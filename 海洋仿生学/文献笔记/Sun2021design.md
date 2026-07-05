---
title: "Design and optimization of a bio-inspired hull shape for AUV by surrogate model technology"
authors: "Sun, T., et al."
year: 2021
journal: "Engineering Applications of Computational Fluid Mechanics"
doi: "10.1080/19942060.2021.1943990"
tags: ["海洋仿生学", "座头鲸仿生", "外形优化", "代理模型", "AUV设计"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Design and optimization of a bio-inspired hull shape for AUV by surrogate model technology

## 一句话总结

> 基于座头鲸胸鳍前缘结节结构，使用代理模型（RSM、TPLHD）优化 AUV 外形，在减阻与增大内部容积之间实现多目标优化，并通过水槽试验验证 CFD 精度。

## 研究问题

- 座头鲸胸鳍的结节结构是否可以移植到 AUV 外形设计？
- 代理模型（Surrogate Model）能否替代全 CFD 循环以降低优化成本？
- 减阻（阻力系数）和增大内部容积（包络体积）如何权衡？

## 核心方法

- **仿生对象**：座头鲸（Megaptera novaeangliae）胸鳍前缘结节（tubercles）
- **参数化**：NURBS 曲面参数化结节的高度、间距、位置
- **代理模型**：RSM（响应面）+ TPLHD（平移拉丁超立方）采样
- **CFD 验证**：RANS + 水槽试验（拖曳水池，Re ≈ 10^6）
- **优化算法**：NSGA-II 多目标优化

## 关键发现

- **结节效应**：适当尺寸的结节可在不显著增加阻力的情况下提升升力系数 5-8%
- **代理模型精度**：RSM 预测阻力误差 < 5%，比全 CFD 优化快约 50 倍
- **最优外形**：Pareto 最优解中，结节高度约 3-5% 翼弦时升阻比最优
- **试验验证**：水槽试验 CFD 误差 3.68%，验证了数值方法的可靠性

## 局限性

- 结节仅应用于中段，未探索头部/尾部的结节布局
- 代理模型在远离采样点的区域精度下降
- 未考虑结节对噪声特征的影响（声学隐身需求）

## 与我的研究的关联

- **代理模型方法论**：RSM 快速评估方案可引入 Myring 参数化外形优化
- **多目标优化框架**：NSGA-II + 代理模型的结构值得复现
- **结节仿生**：与鱼体表面沟槽结构可结合为多层次减阻方案

## 待查概念

- [ ] TPLHD（平移拉丁超立方）与常规 LHD 的区别
- [ ] RSM 多项式阶数选择对预测精度的影响
- [ ] 座头鲸结节的具体生物学参数（间距、高度比）

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "外形优化") OR contains(tags, "AUV设计")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```