---
title: Newton-Raphson迭代
tags: [工业机器人, 数值方法, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Newton-Raphson Method, 牛顿迭代, NR迭代, Newton法]
---

# Newton-Raphson 迭代（逆运动学数值求解）

> 求解非线性方程组的迭代数值方法。在 [[逆运动学]] 中，将位姿误差通过雅可比伪逆映射为关节角度修正量，逐步逼近目标位姿。收敛对初始猜测和奇异点敏感。

## 定义

Newton-Raphson 方法是机器人逆运动学**数值解**的核心引擎。给定目标末端位姿 $\mathbf{T}_d \in SE(3)$，定义误差函数：

$$\mathbf{e}(\mathbf{q}) = \mathbf{T}_d \ominus f(\mathbf{q})$$

其中 $f(\mathbf{q})$ 为 [[正运动学]] 映射，$\ominus$ 表示 SE(3) 中的位姿差（通常用 $6 \times 1$ 旋量坐标表示）。Newton-Raphson 迭代公式：

$$\mathbf{q}_{k+1} = \mathbf{q}_k + \mathbf{J}^+(\mathbf{q}_k) \cdot \mathbf{e}(\mathbf{q}_k)$$

其中 $\mathbf{J}^+$ 为 [[雅可比矩阵]] $\mathbf{J}$ 的**伪逆**（Moore-Penrose Pseudoinverse）。当 $\mathbf{J}$ 为方阵且满秩时 $\mathbf{J}^+ = \mathbf{J}^{-1}$，对冗余机器人（$n > 6$）$\mathbf{J}^+ = \mathbf{J}^\top(\mathbf{J}\mathbf{J}^\top)^{-1}$。

## 算法

```
NewtonRaphsonIK(q_init, T_d, ε, max_iter):
    q ← q_init
    for k = 1 to max_iter:
        e ← PoseError(T_d, ForwardKinematics(q))           // 6×1 位姿误差
        if ‖e‖ < ε: return q                                // 收敛
        J ← ComputeJacobian(q)                              // 6×n 雅可比
        Δq ← pseudoinverse(J) · e                           // 关节修正量
        q ← q + Δq                                          // 更新
    return FAILURE                                           // 未收敛
```

### 位姿误差计算

位置误差：$\mathbf{e}_p = \mathbf{p}_d - \mathbf{p}(\mathbf{q})$

姿态误差（多种表示方式）：
- **旋转矩阵差**：$\mathbf{e}_R = \frac{1}{2}(\mathbf{R}_d^\top\mathbf{R} - \mathbf{R}^\top\mathbf{R}_d)^\vee$（取反对称矩阵的向量）
- **四元数差**：$\mathbf{e}_o = 2 \cdot \text{Im}(\mathbf{q}_d \otimes \mathbf{q}^{-1})$（虚部放大）
- **角速度误差**：$\mathbf{e}_\omega = \log(\mathbf{R}_d \mathbf{R}^\top)^\vee$（等价于轴角表示）

## 收敛特性

| 因素 | 影响 |
|------|------|
| **初始猜测 $\mathbf{q}_0$** | 距离真解越近收敛越快；若处于不同吸引盆可能收敛到非预期的解 |
| **奇异点附近** | $\mathbf{J}$ 接近降秩 → $\mathbf{J}^+$ 数值不稳定 → $\Delta\mathbf{q}$ 过大或方向错误 |
| **冗余机器人** | $\mathbf{J}^+$ 给出最小范数解，但可叠加零空间运动 $\mathbf{N} \dot{\mathbf{q}}_0$（不改变末端姿态） |
| **收敛速度** | 局部二次收敛（若误差 Jacobian 满足 Lipschitz 连续） |

## 改进方法

### 阻尼最小二乘（DLS / Levenberg-Marquardt）

牛顿迭代在奇异点附近产生的剧烈关节速度跳变，可用**阻尼**缓解：

$$\Delta\mathbf{q} = \mathbf{J}^\top (\mathbf{J}\mathbf{J}^\top + \lambda^2 \mathbf{I})^{-1} \mathbf{e}$$

- $\lambda$ 为阻尼因子：奇异区域 $\lambda$ 大 → 限制 $\|\Delta\mathbf{q}\|$，非奇异区域 $\lambda \to 0$ → 退化为标准牛顿法
- Levenberg-Marquardt 变体：在奇异区域（$\sigma_{\min} < \tau$）动态增大 $\lambda$；远离奇异区域减小 $\lambda$

### 其他变体

- **加权阻尼最小二乘**：对不同关节（轻重惯量）或不同任务方向（位置 vs 姿态）施加不同阻尼
- **零空间投影法**：在伪逆解之外叠加关节极限规避、碰撞回避等二次任务

## 与解析解的对比

| 维度 | 解析法 | Newton-Raphson 数值法 |
|------|--------|---------------------|
| 适用条件 | 需满足 Pieper 准则（后三轴交于一点） | 任意构型 |
| 计算时间 | 极短（$\mu s$ 级） | 较长（ms 级，迭代次数不定） |
| 多解处理 | 显式枚举所有解 | 仅收敛到吸引盆内的解 |
| 确定性 | 100% | 依赖初始猜测 |
| 工业应用 | 实时控制周期（1–4 ms） | 离线规划、冗余度利用 |

## 链接网络

前置：[[逆运动学]]、[[雅可比矩阵]]、[[正运动学]]
深入：[[阻尼最小二乘法]]、[[Levenberg-Marquardt算法]]、[[零空间投影]]
同类：[[逆运动学解析解]]、[[CCD算法]]、[[FABRIK算法]]
应用于：[[冗余机器人控制]]、[[数值IK求解器]]
但见：[[逆运动学#解析 vs 数值方法]]

## 来源标注

- Siciliano, B., Sciavicco, L., Villani, L., & Oriolo, G. (2010). *Robotics: Modelling, Planning and Control*. Springer. Ch. 3.
- Buss, S. R. (2004). Introduction to inverse kinematics with Jacobian transpose, pseudoinverse and damped least squares methods. *IEEE Journal of Robotics and Automation*.
- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. Ch. 11.
