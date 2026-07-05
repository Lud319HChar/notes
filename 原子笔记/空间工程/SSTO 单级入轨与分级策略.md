---
title: SSTO 单级入轨与分级策略
tags: [空间工程, 火箭设计, SSTO, 分级, 发射策略]
category: 原子笔记/空间工程
status: growing
aliases: [SSTO, Single Stage To Orbit, 单级入轨, Staging, 分级火箭, TSTO, 多级火箭]
---

# SSTO 单级入轨与分级策略 SSTO and Staging Strategy

## 概念定义

| 术语 | 全称 | 含义 |
|:---|------|------|
| **SSTO** | Single Stage To Orbit | 航天器不分离任何部件，从地面发射到入轨全程使用同一结构 |
| **TSTO** | Two Stage To Orbit | 两级入轨，第一级分离后第二级继续入轨 |
| **分级 (Staging)** | — | 逐级抛弃燃尽的贮箱和发动机，减轻后续飞行中的死重 |

SSTO 是航天工程师的"圣杯"——如果能做到，意味着航天器像飞机一样：加满燃料→起飞→入轨→返回→加燃料→再飞。无需组装、无需海上回收船、无需丢弃昂贵的发动机。

## 为什么要分级？

分级是 前置：[[齐奥尔科夫斯基火箭方程 Tsiolkovsky Rocket Equation]] 的直接推论。

**问题**：LEO 入轨需 ΔV ≈ 9.4 km/s(含重力和气动损失约 1.5–2.0 km/s)。单级火箭能否做到？

假设化学火箭 Isp = 350s(LOX/RP-1 真空中等水平)、结构比 ε = 0.10(结构质量占总质量 10%)：

$$\Delta V_{max} = I_{sp} \times g_0 \times \ln\left(\frac{1}{\varepsilon}\right) \approx 350 \times 9.8 \times \ln(10) \approx 7.9 \text{ km/s}$$

**不够入轨。** 即使优化到 ε = 0.08、Isp = 450s(液氢液氧)：

$$\Delta V_{max} \approx 450 \times 9.8 \times \ln(12.5) \approx 11.1 \text{ km/s}$$

仅勉强跨越门槛，但实际工程中重力损失、气动损失、推力矢量控制等会吃掉 1.5–2 km/s，安全裕度几乎为零。

**解决方案：分级**——抛掉第一级贮箱和发动机后，第二级计算 ε 时只算自身结构，不再背负第一级的死重。Falcon 9 一级干质量 ~27 吨，如果这 27 吨跟着二级一起飞全程，入轨基本不可能。

## SSTO 的可行性条件

SSTO 要可行，必须同时满足三个苛刻条件：

1. **极高结构比**： $\varepsilon < 0.05$（结构质量 < 总质量的 5%）。推进剂占比 > 95%，结构与有效载荷共享剩余的 < 5%
2. **高 Isp**：$\ge 400$ s（接近化学火箭上限，LOX/LH2 级别）
3. **极低干质量**：贮箱、热防护、发动机、航电的总质量被极度挤压

历史上 SSTO 概念项目：

| 项目 | 年代 | 方案 | 结局 |
|:---|:---:|------|------|
| **VentureStar / X-33** | 1996–2001 | 洛克希德·马丁，升力体+气动塞式喷管发动机(aerospike)，复合液氢贮箱 | 碳纤维液氢贮箱多次分层失效，NASA 取消 |
| **Skylon / SABRE** | 1990s–至今 | Reaction Engines，预冷吸气火箭发动机(大气层内吸空气作氧化剂→闭循环液氧入轨) | 概念阶段；2019 年关键预冷器试验成功，但全尺寸发动机和机身融资未落实[待核实] |
| **Delta Clipper / DC-X** | 1991–1996 | 麦道，垂直起降(VTVL)验证机，1/3 缩比 | 验证了 VTVL 可行性（SpaceX 后来的技术路线），但从未以 SSTO 为设计目标 |
| **Starship** | 2020s–至今 | SpaceX，不锈钢壳体+全流量分级燃烧 Raptor，完全可复用 | 严格说是 TSTO(Super Heavy 第一级)，但 Ship 自身接近 SSTO 从 LEO 到火星的能力 |

> **关键结论**：SSTO 的困难不是物理定律禁止它，而是工程上接近材料与推进技术的极限边界。分级是更务实的工程方案——牺牲了"全机复用"的优雅，换取了可靠性和有效载荷能力。

## 与非火箭发射的关系

所有 同类：[[非火箭发射系统 MOC]] 中的方案，逻辑上都是某种 SSTO：

| 方案 | SSTO 等价性 | 解释 |
|------|:---:|------|
| 同类：[[太空电梯 Space Elevator]] | **终极 SSTO** | 升降舱沿缆绳从地面直达 GEO，不分离任何部件。电梯舱是 SSTO 的物理实现，只是加速方式换成了电能慢爬 |
| 同类：[[天钩 Skyhook 动量交换绳系]] | **将 SSTO 拆分为两步** | 天钩本身是轨道级"第二级"，发射器只需 SSTO 到亚轨道(Mach 10–12)——大幅降低了 SSTO 的 ΔV 需求 |
| 同类：[[质量加速器 Mass Driver]] | **地面 SSTO** | 所有加速在地面完成，载荷仅携带上面级圆化轨道 |
| 同类：[[发射环 Launch Loop]] | **SSTO 的分布式实现** | 加速分散在数百公里长的环中，G 力可低至 3G |

> 非火箭方案的本质洞察：化学火箭 SSTO 困难是因为"自带全部推进剂做全 ΔV"，而非火箭方案将 ΔV 分解为"地面段 + 轨道段"或"基础设施供能"，使每次发射的载荷不再背负整个系统的结构质量。

## KSP 经验

**RAPIER 引擎 SSTO 设计**是 Kerbal 玩家的经典挑战：

| 阶段 | RAPIER 模式 | 高度 | Isp | 关键 |
|:---|:---|:---:|:---:|------|
| 大气爬升 | 喷气模式(吸气) | 0→23 km | ~3200s | 利用大气中的氧化剂，Isp 极高，节省液氧质量 |
| 模式切换 | 切换至闭循环 | ~23–25 km | 骤降至 305s | 空气稀薄后必须自带氧化剂，Isp 断崖式下降 |
| 入轨冲刺 | 闭循环 | 25 km→轨道 | 305s | 纯火箭模式，考验剩余 ΔV 是否足够圆化轨道 |

KSP 直观展示了 SSTO 设计的"走钢丝"特性：推重比极低(喷气模式推力仅够维持平飞)、Isp 切换点的精准把控(太早切→剩余 ΔV 不足、太晚切→进气不足发动机熄火)、气动外形对 ΔV 损失的巨大影响。

## 语义链接网络

- `前置：[[齐奥尔科夫斯基火箭方程 Tsiolkovsky Rocket Equation]]` — 分级是方程的数学推论
- `前置：[[化学火箭 Chemical Rocket]]` — SSTO 的基准技术平台
- `同类：[[非火箭发射系统 MOC]]` — 非火箭方案逻辑上都是 SSTO 或其等价实现
- `相关：[[比冲 Isp 与推进效率]]` — Isp 是 SSTO 可行性的关键参数
- `相关：[[有效载荷 Payload]]` — SSTO 的致命代价通常是有效载荷比极低
- `但见：[[太空电梯 Space Elevator]]` — 地面直达 GEO 的终极 SSTO
- `但见：[[天钩 Skyhook 动量交换绳系]]` — 将 SSTO 问题拆分为亚轨道 SSTO + 轨道动量交换

---

## 引用格式

### 中文 GB/T 7714-2015

[1] TSIOLKOVSKY K E. Exploration of outer space by means of rocket devices[J]. *Nauchnoe Obozrenie*, 1903(5).

[2] HEPPENHEIMER T A. *Countdown: A history of space flight*[M]. New York: John Wiley & Sons, 1997.

[3] SUTTON G P, BIBLARZ O. *Rocket propulsion elements*[M]. 9th ed. Hoboken: John Wiley & Sons, 2016.

### 英文 APA 7th

[1] Tsiolkovsky, K. E. (1903). Exploration of outer space by means of rocket devices. *Nauchnoe Obozrenie*, (5).

[2] Heppenheimer, T. A. (1997). *Countdown: A history of space flight*. John Wiley & Sons.

[3] Sutton, G. P., & Biblarz, O. (2016). *Rocket propulsion elements* (9th ed.). John Wiley & Sons.

[4] Salkeld, R. (1971). Single-stage shuttles for ground launch and air launch. *Astronautics and Aeronautics*, *9*(3), 44–64.

---

*（内容由AI辅助生成，人工审核）*
*Skylon/SABRE 全尺寸融资状态为 [待核实]*
