---
title: "Tailscale 内网穿透原理与配置"
tags: [Tailscale, 内网穿�? DERP, WireGuard, NAT穿�? P2P]
category: "远程连接技�?
status: mature
created: 2026-06-15
updated: 2026-06-15
aliases: [Tailscale 配置, Tailscale DERP, Tailscale 直连]
---

# Tailscale 内网穿透原理与配置

> Tailscale 基于 WireGuard 构建 Mesh 网络，优�?P2P 直连，降级时�?DERP 中继�?
## 定义

Tailscale 是在 WireGuard 之上叠加了协调层（Coordination Server）和中继层（DERP）的零配�?VPN 方案。每台设备生�?WireGuard 密钥对，由协调服务器分发公钥和节点信息，节点间尝�?UDP 打洞建立直连；打洞失败则通过 DERP（Detoured Encrypted Routing Protocol）中继服务器转发流量�?
## 两种传输模式

| 模式 | 数据路径 | 延迟 | 带宽 | 触发条件 |
|------|---------|------|------|---------|
| **P2P 直连** | 端到�?WireGuard 隧道 | 物理延迟 + 加密开销 | 受限于两端带�?| NAT 打洞成功 |
| **DERP 中继** | �?�?DERP 服务�?�?�?| 物理延迟 + 中继转发 | 受限�?DERP 服务器带�?| NAT 对称/限制型，打洞失败 |

### DERP 中继的性能代价

以实际诊断案例为例：Mac（国内）�?东京 DERP �?Windows PC（国内），单程增�?80-120ms。意味着每帧画面的往返至少增�?160-240ms，这对实时交互是灾难性的�?
Tailscale 状态命令可确认当前模式�?```bash
tailscale status
# 直连示例�?00.78.4.8    mac        active; direct x.x.x.x:41641
# 中继示例�?00.78.4.8    mac        active; relay "tokyo"
```

## 打�?P2P 直连的方�?
### 1. NAT 穿透优�?
- 确保路由器开�?**UPnP** �?**NAT-PMP**（Tailscale 默认使用�?- 在路由器上对 **UDP 41641** 端口做端口转发（Tailscale 默认端口�?- 如果一端有公网 IP，直连概率大幅提�?
### 2. 自建国内 DERP 节点

在国内云服务器（阿里�?腾讯云，最�?1C1G）上部署 DERP�?
```bash
# 1. 安装 Go 环境
# 2. 获取 derper
go install tailscale.com/cmd/derper@latest

# 3. 启动 derper（需 SSL 证书�?derper -hostname=derp.your-domain.com -certmode=manual \
       -certdir=/etc/ssl/derp -stun
```

�?Tailscale ACL（Access Control List）中配置自定�?DERP 地图�?
```json
{
  "derpMap": {
    "Regions": {
      "900": {
        "RegionID": 900,
        "RegionCode": "cn-custom",
        "Nodes": [{
          "Name": "cn-1",
          "RegionID": 900,
          "HostName": "derp.your-domain.com",
          "IPv4": "1.2.3.4"
        }]
      }
    }
  }
}
```

### 3. 使用 Headscale

Headscale �?Tailscale 的开源控制服务器实现。自�?Headscale + 国内 DERP 可实现全链路国内中转，零海外依赖�?
## NAT 类型与直连概�?
| 本端 NAT | 对端 NAT | 直连概率 |
|----------|---------|----------|
| Full Cone | 任意 | 100% |
| Restricted Cone | Full Cone / Restricted Cone | �?|
| Port Restricted | Full Cone | �?|
| Symmetric | Symmetric | 极低（需 DERP�?|

大多数家庭宽带为 Port Restricted �?Symmetric NAT，这�?Tailscale 经常回落 relay 的根本原因�?
前置：[[远程连接技�?MOC]]
深入：[[内网穿透方案对比]]（frp / ZeroTier / WireGuard 等替代方案）
同类：[[TCP vs UDP 传输协议对比]]（WireGuard 底层使用 UDP�?应用于：[[RDP 远程桌面协议与性能调优]]（Tailscale relay 下的 RDP 调优�?