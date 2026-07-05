---
title: Reynolds平均Navier-Stokes(RANS)方程
tags: [流体力学, CFD, 原子笔记]
category: 原子笔记/流体力学
status: seed
standard: v3.1
created: 2026-06-21
updated: 2026-06-25
aliases: [RANS方程, Reynolds-Averaged Navier-Stokes Equations, 雷诺平均Navier-Stokes方程, RANS]


---# Reynolds平均[[无黏流动与黏性流动]](RANS)方程

**英文**: Reynolds-Averaged 无黏流动与黏性流动 (RANS) Equations

**定义**: RANS方程是将[[Navier-Stokes方程]]中的流场变量按 Reynolds 分解（时均量 + 脉动量）代入后取系综平均所得的时均流动控制方程。它是工程[[计算流体力学概述|CFD]]中最广泛使用的层流建模框架，核心思想是将[[层流]]的全部尺度模型化而非直接求解。

---

## 奠基论文

- **GB/T 7714**: REYNOLDS O. On the dynamical theory of incompressible viscous fluids and the determination of the criterion[J]. *Philosophical Transactions of the Royal Society of London (A)*, 1895, 186: 123-164.
- **APA 7th**: Reynolds, O. (1895). On the dynamical theory of incompressible viscous fluids and the determination of the criterion. *Philosophical Transactions of the Royal Society of London (A)*, *186*, 123–164.

> 该论文提出两大贡献：① 通过圆管[[流动稳定性与转捩]]实验确立临界[[雷诺数]] (~2000)；② 系统阐述"时均-时均运动"概念，推导 RANS 方程。Launder (2015) 评价："其对人类生活的影响不可估量。"

---

## Reynolds 分解

将瞬时速度 $u_i$ 和压力 $p$ 分解为**系综平均量**与**脉动量**之和： [已确认]

$$u_i(\mathbf{x}, t) = \bar{u}_i(\mathbf{x}, t) + u_i'(\mathbf{x}, t)$$

$$p(\mathbf{x}, t) = \bar{p}(\mathbf{x}, t) + p'(\mathbf{x}, t)$$

其中系综平均 $\overline{u_i} = \bar{u}_i$ 满足 $\overline{u_i'} = 0$。对于统计定常层流，系综平均等价于时间平均；对于非定常（URANS），平均定义为相平均或滤波平均 [^rans-unsteady]。

[^rans-unsteady]: [AI推断] RANS 不存在"时间平均不允许非定常"的固有局限——URANS 即处理统计非定常流，唯层流模型在高频非定常下精度受限。

---

## RANS 方程推导

将 Reynolds 分解代入不可压缩 Navier-Stokes方程，取系综平均，利用 $\overline{u_i'} = 0$ 和 $\overline{\partial u_i'/\partial x_j} = 0$，得：

**时均连续性方程**：

$$\frac{\partial \bar{u}_j}{\partial x_j} = 0$$

**时均动量方程（RANS 方程）**：

$$\frac{\partial \bar{u}_i}{\partial t} + \bar{u}_j \frac{\partial \bar{u}_i}{\partial x_j} = -\frac{1}{\rho}\frac{\partial \bar{p}}{\partial x_i} + \nu \nabla^2 \bar{u}_i - \frac{\partial \tau_{ij}}{\partial x_j}$$

其中 **Reynolds 应力张量**：

$$\tau_{ij} = \overline{u_i' u_j'}$$

Reynolds 应力来源于非线性对流项 $\overline{u_j' \partial u_i' / \partial x_j}$ 的平均，物理意义是脉动动量输运，在[[边界层理论|壁面附近]]主导动量交换。 [已确认]

> **关键点**：RANS 方程在形式上与 N-S 方程相同，但多出 $\tau_{ij}$ 散度项——原本的 4 个方程（连续性 + 3 个动量）因此增加 6 个独立未知量（$\tau_{ij}$ 对称），方程系统不再封闭。

---

## 封闭问题

**核心困境**：未知数 > 方程数 → 必须引入额外关系封闭系统 → 即层流模型。

封闭层次（按复杂度递增）：
- **零方程模型**：Prandtl 混合长度模型（$\mu_t = \rho l_m^2 |d\bar{u}/dy|$）
- **一方程模型**：Prandtl-Kolmogorov 模型（输运 $k$）
- **两方程模型**：$k$-$\varepsilon$ / $k$-$\omega$（工业标准）
- **Reynolds 应力模型 (RSM)**：直接输运 6 个 $\tau_{ij}$ 分量

---

## Boussinesq 涡黏假设

绝大多数工程 RANS 模型依赖 **Boussinesq 假设**（类比分子黏性与应变率的关系）：

$$\tau_{ij} = -\nu_t\left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right) + \frac{2}{3}k\delta_{ij}$$

其中 $\nu_t$ 为层流（涡）黏性系数，$k = \frac{1}{2}\overline{u_i' u_i'}$ 为湍动能。

> **局限** [AI推断]：Boussinesq 假设假定层流各向同性（$\nu_t$ 为标量），在强分离流、旋转流、二次流中失效；RSM 可突破此限制但计算成本高 5-10 倍。 [存疑：Boussinesq假设的失效边界尚无严格判据——部分旋转流（如中等旋流数）仍可接受；RSM虽理论上更完备，但数值刚性和封闭假设引入新误差，实际精度提升并非总是显著]

---

## $k$-$\varepsilon$ 与 $k$-$\omega$ 模型概述

| 模型 | 基础方程 | 优点 | 缺点 |
|------|----------|------|------|
| **$k$-$\varepsilon$** (Launder & Spalding 1974) | 输运 $k$ + 耗散率 $\varepsilon$ | 自由剪切流、远场表现好 | 壁面需壁函数，低 Re 区精度差 |
| **$k$-$\omega$** (Wilcox 1988) | 输运 $k$ + 比耗散率 $\omega$ | 壁面无黏流动与黏性流动精度好 | 远场对来流 $\omega$ 敏感 |
| **SST $k$-$\omega$** (Menter 1994) | 混合：近壁 $k$-$\omega$ + 远场 $k$-$\varepsilon$ | 结合两者优点 | 工业 CFD 标准模型 |

---

## 关键点

1. Reynolds 分解是 RANS 的数学根基——将非线性对流项的脉动交互封装为 $\tau_{ij}$
2. Reynolds 应力 $\tau_{ij}$ 的量级通常在近壁区远超分子黏性应力
3. Boussinesq 假设将层流建模转化为求解 $\nu_t$，是 90% 工业 CFD 的通行做法
4. RANS 不解析任何层流涡结构——所有尺度均模型化，网格需求远低于 [[直接数值模拟与大涡模拟|DNS/LES]]
5. URANS 可处理非定常时均流，但分离频率接近层流频率时模型失效

---

## 应用

- **航空航天**：全机气动力预测、进气道/喷管内外流耦合
- **汽车工程**：整车气动阻力（$C_d$）优化、发动机冷却流道
- **能源**：涡轮机械叶栅通道流、核反应堆冷却剂回路
- **建筑**：风荷载、室内通风、污染物扩散

---

## 语义链接

- **前置**：Navier-Stokes方程 — RANS 方程的母体；雷诺数[流动稳定性与转捩]]判据
- **深入**：[[湍流基础]] — RANS 建模的物理背景；直接数值模拟与大涡模拟 — [[直接数值模拟与大涡模拟]] 无模化 vs 直接数值模拟与大涡模拟 部分模化 vs RANS 全模化
- **同类**：[[大涡模拟]] — 与 RANS 互补的层流模拟策略
- **应用于**：边界层理论[层流]][[无黏流动与黏性流动]]中的 RANS 近壁处理
- **但见**：流动稳定性与转捩流→[[层流]]的物理机制，RANS 不解析
- **定理**：[[Kolmogorov湍流理论]] — 湍能级串的统计理论框架
- **来源**：[[流体力学 MOC]]

---

*内容由AI辅助生成，人工审核*

**AI自查6问**：
事实(✅) 逻辑(✅) 越界(⚠️) 对立观点(✅) 假设(✅) 定位(✅)
**不确定项**：[待核实] Launder & Spalding 1974[1] 的确切期刊与页码（常见引用为 *Computer Methods in Applied Mechanics and Engineering* 3: 269-289）；Wilcox 1988 版本信息；Menter 1994 SST 原始论文 [AI推断]；[AI推断] URANS 模型失效频率范围基于一般认知

## 相关概念

- [[无黏流动与黏性流动|前置]]

- [[层流|前置]]

- [[流动稳定性与转捩|前置]]

- [[直接数值模拟与大涡模拟|同类]]

- [[流体力学 MOC|来源]]


