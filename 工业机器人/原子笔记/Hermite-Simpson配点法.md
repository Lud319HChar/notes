---
title: Hermite-Simpson配点法
tags: [工业机器人, 轨迹规划, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-18
aliases: [Hermite-Simpson Collocation, HS配点, Simpson配点, 三次Hermite配点]
---

# Hermite-Simpson配点法

## 定义

**Hermite-Simpson配点法**是直接配点法中最常用的一种具体配点方案：在每个时间区间 $$[t_k, t_{k+1}]$$ 上用**三次 Hermite 插值多项式**逼近状态轨迹，用 **Simpson 积分规则**作为配点条件，在区间中点 $$t_c = (t_k + t_{k+1})/2$$ 施加动力学约束。它是直接配点法的标杆算法，精度 $$O(h^4)$$、实现简单、鲁棒性好。

> **一句话概括**：把轨迹切成 N 段，每段用三次多项式近似位置的曲线，在每段中点要求动力学方程成立——这就是 Hermite-Simpson 配点。

## 数学模型

### 状态插值（三次 Hermite）

对区间 $$[t_k, t_{k+1}]$$，引入归一化时间 $$\tau = (t - t_k) / h \in [0, 1]$$，$$h = t_{k+1} - t_k$$：

$$x(\tau) = a_0 + a_1 \tau + a_2 \tau^2 + a_3 \tau^3$$

以区间端点状态和导数作为边界条件：

$$x(0) = x_k, \quad x(1) = x_{k+1}, \quad x'(0) = h \dot{x}_k, \quad x'(1) = h \dot{x}_{k+1}$$

解得 Hermite 基函数形式：

$$x(\tau) = x_k (1-3\tau^2+2\tau^3) + x_{k+1} (3\tau^2-2\tau^3) + h \dot{x}_k (\tau - 2\tau^2 + \tau^3) + h \dot{x}_{k+1} (-\tau^2 + \tau^3)$$

### 配点条件（Simpson 积分）

在中点 $$\tau = 1/2$$ 处：

**状态中点值**：
$$x_c = \frac{1}{2}(x_k + x_{k+1}) + \frac{h}{8}(\dot{x}_k - \dot{x}_{k+1})$$

**导数中点值**：
$$\dot{x}_c = \frac{3}{2h}(x_{k+1} - x_k) - \frac{1}{4}(\dot{x}_k + \dot{x}_{k+1})$$

**配点约束**（系统动力学在中点必须成立）：

$$\dot{x}_c = f(x_c, u_c)$$

或以**缺陷方程**（defect）形式：

$$\zeta_k = \dot{x}_c - f(x_c, u_c) = 0$$

### NLP 变量组织

对于 $$n_x$$ 维状态、$$n_u$$ 维控制、$$N$$ 个区间的系统：

| 变量类型 | 每区间数量 | 总量 |
|---------|:---:|------|
| 状态 $$x_k$$ | $$n_x$$ | $$n_x(N+1)$$ |
| 控制 $$u_k$$ | $$n_u$$ | $$n_u N$$（端点）或 $$n_u(N+1)$$（含中点） |
| 配点处 $$u_c$$ | $$n_u$$ | $$n_u N$$（可单独优化或线性插值） |

## $$h$$ 步长与精度

| 步长 $$h$$ | 局部截断误差 | 全局误差 | 配点数（10s 轨迹） |
|:---:|------|------|:---:|
| 0.5 s | $$O(h^5) \approx 0.03$$ | $$O(h^4) \approx 0.06$$ | 21 |
| 0.1 s | $$O(h^5) \approx 1 \times 10^{-5}$$ | $$O(h^4) \approx 1 \times 10^{-4}$$ | 101 |
| 0.01 s | $$O(h^5) \approx 1 \times 10^{-10}$$ | $$O(h^4) \approx 1 \times 10^{-8}$$ | 1001 |

> **经验法则**：机器人轨迹规划中 $$h = 0.05 \sim 0.1$$ s 通常在精度和 NLP 规模间取得平衡。

## 关键性质

1. **精度-效率折中**：$$O(h^4)$$ 全局精度，比梯形配点（$$O(h^2)$$）高两个数量级，比伪谱法（谱精度）低但实现简单得多。
2. **稀疏 Jacobian**：动力学约束仅在相邻配点间耦合，Jacobian 呈块对角 + 带状稀疏，可利用稀疏 NLP 求解器高效求解。
3. **中点配点**：配点条件放在区间中点（而非端点），利用 Simpson 规则的对称性获得更高精度。
4. **通用性**：与动力学模型无关——只要 $$f(x, u)$$ 可计算，HS 配点即适用。

## 与论文关联

Hermite-Simpson 配点是题目三（轨迹规划）中直接配点法的具体实现方案，也是 [[GPOPS-II]] 等工具链的默认配点之一。与 [[直接配点法]] 是方法总体与具体实现的关系。

## 来源

- Betts, J. T. (2010). *Practical Methods for Optimal Control and Estimation Using Nonlinear Programming* (2nd ed.). SIAM. Chapter 3-4.
- Hargraves, C. R., & Paris, S. W. (1987). Direct Trajectory Optimization Using Nonlinear Programming and Collocation. *Journal of Guidance*, 10(4), 338-342.
- Kelly, M. (2017). An Introduction to Trajectory Optimization. *SIAM Review*, 59(4), 849-904.

---

向上：[[机器人学世界观 MOC]]
平行：[[伪谱法]]（直接法的另一种配点方案） | [[梯形配点法]]（更简单的配点）
前置：[[直接配点法]]（总体方法框架） | [[多项式插值]]（Hermite 多项式的数学基础）
深入：[[hp自适应高斯配点]]（步长与阶次自适应的高阶配点）

---

*（内容由AI辅助生成，人工审核）*
