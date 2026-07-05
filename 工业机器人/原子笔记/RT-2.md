---
title: RT-2
tags: [工业机器人, AI, 具身智能, VLA, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Robotics Transformer 2, RT-2模型]
---

# RT-2 (Robotics Transformer 2)

## 定义与核心思想

**RT-2** 是 Google DeepMind 于 2023 年提出的 Vision-Language-Action（VLA）模型，首次将视觉理解、语言推理与机器人动作生成统一于单一 Transformer 架构。其核心创新在于：将机器人动作 token 化为与自然语言 token 相同的离散表示，使得网络爬虫数据中的语义知识能直接迁移至物理动作——机器人看到从未见过的物体时，可通过网络图文知识推理出如何操作。

> **一句话概括**：RT-2 证明了"看图识物→语言推理→执行动作"可在同一个 Transformer 中端到端完成，Web 知识就是机器人动作的先验。

## 关键机制

### VLA 统一框架

RT-2 将三类信息编码为统一 token 序列，输入 PaLI-X 或 PaLM-E 视觉语言主干：

| Token 类型 | 内容 | 示例 |
|-----------|------|------|
| 视觉 | 相机图像 | 桌面场景 RGB |
| 语言 | 自然语言指令 | "把香蕉捡起来" |
| 动作 | 末端位姿离散化 | $\Delta x, \Delta y, \Delta z, \Delta \phi, \Delta \theta, \Delta \psi$ |

动作离散化：将连续动作空间按固定 bin 宽度分割为 256 个离散 token，每维 8 位精度，形成 $$A = \{a_1, a_2, ..., a_6\}$$ 六维离散动作序列。

### Co-Fine-Tuning 策略

在视觉语言数据（图文对）和机器人遥操作数据上联合微调，而非微调后遗忘原始视觉语言能力——这使得模型保留了语义推理链。

### Emergent 能力验证

RT-2 展现出三项非训练目标的涌现能力：
- **符号理解**：能将"→"箭头符号解释为方向指令
- **人类意图推理**：对"我饿了"能自主推导出"递食物"而非"冰箱"
- **语义长链推理**：将可乐罐推倒 → 自动识别需找替代饮料

## 原始出处

**中文（GB/T 7714）**：
[1] BROHAN A, BROWN N, CARBAJAL J, et al. RT-2: Vision-language-action models transfer web knowledge to robotic control[EB/OL]. arXiv: 2307.15818, 2023.

**英文（APA / IEEE）**：
[1] Brohan, A., Brown, N., Carbajal, J., et al. (2023). RT-2: Vision-language-action models transfer web knowledge to robotic control. *arXiv preprint*, arXiv:2307.15818. Presented at CoRL 2023.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属 AI / 具身智能子领域
- **平行**：[[VLA]]（同源概念）、[[TAMP]]（传统符号-动作规划对照）、[[LfD]]（数据驱动 vs 知识驱动对照）
- **向下**：[[DenseFusion]]（视觉感知前端）、[[sim-to-real迁移]]（部署瓶颈）
- **应用**：[[导纳控制]]（低层执行）、[[碰撞检测]]（安全约束）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 22 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
