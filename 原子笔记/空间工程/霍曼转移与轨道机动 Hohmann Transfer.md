---
title: 霍曼转移与轨道机动
tags:
  - 空间工程
  - 轨道力学
  - 轨道转移
  - 轨道机动
  - 交会对接
category: 原子笔记/空间工程
status: growing
aliases:
  - Hohmann Transfer
  - 霍曼转移轨道
  - Orbital Maneuver
  - 轨道机动
  - 双椭圆转移
  - Bi-elliptic Transfer
  - 霍曼轨道
created: 2026-06-21
ai_generated: true
---

# 霍曼转移与轨道机动

## 概念定义

**霍曼转移**（Hohmann Transfer）是两个同心共面圆轨道之间能量最省的轨道转移方式。由德国工程师 Walter Hohmann 于 1925 年在著作《天体的可达性》（*Die Erreichbarkeit der Himmelskörper*）中首次提出。

核心操作：在初始轨道和目标轨道之间的椭圆转移轨道上施加**两次切向速度脉冲**——
1. 第一次脉冲：从内圆轨道加速进入椭圆转移轨道（近地点）
2. 第二次脉冲：在椭圆轨道的远地点（即目标轨道半径处）再次加速，将轨道圆化为目标圆轨道

**双椭圆转移**（Bi-elliptic Transfer）：由 Ary Sternfeld 于 1934 年提出。当初始轨道与目标轨道的半径比 **> 11.94** 时，采用三次脉冲的双椭圆转移反而比两次脉冲的霍曼转移更省能。原理是先将航天器推到远超目标轨道的极高远地点，在那里以极低速度完成倾角或轨道面变更。

## 核心公式

两次切向脉冲的 ΔV 之和：

$$\Delta V_{\text{total}} = \Delta V_1 + \Delta V_2$$

$$\Delta V_1 = \sqrt{\frac{\mu}{r_1}} \left( \sqrt{\frac{2r_2}{r_1 + r_2}} - 1 \right)$$

$$\Delta V_2 = \sqrt{\frac{\mu}{r_2}} \left( 1 - \sqrt{\frac{2r_1}{r_1 + r_2}} \right)$$

其中 $r_1$ 为初始圆轨道半径，$r_2$ 为目标圆轨道半径，$\mu$ 为中心天体的引力参数。

**转移时间**（半椭圆轨道周期）：

$$T_{\text{transfer}} = \pi \sqrt{\frac{a^3}{\mu}}$$

其中 $a = (r_1 + r_2) / 2$ 是转移椭圆的半长轴。

## 轨道机动类型

| 机动类型 | 脉冲次数 | 适用条件 | 特点 |
|:---|:---:|:---|:---|
| 霍曼转移 | 2 | 任意半径比 | 共面圆轨道间能量最省 |
| 双椭圆转移 | 3 | 半径比 > 11.94 | 时间更长但 ΔV 更低 |
| 平面变更 | 1-2 | 需改变轨道倾角 | 最好在远地点做（速度低） |
| 组合机动 | 2-3 | 同时改变倾角和高度 | 在霍曼远地点同步平面变更 |
| 低推力螺旋 | 连续 | 电推进航天器 | 低推力长时间，ΔV 代价高于脉冲 |

## 与非火箭发射的交叉

1. **天钩对接**：天钩捕获亚轨道载荷天然是霍曼交会问题。载荷从亚轨道进入天钩末端需要精确轨道相位匹配，本质上即二体交会（rendezvous）问题。

2. **发射环出口**：发射环出口速度约 8 km/s，已接近 LEO 轨道速度。可直接入轨，但仍需相位对准——环的安装纬度决定了轨道倾角。

3. **轨道类型体系中的 GTO**：地球同步转移轨道（GTO）本质就是霍曼转移轨道——近地点在 LEO 高度，远地点在 GEO 高度（35786 km），卫星在远地点自行圆化为 GEO。

4. **ΔV 预算的核心组成**：行星际霍曼转移 ΔV 之和是 ΔV 地图（ΔV map）的核心骨架。

## KSP 游戏体现

- **ΔV map** 的核心就是各天体之间霍曼转移 ΔV 的逐级累加
- **Mun / Minmus 转移窗口**：KSP 中的转移窗口规划器本质是计算相位角，确保航天器到达远地点时目标天体恰好在那里
- **直接上升 vs 霍曼转移**：KSP 玩家常面临的取舍——直接上升更快但 ΔV 浪费巨大，霍曼转移最省但需要精确的时机把握
- **Alexmoon's Transfer Window Planner**：KSP 社区经典 mod，背后就是霍曼转移的数值求解

## 语义链接

- `前置：[[轨道类型体系 Orbital Regime]]` — GTO 本质即霍曼转移轨道
- `前置：[[齐奥尔科夫斯基火箭方程 Tsiolkovsky Rocket Equation]]` — ΔV 的计算基础
- `应用：[[天钩 Skyhook 动量交换绳系]]` — 天钩对接需要精确轨道相位匹配
- `相关：[[ΔV 速度增量预算 Delta-V Budget]]` — 霍曼 ΔV 是预算的核心组成
- `同类：[[重力助推 Gravity Assist]]` — 两种不同的"省燃料"策略：一个是轨道机动最省，一个是借行星引力省

## 来源

1. Hohmann, W. (1925). *Die Erreichbarkeit der Himmelskörper*. Oldenbourg.
2. Bate, R.R., Mueller, D.D. & White, J.E. (1971). *Fundamentals of Astrodynamics*. Dover Publications.
3. Sternfeld, A. (1934). Sur les trajectoires permettant d'approcher d'un corps attractif central à partir d'une orbite keplérienne donnée. *Comptes rendus de l'Académie des sciences*, 198, 711-713.
4. Vallado, D.A. (2013). *Fundamentals of Astrodynamics and Applications* (4th ed.). Microcosm Press.

---

> *本篇由 AI 辅助生成，基于用户提供的笔记框架扩展。ΔV 公式数学推导路径标注 `[AI推断]`，建议交叉核对原始教材。双椭圆半径比临界值 11.938765 来自 Sternfeld 原始推导，数字精度标注 `[待核实]`。*
