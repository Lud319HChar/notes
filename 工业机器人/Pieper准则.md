---
title: Pieper准则
tags: [工业机器人, 运动学, 逆运动学, 机械设计, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Pieper's Criterion, Piper准则, 6R解析解条件, 封闭解条件]
---

# Pieper准则（Pieper's Criterion）

> 6R 串联机器人逆运动学存在封闭解（解析解）的充分条件——三个相邻关节轴平行，或三个相邻关节轴交于一点。满足此条件的机器人可将 IK 降为不超过 4 阶多项式求解；不满足则必须借助数值迭代。

## 定义

Pieper 准则由 Donald L. Pieper 在其 1968 年博士论文（导师 Bernard Roth）中提出，给出了 6 自由度串联旋转关节机器人存在**逆运动学封闭解**的充分条件：

> **条件 1（腕部解耦）**：最后三个关节轴（通常为腕部 4-5-6 轴）交于一点。
>
> **条件 2（肩肘平行）**：存在三个相邻关节轴互相平行。

满足任意一个条件，逆运动学问题可通过消元法化简为不超过 4 阶的一元多项式方程求解（解析根公式存在）。绝大多数工业机器人（PUMA 560、KUKA KR、ABB IRB、FANUC M 系列）均在机构设计阶段刻意满足此准则。

## 条件 1：腕部三轴交于一点

最常见的满足形式——**球形腕**（spherical wrist）。设腕心为 $\mathbf{p}_w$（4-5-6 轴交点），IK 问题分解为两步：

**第一步：位置 IK（确定前三轴）**

$$\mathbf{p}_w = \mathbf{p}_e - d_6 \cdot \mathbf{z}_e$$

其中 $\mathbf{p}_e$ 为期望末端位置，$\mathbf{z}_e$ 为期望末端朝向（Z 轴），$d_6$ 为腕心到末端的偏移。这样 $\mathbf{p}_w$ 只依赖于前三关节角度 $(\theta_1, \theta_2, \theta_3)$，可独立求解。

**第二步：姿态 IK（确定后三轴腕部）**

$$\mathbf{R}_4^0(\theta_1, \theta_2, \theta_3) \cdot \mathbf{R}_6^4(\theta_4, \theta_5, \theta_6) = \mathbf{R}_6^{0,\text{des}}$$

已知 $\theta_1, \theta_2, \theta_3$ 后，$\mathbf{R}_6^4$ 可直接用欧拉角分解求解 $\theta_4, \theta_5, \theta_6$。

> 这是工业机器人 IK 的标准流程——位置和姿态**解耦求解**，每个子问题仅涉及 3 个关节。PUMA 560、KUKA KR6、ABB IRB 120 均采用球形腕设计。

## 条件 2：三轴平行

当三个相邻关节轴互相平行时（例如关节 2、3、4 平行），该三轴子链的运动学方程在 $\sin$ 和 $\cos$ 上呈**二阶**关系，通过切半角替换 $t = \tan(\theta/2)$ 可化为不超过 4 次多项式。

$$\sin\theta = \frac{2t}{1+t^2}, \quad \cos\theta = \frac{1-t^2}{1+t^2}$$

常见实例：SCARA 机器人前三轴（Z-Z-Z 平行，满足三轴平行条件）具有解析逆解。

## 为什么需要封闭解？

| 维度 | 封闭解（解析 IK） | 数值迭代（如 [[Newton-Raphson迭代]]） |
|------|------------------|--------------------------------------|
| 速度 | **极快**（微秒级，仅代数运算） | 较慢（毫秒级，需多次迭代） |
| 确定性 | **保证**找到所有解 | 不保证收敛，依赖初值 |
| 多解性 | 返回所有构型（上肘/下肘、前腕/后腕等） | 只能找到附近一个解 |
| 奇异点处理 | 预判并规避 | 雅可比病态导致收敛失败 |
| 实时性 | 适合硬实时控制（1 kHz+） | 勉强（需保证每步迭代次数上限） |

工业机器人控制器必须在 **< 1 ms** 内完成 IK 计算（1 kHz 控制回路）。数值迭代无法提供此保证 → Pieper 准则成为**工业机器人机械设计的硬约束**。

## 不满足 Pieper 准则怎么办？

对于一般 6R 机构（不满足两条件之一），逆运动学最多涉及 16 次多项式（Primrose 1986 证明），无根式解。此时只能用：

1. [[Newton-Raphson迭代]]：雅可比伪逆迭代（但需好的初始猜测）
2. 阻尼最小二乘（DLS）：处理奇异构型附近的数值病态
3. 基于采样的 IK（IKFast 对特定参数仍可编译出封闭解代码）
4. 神经网络近似 IK（离线训练后在线推理）

## 链接网络

前置：[[逆运动学]]、[[改进D-H法]]、[[雅可比矩阵]]
深入：[[球形腕IK]]、[[一般6R逆解]]
同类：[[Newton-Raphson迭代]]、[[解析IK vs 数值IK]]
应用于：[[工业机器人控制]]、[[轨迹规划]]、[[机器人机械设计]]
但见：[[Newton-Raphson迭代#当Pieper失效时]]

## 来源标注

- Pieper, D. L. (1968). *The Kinematics of Manipulators Under Computer Control*. PhD Thesis, Stanford University.
- Pieper, D. L., & Roth, B. (1969). The kinematics of manipulators under computer control. *Proc. 2nd Int. Congress on TMM*, 2, 159–169.
- Siciliano, B., Sciavicco, L., Villani, L., & Oriolo, G. (2010). *Robotics*. Springer. Ch. 2 (逆运动学).
- Primrose, E. J. F. (1986). On the input-output equation of the general 7R mechanism. *Mechanism and Machine Theory*, 21(6), 509–510.
