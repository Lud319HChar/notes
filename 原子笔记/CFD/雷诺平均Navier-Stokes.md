---
tags: [CFD, 湍流, 数值模拟]
category: CFD
created: 2026-05-30
---

# 雷诺平均Navier-Stokes

**英文**: Reynolds-Averaged Navier-Stokes, RANS

**缩写**: RANS

## 定义

将 Navier-Stokes 方程中的瞬时量分解为时间平均量和脉动量，并对时间平均后的方程引入湍流模型封闭雷诺应力的工程 CFD 方法。

## 详细说明

RANS 是工程 CFD 中最常用的湍流模拟方法。Osborne Reynolds 于 1895 年提出雷诺分解：$\mathbf{u} = \overline{\mathbf{u}} + \mathbf{u}'$。代入 N-S 方程并取时间平均后，产生额外项——雷诺应力 $\overline{u_i'u_j'}$。由于雷诺应力引入的新未知量导致方程不封闭，需要湍流模型来建立雷诺应力与平均流动的关系。

常用湍流模型分级：
- **零方程模型**：Baldwin-Lomax
- **一方程模型**：Spalart-Allmaras（S-A，适合航空外流）
- **两方程模型**：$k$-$\varepsilon$（适合充分发展湍流）、$k$-$\omega$（适合近壁面）、SST $k$-$\omega$（Menter 1994，结合两者优势，广泛用于水下航行器仿真）
- **雷诺应力模型 (RSM)**：直接求解各雷诺应力分量，精度高但计算量大

水下航行器 fuselage 外形优化中推荐使用 SST $k$-$\omega$ 模型。

## 数学公式

雷诺平均方程（不可压缩）：

$$
\frac{\partial \overline{u}_i}{\partial t} + \overline{u}_j\frac{\partial \overline{u}_i}{\partial x_j} = -\frac{1}{\rho}\frac{\partial \overline{p}}{\partial x_i} + \nu\frac{\partial^2 \overline{u}_i}{\partial x_j^2} - \frac{\partial \overline{u_i'u_j'}}{\partial x_j}
$$

Boussinesq 涡粘假设：

$$
-\overline{u_i'u_j'} = \nu_t\left(\frac{\partial \overline{u}_i}{\partial x_j} + \frac{\partial \overline{u}_j}{\partial x_i}\right) - \frac{2}{3}k\delta_{ij}
$$

## 相关概念

- [[计算流体力学]]
- [[有限体积法]]
- [[雷诺数]]
- [[大涡模拟]]
- [[边界层]]

## 参考资料

- 来源笔记：[[01-空气动力学与飞行器设计]]、[[鱼类外形仿生与Fuselage设计]]
- Menter F.R. Two-equation eddy-viscosity turbulence models for engineering applications. AIAA J., 1994.
- Anderson J.D. Fundamentals of Aerodynamics. 2017.
