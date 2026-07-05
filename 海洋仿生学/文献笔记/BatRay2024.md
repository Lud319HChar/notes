---
title: "Development of a Vertical Submerging and Emerging Bat-Ray-Inspired Underwater Vehicle"
authors: "Anonymous"
year: 2024
journal: "Biomimetics"
doi: "10.3390/biomimetics9100582"
tags: ["海洋仿生学", "蝠鲼仿生", "水下航行器", "三维机动", "扑翼推进"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Development of a Vertical Submerging and Emerging Bat-Ray-Inspired Underwater Vehicle

## 一句话总结

> 基于蝠鲼（蝙蝠鳐）仿生设计可垂直潜浮和三维机动的水下航行器，仅使用两个推进器和两个关节翼实现复杂机动，验证了柔性鳍面推进的高效率和高机动性。

## 研究问题

- 蝠鲼的扑翼推进模式如何转化为工程可控的推进机构？
- 仅两个推进器+两个鳍能否实现完整的垂直潜浮和 3D 空间机动？
- 柔性鳍面扑动产生的推力、升力和力矩的定量关系如何？

## 核心方法

- **仿生对象**：蝠鲼（Mobula），典型胸鳍扑翼推进
- **机械设计**：2 个推进器（垂直） + 2 个关节翼（胸鳍），3 自由度/翼
- **动力学建模**：拉格朗日方程 + 流体动力学（Morison 方程修正）
- **数值仿真**：MATLAB/Simulink 6-DOF 运动仿真
- **实验验证**：水池航行试验（潜浮轨迹、横摇/纵摇稳定性）

## 关键发现

- **垂直潜浮**：蝠鲼型可垂直潜浮（俯仰 90°），常规鱼雷型 AUV 无法实现
- **翼面效率**：关节翼的扑动频率 0.5-2 Hz 时推进效率最高（Froude 效率 ~75%）
- **机动性**：最小转弯半径 ~1.2 体长（鱼雷型 ~3-5 体长）
- **稳定性**：翼面提供天然稳定裕度（恢复力矩系数 > 0），无需主动控制

## 局限性

- 扑翼机构复杂性限制了低速巡航的续航能力
- 未优化翼面截面形状（平板简化），可能低估推力 10-15%
- 浅水试验（水深 < 5 m），未验证深海（> 500 m）工况

## 与我的研究的关联

- **仿生对象拓展**：除鱼类 BCF 推进外，MPF 模式的翼面设计可参考
- **Fuselage 融合**：蝠鲼的扁平外形可为 fuselage 中段截面设计提供新思路
- **机动性指标**：转弯半径量化方法可引入 SUBOFF 操纵性评估

## 待查概念

- [ ] Morison 方程的适用条件和修正参数
- [ ] Froude 效率在扑翼推进中的定义和物理含义
- [ ] 关节翼的 3 自由度参数化建模方法

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "水下航行器") OR contains(tags, "扑翼推进")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```