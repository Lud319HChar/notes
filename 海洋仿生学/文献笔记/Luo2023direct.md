---
title: "Direct CFD simulations of standard maneuvering tests for DARPA Suboff"
authors: "Luo, Wei, et al."
year: 2023
journal: "Ocean Engineering"
doi: "10.1016/j.oceaneng.2023.115876"
tags: ["海洋仿生学", "SUBOFF模型", "CFD验证", "操纵性", "6-DOF"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Direct CFD simulations of standard maneuvering tests for DARPA Suboff

## 一句话总结

> 使用动态重叠网格技术直接模拟 SUBOFF 标准操纵性试验（回转、Z 形操纵），无需系统辨识即可预测操纵运动，为仿生外形操纵性评估提供高精度 CFD 基准。

## 研究问题

- 如何直接使用 CFD 模拟 SUBOFF 的 6-DOF 自由航行操纵运动？
- 动态重叠网格在处理附体（舵、螺旋桨）大变形时的精度和效率如何？
- CFD 预测的操纵性与 PMM（平面运动机构）试验数据的一致性如何？

## 核心方法

- **CFD 方法**：RANS 求解器，SST k-ω 湍流模型，动态重叠网格处理舵偏转
- **操纵试验**：标准 20°/20° Z 形操纵、回转试验（战术直径、横倾）
- **验证数据**：与 PMM 试验和旋转臂试验数据对比
- **计算资源**：高性能计算集群（128 核，并行效率 > 80%）

## 关键发现

- **轨迹预测**：CFD 预测的回转战术直径与试验误差 < 5%，Z 形操纵的超越角误差 < 8%
- **舵效模拟**：动态重叠网格能准确捕捉舵偏转后的涡脱落和侧向力滞后效应
- **计算成本**：单次 Z 形操纵模拟需约 72 小时（128 核），适合设计阶段验证但不适合实时优化
- **敏感性**：网格分辨率对舵力预测影响显著，建议 y+ < 1（边界层网格）

## 局限性

- 未考虑螺旋桨-舵干扰效应（单独模拟舵偏转，螺旋桨简化为体积力）
- 自由液面效应未考虑（适用于全潜式 AUV）
- 计算成本高，不适合大规模外形优化中的快速评估

## 与我的研究的关联

- **验证基准**：SUBOFF CFD 数据可用于验证自研 Myring 外形的 CFD 设置
- **操纵性指标**：战术直径、超越角等指标可纳入外形优化目标函数
- **网格策略**：动态重叠网格技术可应用于仿生外形的舵-体干扰仿真

## 待查概念

- [ ] SUBOFF 标准 PMM 试验的具体数据格式（力系数、力矩系数）
- [ ] 动态重叠网格在 OpenFOAM 中的实现（overInterDyMFoam 或自定义）
- [ ] 舵偏转速率对侧向力滞后的定量影响

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "SUBOFF模型") OR contains(tags, "CFD验证")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```
