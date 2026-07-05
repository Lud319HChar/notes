---
title: "Numerical investigation of the hydrodynamics of carangiform swimming in the transitional and inertial flow regimes"
authors: "Borazjani, Iman, Sotiropoulos, Fotis"
year: 2008
journal: "Journal of Experimental Biology"
doi: "10.1242/jeb.015644"
tags: ["海洋仿生学", "CFD仿真", "鲹科游泳", "涡动力学", "推进效率"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Numerical investigation of the hydrodynamics of carangiform swimming

## 一句话总结

> 使用高精度浸入边界法（IBM）模拟鲹科型游泳在层流到湍流过渡区的流体动力学，揭示了身体波动与尾涡相互作用的机理。

## 研究问题

- 鲹科游泳模式在不同雷诺数下的推力产生机制是什么？
- 身体波动的相位与尾涡脱落如何耦合？
- 过渡流区（Re ~ 10^4）的流动结构与完全湍流有何差异？

## 核心方法

- **数值方法**：浸入边界法（Immersed Boundary Method）模拟柔性鱼体
- **流态覆盖**：Re = 300-10^5（层流、过渡流、惯性流区）
- **分析指标**：推力系数、侧向力、涡量场、尾迹结构
- **验证**：与实验数据（DPIV）对比验证数值精度

## 关键发现

- **Re 依赖性**：推力系数在 Re > 10^4 后趋于稳定，说明惯性效应主导
- **涡对形成**：尾鳍下摆形成反向旋转涡对，上摆形成单个涡，不对称性产生净推力
- **身体波动贡献**：后 1/3 身体的波动贡献约 30% 总推力
- **最优摆动频率**：对应 St ≈ 0.3-0.35，与生物学观测一致

## 局限性

- 鱼体模型为刚性骨架+柔性外包，未考虑肌肉主动变形的影响
- 尾鳍为简化二维翼型，未模拟真实的三维尾鳍几何
- 未考虑自由液面效应（适用于深水航行器设计）

## 与我的研究的关联

- 提供 CFD 仿真鲹科游泳的基准案例，可复现用于 Myring 外形优化
- 身体波动参数（振幅包络、波长）可转化为参数化建模的输入
- 推力系数计算公式可直接用于外形优化目标函数

## 待查概念

- [ ] 浸入边界法在 OpenFOAM 中的实现（IBM 库或自定义 UDF）
- [ ] 鲹科游泳的振幅包络参数化公式
- [ ] 尾涡脱落频率与摆动频率的定量关系

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "CFD仿真") OR contains(tags, "鲹科游泳")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```
