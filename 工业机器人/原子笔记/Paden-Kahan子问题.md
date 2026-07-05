---
title: Paden-Kahan子问题
tags: [工业机器人, 运动学, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-18
aliases: [Paden-Kahan Subproblems, PK子问题, 旋量逆运动学]
---

# Paden-Kahan子问题

## 定义

**Paden-Kahan子问题**是一组基于旋量理论的逆运动学标准几何问题，由 Paden 在其 1986 年博士论文中系统提出。其核心思想是：将一般串联机器人的逆运动学（IK）方程**分解**为一组具有闭式解的简单几何子问题，每个子问题对应一种旋量运动的几何构型。

> **一句话概括**：把复杂的逆运动学拆成几个标准几何小问题（绕轴旋转到某点/某线），每个小问题都有闭式解，组合起来即得完整 IK。

## 三类标准子问题

### 子问题 1：绕单轴旋转到一点

**给定**：点 $$p, q \in \mathbb{R}^3$$，转轴 $$\xi$$（过原点）
**求**：$$\theta$$ 使得

$$\exp(\hat{\xi} \theta) p = q$$

**解**：将 $$p, q$$ 投影到垂直于 $$\omega$$ 的平面，$$\theta = \text{atan2}(\omega^T (u \times v), u \cdot v)$$，其中 $$u, v$$ 为投影向量。

### 子问题 2：绕两相交轴旋转到一点

**给定**：转轴 $$\xi_1, \xi_2$$（相交），点 $$p, q \in \mathbb{R}^3$$
**求**：$$\theta_1, \theta_2$$ 使得

$$\exp(\hat{\xi}_1 \theta_1) \exp(\hat{\xi}_2 \theta_2) p = q$$

**解法思路**：设中间点 $$r = \exp(\hat{\xi}_2 \theta_2) p$$，则 $$\|r\| = \|p\|$$（旋转保距）。$$\theta_1$$ 将 $$r$$ 旋转至 $$q$$，同时 $$r$$ 在以 $$\xi_1$$ 为轴的圆上；$$r$$ 又必须在以 $$\xi_2$$ 为轴的圆上；两圆的交点即为 $$r$$ 的可能位置，最多 2 解。

### 子问题 3：绕单轴旋转到指定距离

**给定**：转轴 $$\xi$$，点 $$p, q \in \mathbb{R}^3$$，距离 $$\delta$$
**求**：$$\theta$$ 使得

$$\|\exp(\hat{\xi} \theta) p - q\| = \delta$$

**解**：旋转使 $$p$$ 落在以 $$q$$ 为球心、$$\delta$$ 为半径的球面上。最多 2 解，由球与旋转圆的交点确定。

## IK 归约方法

### 一般流程

1. **写出 POE 正运动学方程**：$$T(\theta) = \exp(\hat{\xi}_1 \theta_1) \cdots \exp(\hat{\xi}_n \theta_n) M$$
2. **设定目标位姿**：$$T_{goal} = \exp(\hat{\xi}_1 \theta_1) \cdots \exp(\hat{\xi}_n \theta_n) M$$
3. **逐项消去以得到子问题形式**：利用恒等式将方程重写为 $$\exp(\hat{\xi}_k \theta_k) \cdot (\cdots) = (\cdots)$$ 的形式，右边的点或线由已知量构成
4. **按子问题求解**：每次识别出一个子问题类型，解得 $$\theta_k$$，前向代入继续

### 经典示例：6-DOF elbow 机器人

遇到前三关节相交构成球腕时，可先解腕部位置（子问题 2），再解腕部姿态（子问题 1），将 6-DOF IK 归约为两个低维子问题。

## 关键性质

1. **几何直观**：每个子问题对应明确的几何意义（旋转到点、旋转到线、旋转到球面），符合人类空间直觉。
2. **多解自动化**：每个子问题最多 2 解（对应圆周交点），组合后自然得到 IK 的全部解——无需像代数法那样手动推导。
3. **可扩展性**：除三类基本子问题外，还有扩展子问题（平行轴、移动关节等），覆盖大多数常见机器人构型。
4. **局限性**：不适用于一般 6R 机器人——仅对具有特殊几何结构（如相交轴、平行轴）的构型有效。通用情况仍需数值方法。
5. **与 POE 配套**：子问题分解以指数积公式为基础，二者共同构成旋量运动学的完整工具箱。

## 与论文关联

在论文轨迹规划部分，IK 是轨迹约束（末端位姿 → 关节空间映射）的核心环节。Paden-Kahan 子问题代表了 IK 的几何/旋量学派，与代数法、数值法并列。

## 来源

- Paden, B. (1986). *Kinematics and Control of Robot Manipulators*. PhD thesis, UC Berkeley.
- Murray, R. M., Li, Z., & Sastry, S. S. (1994). *A Mathematical Introduction to Robotic Manipulation*. CRC Press. Chapter 3.
- Siciliano, B., et al. (2009). *Robotics: Modelling, Planning and Control*. Springer. Section 2.10.

---

向上：[[机器人学世界观 MOC]]
平行：[[逆运动学]]（IK 全貌） | [[指数积公式]]（子问题的 POE 基础）
前置：[[旋量理论与POE]]（旋量理论基础） | [[Chasles定理]]（螺旋运动几何）
应用于：[[多项式插值]]（IK 解 → 关节空间轨迹的边界条件）

---

*（内容由AI辅助生成，人工审核）*
