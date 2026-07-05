---
aliases: [SVPWM, Space Vector PWM, 空间矢量调制]
tags: [无刷电机, 原子笔记, 调制策略, 功率电子]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
---

# SVPWM 空间矢量调制

## 1. 定义

**空间矢量脉宽调制**（Space Vector Pulse Width Modulation, SVPWM）是一种从**电压空间矢量合成**角度出发的 PWM 策略。它将三相逆变桥的 8 种开关状态映射为 6 个空间互差 60° 的有效电压矢量和 2 个零矢量，通过在任意扇区内用相邻两个有效矢量和零矢量分时作用，合成任意方向的期望电压矢量。

> **核心优势**：相比传统 SPWM，SVPWM 的**直流母线电压利用率提高 15.47%**，且在数字控制器（DSP/MCU）中天然适合定时器实现。

## 2. 三相逆变桥的 8 种开关状态

三相逆变桥三个半桥的上管状态记为 $(S_a, S_b, S_c)$，$S_x=1$ 为上管导通、$S_x=0$ 为下管导通（下管逻辑取反，死区保护后）。

| 状态 | 开关矢量 $(S_a,S_b,S_c)$ | 电压空间矢量 | 幅值 | 类型 |
|:---:|:---:|:---:|:---:|:---:|
| $V_0$ | 000 | $\vec{0}$ | 0 | 零矢量 |
| $V_1$ | 100 | $V_{DC} \angle 0°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_2$ | 110 | $V_{DC} \angle 60°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_3$ | 010 | $V_{DC} \angle 120°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_4$ | 011 | $V_{DC} \angle 180°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_5$ | 001 | $V_{DC} \angle 240°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_6$ | 101 | $V_{DC} \angle 300°$ | $\frac{2}{3}V_{DC}$ | 有效 |
| $V_7$ | 111 | $\vec{0}$ | 0 | 零矢量 |

6 个有效矢量将复平面等分为 6 个扇区（Sector I–VI），每个扇区 60°。任意期望电压矢量 $\vec{V}_{ref}$ 由其所在扇区的两个相邻有效矢量 + 零矢量合成。

> **图景描述**：6 个有效矢量顶点构成一个正六边形——即 SVPWM 的**线性调制边界**。六边形的内切圆半径 $r = \frac{1}{\sqrt{3}}V_{DC} \approx 0.577 V_{DC}$，这是不失真正弦输出的最大相电压幅值。

## 3. 扇区判断

给定参考电压 $\vec{V}_{ref} = (V_\alpha, V_\beta)$（来自反 Park 变换），计算三个中间变量：

$$
\begin{aligned}
U_1 &= V_\beta \\
U_2 &= \frac{\sqrt{3}}{2} V_\alpha - \frac{1}{2} V_\beta \\
U_3 &= -\frac{\sqrt{3}}{2} V_\alpha - \frac{1}{2} V_\beta
\end{aligned}
$$

扇区号 $N = \text{sign}(U_1) + 2\cdot\text{sign}(U_2) + 4\cdot\text{sign}(U_3)$，其中 $\text{sign}(x) = 1$ 当 $x > 0$，否则 $0$。

$N$ 到扇区的映射：$N=3\rightarrow\text{I}$，$N=1\rightarrow\text{II}$，$N=5\rightarrow\text{III}$，$N=4\rightarrow\text{IV}$，$N=6\rightarrow\text{V}$，$N=2\rightarrow\text{VI}$。

## 4. 作用时间计算

设参考矢量位于扇区 I（相邻矢量为 $V_1$(100) 和 $V_2$(110)），PWM 周期为 $T_s$：

$$
\begin{aligned}
T_1 &= \frac{\sqrt{3} \cdot T_s}{V_{DC}} \cdot |\vec{V}_{ref}| \cdot \sin(60^\circ - \theta) \\
T_2 &= \frac{\sqrt{3} \cdot T_s}{V_{DC}} \cdot |\vec{V}_{ref}| \cdot \sin\theta \\
T_0 &= T_s - T_1 - T_2
\end{aligned}
$$

其中 $\theta$ 为 $\vec{V}_{ref}$ 在当前扇区内的角度（$0 \le \theta \le 60°$）。

**通式**（任意扇区）：定义 $X = \sqrt{3} \cdot T_s \cdot V_\beta / V_{DC}$，$Y = T_s(\sqrt{3}V_\beta + 3V_\alpha) / (2V_{DC})$，$Z = T_s(\sqrt{3}V_\beta - 3V_\alpha) / (2V_{DC})$，各扇区作用时间查表取值。

## 5. 七段式调制（对称波形）

为减小谐波，SVPWM 采用**七段式对称调制**，将零矢量分散在 PWM 周期两端和中间：

**扇区 I 示例**（$T_s$ 顺序）：

| 段 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 矢量 | $V_0$(000) | $V_1$(100) | $V_2$(110) | $V_7$(111) | $V_2$(110) | $V_1$(100) | $V_0$(000) |
| 时长 | $T_0/4$ | $T_1/2$ | $T_2/2$ | $T_0/2$ | $T_2/2$ | $T_1/2$ | $T_0/4$ |

> **关键性质**：每次切换仅改变一个开关管状态，开关次数最小化；波形对称，消除偶次谐波。

## 6. 电压利用率

SVPWM 最大不失真输出相电压基波幅值：

$$V_{ph,max} = \frac{V_{DC}}{\sqrt{3}}$$

对应线电压幅值 $V_{LL,max} = V_{DC}$。

对比 SPWM 的最大不失真相电压幅值 $V_{DC}/2$，SVPWM 电压利用率提升：

$$\eta_{SVPWM/SPWM} = \frac{V_{DC}/\sqrt{3}}{V_{DC}/2} = \frac{2}{\sqrt{3}} \approx 1.1547 \quad (+15.47\%)$$

**本质**：SVPWM 等效于 SPWM + 注入幅值 $V_{DC}/6$ 的三次谐波（零序分量），使调制波形呈马鞍形，在相电压不失真的前提下最大化基波幅值。

## 7. 过调制

当 $|\vec{V}_{ref}|$ 超出六边形内切圆（$> V_{DC}/\sqrt{3}$）但仍在六边形内（$< \frac{2}{3}V_{DC}$）时，进入**过调制区**：

- **过调制模式 I**（$0.577 V_{DC} < |V_{ref}| < 0.606 V_{DC}$）：部分截断，保持角度，压低幅值
- **过调制模式 II**（$0.606 V_{DC} < |V_{ref}| < \frac{2}{3}V_{DC}$）：六步运行极限，退化为方波电压

过调制引入低次谐波（5 次、7 次），在要求严格的伺服应用中需避免。

## 8. 文献引用

**GB/T 7714 格式：**

[1] van der Broeck H W, Skudelny H C, Stanke G V. Analysis and realization of a pulsewidth modulator based on voltage space vectors[J]. IEEE Transactions on Industry Applications, 1988, 24(1): 142-150.
[2] Holmes D G, Lipo T A. Pulse Width Modulation for Power Converters: Principles and Practice[M]. Hoboken: Wiley-IEEE Press, 2003.
[3] Holtz J. Pulsewidth modulation—A survey[J]. IEEE Transactions on Industrial Electronics, 1992, 39(5): 410-420.

**APA 7th 格式：**

van der Broeck, H. W., Skudelny, H. C., & Stanke, G. V. (1988). Analysis and realization of a pulsewidth modulator based on voltage space vectors. *IEEE Transactions on Industry Applications*, *24*(1), 142–150.
Holmes, D. G., & Lipo, T. A. (2003). *Pulse width modulation for power converters: Principles and practice*. Wiley-IEEE Press.
Holtz, J. (1992). Pulsewidth modulation—A survey. *IEEE Transactions on Industrial Electronics*, *39*(5), 410–420.

## 9. 关联笔记

- 调制基础：[[PWM调制与无刷电机]]
- 控制上游：[[FOC矢量控制原理]]
- 硬件执行：[[无刷电调ESC工作原理]]
- 补偿相关：[[死区时间效应与补偿]]
- 扩展：[[弱磁控制原理]]
- 总纲：[[无刷电机世界观 MOC]]

- 补充：[[六步换相与FOC对比]]
- 补充：[[相电流采样方案]]
<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - 8种开关状态及幅值$2V_{DC}/3$与 van der Broeck(1988) 原始论文一致。
   - 扇区判断公式$N=sign(U_1)+2sign(U_2)+4sign(U_3)$为标准查表法。
   - 电压利用率$2/\sqrt{3}$推导路径已完整。
2. 公式推导是否完整自洽？
   - 扇区I作用时间→通用X/Y/Z查表→七段式时序，完整链路闭合。
3. 是否需要补充图表？
   - 八种开关状态表、七段式波形序列表、过调制分区描述均已结构化呈现。
4. 哪些陈述可以更精确？
   - 过调制模式I/II的精确边界为$V_{DC}/\sqrt{3}$和$2V_{DC}/3$，已标明。
5. 是否区分了已有引用和未引用来源？
   - van der Broeck(1988)为SVPWM创始文献，Holmes & Lipo(2003)为标准教材，Holtz(1992)为PWM综述。
6. 哪些概念与相邻笔记存在交叉依赖？
   - PWM调制与无刷电机（PWM基础→SVPWM进阶）、FOC矢量控制（反Park输出→SVPWM输入端）。
=================================================
-->
