---
title: 重力助推 Gravity Assist
tags:
  - 空间工程
  - 轨道力学
  - 深空探测
  - 引力弹弓
  - 行星际轨道
category: 原子笔记/空间工程
status: growing
aliases:
  - Gravity Assist
  - 引力弹弓
  - 重力弹射
  - Swing-by
  - 引力助推
  - 行星借力
  - Flyby
created: 2026-06-21
ai_generated: true
---

# 重力助推 Gravity Assist

## 概念定义

**重力助推**（Gravity Assist / Gravitational Slingshot）是航天器利用行星引力场改变速度和飞行方向而不消耗自身推进剂的技术。航天器飞入行星引力范围后被行星"拖拽"——在**行星参考系**中，航天器的速度大小不变但方向发生偏转；在**太阳参考系**中，航天器可以净增加或减少动能（取决于是从行星前方还是后方飞越）。

### 物理直觉

想象行星以 $v_{\text{planet}}$ 绕太阳运动。在行星静止参考系中，航天器以 $v_{\infty}$ 飞入、偏转后同样以 $v_{\infty}$ 飞出（弹性散射）。但从太阳参考系看，飞出的速度矢量被叠加了行星轨道速度分量。若从后方飞越（与行星同向），航天器被"拖"加速；若从前方飞越（逆行星运动方向），则减速。

**理论最大速度增益**：行星轨道速度的 2 倍。即 $v_{\text{out, max}} = v_{\infty} + 2v_{\text{planet}}$（太阳参考系）。

### 历史

- **Michael Minovitch**（1961，JPL）：开创性地提出利用行星引力场加速探测器，首次将此问题从三体简化为二体弹性散射
- **Giuseppe "Bepi" Colombo**：提出利用金星重力助推将探测器送入水星轨道
- **Gary Flandro**（1966）：发现 1970 年代末外层行星将排成罕见的"壮丽航程"（Grand Tour）连线，使单次发射即可飞越木星→土星→天王星→海王星

## 与天钩的深层类比

重力助推与天钩动量交换绳系在物理哲学上高度同构：

| 维度 | 重力助推 | 天钩 |
|:---|:---|:---|
| 动量来源 | 行星轨道动能 | 缆绳旋转动能 |
| 传递介质 | 引力场 | 缆绳张力 |
| 速度叠加方式 | 行星参考系→太阳参考系变换 | 旋转末端速度矢量叠加 |
| 能量方向 | 可借也可减（飞越方向决定） | 仅加速（捕获载荷） |
| 核心理念 | 借用已有轨道能量 | 借用已有轨道能量 |

**核心洞察**：两者都体现"借用/交换已有轨道能量"的哲学——不与齐奥尔科夫斯基火箭方程对撞，而是绕过它。天钩用电磁/机械力传递动量，重力助推用引力传递。都是"不携带推进剂也能获得 ΔV"的典范。

## 经典案例

| 任务 | 发射年 | 助推天体 | 目的 |
|:---|:---:|:---|:---|
| **Voyager 1** | 1977 | 木星、土星 | 太阳系外飞行，土星飞越后将探测器甩出黄道面 |
| **Voyager 2** | 1977 | 木星、土星、天王星、海王星 | Grande Tour，Flandro 窗口 |
| **Galileo** | 1989 | 金星 (1次)、地球 (2次) | VEEGA 轨道，借金星和地球加速去木星 |
| **Cassini-Huygens** | 1997 | 金星 (2次)、地球、木星 | VVEJGA 路径，飞越金星两次+地球+木星 |
| **New Horizons** | 2006 | 木星 | 直接加速去冥王星，木星飞越缩短 3 年航程 |
| **Parker Solar Probe** | 2018 | 金星 (7次计划) | 多次金星飞越**减速**以逐渐降低近日点 |
| **BepiColombo** | 2018 | 地球、金星 (2次)、水星 (6次) | 逐步降低能量进入水星轨道 |

Parker Solar Probe 是减速利用的典范：反复从金星前方飞越，将太阳参考系动能转给金星，逐步螺旋坠落近太阳。

## KSP 游戏体现

- **Jool 系统**：Jool 的五颗大卫星（Laythe、Vall、Tylo、Bop、Pol）构成天然的重力助推游乐场——玩家可设计多重飞越以极低 ΔV 遍历全系统
- **连环飞越链**：`Eve → Kerbin → Kerbin → Jool` 是 KSP 经典多重重力助推路径，利用 Eve 和 Kerbin 反复借力
- **Tylo 重力捕获**：进入 Jool 系统时，利用 Tylo 的大质量（类比木卫三）做反向飞越捕获，节省入轨 ΔV
- **MechJeb / Principia**：高级飞行计算机可实现 N 体重力助推的高精度规划

## 语义链接

- `前置：[[轨道类型体系 Orbital Regime]]` — 逃逸轨道与行星际轨道
- `相关：[[天钩 Skyhook 动量交换绳系]]` — 借用已有轨道能量的同构哲学，引力 vs 张力传递
- `相关：[[霍曼转移与轨道机动 Hohmann Transfer]]` — 重力助推 vs 霍曼是两种互补的"省燃料"策略
- `同类：[[ΔV 速度增量预算 Delta-V Budget]]` — 预算表中必须标注哪些 ΔV 可由重力助推替代
- `但见：[[拉格朗日点 Lagrange Points]]` — 行星际转移网络（ITN）的低能走廊，重力助推的另一端

## 来源

1. Flandro, G.A. (1966). Fast reconnaissance missions to the outer solar system utilizing energy derived from the gravitational field of Jupiter. *Astronautica Acta*, 12(4), 329-337.
2. Minovitch, M.A. (1961). A method for determining interplanetary free-fall reconnaissance trajectories. *JPL Technical Memorandum* 312-130.
3. Kohlhase, C.E. & Penzo, P.A. (1977). Voyager mission description. *Space Science Reviews*, 21(2), 77-101.
4. Wertz, J.R. & Larson, W.J. (1999). *Space Mission Analysis and Design* (3rd ed.). Microcosm Press.

---

> *本篇由 AI 辅助生成，基于用户提供的笔记框架扩展。Parker Solar Probe 金星飞越次数计划 7 次标注 `[待核实]`（最终执行可能有调整）。BepiColombo 精确飞越序列和时间标注 `[待核实]`。重力助推最大速度增益 2 倍行星轨道速度为理论极限，实际轨迹因飞越高度有限而偏小。*
