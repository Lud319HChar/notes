---
title: "Optimal undulatory swimming for a single fish-like body and for a pair of interacting swimmers"
authors: "Maertens, Audrey P., Gao, An, Triantafyllou, Michael S."
year: 2017
journal: "Journal of Fluid Mechanics"
doi: "10.1017/jfm.2017.11"
tags: ["海洋仿生学", "最优控制", "波动游泳", "群游水动力", "涡动力学"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Optimal undulatory swimming for a single fish-like body

## 一句话总结

> 使用最优控制理论确定单体鱼类和双鱼配对游动的最优波形参数，揭示了涡动力学在效率优化中的关键作用，为仿生航行器运动控制提供理论最优波形参考。

## 研究问题

- 单体鱼类游动的最优身体波动波形是什么？
- 双鱼配对游动时，相位差和间距如何影响彼此的效率？
- 涡动力学如何解释最优波形和配对优势？

## 核心方法

- **最优控制框架**：伴随法（Adjoint Method）求解最小功耗问题
- **流动模型**：2D 势流理论 + 涡面法（Vortex Sheet Method）
- **优化变量**：身体波动幅度分布、波数、频率
- **分析指标**：Froude 效率、推力系数、涡量分布

## 关键发现

- **最优波形**：最优单体波动波形近似后1/3体长线性增大幅值（与鲹科鱼真实波形高度一致）
- **最优 St ≈ 0.25**：与生物学观测一致，对应最高 Froude 效率
- **配对优势**：领先者（Leader）的涡脱落为跟随者（Follower）提供有利来流条件，跟随者可节省 20-30% 能量
- **相位关系**：最优跟随相位差为 180°（反相），此时涡吸收效率最高

## 局限性

- 2D 简化未考虑三维效应（展向涡脱落、横流不稳定性）
- 势流模型忽略粘性分离，低估大攻角工况的功耗
- 未考虑鱼类主动刚度调节（肌肉激活模式对波形的影响）

## 与我的研究的关联

- **理论波形参考**：最优波形可作为 fuselage 运动控制的参考输入
- **效率和St关系**：为推进效率评估提供理论基准（Froude效率上限）
- **群游效应**：多航行器编队的水动力节能策略可借鉴双鱼配对机制

## 待查概念

- [ ] 伴随法（Adjoint Method）在最优控制中的实现流程
- [ ] 涡面法（Vortex Sheet Method）与涡粒子法的区别
- [ ] Froude 效率在鱼类推进中的定义（与螺旋桨推进的差异）

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "最优控制") OR contains(tags, "涡动力学")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```