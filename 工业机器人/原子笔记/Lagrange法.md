---
title: Lagrange法
tags: [工业机器人, 动力学, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-18
aliases: [Lagrangian Dynamics, Lagrangian Mechanics, 拉格朗日动力学, 拉格朗日法]
---

# Lagrange法 (Lagrangian Dynamics)

## 定义

**Lagrange法**是分析力学框架下的动力学建模方法，通过系统的动能 $$K$$ 和势能 $$P$$ 构造 **Lagrangian** $$L = K - P$$，然后代入 Lagrange 方程直接导出系统运动微分方程。它绕过 Newton-Euler 法的矢量力学繁琐推导，**以能量标量替代力矢量**，特别适合处理含约束的多体系统——尤其是闭链机构（并联机器人）。

> **一句话概括**：用能量之差描写整个系统的动力学，不画受力分析图，只算动能和势能，适合并联机构和含约束系统。

## 数学模型

### 核心方程

对每个广义坐标 $$q_i$$（$$i = 1, 2, \dots, n$$），有：

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = Q_i$$

其中：
- $$L = K - P$$ 为 Lagrangian（系统动能减势能）
- $$Q_i$$ 为对应于广义坐标 $$q_i$$ 的**广义力**（非保守力）——对于机器人，通常包含关节驱动力矩 $$\tau_i$$ 和摩擦力

### 机器人动力学标准形式

将 Lagrange 方程展开后，机器人动力学方程统一为：

$$M(q)\ddot{q} + C(q, \dot{q})\dot{q} + G(q) = \tau$$

| 矩阵 | 含义 | 来源 |
|------|------|------|
| $$M(q)$$ | 惯性矩阵（$$n \times n$$ 对称正定） | 由动能 $$K$$ 推导 |
| $$C(q, \dot{q})$$ | 科里奥利力 + 离心力矩阵 | 由 $$\frac{d}{dt}(\partial L/\partial \dot{q})$$ 含速度交叉项 |
| $$G(q)$$ | 重力项 | 由势能 $$P$$ 推导 |
| $$\tau$$ | 关节驱动力/力矩 | 广义力 $$Q_i$$ |

### 广义力计算

$$\delta W = \sum_{j} F_j \cdot \delta r_j = \sum_i Q_i \delta q_i$$

对关节空间：$$\tau_i = \sum_j F_j^T \frac{\partial p_j}{\partial q_i}$$

## 与 Newton-Euler 法对比

| 维度 | Lagrange 法 | Newton-Euler 法 |
|------|------------|-----------------|
| 理论基础 | 分析力学（能量标量） | 矢量力学（力/力矩矢量） |
| 推导方式 | 能量函数 → 偏微分方程 | 逐连杆递推力/力矩平衡 |
| 计算复杂度 | $$O(n^3)$$（惯性矩阵求逆） | $$O(n)$$（递推） |
| **闭链机构** | **天然适合**（广义坐标自动消除约束力） | 需额外引入 Lagrange 乘子 |
| 物理直观性 | 较弱（能量视角抽象） | 强（受力分析直观） |
| 实时控制适用性 | 差（$$O(n^3)$$ 限制） | 好（$$O(n)$$ 递推） |
| 约束力显式 | 不显式给出 | 递推中自然得到 |

## 关键性质

1. **闭链友好**：并联机构、闭链机构中，广义坐标数少于实际关节数，Lagrange 法自动消去约束力，推导更简洁。
2. **系统级视角**：从整体能量出发，不关心内部力传递细节，适合做理论分析和控制设计（如 Lyapunov 稳定性分析）。
3. **计算代价高昂**：惯性矩阵 $$M(q)$$ 的符号推导和求逆带来 $$O(n^3)$$ 复杂度，不适于高自由度实时控制。
4. **广义力通用性**：不仅处理关节力矩，还能统一处理外力、摩擦力等非保守力。
5. **与 N-E 法互补**：理论研究用 Lagrange（简洁、适合证明），工程实现用 Newton-Euler（高效递推）。

## 与论文关联

在论文的机构学与轨迹规划讨论中，Lagrange 法是并联机构和闭链机构动力学的标准建模工具，也是轨迹优化中动力学约束（$$f(x, u)$$）的理论来源之一。

## 来源

- Murray, R. M., Li, Z., & Sastry, S. S. (1994). *A Mathematical Introduction to Robotic Manipulation*. CRC Press. Chapter 4.
- Craig, J. J. (2005). *Introduction to Robotics: Mechanics and Control* (3rd ed.). Pearson. Chapter 6.
- Featherstone, R. (2008). *Rigid Body Dynamics Algorithms*. Springer. Chapter 6-7.

---

向上：[[机器人学世界观 MOC]]
平行：[[Newton-Euler法]]（互补方法） | [[旋量理论与POE]]（共同构成动力学完整框架）
前置：[[正运动学]]（需要已知运动学模型） | [[逆运动学]]
深入：[[可重构机构]]（变拓扑机构的动力学建模需 Lagrange 框架）

---

*（内容由AI辅助生成，人工审核）*
