---
title: TAMP
tags: [工业机器人, AI, 规划, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Task and Motion Planning, 任务与运动规划]
---

# TAMP (Task and Motion Planning / 任务与运动规划)

## 定义与核心思想

**TAMP**（Task and Motion Planning）将高层**符号任务规划**（如"拿起杯子 → 放入微波炉 → 关门 → 启动"）与低层**连续运动规划**（碰撞避免、逆运动学、抓取位姿）统一为一个联合搜索问题。

传统机器人规划将两者割裂：先用 STRIPS/PDDL 等符号规划器生成动作序列，再逐动作调用运动规划器。但当运动规划失败（如杯子被挡住无法抓取），符号规划器无法感知几何约束而盲选其他动作。TAMP 将**几何可行性**嵌入符号搜索，使规划器能在符号层"感知"哪些动作在物理上可行。

> **一句话概括**：让机器人明白"先拿杯子再开门"在物理上是否真的走得通，而不只是逻辑上通。

## 核心框架

### PDDLStream（Garrett et al., 2020）

TAMP 的代表性框架。引入"流"（stream）概念——将连续量（物体位姿、抓取姿态、运动轨迹）的采样与符号搜索交织：

1. **符号规划器**：在 PDDL 域上搜索动作序列 $$a_1, a_2, ..., a_K$$
2. **Stream** ​​采样器**：对连续量实例化——如采样抓取姿态 $$g \in SE(3)$$，验证其无碰撞且力闭合
3. **反馈循环**：采样失败 → 触发符号层回溯，选择替代动作

### 分层 TAMP 的分类（Kaelbling & Lozano-Pérez, 2011）

| 层次 | 内容 | 求解 |
|------|------|------|
| 任务层 | 逻辑前提-效果（如 `holding(?o)`） | SAT / PDDL 规划器 |
| 优化层 | 连续轨迹时间/能量最小化 | [[直接配点法]]、[[S形速度曲线]] |
| 运动层 | 无碰撞运动、IK | RRT、PRM、IK 求解器 |
| 抓取层 | 可行抓取姿态 | 力闭合分析、[[DenseFusion]] |

## 原始出处

**中文（GB/T 7714）**：
[1] GARRETT C R, LOZANO-PÉREZ T, KAELBLING L P. PDDLStream: Integrating symbolic planners and blackbox samplers[C]//Proceedings of the 30th International Conference on Automated Planning and Scheduling (ICAPS). Nancy: AAAI Press, 2020: 138-146.

**英文（APA / IEEE）**：
[1] Garrett, C. R., Lozano-Pérez, T., & Kaelbling, L. P. (2020). PDDLStream: Integrating symbolic planners and blackbox samplers. In *Proceedings of the 30th International Conference on Automated Planning and Scheduling (ICAPS)* (pp. 138–146). AAAI Press.

> 注：TAMP 先驱论文：Kaelbling, L. P., & Lozano-Pérez, T. (2011). Hierarchical task and motion planning. *ICRA 2011*.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属 AI / 规划子领域
- **平行**：[[RT-2]]（端到端 vs 分层对照）、[[LfD]]（规划 vs 学习对照）
- **向下**：[[正运动学]]（约束方程基础）、[[逆运动学]]（IK 采样）、[[碰撞检测]]（几何可行性验证）、[[直接配点法]]（最优轨迹层）
- **交叉**：[[Stewart平台]]（复杂机构 TAMP 的挑战场景）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 24 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
