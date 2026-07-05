---
title: "Scale effects on DARPA Suboff maneuvering characteristics from free-running CFD simulations"
authors: "Ünlü, Deniz, Delen, Cagatay"
year: 2026
journal: "Ocean Engineering"
doi: "10.1016/j.oceaneng.2025.123479"
tags: ["海洋仿生学", "SUBOFF模型", "尺度效应", "CFD仿真", "操纵性"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Scale effects on DARPA Suboff maneuvering characteristics

## 一句话总结

> 系统研究 SUBOFF 模型从缩尺（λ = 24）到全尺度（λ = 1）的尺度效应对自航操纵特性（回转、Z 形操纵）的影响，发现全尺度回转直径紧凑约 29%、超越角增大，揭示模型尺度到实艇尺度的非线性动力学差异。

## 研究问题

- 模型尺度（λ = 24）的自由航行 CFD 预测如何外推至全尺度（λ = 1）？
- 尺度效应对回转直径、超越角、横摇角等操纵指标的定量影响？
- 尺度效应的物理机制（边界层厚度比、分离区尺寸、舵效差异）是什么？

## 核心方法

- **CFD 方法**：自由航行（6-DOF），SST k-ω 湍流模型，MRF（Multiple Reference Frame）处理螺旋桨
- **尺度系列**：λ = 24, 12, 6, 2, 1（从实验室尺度到全尺度）
- **操纵试验**：回转（舵角 35°），Z 形操纵（20°/20°）
- **对比验证**：每个尺度的 CFD 结果与已有试验数据交叉验证

## 关键发现

- **回转直径**：全尺度（λ = 1）的战术直径比模型尺度（λ = 24）紧凑 ~29%
- **超越角**：全尺度的 Z 形操纵超越角增加（惯性效应更大，舵效相对降低）
- **边界层效应**：模型尺度边界层相对更厚（λ/R 更大），分离区更靠前，舵效降低
- **尺度准则**：必须使用全尺度 CFD 或模型尺度结果经过尺度效应修正才能用于实艇设计

## 局限性

- 仅研究裸壳体+舵配置，未考虑附体（桅杆、天线）对尺度效应的影响
- MRF 螺旋桨模型简化，未考虑螺旋桨-舵非定常干扰
- CFD 计算成本随 λ 减小呈指数增长（全尺度需 2-3 周计算时间）

## 与我的研究的关联

- **尺度效应警示**：仿生外形 CFD 优化必须考虑尺度效应，模型尺度结果不可直接外推
- **操纵性评估**：回转直径、超越角的量化方法可复用于 Myring 外形的操纵性评估
- **MRF 设置**：螺旋桨简化建模方法可参考（避免全动网格的计算开销）

## 待查概念

- [ ] MRF（Multi-Reference Frame）方法的数学原理和适用条件
- [ ] SUBOFF 标准螺旋桨（INSEAN E1619）和舵（NACA 0020）的几何参数
- [ ] 尺度效应修正公式（ITTC 1978 方法在水下航行器的适用性）

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "SUBOFF模型") OR contains(tags, "操纵性")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```