---
title: Gibbs 自由能
tags: [热力学, 热力学函数, 原子笔记]
category: 原子笔记/热力学
standard: v3.1
status: mature
created: 2026-01-01
updated: 2026-01-01
aliases: [Gibbs自由能, Gibbs Free Energy, G]
---



# Gibbs 自由能

**英文**: Gibbs Free Energy

**符号**: $G$

## 定义

Gibbs 自由能是在**等温等压**条件下判断过程自发方向和化学平衡的状态函数：

$$G = H - TS$$

### 微分形式

$$dG = -S \, dT + V \, dp + \sum_i \mu_i \, dn_i$$

其中 $\mu_i$ 为化学势，$n_i$ 为各组分的物质的量。

## 物理意义：最大非 $pV$ 功

等温等压过程中，Gibbs 自由能的变化等于系统所能做的**最大非 $pV$ 功**（如电化学功）：

$$\Delta G = W_{max, non\text{-}pV}$$

这是电池、燃料电池电动势计算的基础。

## 自发过程判据

| 条件 | $\Delta G$ 符号 | 过程方向 |
|------|:--:|------|
| 等温等压、无非 $pV$ 功 | $\Delta G < 0$ | **自发** |
| | $\Delta G = 0$ | 平衡（可逆） |
| | $\Delta G > 0$ | 非自发（需外界做功驱动） |

## Gibbs-Helmholtz 方程

$$\left[\frac{\partial (G/T)}{\partial T}\right]_p = -\frac{H}{T^2}$$

等价形式：$\Delta G = \Delta H - T \Delta S$

## 在工程中的应用

### 燃烧与推进

推进剂燃烧的 $\Delta G$ 决定了理论最大推力。燃烧产物的 Gibbs 自由能最小化 → 化学平衡组分 → 绝热火焰温度。

### 化学反应平衡

$$\Delta G^\circ = -RT \ln K$$

其中 $K$ 为平衡常数。$\Delta G^\circ$ 负得越多，平衡越偏向产物 → 反应越"彻底"。

### CFD 燃烧模型

OpenFOAM 中涉及多组分反应时，化学平衡通过 Gibbs 自由能最小化求解：

```
// constant/thermophysicalProperties — 多组分混合物
mixture reactingMixture;
chemistryReader foamChemistryReader;
```

## Gibbs vs Helmholtz

| 自由能 | 定义 | 自然变量 | 适用场景 |
|--------|------|---------|---------|
| **Gibbs $G$** | $H - TS$ | $T, p$ | 等温等压（最常见工程条件） |
| **Helmholtz $F$** | $U - TS$ | $T, V$ | 等温等容（封闭容器） |

两者关系：$G = F + pV$

## 相关概念

- 前置：[[焓|热力学]]、[[熵|热力学]]
- 同伴：[[Helmholtz自由能|热力学]]、[[内能|热力学]]
- 深化：[[化学平衡与平衡常数|化学]]、[[反应焓与生成焓|化学]]
- 工程：[[燃烧热与热值|工程]]、[[绝热火焰温度|燃烧]]
- MOC：[[热力学 MOC|MOC]]

## 参考资料

- [1] Gibbs, J.W. (1876). "On the Equilibrium of Heterogeneous Substances."（化学热力学奠基之作）
- [2] Cengel & Boles. *Thermodynamics.* Ch.16.

*（内容由AI辅助生成，人工审核）*
