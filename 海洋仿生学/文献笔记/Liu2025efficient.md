---
title: "Efficient Hydrodynamic Shape Optimization of a Sea-Turtle-Inspired AUH Using an Optuna-Tuned NSGA-II"
authors: "Liu, B., et al."
year: 2025
journal: "Journal of Marine Science and Engineering"
doi: "10.3390/jmse13050892"
tags: ["海洋仿生学", "外形优化", "Myring方程", "NSGA-II", "Optuna", "海龟仿生"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Efficient Hydrodynamic Shape Optimization of a Sea-Turtle-Inspired AUH

## 一句话总结

> 基于改进 Myring 方程参数化海龟仿生 AUV 外形，使用 Optuna 自动调参的 NSGA-II 算法实现阻力与稳定性的多目标优化。

## 研究问题

- 如何基于 Myring 方程建立适用于海龟仿生 AUV 的参数化外形模型？
- 如何平衡减阻与稳定性（重心/浮心位置）的多目标优化？
- Optuna 超参数优化能否提升 NSGA-II 的收敛速度和优化质量？

## 核心方法

- **参数化建模**：改进 Myring 方程，引入两个无量纲形状因子控制头部/尾部曲线
- **CFD 评估**：OpenFOAM 求解 RANS 方程，SST k-ω 湍流模型
- **优化算法**：NSGA-II + Optuna 自动调参（种群大小、交叉/变异概率）
- **目标函数**：最小化总阻力系数 Cd，最大化纵向稳定性指标

## 关键发现

- **形状因子影响**：头部形状因子对阻力影响显著（ΔCd ≈ 15%），尾部形状因子主要影响尾流均匀性
- **Optuna 优势**：相比默认 NSGA-II，Optuna 调参后收敛代数减少 40%，Pareto 前沿更均匀
- **最优外形**：海龟仿生外形的阻力比传统轴对称体降低 12%，同时稳定性提升 8%
- **敏感性分析**：长细比（FR）是最敏感参数，其次是最大厚度位置

## 局限性

- 优化仅考虑直航工况，未考虑机动性（转弯阻力矩）
- 外形参数化未考虑内部载荷空间约束（电池、传感器布局）
- CFD 验证仅限 Re ≈ 10^6，对低速 AUV 适用性需进一步验证

## 与我的研究的关联

- **直接参考**：Myring 方程改进方案可直接用于鱼类外形仿生参数化
- **优化框架**：Optuna + NSGA-II 的组合可复现于 SUBOFF 外形优化
- **多目标权衡**：阻力 vs. 稳定性的 Pareto 前沿分析方法值得借鉴

## 待查概念

- [ ] 改进 Myring 方程的具体数学表达式（两个形状因子的定义）
- [ ] Optuna 在 NSGA-II 中的调参范围设置（trial 数、搜索空间）
- [ ] 海龟仿生外形的长细比和厚度分布数据

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "外形优化") OR contains(tags, "Myring方程")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```
