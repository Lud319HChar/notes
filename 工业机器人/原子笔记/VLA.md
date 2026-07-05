---
title: VLA
tags: [工业机器人, AI, 具身智能, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Vision-Language-Action, 视觉-语言-动作模型, VLA模型]
---

# VLA (Vision-Language-Action 模型)

## 定义与核心思想

**VLA**（Vision-Language-Action）是以 [[RT-2]] 为代表的机器人基础模型范式，将视觉感知、语言理解与动作生成统一为单一大模型。其核心范式转变在于：机器人控制从"感知→规划→控制"的模块化流水线，变为 **$$(\text{Image}, \text{Instruction}) \rightarrow \text{Action}$$** 的端到端单一前向传播。

VLA 范式与 [[RT-2]] 共享同一原始文献——RT-2 论文（Brohan et al., 2023）首次提出该术语。本笔记聚焦 VLA 作为**一类模型范式**的概念辨析与生态定位。

> **一句话概括**：VLA = 机器人领域的 GPT 时刻——把视觉、语言和动作塞进同一个 Transformer，从"I see + I hear"直接到"I do"。

## 范式对比

### 传统模块化架构 vs VLA

| 维度 | 传统模块化 | VLA |
|------|----------|-----|
| 视觉 | 独立目标检测（YOLO、Mask R-CNN）| 与语言/动作共享主干 |
| 位姿估计 | 独立模块（[[DenseFusion]]）| 隐式学习 |
| 任务规划 | 符号规划器（[[TAMP]] 或 PDDL）| 自回归解码生成 |
| 运动规划 | RRT / 轨迹优化 | 直接输出动作 token |
| 泛化 | 依赖手工特征 | 依赖网络规模知识 |

### VLA 作为模型类别

| 实例 | 机构 | 视觉主干 | 规模 | 关键贡献 |
|------|------|---------|------|---------|
| RT-2 | Google DeepMind | PaLI-X / PaLM-E | 55B | 首创 VLA 术语，互联网知识迁移 |
| Octo | UC Berkeley 等 | ViT | 93M-800M | 开放权重，跨机器人泛化 |
| OpenVLA | Stanford 等 | SigLIP + Llama | 7B | 开源可微调 VLA |

## 关键能力与局限

### 涌现能力

VLA 模型展现出三方面的涌现行为：
- **语义推理**：理解非指令语言（"我口渴"→取水）
- **工具使用**：利用环境物体作为工具
- **多步规划**：从语言目标隐式生成多步动作序列

### 当前局限

| 局限 | 表现 | 解决方向 |
|------|------|---------|
| 实时性 | 55B 模型推理延迟 >1s | 模型蒸馏、量化 |
| 精度 | 细粒度装配姿态不稳定 | 混合模型+VLA |
| 数据饥渴 | 需要 10⁵-10⁶ 遥操作 episode | [[sim-to-real迁移]]、数据增强 |
| 安全 | 不可解释的动作序列 | [[ISO/TS 15066]]约束、安全层 |

## 原始出处

**中文（GB/T 7714）**：
[1] BROHAN A, BROWN N, CARBAJAL J, et al. RT-2: Vision-language-action models transfer web knowledge to robotic control[EB/OL]. arXiv: 2307.15818, 2023.

**英文（APA / IEEE）**：
[1] Brohan, A., Brown, N., Carbajal, J., et al. (2023). RT-2: Vision-language-action models transfer web knowledge to robotic control. *arXiv preprint*, arXiv:2307.15818.

> 注：VLA 术语由 RT-2 论文首创。与 RT-2 共享同一原始文献。

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属 AI/具身智能子领域
- **平行**：[[RT-2]]（同源概念，具体实例）、[[TAMP]]（传统规划对照）、[[LfD]]（数据来源对照）
- **向下**：[[DenseFusion]]（可作为 VLA 的感知前端）
- **应用**：[[sim-to-real迁移]]（VLA 部署瓶颈）、[[导纳控制]]（VLA 动作的低层执行器）
- **交叉**：[[碰撞检测]]（VLA 的安全最后一公里）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 27 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
