---
title: "Numerical study of hydrodynamic drag effects of streamwise riblet structures on SUBOFF bare hull model"
authors: "Kim, S., et al."
year: 2024
journal: "Ocean Engineering"
doi: "10.1016/j.oceaneng.2024.118783"
tags: ["海洋仿生学", "沟槽减阻", "SUBOFF模型", "鲨鱼皮效应", "CFD仿真"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Numerical study of hydrodynamic drag effects of streamwise riblet structures on SUBOFF bare hull model

## 一句话总结

> 在 SUBOFF 全尺度潜艇模型表面铺设微米级 V 型沟槽（riblets），CFD 仿真表明最优沟槽（100 μm）可降低总阻力约 3%，而不当设计（500 μm）反而增加阻力约 3%。

## 研究问题

- 仿生鲨鱼皮沟槽（riblets）在 SUBOFF 潜艇模型上能否有效减阻？
- 最优沟槽尺寸（高度、间距）与边界层厚度的关系是什么？
- 全尺度 CFD（Re ≈ 10^7-10^8）中沟槽减阻与模型尺度 CFD 的差异？

## 核心方法

- **CFD 方法**：RANS + SST k-ω 湍流模型，y+ < 1（全尺度分辨率）
- **沟槽参数**：V 形沟槽，高度 h = 30-500 μm，间距 s ≈ h
- **铺设范围**：中段 50% 面积（最大湍流强度区）
- **评估指标**：总阻力系数 Cd、摩擦阻力系数 Cf、压差阻力系数 Cp

## 关键发现

- **最优尺寸**：h = 100 μm（对应无量纲间距 s+ ≈ 15），总阻力降低 ~3%
- **反向效应**：h = 500 μm 时沟槽自身成为粗糙元件，阻力增加 ~3%
- **减阻机制**：沟槽"阻尼"近壁湍流的扫掠事件（sweeping event），降低壁面摩擦
- **尺度不变性**：无量纲 s+ 是最关键参数，实际沟槽尺寸需根据 Re 缩放

## 局限性

- 未考虑海洋生物附着对沟槽性能的退化（污损效应）
- 沟槽几何简化为 V 形，真实鲨鱼皮具有更复杂的三维结构
- CFD 未考虑沟槽诱导的流向涡（secondary flow）对尾流的影响

## 与我的研究的关联

- **多层次减阻**：外形优化（宏观减阻）+ 沟槽减阻（微观减阻）可协同设计
- **表面设计输入**：沟槽参数可纳入 fuselage 设计的表面粗糙度规范
- **CFD 设置参考**：y+ < 1 的全尺度网格策略可复用于自研 Myring 外形

## 待查概念

- [ ] s+（无量纲沟槽间距）的物理含义和计算方式
- [ ] 湍流扫掠事件（sweeping event）的定量描述
- [ ] 真实鲨鱼皮沟槽的 AFM/SEM 显微参数

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "SUBOFF模型") OR contains(tags, "沟槽减阻")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```