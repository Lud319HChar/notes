---
title: Newton-Euler法
tags: [工业机器人, 动力学, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-18
aliases: [Newton-Euler, NE法, 牛顿-欧拉法, Newton-Euler Method]
---

# Newton-Euler 法 (Newton-Euler Method)

## 定义

**Newton-Euler 法**是基于牛顿力学（力-加速度）和欧拉方程（力矩-角加速度）的机器人动力学递推算法。通过**向外递推**计算各连杆的运动学量（速度、加速度），再**向内递推**计算各关节的力和力矩。

> **一句话概括**：从基座往外推速度和加速度，再从末端往回推力和力矩——两层递推即可得到逆动力学结果。

## 递推公式

### 向外递推（Forward Recursion）：$$i: 0 \to n-1$$

从基座向末端逐连杆计算速度、加速度、惯性力：

**角速度：**
$$^{i+1}\omega_{i+1} = \, ^{i+1}R_i \, ^i\omega_i + \dot{q}_{i+1} \, ^{i+1}\hat{Z}_{i+1}$$

**角加速度：**
$$^{i+1}\dot{\omega}_{i+1} = \, ^{i+1}R_i \, ^i\dot{\omega}_i + \, ^{i+1}R_i \, ^i\omega_i \times \dot{q}_{i+1} \, ^{i+1}\hat{Z}_{i+1} + \ddot{q}_{i+1} \, ^{i+1}\hat{Z}_{i+1}$$

**线加速度：**
$$^{i+1}\dot{v}_{i+1} = \, ^{i+1}R_i \left( ^i\dot{\omega}_i \times ^iP_{i+1} + ^i\omega_i \times (^i\omega_i \times ^iP_{i+1}) + ^i\dot{v}_i \right)$$

**质心加速度：**
$$^{i+1}\dot{v}_{C_{i+1}} = \, ^{i+1}\dot{\omega}_{i+1} \times ^{i+1}P_{C_{i+1}} + ^{i+1}\omega_{i+1} \times (^{i+1}\omega_{i+1} \times ^{i+1}P_{C_{i+1}}) + ^{i+1}\dot{v}_{i+1}$$

**惯性力与惯性力矩：**
$$^{i+1}F_{i+1} = m_{i+1} ^{i+1}\dot{v}_{C_{i+1}}$$
$$^{i+1}N_{i+1} = \, ^{C_{i+1}}I_{i+1} ^{i+1}\dot{\omega}_{i+1} + ^{i+1}\omega_{i+1} \times (^{C_{i+1}}I_{i+1} ^{i+1}\omega_{i+1})$$

### 向内递推（Backward Recursion）：$$i: n \to 1$$

从末端向基座计算关节力/力矩：

**力平衡：**
$$^i f_i = \, ^iR_{i+1} ^{i+1}f_{i+1} + ^iF_i$$

**力矩平衡：**
$$^i n_i = \, ^iR_{i+1} ^{i+1}n_{i+1} + ^iN_i + ^iP_{C_i} \times ^iF_i + ^iP_{i+1} \times \left( ^iR_{i+1} ^{i+1}f_{i+1} \right)$$

**关节力矩（旋转关节）：**
$$\tau_i = \, ^i n_i^T \, ^i\hat{Z}_i$$

## 与 Lagrange 法的对比

| 维度 | Newton-Euler | Lagrange |
|------|:---:|:---:|
| 计算复杂度 | $$O(n)$$ | $$O(n^3)$$（一般形式） |
| 推导方式 | 递推 | 解析（封闭形式） |
| 中间变量 | 力、力矩、加速度 | 动能、势能 |
| 控制应用 | 实时计算优 | 动力学分析、控制器设计 |
| 闭式表达 | 无 | 有（便于理论分析） |
| 约束力计算 | 自然支持 | 需要额外方法 |

**核心差异**：NE 法的 $$O(n)$$ 递推结构使其天然适合**实时逆动力学**——已知期望轨迹的 $$\mathbf{q}, \dot{\mathbf{q}}, \ddot{\mathbf{q}}$$，快速计算所需关节力矩 $$\boldsymbol{\tau}$$。这正是机器人前馈控制的核心需求。

## 关键性质

1. **$$O(n)$$ 计算效率**：NE 法是机器人动力学中计算效率最高的精确方法之一，12 个自由度以内的工业机器人可在 $$< 1\text{ms}$$ 完成逆动力学计算。
2. **无需求导 Lagrangian**：避免了 Lagrange 法中惯量矩阵 $$M(\mathbf{q})$$ 对 $$\mathbf{q}$$ 的复杂偏导，仅通过递推规则即可得到 $$\boldsymbol{\tau} = M(\mathbf{q})\ddot{\mathbf{q}} + C(\mathbf{q}, \dot{\mathbf{q}})\dot{\mathbf{q}} + G(\mathbf{q})$$ 的数值结果。
3. **递归结构天然并行化**：向外递推各连杆互不依赖，可并行计算；[AI推断] 这种结构特性在现代 GPU 加速逆动力学中有应用前景。
4. **约束力分析**：向内递推自然得到各关节的约束力和力矩，这对机械结构强度校核和关节轴承选型直接有用。

## 与论文关联

- **题目三（轨迹规划）**：最优轨迹规划中，动力学约束（关节力矩上限）通过 NE 法高效计算，是 [[直接配点法]] 中非线性约束的核心组成部分。
- **动力学参数辨识**：NE 法的线性参数化形式是机器人动力学参数辨识的标准框架。

## 来源标注

- 原始推导：Luh, Walker & Paul (1980), "On-line computational scheme for mechanical manipulators"
- 标准教材：Craig, *Introduction to Robotics* (4th Ed.), Chapter 6
- 复杂度分析：Featherstone (1983), "The calculation of robot dynamics using articulated-body inertias"
- 论文引用溯源：[[专有名词覆盖扫描-权重排序]]

---

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 本笔记归属工业机器人动力学子领域
- **平行** — [[Lagrange法]]（替代方法）、[[正运动学]]（运动学输入）、[[雅可比矩阵]]
- **向下** — [[逆动力学]]（NE 的核心应用）、[[动力学参数辨识]]
- **应用**：[[直接配点法]]（动力学约束计算）、前馈控制

*（内容由AI辅助生成，人工审核）*
