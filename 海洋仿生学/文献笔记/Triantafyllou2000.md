---
title: "Hydrodynamics of fishlike swimming"
authors: "Triantafyllou, Michael S., Triantafyllou, George S., Yue, Dick K. P."
year: 2000
journal: "Annual Review of Fluid Mechanics"
doi: "10.1146/annurev.fluid.32.1.33"
tags: ["海洋仿生学", "鱼类游泳", "流体力学", "BCF推进", "涡动力学"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Hydrodynamics of fishlike swimming

## 一句话总结

> 综述了鱼类游动的流体力学理论，重点讨论 BCF 推进模式的涡结构、推力产生机制和效率优化，是仿生水下航行器设计的奠基性文献。

## 研究问题

- 鱼类如何通过身体波动和尾鳍运动产生推力？
- 不同游泳模式（Thunniform, Carangiform, Anguilliform）的流体力学差异是什么？
- 涡结构在推力产生和效率提升中扮演什么角色？

## 核心方法

- 理论分析：基于势流理论和涡动力学建立 BCF 推进的数学模型
- 实验验证：使用 DPIV（数字粒子图像测速）技术观察尾迹涡结构
- 参数分析：研究 Strouhal 数（St）、雷诺数（Re）对推进效率的影响

## 关键发现

- **最优 St 范围**：鱼类游泳的最优 St 数为 0.2-0.4，对应最高推进效率
- **涡对脱落机制**：尾鳍摆动产生反向旋转的涡对，通过涡动量注入流体产生推力
- **柔性效应**：身体柔性可以调节涡脱落相位，提高能量传递效率
- **三维效应**：三维尾鳍形状（新月形）比二维翼型更高效

## 局限性

- 理论模型主要基于二维假设，对三维流动的描述有限
- 实验数据主要来自鲹科鱼类，对其他游泳模式的适用性需验证
- 未充分考虑鱼类主动控制（如刚度调节）对性能的影响

## 与我的研究的关联

- 为 Myring 方程参数化建模提供流体力学理论基础
- St 数优化可作为外形优化的约束条件之一
- 涡结构分析可指导尾鳍形状设计（如新月形尾鳍的仿生设计）

## 待查概念

- [ ] Strouhal 数在仿生航行器中的具体应用案例
- [ ] 反向旋转涡对的定量分析方法
- [ ] 三维尾鳍参数化建模方法

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "鱼类游泳") OR contains(tags, "流体力学")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```
