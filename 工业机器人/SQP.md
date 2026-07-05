---
title: SQP
tags: [工业机器人, 数值优化, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [序列二次规划, Sequential Quadratic Programming]
---

# SQP（序列二次规划）

> 求解非线性约束优化问题的迭代方法。每步将原 NLP 近似为 QP 子问题——目标做二次近似、约束做线性化——求解 QP 得到搜索方向，再用线搜索或信赖域确定步长。

## 定义

SQP（Sequential Quadratic Programming）是求解一般形式非线性规划（NLP）

$$\min_{\mathbf{x}} \; f(\mathbf{x}) \quad \text{s.t.} \quad \mathbf{c}(\mathbf{x}) = \mathbf{0},\; \mathbf{x} \geq \mathbf{0}$$

的主流迭代算法。其核心思想是：在每个迭代点 $\mathbf{x}_k$ 处，将原 NLP 近似为一个**二次规划（QP）子问题**，求解该 QP 得到一个搜索方向 $\mathbf{d}_k$，再沿该方向更新 $\mathbf{x}_{k+1} = \mathbf{x}_k + \alpha_k \mathbf{d}_k$。

SQP 可以理解为 **Newton 法在约束优化中的推广**——如果原问题无约束且 $f$ 二阶连续可微，SQP 退化为 Newton 法（每次解 $\nabla^2 f \cdot \mathbf{d} = -\nabla f$ 得到搜索方向）。

## QP 子问题

在第 $k$ 次迭代，构建如下 QP：

$$\min_{\mathbf{d}} \; \nabla f(\mathbf{x}_k)^\top \mathbf{d} + \frac{1}{2}\mathbf{d}^\top \mathbf{H}_k \mathbf{d}$$

$$\text{s.t.} \quad \mathbf{c}(\mathbf{x}_k) + \nabla \mathbf{c}(\mathbf{x}_k)^\top \mathbf{d} = \mathbf{0},\; \mathbf{x}_k + \mathbf{d} \geq \mathbf{0}$$

- **目标二次近似**：$\mathbf{H}_k$ 是 Lagrangian $L(\mathbf{x}, \boldsymbol{\lambda}) = f(\mathbf{x}) + \boldsymbol{\lambda}^\top \mathbf{c}(\mathbf{x})$ 的 Hessian 近似。常用 BFGS 拟牛顿更新维护，保证正定性
- **约束线性化**：等式约束和不等式约束在工作点处做一阶 Taylor 展开
- 求解这个 QP 得到搜索方向 $\mathbf{d}_k$ 和 Lagrange 乘子估计 $\boldsymbol{\lambda}_{k+1}$

### 步长确定

- **线搜索（Line Search）**：沿 $\mathbf{d}_k$ 方向搜索步长 $\alpha_k$，使得某个**价值函数**（merit function）——如 $\ell_1$ 惩罚函数 $f(\mathbf{x}) + \mu \|\mathbf{c}(\mathbf{x})\|_1$——充分下降
- **信赖域（Trust Region）**：限制 $\|\mathbf{d}\| \leq \Delta_k$，根据实际下降与预测下降的比值动态调整 $\Delta_k$。在高度非线性问题中更鲁棒

## SQP 在轨迹优化中的应用

在 [[直接配点法]]（Direct Collocation）中，连续轨迹优化被离散为一个大规模稀疏 NLP：

- 决策变量：所有配点上的状态 $\mathbf{x}_i$ 和控制 $\mathbf{u}_i$（通常数千至数万维）
- 约束：系统动力学（配点缺陷约束）、路径约束、边界条件——均为稀疏结构
- 目标：最小化时间 / 能量 / 跟踪误差等积分型泛函的离散近似

**SQP 是求解此 NLP 的工作马力**。利用约束的稀疏结构，QP 子问题可高效求解（稀疏 QP 求解器如 OSQP、qpOASES）。

SQP 在该场景的优势：
- **二阶收敛**（拟牛顿），迭代次数少
- **热启动友好**：上次求解的 Hessian 近似和乘子估计可直接用于下一轮（如 MPC 的连续求解）
- **稀疏结构可利用**：约束 Jacobian 和 Hessian 的稀疏模式在 NLP 离散化时就已知

## 与其他方法对比

| 方法 | 每次迭代求解 | 收敛速度 | NLP 规模适应性 |
|------|------------|:---:|:---:|
| **SQP** | QP 子问题 | 二阶（拟牛顿） | 中→大（稀疏 QP 求解器） |
| 内点法（IPOPT） | 线性系统（KKT 条件扰动） | 二阶 | 大→超大 |
| 增广拉格朗日 | 无约束优化子问题 | 一阶 / 二阶 | 中 |

SQP 和 IPOPT 是当前轨迹优化领域最主流的两类 NLP 求解方案，选择通常取决于问题稀疏结构和 QP 求解器可用性。

## 链接网络

前置：[[非线性规划]]、[[KKT条件]]、[[二次规划]]
深入：[[BFGS更新]]、[[稀疏QP求解]]、[[内点法]]
同类：[[内点法]]、[[增广拉格朗日法]]
应用于：[[直接配点法]]、[[模型预测控制]]、[[轨迹优化]]
但见：[[直接配点法#NLP求解器选择]]

## 来源标注

- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. Ch. 18 — Sequential Quadratic Programming.
- Betts, J. T. (2010). *Practical Methods for Optimal Control and Estimation Using Nonlinear Programming* (2nd ed.). SIAM. Ch. 1–2.
- Gill, P. E., Murray, W., & Saunders, M. A. (2005). SNOPT: An SQP algorithm for large-scale constrained optimization. *SIAM Review*, 47(1), 99–131.
