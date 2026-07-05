---
title: "DNS 域名系统"
tags: [DNS, 域名解析, MagicDNS, Tailscale, 递归查询, DNS记录]
category: "计算机网�?
status: mature
created: 2026-06-15
updated: 2026-06-15
aliases: [域名系统, Domain Name System, DNS解析, DNS记录类型]
---

# DNS 域名系统

> DNS 是互联网的电话簿——将人类可读的域名翻译为机器可路由的 IP 地址。Tailscale MagicDNS 将这个概念带入私有网络，实现 `hostname` �?`100.x.x.x` 的零配置解析�?
## 定义

**DNS（Domain Name System�?* 是一个层次化、分布式的命名系统，核心功能是将域名（如 `tailscale.com`）解析为 IP 地址（如 `100.78.4.8`）。DNS 使用 UDP 53 端口（标准查询）�?TCP 53 端口（区域传�?大响应），基于树状命名空间逐级委派�?
## 域名空间结构

```
                            .（根域）
           ┌─────────────────┼──────────────────�?          com               org                cn
      ┌────┴────�?           �?            ┌───┴────�?  tailscale   google    wikipedia       edu       com
      �?                                     ┌──┴──�?     www                                    pku  tsinghua
```

完全限定域名（FQDN）：`www.tailscale.com.`（末尾的点表示根域，通常省略）�?
## 两种查询模式

### 递归查询（Recursive�?
客户�?�?本地 DNS 解析器（�?`8.8.8.8`），解析器负责完成全部查询链，最终返回结果给客户端。客户端只做一次请求�?
```mermaid
sequenceDiagram
    participant C as 客户�?    participant R as 递归解析�?br/>�?.8.8.8�?    participant Root as 根服务器
    participant TLD as .com 服务�?    participant Auth as tailscale.com<br/>权威服务�?
    C->>R: www.tailscale.com A?
    R->>Root: www.tailscale.com A?
    Root-->>R: .com 服务器地址
    R->>TLD: www.tailscale.com A?
    TLD-->>R: tailscale.com 权威服务器地址
    R->>Auth: www.tailscale.com A?
    Auth-->>R: 1.2.3.4
    R-->>C: 1.2.3.4
```

### 迭代查询（Iterative�?
递归解析器向根服务器发起查询，根返回下级服务器地址；解析器再向下级发起查询，如此逐级迭代直到获得最终答案。客户端通常不直接做迭代查询�?
| 维度 | 递归 | 迭代 |
|------|------|------|
| 发起�?| 客户�?�?解析器（一次请求） | 解析�?�?各级服务器（多次请求�?|
| 负载 | 解析器承�?| 解析器与各级服务器分�?|
| 客户端感�?| 简单（一�?RTT�?| 不直接暴露给客户�?|

> 实际互联网中，用户侧�?"递归" 和解析器侧的 "迭代" 是协作关系：用户�?`114.114.114.114` 发起递归请求，`114` 在后台走迭代链�?
## DNS 记录类型

| 类型 | 全称 | 用�?| 示例 |
|:---:|------|------|------|
| **A** | Address | 域名 �?IPv4 地址 | `tailscale.com. 300 IN A 1.2.3.4` |
| **AAAA** | IPv6 Address | 域名 �?IPv6 地址 | `tailscale.com. 300 IN AAAA 2001:db8::1` |
| **CNAME** | Canonical Name | 域名别名 �?规范域名 | `www.tailscale.com. CNAME tailscale.com.` |
| **MX** | Mail Exchange | 邮件服务器优先级+域名 | `tailscale.com. MX 10 mail.tailscale.com.` |
| **TXT** | Text | 任意文本（SPF/DKIM/验证�?| `tailscale.com. TXT "v=spf1 include:_spf.google.com ~all"` |
| **NS** | Name Server | 权威 DNS 服务�?| `tailscale.com. NS ns1.dnsimple.com.` |
| **SOA** | Start of Authority | 域的管理信息 | �?DNS、管理员邮箱、序列号、刷新间�?|
| **SRV** | Service | 特定服务的主�?端口 | `_sip._tcp.example.com. SRV 10 60 5060 sip.example.com.` |
| **PTR** | Pointer | IP �?域名（反向解析） | `4.3.2.1.in-addr.arpa. PTR tailscale.com.` |

### CNAME 的栽坑后�?
`CNAME` 不能与其他记录共存（RFC 1034）。如果一个域名已�?`CNAME`，则不能同时�?`A` �?`MX` 记录。这在配�?CDN + 邮件时会踩坑：`example.com CNAME cdn.example.net` 会导�?`example.com MX` 被忽略，邮件投递失败�?
## Tailscale MagicDNS 原理

MagicDNS �?Tailscale 内置的私�?DNS 解析器，实现 `hostname` �?`100.x.x.x` 的自动映射�?
### 工作原理

```mermaid
flowchart LR
    A["本地应用<br/>ping my-server"] --> B["本地 DNS 请求<br/>my-server �??"]
    B --> C["Tailscale DNS 代理<br/>100.100.100.100"]
    C --> D["查询 Tailscale<br/>协调服务�?]
    D --> E["返回: my-server = 100.78.4.8"]
    E --> F["解析完成<br/>流量�?WireGuard 隧道"]
```

关键机制�?
| 组件 | 作用 |
|------|------|
| **100.100.100.100** | Tailscale 在每台设备上监听�?DNS 代理地址（MagicDNS 入口�?|
| **split DNS** | 仅对 `ts.net` 域名�?`hostname` �?MagicDNS 解析，其他域名仍走系�?DNS |
| **协调服务�?* | 维护 `hostname �?Tailscale IP` 的映射表，设备上�?下线实时更新 |
| **hostname 来源** | 取设备的 OS hostname，在 Tailscale admin console 可自定义 |

### 使用示例

```bash
# 开�?MagicDNS（默认启用）
tailscale up --accept-dns

# 直接通过 hostname 访问
ssh user@my-server          # 自动解析�?100.78.4.8
ping my-workstation         # 自动解析�?100.95.3.12

# 完整域名格式
ssh user@my-server.tailnet-name.ts.net
```

### 与系�?DNS 的协�?
Tailscale DNS 代理采用 split-horizon 策略，不会劫持全局 DNS�?
```
�?Tailscale 域名（baidu.com）→ 系统 DNS�?92.168.1.1 / 114.114.114.114�?Tailscale 主机名（my-server）→ MagicDNS�?00.100.100.100�?ts.net 域名（my-server.tailnet.ts.net）→ MagicDNS
```

## 信息权重

| 内容 | 权重 |
|------|:---:|
| DNS 记录类型（A/CNAME/MX/TXT�?| S |
| 递归 vs 迭代查询 | A |
| Tailscale MagicDNS 原理 | S |
| CNAME 共存限制 | B |

前置：[[远程连接技�?MOC]]、[[OSI 七层模型�?TCP-IP 四层模型]]（L7 应用层）
深入：[[Tailscale 内网穿透原理与配置]]（MagicDNS 依赖 Tailscale 网络层）
同类：[[IP 地址与子网划分]]（DNS 解析的目标是 IP�?应用于：[[TLS-SSL 加密原理]]（证书验证依�?DNS�?