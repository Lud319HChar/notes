---
title: "Optimization design of forebody shape of an underwater axisymmetric body for transition delay using a genetic algorithm"
authors: "Lv, J., et al."
year: 2024
journal: "Ocean Engineering"
doi: "10.1016/j.oceaneng.2024.117529"
tags: ["海洋仿生学", "转捩延迟", "遗传算法", "NURBS", "eN方法", "头部外形优化"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Optimization design of forebody shape of an underwater axisymmetric body for transition delay

## 一句话总结

> 使用遗传算法联合 NURBS 参数化和 eN 转捩预测方法，优化轴对称水下航行体头部外形以推迟边界层转捩，实现减阻与降噪的双重目标。

## 研究问题

- 头部外形如何影响轴对称体的边界层转捩位置？
- eN 方法（基于线性稳定性理论）能否准确预测水下航行体转捩？
- 遗传算法在转捩延迟外形优化中的收敛性和鲁棒性如何？

## 核心方法

- **参数化**：NURBS 曲线定义头部外形，6 个设计变量（前缘半径、最大直径位置等）
- **CFD 方法**：RANS + γ-Reθ 转捩模型（验证 eN 预测）
- **稳定性分析**：eN 方法（N ≈ 9，基于 Tollmien-Schlichting 波的 N 因子）
- **优化算法**：遗传算法（GA），种群 50，迭代 100 代
- **目标函数**：最大化转捩位置（轴向距离占比）

## 关键发现

- **转捩后移**：最优头部外形的转捩位置后移 ~15%（全湍流区缩小）
- **阻力降低**：转捩延迟使总阻力降低 ~6-8%（层流区摩擦阻力远低于湍流区）
- **关键参数**：前缘半径是转捩最敏感参数（贡献 > 40%），其次是 20% 弦长处的曲率
- **eN vs CFD**：eN 方法预测转捩与 CFD（γ-Reθ）一致性良好（误差 < 3% 弦长）

## 局限性

- eN 方法依赖 TS（Tollmien-Schlichting）波转捩路径，未考虑横流不稳定性
- 优化结果对来流湍流度敏感（Tu = 0.1-1% 影响转捩位置预测）
- 仅优化头部，未联合尾部外形优化（尾部也是转捩关键区）

## 与我的研究的关联

- **Myring 头部改进**：转捩延迟的几何准则可指导 Myring 方程头部参数选择
- **优化方法移植**：GA + eN 方法可移植到 Myring 参数化外形（替换 NURBS）
- **多目标**：减阻 + 转捩延迟可作为联合优化目标

## 待查概念

- [ ] eN 方法的具体实现（N ≈ 9 的物理含义、XFOIL/SU2 计算流程）
- [ ] Tollmien-Schlichting 波的频率选择和放大因子
- [ ] γ-Reθ 转捩模型在 OpenFOAM 中的边界条件设置

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "转捩延迟") OR contains(tags, "头部外形优化")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```