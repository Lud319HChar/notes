---
title: NLP
tags: [工业机器人, 自然语言处理, LLM, 人机交互, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Natural Language Processing in Robotics, 机器人自然语言处理, 机器人NLP, 语言指令理解]
---

# NLP in Robotics（机器人自然语言处理）

> 自然语言处理在机器人中的三类应用——语音指令理解（SayCan/RT-2）、人机对话（多轮上下文维护）、知识获取（文档理解）——与大语言模型（LLM）和视觉-语言模型（VLM）深度交织。

## 定义

NLP in Robotics 是自然语言处理技术在机器人领域的交叉应用，核心目标：让机器人在物理世界中**理解、推理并执行**人类用自然语言表达的任务。与传统 NLP 的区别在于——机器人 NLP 的输出不是文本，而是**在物理世界中可执行的动作序列**。这要求将语言语义映射到机器人技能空间。

## 三类核心应用

### 1. 语音指令理解：语言 → 动作

将口语/文字任务描述映射为机器人的动作序列（任务规划）：

```
用户: "把桌上的咖啡端过来"
  → 语义解析 → 目标分解:
    [导航到桌子] → [检测咖啡杯] → [抓取杯子] → [导航到用户] → [放置杯子]
```

**SayCan (Google, 2022)**：

这是一个将 LLM 的语言理解与机器人可行技能结合的框架：

- **LLM 语言层**：用大语言模型（如 PaLM）对任务做高层语义分解，为每一步生成"有用性"概率——"该步骤多大程度有助于完成任务"
- **Affordance 层**：机器人技能库的每个技能输出"可行性"概率——"在当前状态下该技能是否能成功执行"
- **联合决策**：每一步选择 $\arg\max$ (有用性 × 可行性)

$$\text{action} = \arg\max_{a \in \text{skills}} P_{\text{LLM}}(a \text{ is useful}) \cdot P_{\text{affordance}}(a \text{ is feasible})$$

> SayCan 的核心洞察：LLM 虽然不懂物理世界，但其对"任务语义空间"的丰富知识可以显著约束搜索——语言阶段淘汰物理上无意义的步骤。

**RT-2 (Google DeepMind, 2023)**：视觉-语言-动作（VLA）模型，将视觉和语言 token 与机器人动作 token 统一在同一 Transformer 中训练 → 看到图片+听到指令 → 直接输出末端位姿增量。代表端到端范式。

### 2. 人机对话：多轮任务交互

| 能力 | 示例 | 技术要求 |
|------|------|---------|
| **指令澄清** | 人："拿那个零件" 机器人："红色的还是蓝色的？" | 歧义检测 + 指代消解 |
| **上下文维护** | "再拿一个" → 知道"一个"指刚操作的同类型物品 | 对话状态跟踪（DST） |
| **异常报告** | "左臂力矩超限，需要人工干预" | 状态 → 语言生成 |
| **渐进教学** | "不对，稍微往左一点…好！记住这个位置" | 在线纠错 + 偏好学习 |

### 3. 知识获取：从文档中提取操作知识

- **手册理解**：从设备操作手册中提取参数（力矩值/安全距离/维护周期）→ 写入机器人控制器参数
- **工艺文件解析**：从 SOP 文本提取装配步骤 → 转换为机器人技能序列
- **维修日志挖掘**：从自由文本维修记录中提取故障模式 → 构建预测维护知识库

## 与大模型的关系

| 模型类型 | 代表 | 在机器人 NLP 中的角色 |
|---------|------|---------------------|
| **LLM**（纯语言） | GPT-4, PaLM, LLaMA | 语义分解、指令理解、常识推理 |
| **VLM**（视觉-语言） | GPT-4V, PaLI, Florence-2 | 视觉指代理解（"红色的那个"→ 像素区域） |
| **VLA**（视觉-语言-动作） | RT-2, Octo, OpenVLA | 端到端 图像+语言→动作 |

## 技术栈层次

```
层 5: 任务执行 (Task Execution)
         ↓ 动作序列
层 4: 语义规划 (Semantic Planning) — SayCan / LLM
         ↓ 子任务序列
层 3: 技能匹配 (Skill Grounding) — Affordance 模型
         ↓ 选中的技能 + 参数
层 2: 技能执行 (Skill Execution) — 运动规划 / 控制
         ↓ 关节轨迹
层 1: 硬件层 (Hardware) — 电机 / 传感器
```

> NLP 在机器人中不是孤立模块——它是连接用户意图（层 4）和机器人执行（层 2–1）的语义桥梁。

## 链接网络

前置：[[大语言模型LLM]]、[[SayCan]]、[[视觉-语言模型VLM]]
深入：[[RT-2]]、[[端到端VLA]]、[[任务规划]]
同类：[[机器视觉]]、[[语音交互]]、[[示教学习LfD]]
应用于：[[服务机器人指令执行]]、[[人机协作对话]]、[[知识抽取]]
但见：（暂无对立的本地笔记）

## 来源标注

- Ahn, M., Brohan, A., Brown, N., et al. (2022). Do as I can, not as I say: Grounding language in robotic affordances. *Proc. CoRL*.
- Brohan, A., Brown, N., Carbajal, J., et al. (2023). RT-2: Vision-language-action models transfer web knowledge to robotic control. *arXiv preprint arXiv:2307.15818*.
- Tellex, S., Gopalan, N., Kress-Gazit, H., & Matuszek, C. (2020). Robots that use language. *Annual Review of Control, Robotics, and Autonomous Systems*, 3, 25–55.
