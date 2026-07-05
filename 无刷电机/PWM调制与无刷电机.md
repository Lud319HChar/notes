---
aliases: [PWM, Pulse Width Modulation, 脉宽调制]
tags: [无刷电机, 原子笔记, 调制策略, 功率电子]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
modified: 2026-06-22
---

# PWM 在无刷电机中的应用

> 关于 PWM 基本原理和应用全景，参见 [[PWM脉宽调制]]。本文仅讨论 PWM 在无刷电机驱动中的特化应用。

## 1. 定义

在无刷电机驱动中，PWM 由 MCU/DSP 定时器外设产生，输出到栅极驱动 IC，最终控制三相逆变桥的 MOSFET 开断。其本质是将直流母线电压 $V_{DC}$ 斩波为一系列宽度可调的脉冲，电机绕组电感起到低通滤波作用，使电流近似连续，等效于一个可调直流电压源。

## 2. 互补 PWM 与死区

### 2.1 为什么需要互补 PWM

三相逆变桥的每个半桥由上管和下管串联构成。若上下管**同时导通**，将发生**直通短路**（Shoot-through），直流母线通过极低阻抗路径直接对 GND 放电，瞬间电流可达数百安培，烧毁 MOSFET。

因此，上下管的 PWM 驱动信号必须**互补**——一个导通时另一个关断。并且必须插入**死区时间**，确保一个管彻底关断后，另一个才导通。死区的基本原理和通用补偿方法，参见 [[死区时间与互补PWM]]。

### 2.2 死区时间选择

$$t_{dead} \gt \max(t_{d,off} - t_{d,on} + t_f, \ 2 \cdot t_{d,off})$$

工程上取 MOSFET 关断时间的 2–3 倍，并加 50–100 ns 余量。

| MOSFET 类型 | 典型 $t_{d,off}$ | 推荐 $t_{dead}$ |
|------|:---:|:---:|
| 小功率（< 20A） | 30–60 ns | 200–400 ns |
| 中功率（20–100A） | 60–150 ns | 400–800 ns |
| 大功率（> 100A） | 150–300 ns | 800–2000 ns |

### 2.3 死区导致的电压误差

死区时间内上下管均关断，相电流通过下管体二极管续流。这导致输出电压偏离理想值：

$$\Delta V = \frac{t_{dead}}{T_{PWM}} \cdot V_{DC}$$

**例**：$V_{DC}=24\text{ V}$，$f_{PWM}=20\text{ kHz}$，$t_{dead}=1\text{ μs}$，则 $\Delta V = 1\times10^{-6} \times 20\times10^3 \times 24 = 0.48\text{ V}$（约 2% 误差）。

低速轻载时死区误差显著恶化——因为有效占空比本身就小，死区占比相对更大。电机特化补偿策略见 [[死区时间效应与补偿]]。

## 3. 调制方式

三相逆变桥的六步换相中，导通的两相以 PWM 方式调制电流/电压。根据上下管的 PWM 分配模式分为三种：

| 调制方式 | 上管 | 下管 | 开关损耗分布 | 特点 |
|------|:---:|:---:|:---:|------|
| **H-PWM-L-ON** | PWM 斩波 | 常通 | 全部集中在上管 | 上管发热大，需更强散热；下管简单 |
| **H-ON-L-PWM** | 常通 | PWM 斩波 | 全部集中在下管 | 下管发热大；自举电容在上管常通时无法刷新 |
| **ON-PWM**（对称互补） | 互补 PWM | 互补 PWM | 上下管均分 | 损耗对称、自举可靠、最常用 |

> **工程推荐**：ON-PWM（对称互补）是当前主流方案，死区由 MCU 硬件自动插入。

## 4. 谐波与电流纹波

### 4.1 电流纹波公式

PWM 斩波在电机绕组电感上产生的电流纹波峰峰值：

$$\Delta I_{pp} = \frac{V_{DC} \cdot D \cdot (1-D)}{L \cdot f_{PWM}}$$

- $L$ 为相电感（含绕组自感 + 互感效应，单相等效约 $2L_s$）
- 最大纹波出现在 $D = 0.5$ 时：$\Delta I_{pp,max} = \dfrac{V_{DC}}{4L \cdot f_{PWM}}$

### 4.2 频率对系统的影响

| 影响维度 | $f_{PWM}$ 偏低 (8–12 kHz) | $f_{PWM}$ 偏高 (24–40 kHz) |
|------|------|------|
| 电流纹波 | 大 → 铁损↑、转矩脉动↑ | 小 → 电流平滑 |
| 开关损耗 | 低 | 高（与 $f$ 近似正比） |
| 听觉噪声 | 8 kHz 在人耳最敏感区（啸叫） | > 16 kHz 超出人耳范围（安静） |
| 死区占比 | 低（死区损失小） | 高（误差恶化） |
| 电流环带宽 | 受限（采样周期长） | 更高带宽可用 |

**选择策略**：穿越机/竞速 ESC 取 24–48 kHz（响应第一），工业伺服取 8–16 kHz（大功率 IGBT 开关损耗主导），家用电器取 16–24 kHz（折中）。

## 5. SVPWM 简介

传统 SPWM（正弦脉宽调制）通过三相正弦波与三角载波比较产生 PWM，最大线性调制比 $m = 1$，线电压基波幅值 $V_{LL,max} = V_{DC} / \sqrt{2}$。

SVPWM 通过向调制波注入**三次谐波（零序分量）**，将调制波形变为马鞍形，最大线性调制比提升至 $m = 2/\sqrt{3} \approx 1.1547$，**电压利用率提高 15.47%**：

$$V_{LL,max,SVPWM} = V_{DC}$$

详见 [[SVPWM空间矢量调制]]。

## 6. 应用场景

| 场景 | $f_{PWM}$ 典型值 | 特殊需求 |
|------|:---:|------|
| FPV 穿越机 ESC | 24–48 kHz | 超高动态响应、DShot 协议 |
| 航拍无人机 | 16–24 kHz | 低噪声、效率优先 |
| 电动工具 | 8–16 kHz | 大电流、成本敏感 |
| 工业伺服驱动器 | 8–16 kHz | 大功率 IGBT、SVPWM |
| 变频家电 | 16–24 kHz | 静音要求、高效率 |

## 7. 文献引用

**GB/T 7714 格式：**

[1] Holtz J. Pulsewidth modulation—A survey[J]. IEEE Transactions on Industrial Electronics, 1992, 39(5): 410-420.
[2] Zhou K, Wang D. Relationship between space-vector modulation and three-phase carrier-based PWM: A comprehensive analysis[J]. IEEE Transactions on Industrial Electronics, 2002, 49(1): 186-196.
[3] Holmes D G, Lipo T A. Pulse Width Modulation for Power Converters: Principles and Practice[M]. Hoboken: Wiley-IEEE Press, 2003.

**APA 7th 格式：**

Holtz, J. (1992). Pulsewidth modulation—A survey. *IEEE Transactions on Industrial Electronics*, *39*(5), 410–420.
Zhou, K., & Wang, D. (2002). Relationship between space-vector modulation and three-phase carrier-based PWM: A comprehensive analysis. *IEEE Transactions on Industrial Electronics*, *49*(1), 186–196.
Holmes, D. G., & Lipo, T. A. (2003). *Pulse width modulation for power converters: Principles and practice*. Wiley-IEEE Press.

## 8. 关联笔记

- PWM 通用原理 → [[PWM脉宽调制]]
- 互补 PWM 与死区基础 → [[死区时间与互补PWM]]
- 前置基础：[[无刷直流电机基础原理]]
- 硬件承载：[[无刷电调ESC工作原理]]
- 调制进阶：[[SVPWM空间矢量调制]]
- 补偿技术：[[死区时间效应与补偿]]
- 器件选型：[[MOSFET选型与驱动电路设计]]
- 电气特性：[[电流电压功率与电机特性]]
- 总纲：[[无刷电机世界观 MOC]]
- 补充：[[六步换相与FOC对比]]

<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - SVPWM 15.47% 电压利用率提升来自 $2/\sqrt{3}$ 推导，与 Holtz(1992) 综述一致。
   - 电流纹波公式 $\Delta I = V_{DC}D(1-D)/(L f_{PWM})$ 为标准 Buck 拓扑派生。
2. 公式推导是否完整自洽？
   - 死区电压误差公式已给出完整参数代入示例。
3. 是否需要补充图表？
   - 调制方式对比表、频率影响表、应用场景表均为结构化完整呈现。
4. 哪些陈述可以更精确？
   - "死区取关断时间 2-3 倍"已标注为工程经验，实际需结合具体器件 datasheet。
5. 是否区分了已有引用和未引用来源？
   - Holtz(1992)为 PWM 综述经典、Zhou(2002)为 SVPWM-载波 PWM 统一理论、Holmes(2003)为标准教材。
6. 哪些概念与相邻笔记存在交叉依赖？
   - SVPWM（本文引出目标）、死区补偿（本文问题→下一篇解法）、MOSFET 选型（开关损耗的器件级落地）。
   - PWM 通用原理已提取为独立笔记 [[PWM脉宽调制]]，死区基础已提取为 [[死区时间与互补PWM]]。
=================================================
-->
