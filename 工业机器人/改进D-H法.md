---
title: 改进D-H法
tags: [工业机器人, 运动学建模, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Modified DH, MDH, 修正D-H, Khalil-Dombre参数]
---

# 改进D-H法（Modified DH）

> 标准 D-H 参数的变体——坐标系 $\{i\}$ 建立在连杆 $i$ 的近端（关节 $i$ 处），变换顺序为 Rot → Trans → Trans → Rot。参数物理意义更直观，广泛用于 KUKA/ABB 控制系统和 [[SCARA]] 等平面机构建模。

## 定义

改进 D-H 法（Modified Denavit-Hartenberg, MDH）是对经典 Denavit-Hartenberg 参数法的修正，由 Khalil 和 Dombre 等人在机器人学教材中系统推广。其与标准 D-H 的核心差异在于坐标系附着位置和变换顺序。

### 坐标系附着规则（MDH）

| 规则 | 标准 D-H | 改进 D-H (MDH) |
|------|---------|---------------|
| 坐标系 $\{i\}$ 位置 | 连杆 $i$ 远端（关节 $i+1$ 处） | 连杆 $i$ **近端（关节 $i$ 处）** |
| $z_i$ 轴 | 关节 $i+1$ 的旋转/平移轴 | 关节 $i$ 的旋转/平移轴 |
| $x_i$ 轴 | $z_{i-1}$ 与 $z_i$ 的公垂线 | $z_i$ 与 $z_{i+1}$ 的公垂线 |
| 变换含义 | $^{i-1}T_i$：$\{i-1\} \to \{i\}$ | $^{i-1}T_i$：$\{i-1\} \to \{i\}$ |

### 变换顺序

两者均使用 4 个参数 $(a, \alpha, d, \theta)$，但变换顺序不同：

**标准 D-H**（先 Rot 后 Trans）：
$$^{i-1}T_i = \text{Rot}_z(\theta_i) \cdot \text{Trans}_z(d_i) \cdot \text{Trans}_x(a_i) \cdot \text{Rot}_x(\alpha_i)$$

**改进 D-H**（先 Trans 后 Rot）：
$$^{i-1}T_i = \text{Rot}_x(\alpha_{i-1}) \cdot \text{Trans}_x(a_{i-1}) \cdot \text{Rot}_z(\theta_i) \cdot \text{Trans}_z(d_i)$$

注意：MDH 中的 $a_{i-1}$ 和 $\alpha_{i-1}$ 下标偏移——它们属于连杆 $i-1$ 的参数，物理意义为"沿 $x_{i-1}$ 的连杆长度和扭转角"。

## MDH 四参数

| 参数 | 符号 | 物理含义（MDH） |
|------|------|---------------|
| 连杆长度 | $a_{i-1}$ | 沿 $x_{i-1}$ 从 $z_{i-1}$ 到 $z_i$ 的距离 |
| 连杆扭转 | $\alpha_{i-1}$ | 绕 $x_{i-1}$ 从 $z_{i-1}$ 到 $z_i$ 的转角 |
| 关节偏置 | $d_i$ | 沿 $z_i$ 从 $x_{i-1}$ 到 $x_i$ 的距离 |
| 关节角度 | $\theta_i$ | 绕 $z_i$ 从 $x_{i-1}$ 到 $x_i$ 的转角 |

### 参数下标约定对照

| 场景 | 标准 D-H | MDH |
|------|---------|-----|
| 旋转关节 | $\theta_i$ 为变量 | $\theta_i$ 为变量 |
| 移动关节 | $d_i$ 为变量 | $d_i$ 为变量 |
| 连杆参数 | $a_i, \alpha_i$（连杆 $i$） | $a_{i-1}, \alpha_{i-1}$（连杆 $i-1$） |

## MDH vs 标准 D-H 选择

| 维度 | 标准 D-H | 改进 D-H |
|------|---------|---------|
| 直观性 | $\{i\}$ 在连杆远端——与物理连杆末端对齐 | $\{i\}$ 在关节 $i$ 处——与驱动器/编码器位置对齐，更直观 |
| 树/支链结构 | 不便（每杆只有一个远端） | 方便（坐标系建立在关节，多连杆可共享） |
| 工业采用 | Fanuc、Motoman | KUKA、ABB |
| 教材 | Craig (2005) | Khalil & Dombre (2002), Siciliano et al. (2010) |
| [[SCARA]] 建模 | 可行 | **更自然**（关节 2 的坐标直接在肘关节，而非手腕处） |

> ⚠️ **互操作性注意**：给定机器人厂商的 D-H 参数表，必须先确认是标准 D-H 还是 MDH。两者参数不可互换——同样的 $a, d, \alpha, \theta$ 在不同约定下生成不同位姿。

## 应用场景

- KUKA/ABB 工业机器人控制器的内部运动学模型
- 树形/支链机器人（如人形机器人、多臂系统）的统一参数化
- [[SCARA]] 等平面机构建模（关节坐标系与物理关节对齐更直观）
- 与 [[旋量理论与POE]] 对比的基础——D-H（包括 MDH）是局部参数法，POE 是全局无参法

## 链接网络

前置：[[正运动学]]、[[刚体运动与齐次变换]]
深入：[[Khalil-Dombre参数辨识]]、[[树形机器人运动学]]
同类：[[旋量理论与POE]]、[[标准D-H法]]
应用于：[[SCARA]]、[[KUKA控制系统]]、[[ABB机器人]]
但见：[[旋量理论与POE#POE vs D-H 参数法]]

## 来源标注

- Khalil, W., & Dombre, E. (2002). *Modeling, Identification and Control of Robots*. Hermes Penton Science. Ch. 3.
- Siciliano, B., Sciavicco, L., Villani, L., & Oriolo, G. (2010). *Robotics: Modelling, Planning and Control*. Springer. Ch. 2.
- Craig, J. J. (2005). *Introduction to Robotics: Mechanics and Control* (3rd ed.). Pearson. Ch. 3.
