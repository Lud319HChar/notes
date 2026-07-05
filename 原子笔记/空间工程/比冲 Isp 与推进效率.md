---
title: 比冲 Isp 与推进效率
tags: [空间工程, 推进系统, 比冲, 推进效率, 发动机]
category: 原子笔记/空间工程
status: growing
aliases: [Specific Impulse, Isp, 比推力, 比冲量, Propulsion Efficiency, 推进效率]
---

# 比冲 Isp 与推进效率 Specific Impulse and Propulsion Efficiency

## 概念定义

**比冲(Isp)**是衡量火箭发动机推进剂利用效率的核心参数，定义为单位质量推进剂产生的冲量：

$$I_{sp} = \frac{F}{\dot{m} \times g_0}$$

其中 $F$ 为推力(N)、 $\dot{m}$ 为推进剂质量流量(kg/s)、 $g_0$ = 9.80665 m/s²。单位为**秒(s)**。

**物理意义**：1 kg 推进剂能产生 1 kgf(9.8 N)推力持续多少秒。例如 Isp = 300 s 意味着每 kg 推进剂可维持 1 kgf 推力达 300 秒。

**有效排气速度**： $v_e = I_{sp} \times g_0$ 是推进剂相对于火箭的排气速度，在前置：[[齐奥尔科夫斯基火箭方程 Tsiolkovsky Rocket Equation]] 中，Isp 直接影响 ΔV——Isp 每提高一倍，同样质量比下的 ΔV 翻倍。这就是为什么推进工程师穷尽一生追求更高 Isp。

## 各类推进系统 Isp 范围对比

| 推进类型 | Isp 范围 (s) | 典型发动机/代表 | 关键特征 |
|:---|:---:|------|------|
| **固体火箭** | 250–300 | 航天飞机 SRB、Ariane 5 助推器 | 结构最简单，可长期储存，不可节流 |
| **LOX/RP-1 液体** | 300–350 | Falcon 9 Merlin 1D (282s 海平面 / 311s 真空) | 密度比冲高，贮箱紧凑，煤油结焦限制复用 |
| **LOX/CH4 液体** | 330–380 | Starship Raptor (330s 海平面 / 380s 真空) | 结焦少→复用性好，火星 ISRU 可行 |
| **LOX/LH2 液体** | 400–460 | RL-10 (465s 真空，**化学火箭最高**) | 最高 Isp 化学组合，但 LH2 密度极低→贮箱巨大 |
| **UDMH/N₂O₄** | 270–320 | 长征系列、Proton 上面级 | 自燃、常温储存，但剧毒 |
| **核热推进** | 800–1000 | NERVA (目标 900s) | 氢工质被核反应堆加热，Isp 为化学火箭 2 倍 |
| **电推进 (霍尔/离子)** | 1500–5000 | Dawn 离子引擎 (4200s)、Starlink 霍尔推进器 | 极高 Isp，但推力仅毫牛级，需长时间加速 |
| **电推进 (VASIMR)** | 3000–30000 [AI推断] | 可变比冲磁等离子体火箭 | 可调 Isp/推力比，需大功率电源 |

> **H₂ 的天然优势**：氢气的声速在所有气体中最高( $\sqrt{\gamma RT / M}$ 中 $M$=2 为最小分子量)，这使氢工质的排气速度天然高于其他工质。同类：[[光气炮 Light Gas Gun]] 正是利用同一物理原理——轻气体(氢/氦)的高声速允许多倍于化学火箭的出口速度。

## Isp 选择：推力 vs 效率的权衡

高 Isp 不总是更好——Isp 与推力之间存在根本矛盾：

| 推进类型 | Isp (s) | 推力量级 | 典型任务 |
|:---|:---:|:---:|------|
| 固体火箭 | 250–300 | MN 级 | 起飞助推、导弹 |
| 液体火箭 | 300–460 | MN 级 | 入轨发射、上面级 |
| 核热推进 | 800–1000 | kN 级 | 深空转移、火星货运 |
| 电推进 | 1500–5000 | mN 级 | 在轨维持、深空巡航 |

- **发射段**需要高推力(克服重力)→必须用化学火箭(Isp 低但推力大)
- **深空巡航段**推力不重要(已入轨)→电推进的高 Isp 大幅降低推进剂需求
- 这就是"两个 ΔV 世界"：近天体(化学火箭主场)和深空(电推进主场)

## 在 KSP 中的体现

| KSP 引擎 | Isp (游戏内) | 对应现实 |
|:---|:---:|------|
| LV-T45 "Swivel" / LV-T30 "Reliant" | 265–320s | LOX/RP-1 |
| RE-L10 "Poodle" | 350s (真空) | LOX/LH2 上面级 |
| LV-N "Nerv" 核引擎 | 800s | NERVA 核热推进 |
| IX-6315 "Dawn" 离子引擎 | 4200s | 电推进 |
| CR-7 RAPIER | 3200s (喷气) / 305s (闭循环) | SABRE 预冷吸气火箭概念 |

- **真空 vs 海平面 Isp 差异**：KSP 直观展示同一引擎在海平面和真空的 Isp 差异(喷管扩张比优化的结果)——真空优化喷管的排气在大气层中会产生过膨胀损失
- **RAPIER 双模式**：喷气模式 Isp 极高(3200s)但不产生氧化剂消耗，闭循环模式 Isp 骤降至 305s——生动的 Isp-推力权衡案例

## 语义链接网络

- `前置：[[齐奥尔科夫斯基火箭方程 Tsiolkovsky Rocket Equation]]` — Isp 是火箭方程中唯一由推进技术决定的参数
- `后代：[[化学火箭 Chemical Rocket]]` — Isp 是化学火箭分类和性能对比的主轴
- `同类：[[电推进 Electric Propulsion]]` — 高 Isp(1500–5000s)低推力推进方案
- `同类：[[核热推进 Nuclear Thermal Propulsion]]` — Isp 800–1000s，化学与电推进之间的桥梁
- `相关：[[光气炮 Light Gas Gun]]` — 轻气体高 Isp 优势来自同一物理学(声速 √γRT/M)
- `相关：[[有效载荷 Payload]]` — Isp 提高直接降低所需推进剂质量，提升有效载荷比
- `相关：[[SSTO 单级入轨与分级策略]]` — SSTO 可行性的关键门槛是 Isp ≥ 400s + 极低结构比

---

## 引用格式

### 中文 GB/T 7714-2015

[1] SUTTON G P, BIBLARZ O. *Rocket propulsion elements*[M]. 9th ed. Hoboken: John Wiley & Sons, 2016.

[2] TURNER M J L. *Rocket and spacecraft propulsion: Principles, practice and new developments*[M]. 3rd ed. Berlin: Springer, 2009.

### 英文 APA 7th

[1] Sutton, G. P., & Biblarz, O. (2016). *Rocket propulsion elements* (9th ed.). John Wiley & Sons.

[2] Turner, M. J. L. (2009). *Rocket and spacecraft propulsion: Principles, practice and new developments* (3rd ed.). Springer. https://doi.org/10.1007/978-3-540-69203-4

[3] Heister, S. D., Anderson, W. E., Pourpoint, T. L., & Cassady, R. J. (2019). *Rocket propulsion*. Cambridge University Press. https://doi.org/10.1017/9781108381376

---

*（内容由AI辅助生成，人工审核）*
