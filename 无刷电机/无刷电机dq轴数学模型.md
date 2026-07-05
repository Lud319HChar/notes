---
aliases: [dq-axis Model, 旋转坐标变换, PMSM数学模型, dq Model]
tags: [无刷电机, 原子笔记, 数学模型, 控制理论]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
---

# 无刷电机 dq 轴数学模型

## 1. 定义

**dq 轴数学模型**是 PMSM（永磁同步电机）在**与转子同步旋转的正交坐标系**下的动态数学模型。它是 FOC 矢量控制、无传感器控制、弱磁控制和参数辨识的**理论基石**——所有控制算法最终都归结为对 dq 轴电压方程和转矩方程的求解与实现。

> **核心思想**：将三相静止坐标系下强耦合、时变的交流量，通过 Clarke + Park 变换，映射到 dq 旋转坐标系下解耦为两路**直流量**——d 轴（励磁分量）和 q 轴（转矩分量），类比直流电机的励磁电流和电枢电流独立控制。

## 2. dq 坐标系物理意义

```
        q轴 (交轴)
         ↑
         |    d 轴对齐转子 N 极磁场方向
         |    q 轴超前 d 轴 90° 电角度
         |    旋转角速度 = 电角速度 ω_e
         |
    ─────┼─────→ d轴 (直轴)
         |  永磁体N极
         |
```

- **d 轴**（Direct axis）：对齐永磁体转子磁场 N 极方向。$i_d$ 产生与永磁体方向相同/相反的磁场，用于**弱磁扩速**（$i_d < 0$ 削弱有效气隙磁场）。
- **q 轴**（Quadrature axis）：超前 d 轴 90°。$i_q$ 产生与永磁体磁场正交的磁场，与永磁体磁场相互作用产生**转矩**。

## 3. 定子电压方程

### 3.1 完整 dq 电压方程

$$v_d = R_s i_d + L_d \frac{di_d}{dt} - \omega_e L_q i_q$$

$$v_q = R_s i_q + L_q \frac{di_q}{dt} + \omega_e (L_d i_d + \psi_f)$$

### 3.2 各项物理意义

| 项 | 表达式 | 物理意义 |
|------|------|------|
| 电阻压降 | $R_s i_d$, $R_s i_q$ | 定子绕组铜耗产生的压降 |
| 电感压降（变压器项） | $L_d \frac{di_d}{dt}$, $L_q \frac{di_q}{dt}$ | 电流变化率引起的感应电压，稳态时为 0 |
| **q→d 耦合项** | $-\omega_e L_q i_q$ | q 轴电流在 d 轴绕组中感应的"反电动势"，负号表示去磁方向 |
| **d→q 耦合项** | $\omega_e L_d i_d$ | d 轴电流在 q 轴绕组中感应的耦合电压 |
| **永磁体反电动势** | $\omega_e \psi_f$ | 永磁体转子磁场在 q 轴绕组中的感应电动势——**转矩的根本来源** |

> **FOC 的解耦本质**：$-\omega_e L_q i_q$ 和 $\omega_e L_d i_d$ 是耦合项，FOC 电流环通过前馈消去这两项，使 d 轴和 q 轴等效为两个独立的一阶 RL 环节。

### 3.3 稳态形式

稳态时 $di_d/dt = di_q/dt = 0$，电压方程简化为：

$$v_d = R_s i_d - \omega_e L_q i_q$$
$$v_q = R_s i_q + \omega_e (L_d i_d + \psi_f)$$

## 4. 转矩方程

PMSM 电磁转矩由**永磁转矩**和**磁阻转矩**两部分组成：

$$T_e = \frac{3}{2} p \left[ \psi_f i_q + (L_d - L_q) i_d i_q \right]$$

| 分量 | 表达式 | 来源 |
|------|------|------|
| 永磁转矩 | $\frac{3}{2} p \cdot \psi_f \cdot i_q$ | 永磁体磁场与 q 轴电流的洛伦兹力 |
| 磁阻转矩 | $\frac{3}{2} p \cdot (L_d - L_q) \cdot i_d \cdot i_q$ | dq 轴磁阻差异导致的对齐力 |
| 总转矩 (SPM) | $\frac{3}{2} p \cdot \psi_f \cdot i_q$ | 表贴式 $L_d \approx L_q$，磁阻项归零 |
| 总转矩 (IPM) | $\frac{3}{2} p [\psi_f i_q + (L_d - L_q)i_d i_q]$ | 内嵌式 $L_q > L_d$，磁阻项为正（$i_d < 0$ 时） |

> **IPM 的 MTPA 秘诀**：利用负的 $i_d$ 既可产生正向磁阻转矩，又降低铁耗，这是 IPM 比 SPM 高效的根本原因（见 [[MTPA最大转矩电流比]]）。

## 5. 机械运动方程

$$J \frac{d\omega_m}{dt} = T_e - T_L - B \omega_m$$

其中 $\omega_m = \omega_e / p$（机械角速度），$J$ 为转动惯量，$T_L$ 为负载转矩，$B$ 为粘滞摩擦系数。

## 6. 磁链方程

$$\psi_d = L_d i_d + \psi_f$$
$$\psi_q = L_q i_q$$

**d 轴磁链** = 电流感生磁链 + 永磁体磁链。**q 轴磁链** = 纯电流感生（表贴式与 d 轴对称时 $L_q \approx L_d$）。

## 7. 等效电路

**d 轴等效电路**：$R_s$ 串联 $L_d$，再串联一个**受控电压源** $-\omega_e L_q i_q$（q 轴电流的耦合效应）。

**q 轴等效电路**：$R_s$ 串联 $L_q$，再串联受控源 $\omega_e L_d i_d$（d 轴耦合）和**独立电压源** $\omega_e \psi_f$（永磁体反电动势）。

两个等效电路通过 $\omega_e L_q i_q$ 和 $\omega_e L_d i_d$ 交叉耦合，FOC 前馈解耦的目标就是消除这两个受控源的影响。

## 8. 标幺化（Per-unit System）

### 8.1 基值选取

| 物理量 | 基值 | 定义 |
|------|------|------|
| 电流基值 | $I_{base}$ | 电机额定相电流峰值 |
| 转速基值 | $\omega_{base}$ | 额定电角速度 |
| 电压基值 | $V_{base} = \omega_{base} \cdot \psi_f$ | 额定转速下反电动势幅值 |
| 转矩基值 | $T_{base} = \frac{3}{2} p \cdot \psi_f \cdot I_{base}$ | 额定永磁转矩 |
| 功率基值 | $P_{base} = \frac{3}{2} V_{base} I_{base}$ | — |

### 8.2 标幺化电压方程

$$v_d^{pu} = r_s^{pu} i_d^{pu} + \frac{L_d^{pu}}{\omega_{base}} \frac{di_d^{pu}}{dt} - \omega_e^{pu} L_q^{pu} i_q^{pu}$$

$$v_q^{pu} = r_s^{pu} i_q^{pu} + \frac{L_q^{pu}}{\omega_{base}} \frac{di_q^{pu}}{dt} + \omega_e^{pu}(L_d^{pu} i_d^{pu} + 1)$$

> 标幺化使 $\psi_f$ 归一化为 1，方程形式对不同功率等级的电机关系统一，便于参数整定和跨电机移植控制算法。

## 9. 参数辨识基础

| 参数 | 辨识方法 | 原理 |
|------|------|------|
| $R_s$ | 直流电阻测量（四线法） | 欧姆定律，$R_s = V_{dc}/I_{dc}$ |
| $L_d, L_q$ | 高频注入法（$\omega_h \gg \omega_e$） | 向 d/q 轴注入高频电压，检测高频电流响应计算 $L = v_h/(\omega_h \cdot i_h)$ |
| | 电压脉冲法（静止状态） | 施加电压脉冲，检测电流上升率 $L = V \cdot \Delta t / \Delta I$ |
| $\psi_f$ | 反电动势法（对拖） | 外部电机拖动到 $\omega_e$，测量线间开路电压 → $\psi_f = V_{peak}/\omega_e$ |

## 10. 文献引用

**GB/T 7714 格式：**

[1] Krishnan R. Permanent Magnet Synchronous and Brushless DC Motor Drives[M]. Boca Raton: CRC Press, 2010: Chapter 2.
[2] Underwood S J, Husain I. Online parameter estimation and adaptive control of permanent-magnet synchronous machines[J]. IEEE Transactions on Industrial Electronics, 2010, 57(7): 2435-2443.
[3] Pillay P, Krishnan R. Modeling, simulation, and analysis of permanent-magnet motor drives, Part I: The permanent-magnet synchronous motor drive[J]. IEEE Transactions on Industry Applications, 1989, 25(2): 265-273.

**APA 7th 格式：**

Krishnan, R. (2010). *Permanent magnet synchronous and brushless DC motor drives* (Chapter 2). CRC Press.
Underwood, S. J., & Husain, I. (2010). Online parameter estimation and adaptive control of permanent-magnet synchronous machines. *IEEE Transactions on Industrial Electronics*, *57*(7), 2435–2443.
Pillay, P., & Krishnan, R. (1989). Modeling, simulation, and analysis of permanent-magnet motor drives, Part I: The permanent-magnet synchronous motor drive. *IEEE Transactions on Industry Applications*, *25*(2), 265–273.

## 11. 关联笔记

- 坐标变换：[[FOC矢量控制原理]]（Clarke/Park 变换）
- 控制落地：[[电流环速度环位置环三环PID]]（基于 dq 模型的电流环整定）
- 无传感器：[[反电动势与无传感器控制]]（观测器的数学模型入口）
- 弱磁：[[弱磁控制原理]]（电压极限椭圆 + $i_d < 0$ 的原理）
- 最优控制：[[MTPA最大转矩电流比]]（磁阻转矩利用）
- 总纲：[[无刷电机世界观 MOC]]

- 补充：[[制动回馈与能量回收]]
- 补充：[[无刷电机效率优化策略]]
- 补充：[[无刷直流电机基础原理]]
- 补充：[[电流电压功率与电机特性]]
<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - dq 电压方程与 Krishnan(2010) Ch.2 标准形式一致。
   - 转矩方程永磁项+磁阻项分立与 Pillay(1989) 经典推导一致。
2. 公式推导是否完整自洽？
   - 电压方程→各项物理解释→稳态简化→等效电路文字描述，逻辑闭合。
3. 是否需要补充图表？
   - dq 坐标系示意图、各项物理意义表、标幺化基值表、参数辨识方法表均已结构化。
4. 哪些陈述可以更精确？
   - "SPM $L_d \approx L_q$"是工程近似，实际上凸装式仍有微小凸极（$L_q/L_d$≈1.02-1.05），已注明"约"。
5. 是否区分了已有引用和未引用来源？
   - Krishnan(2010)为电机建模圣经、Underwood(2010)为在线辨识、Pillay(1989)为建模经典。
6. 哪些概念与相邻笔记存在交叉依赖？
   - FOC矢量控制原理（坐标变换的落地）、三环PID（基于dq模型的电流环）、反电动势（观测器的数学模型）。
=================================================
-->
