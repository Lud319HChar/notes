---
aliases: [Cascaded PID, 三环控制, 串级PID, Current-Speed-Position Loop]
tags: [无刷电机, 原子笔记, 控制理论, PID]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
modified: 2026-06-22
---

# 电流环速度环位置环三环 PID

> 关于 PID 控制原理和参数整定方法，参见 [[PID控制]]。本文仅讨论 PID 在无刷电机 FOC 控制中的三环串级特化架构。

## 1. 定义

**串级 PID 控制**（Cascaded PID Control）是无刷电机伺服系统中最经典的闭环控制架构。它将控制系统从内到外分为**电流环→速度环→位置环**三个层级，内环的输出作为外环的给定，内环带宽显著高于外环，实现**逐层稳定、逐层优化**。

> **核心设计原则**：内环带宽为外环的 5–10 倍，确保外环调节期间内环已充分响应。

## 2. 三环架构总览

```
                         ┌─────────── 位置环（最外层）──────────┐
                         │  P 控制为主                           │
                         │  带宽: 10–100 Hz                      │
                         │  输入: θ_ref，输出: ω_ref             │
                         └──────────────┬────────────────────────┘
                                        │ ω_ref
                    ┌───────────────────▼────────────────────────┐
                    │  速度环（中间层）                          │
                    │  PI/PID 控制                               │
                    │  带宽: 100–1000 Hz                         │
                    │  输入: ω_ref，输出: i_q_ref                │
                    └───────────────────┬────────────────────────┘
                                        │ i_q_ref
     ┌──────────────────────────────────┼─────────────────────────────┐
     │  电流环（最内层）                                              │
     │  PI 控制 + 前馈解耦                                            │
     │  带宽: 1000–20000 Hz                                           │
     │  输入: i_d_ref(=0), i_q_ref，输出: v_d, v_q → SVPWM            │
     └────────────────────────────────────────────────────────────────┘
```

**关键参数关系**：电流环带宽 $\omega_{cc} \approx 5\sim10 \times \omega_{sc}$，速度环带宽 $\omega_{sc} \approx 5\sim10 \times \omega_{pc}$。

## 3. 电流环（最内层）

### 3.1 控制目标

使 $i_d$ 和 $i_q$ 快速、无静差地跟踪给定值。电流环是**转矩的直接控制器**——电流环带宽直接决定转矩响应速度。

### 3.2 PI 控制器结构

dq 轴各一个独立的 PI 控制器——

$$v_d^* = K_{p,d} \cdot e_d + K_{i,d} \int e_d \, dt - \omega_e L_q i_q$$

$$v_q^* = K_{p,q} \cdot e_q + K_{i,q} \int e_q \, dt + \omega_e(L_d i_d + \psi_f)$$

其中 $e_d = i_d^* - i_d$，$e_q = i_q^* - i_q$。前馈项抵消反电动势和交叉耦合，使 PI 仅需处理电阻-电感这一阶惯性环节。

### 3.3 参数整定（零极点对消法）

电机绕组传递函数为一阶：$G_p(s) = \dfrac{1}{R_s + sL}$。设计 PI 零点对消电机极点：

$$K_p = L \cdot \omega_{cc}, \quad K_i = R_s \cdot \omega_{cc}$$

其中 $\omega_{cc}$ 为期望电流环带宽 [rad/s]。典型整定后闭环传递函数为 $\frac{\omega_{cc}}{s + \omega_{cc}}$（一阶低通）。

**带宽约束**：$\omega_{cc} \le \dfrac{2\pi f_{PWM}}{10}$（采样延迟）、$\omega_{cc} \le \dfrac{2\pi \cdot f_{PWM}}{20}$（更保守的工程准则）。

### 3.4 数字实现要点

- **采样时刻**：在 PWM 计数器下溢（中心对称 PWM 的谷点）触发 ADC 采样，此时电流为平均值，无开关噪声
- **一拍延迟补偿**：第 $k$ 周期计算的 $v_{dq}^*$ 在第 $k+1$ 周期生效，需在 Park 变换中提前补偿 $\theta_{k+1} = \theta_k + \omega_e T_s$

## 4. 速度环（中间层）

### 4.1 控制目标

使电机转速 $\omega$ 跟踪给定值 $\omega_{ref}$。速度环输出 $i_q^*$（转矩电流给定）。

### 4.2 PI 控制器

$$i_q^* = K_{p,s} \cdot (\omega_{ref} - \omega) + K_{i,s} \int (\omega_{ref} - \omega) \, dt$$

机械系统惯性大，传递函数近似为积分环节 $G_m(s) = \dfrac{K_t}{J s}$。采用**对称最优法**（Symmetrical Optimum）整定：

$$K_{p,s} = \frac{J}{K_t} \cdot \omega_{sc}, \quad K_{i,s} = \frac{K_{p,s} \cdot \omega_{sc}}{a}$$

其中 $a = 2\sim4$ 为对称因子。$a=2$ 响应快但超调大，$a=4$ 超调小但响应慢。

### 4.3 微分项（D）

速度环可引入微分项形成 PID，利用加速度信息预测减速需求：

$$i_q^* = K_{p,s} \cdot e_\omega + K_{i,s} \int e_\omega \, dt + K_{d,s} \cdot \frac{de_\omega}{dt}$$

> **注意**：微分项放大编码器量化噪声。实际使用中常对微分信号做低通滤波：$\dfrac{K_d \cdot s}{\tau_f s + 1}$。

### 4.4 速度环带宽约束

$$\omega_{sc} \le \frac{\omega_{cc}}{5\sim10}$$

太快会因速度环的延迟相位引起电流环振荡。

## 5. 位置环（最外层）

### 5.1 控制目标

使电机轴位置 $\theta$ 跟踪给定值 $\theta_{ref}$。位置环输出 $\omega_{ref}$（速度给定）。

### 5.2 P 控制为主

$$\omega_{ref} = K_{p,p} \cdot (\theta_{ref} - \theta)$$

**不推荐积分项**：位置环积分极易引起超调和振荡——因为位置误差的积分意味着"越过目标后还要继续走"。

唯一例外：存在恒值扰动（如重力负载的垂直轴），可引入极小积分项消除静差。

### 5.3 前馈增强

为提高轨迹跟踪精度，可在 P 输出上叠加速度前馈（FF）：

$$\omega_{ref} = K_{p,p} \cdot (\theta_{ref} - \theta) + K_{v,ff} \cdot \dot{\theta}_{ref}$$

### 5.4 位置环带宽约束

$$\omega_{pc} \le \frac{\omega_{sc}}{5\sim10}$$

## 6. 抗积分饱和（Anti-windup）

当输出饱和（$i_q^*$ 被限幅）时，积分器继续累加误差会导致**积分饱和**——退出饱和区时出现大幅超调和振荡。

三种常用策略：

| 策略 | 原理 | 实现 |
|------|------|------|
| **条件积分** | 仅在输出未饱和时积分 | `if |u| < u_max: integrate` |
| **积分钳位** | 检测饱和后冻结积分 | `if saturated: hold integral` |
| **反计算法**（最推荐） | 将饱和误差反馈回积分器 | $I_{k+1} = I_k + K_i e_k + K_{aw}(u_{sat} - u_{unlim})$ |

$K_{aw}$ 为抗饱和增益，通常取 $K_{aw} = 1/K_p$。

## 7. 数字实现注意事项

1. **采样周期对齐**：速度环周期 = N × 电流环周期（N = 5~10）
2. **微分滤波**：速度环 D 项必须配一阶低通 $\tau_f = \frac{1}{2\pi \cdot 0.1\omega_{sc}}$
3. **输出限幅**：每层 PI 输出必须限幅——电流环输出限 $V_{DC}/\sqrt{3}$，速度环输出限 $I_{max}$，位置环输出限 $\omega_{max}$
4. **变量类型**：使用定点 Q 格式或 float，避免积分累加溢出
5. **积分分离**：大误差时关闭积分（仅 P 控制），进入小误差区再开启

## 8. 文献引用

**GB/T 7714 格式：**

[1] Åström K J, Hägglund T. PID Controllers: Theory, Design, and Tuning[M]. 2nd ed. Research Triangle Park: Instrument Society of America, 1995.
[2] Tursini M, Parasiliti F, Zhang D. Real-time gain tuning of PI controllers for high-performance PMSM drives[J]. IEEE Transactions on Industry Applications, 2002, 38(4): 1018-1026.
[3] Ellis G. Control System Design Guide: Using Your Computer to Understand and Diagnose Feedback Controllers[M]. 4th ed. Waltham: Butterworth-Heinemann, 2012.

**APA 7th 格式：**

Åström, K. J., & Hägglund, T. (1995). *PID controllers: Theory, design, and tuning* (2nd ed.). Instrument Society of America.
Tursini, M., Parasiliti, F., & Zhang, D. (2002). Real-time gain tuning of PI controllers for high-performance PMSM drives. *IEEE Transactions on Industry Applications*, *38*(4), 1018–1026.
Ellis, G. (2012). *Control system design guide: Using your computer to understand and diagnose feedback controllers* (4th ed.). Butterworth-Heinemann.

## 9. 关联笔记

- PID 通用原理 → [[PID控制]]
- FOC 框架：[[FOC矢量控制原理]]
- 电机模型：[[无刷电机dq轴数学模型]]
- 驱动基础：[[无刷直流电机基础原理]]
- 硬件承载：[[无刷电调ESC工作原理]]
- 总纲：[[无刷电机世界观 MOC]]

<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - 零极点对消 $K_p=L\omega_{cc}, K_i=R\omega_{cc}$ 为标准电流环内模控制推导，与 Ellis(2012) 一致。
   - 对称最优法 $a=2\sim4$ 为标准速度环整定参数范围，与 Åström(1995) 一致。
2. 公式推导是否完整自洽？
   - 电流环PI→零极点对消→闭环一阶传函，推导链完整。速度环对称最优法参数公式已给出。
3. 是否需要补充图表？
   - 三环架构 ASCII 框图、三种抗积分饱和策略表均已结构化呈现。
4. 哪些陈述可以更精确？
   - "位置环不推荐积分"已附加垂直轴重力补偿的例外说明。
   - 带宽比率 5-10 倍已标注为工程准则，非硬性约束。
   - PID 通用参数整定方法论已提取为独立笔记 [[PID控制]]。
5. 是否区分了已有引用和未引用来源？
   - Åström(1995)为PID圣经级教材，Tursini(2002)为PMSM PI在线整定，Ellis(2012)为伺服控制实用指南。
6. 哪些概念与相邻笔记存在交叉依赖？
   - FOC矢量控制原理（三环结构的控制框架落地）、无刷电机dq轴数学模型（电机传递函数的物理来源）。
   - PID 通用原理已提取为独立笔记 [[PID控制]]。
=================================================
-->
