---
title: "TLS-SSL 加密原理"
tags: [TLS, SSL, 加密, 证书, CA, Noise协议, WireGuard, Tailscale]
category: "计算机网�?
status: mature
created: 2026-06-15
updated: 2026-06-15
aliases: [TLS握手, SSL/TLS, 传输层安�? Noise Protocol, 证书链]
---

# TLS/SSL 加密原理

> TLS 是互联网安全的基石——每�?HTTPS 连接、每�?WireGuard 隧道都在用它（或其精神后�?Noise 协议）。理解握手过程才能真正理解证书错误的根因�?
## 定义

**TLS（Transport Layer Security�?* 是位�?TCP 之上的加密协议，提供通信双方�?*身份认证**�?*数据加密**�?*完整性校�?*。SSL 是其前身（已废弃），TLS 1.3（RFC 8446）是当前最新版本�?
## TLS 握手过程

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server

    Note over C,S: 1. ClientHello
    C->>S: ClientHello<br/>支持加密套件列表<br/>客户端随机数<br/>TLS版本

    Note over S,C: 2. ServerHello + 证书
    S-->>C: ServerHello<br/>选定加密套件<br/>服务器随机数
    S-->>C: 证书�?br/>（服务器证书 �?中间CA �?根CA�?
    Note over C: 3. 证书验证
    C->>C: 验证证书�?br/>检查有效期/域名匹配<br/>CRL/OCSP吊销检�?
    Note over C,S: 4. 密钥交换
    C->>S: ClientKeyExchange<br/>（ECDHE公钥 / 预主密钥�?    C->>S: ChangeCipherSpec + Finished

    Note over S: 5. 确认
    S-->>C: ChangeCipherSpec + Finished

    Note over C,S: 6. 加密通信开�?    C->>S: Application Data（加密）
```

### 各阶段详�?
#### 1. ClientHello

客户端发送：
- 支持�?TLS 版本（最�?TLS 1.2，推�?1.3�?- 支持的加密套件列表（�?`TLS_AES_256_GCM_SHA384`�?- 客户端随机数�?2 字节�?- 可选：SNI（Server Name Indication）指示目标域�?
#### 2. ServerHello + 证书

服务端返回：
- 选定的加密套�?- 服务器随机数�?2 字节�?- **证书�?*：服务器证书 �?中间 CA 证书 �?�?CA 证书

#### 3. 证书验证（关键安全环节）

客户端验证链�?```
服务器证书（www.example.com�?  �?签发者签名验�?中间 CA（Let's Encrypt R3�?  �?签发者签名验�?�?CA（ISRG Root X1�?�?客户端预置信任的根证书库
```

| 检查项 | 失败后果 |
|--------|---------|
| 证书有效�?| `NET::ERR_CERT_DATE_INVALID`（过�?未生效） |
| 域名匹配（CN/SAN�?| `NET::ERR_CERT_COMMON_NAME_INVALID` |
| 签发者签名链 | `NET::ERR_CERT_AUTHORITY_INVALID`（自签名/不受信任�?|
| 吊销状态（CRL/OCSP�?| `NET::ERR_CERT_REVOKED` |

> **栽坑后果**：自�?DERP 节点时，如果 SSL 证书配置错误（域名不匹配、证书链不完整），Tailscale 客户端会拒绝连接——排查时需�?`openssl s_client -connect derp.example.com:443` 逐级检查证书链�?
#### 4. 密钥交换

- **ECDHE**（TLS 1.3 强制）：使用椭圆曲线 Diffie-Hellman 临时密钥交换，提供前向安全性（服务器私钥泄露不影响历史会话�?- 客户端和服务端各自生�?ECDHE 密钥对，交换公钥后推导出共享�?**预主密钥（Pre-Master Secret�?*
- 预主密钥 + ClientRandom + ServerRandom �?**主密钥（Master Secret�?*
- 主密钥派生出：客户端写入密钥、服务端写入密钥、MAC 密钥�?
**前向安全性（Forward Secrecy�?*：即使服务器长期私钥泄露，也无法解密历史会话——因为每次会话的 ECDHE 临时密钥不存储，会话结束后即销毁�?
## 证书�?CA

| 概念 | 角色 | 示例 |
|------|------|------|
| **�?CA** | 信任锚点，自签名证书 | ISRG Root X1、DigiCert Global Root CA |
| **中间 CA** | 由根 CA 签发，签发终端证�?| Let's Encrypt R3、Cloudflare Inc ECC CA-3 |
| **终端证书** | 网站/服务使用的证�?| `*.tailscale.com`、`derp.example.com` |

> 证书透明度（Certificate Transparency, CT）：CA 签发证书时必须提交到公开�?CT 日志服务器，浏览器可检�?CT 日志确认证书合法性，防止 CA 被入侵后私签证书�?
## WireGuard �?Noise 协议框架

WireGuard 不使�?TLS，而是采用 **Noise Protocol Framework** 设计的自定义握手协议——更轻量、更安全、握手仅 1-RTT�?
### Noise 协议核心理念

Noise 是一个用于设计加密握手协议的**框架**，而非单一协议。它提供基础模式（`NN`/`NK`/`KK` 等）和密码学原语组合方式，WireGuard 选择�?`Noise_IKpsk2` 模式�?
| Noise 模式 | WireGuard 映射 |
|-----------|---------------|
| **I** = 发起者静态密钥立即发�?| 客户端立即发送自己的公钥 |
| **K** = 应答者静态密钥已�?| 客户端已预知服务器公钥（配置�?`[Peer]` 中） |
| **psk2** = 预共享密钥模�?| 可选的额外对称密钥�?|

### WireGuard 1-RTT 握手

```mermaid
sequenceDiagram
    participant I as Initiator<br/>（客户端�?    participant R as Responder<br/>（服务器�?
    Note over I: 已预�?R 的公�?
    I->>R: Initiation<br/>（临时公�?+ 静态公�?+ 时间�?br/>�?R 的公钥加密）
    Note over R: 解密后验证身�?br/>推导会话密钥

    R-->>I: Response<br/>（临时公�?+ 用会话密钥加密的�?payload�?    Note over I: 验证并推导会话密�?
    Note over I,R: 握手完成�?-RTT�?br/>后续数据用会话密�?AEAD 加密
```

| WireGuard 握手 vs TLS 握手 |
|---|
| 握手 1-RTT（TLS 1.3 1-RTT 最小，1.2 需 2-RTT�?|
| 固定加密套件：Curve25519 + ChaCha20-Poly1305 + BLAKE2s（TLS 需协商套件�?|
| 无证书链——公钥即身份（TLS 需 X.509 证书链验证） |
| 无前向安全性妥协——定时重新握手重置会话密�?|

### Tailscale �?Noise 之上的扩�?
Tailscale �?WireGuard 基础上增加了�?- **协调�?*：Tailscale 协调服务器分发节点公钥和端点信息（替代手动填�?WireGuard `[Peer]`�?- **DERP**：握手前先通过 HTTPS 连接 DERP 传输 Noise 握手包（NAT 穿透失败时降级路径�?- **节点密钥 vs 设备密钥**：设备密钥（长期）用于身份认证，节点密钥（短期，定时轮换）用�?WireGuard 加密

## 信息权重

| 内容 | 权重 |
|------|:---:|
| TLS 握手五阶�?| S |
| 证书链验�?| S |
| 前向安全性原�?| A |
| WireGuard/Noise 协议框架 | S |
| DERP SSL 证书配置栽坑 | B |

前置：[[远程连接技�?MOC]]、[[OSI 七层模型�?TCP-IP 四层模型]]（L6 表示层）
深入：[[Tailscale 内网穿透原理与配置]]（WireGuard + Noise �?Tailscale 中的集成�?同类：[[DNS 域名系统]]（证书验证依�?DNS�?应用于：[[内网穿透方案对比]]（各方案的加密层差异�?