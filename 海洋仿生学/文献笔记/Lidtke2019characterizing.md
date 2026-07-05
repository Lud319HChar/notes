---
title: "Characterizing Influence of Transition to Turbulence on the Propulsive Performance of Underwater Gliders"
authors: "Lidtke, Arturs K., et al."
year: 2019
journal: "Journal of Ship Research"
doi: "10.5957/josr.63.3.190023"
tags: ["海洋仿生学", "层流保持", "转捩", "水下滑翔机", "NLF翼型"]
status: "to-read"
rating: 
zotero_key: ""
created: 2026-05-29
modified: 2026-05-29
---

# Characterizing Influence of Transition to Turbulence on the Propulsive Performance of Underwater Gliders

## 一句话总结

> 通过风洞试验对比传统外形与水下滑翔机 NLF（自然层流）头部外形的气动性能，证明 NLF 设计可降低寄生阻力 10%、提升升阻比 13%，为仿生航行器层流控制提供实验依据。

## 研究问题

- 自然层流（NLF）头部外形能否有效推迟转捩、降低水下滑翔机阻力？
- 转捩位置对升阻比和推进效率的影响如何量化？
- 层流分离泡（Laminar Separation Bubble）对性能的影响是什么？

## 核心方法

- **试验平台**：风洞试验（Re ≈ 10^6，模拟水下工况）
- **对比外形**：传统头部（层流分离早）vs. NLF 头部（压力梯度优化）
- **测量指标**：阻力系数、升阻比、转捩位置（油流可视化 + 热膜传感器）
- **CFD 辅助**：RANS 模拟验证转捩位置预测

## 关键发现

- **NLF 优势**：NLF 头部外形的寄生阻力降低 ~10%，升阻比提升 ~13%
- **转捩敏感区**：转捩位置在层流分离泡破裂后迅速前移，导致阻力激增（传统外形尤为明显）
- **攻角影响**：小攻角（< 4°）下 NLF 优势显著，大攻角下层流区域消失，优势减弱
- **设计准则**：NLF 外形需保证前 40% 弦长为顺压梯度，以抑制层流分离

## 局限性

- 风洞试验与真实水下环境的雷诺数差异（水动力学粘性效应更强）
- 未考虑表面粗糙度对转捩的影响（实际 AUV 表面难以保持理想光滑）
- 仅考虑直航工况，机动时的攻角变化对 NLF 性能的影响未研究

## 与我的研究的关联

- **直接应用**：NLF 头部设计准则可集成到 Myring 方程参数化中（优化压力分布）
- **转捩预测**：需在外形优化中引入转捩模型（如 γ-Reθ 模型）而非全湍流假设
- **性能评估**：升阻比可作为外形优化的目标函数之一（替代单纯的阻力系数）

## 待查概念

- [ ] NLF 头部外形的具体几何参数（前缘半径、最大厚度位置）
- [ ] 层流分离泡的 CFD 预测方法（转捩模型选择）
- [ ] 水下滑翔机 Re 范围与 AUV 的对应关系（尺度效应）

## 笔记

（待阅读后补充）

---

## 相关笔记

```dataview
TABLE authors, year, tags, rating
FROM "海洋仿生学/文献笔记"
WHERE contains(tags, "层流保持") OR contains(tags, "NLF翼型")
  AND file.name != this.file.name
SORT year DESC
LIMIT 10
```
