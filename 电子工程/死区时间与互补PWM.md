---
aliases: [Dead Time, 死区时间, Dead-time, Shoot-through Prevention]
tags: [电子工程, 信号调制, 功率电子, 原子笔记]
status: seed
standard: v3.1
category: 电子工程
created: 2026-06-22
---

# 死区时间与互补 PWM

## 1. 定义

**死区时间**（Dead Time）是互补 PWM 驱动中，在上管关断与下管开通之间（或反之）插入的一段**两管均关断**的间隔时间。其唯一目的：防止**直通短路**（Shoot-through）——当上下管因开关延迟而出现导通重叠时，直流电源通过极低阻抗路径直接对地短路，瞬间大电流烧毁功率器件。

$$t_{dead} > \max(t_{d,off} - t_{d,on} + t_f,\ 2 \cdot t_{d,off})$$

## 2. 物理成因

### 2.1 功率开关的非理想动态特性

MOSFET 和 IGBT 的开通与关断存在物理延迟，不是理想开关：

| 参数 | 含义 | 典型范围（MOSFET） |
|------|------|:---:|
| $t_{d,on}$ | 开通延迟时间 | 10–50 ns |
| $t_r$ | 上升时间 | 10–100 ns |
| $t_{d,off}$ | 关断延迟时间 | 20–80 ns |
| $t_f$ | 下降时间 | 10–80 ns |

> 关断延迟通常比开通长（$t_{d,off} > t_{d,on}$），因为栅极驱动需要将栅极电荷完全泄放。

### 2.2 直通短路的物理后果

若上下管在开关瞬态期间出现纳秒级导通重叠 → 直流母线通过上下管串联路径直接对地导通：

$$I_{shoot} \approx \frac{V_{DC}}{R_{ds,on,high} + R_{ds,on,low} + R_{trace}}$$

对于 24V 系统、$R_{ds,on}=5\text{ mΩ}$ 的 MOSFET，直通电流理论上可达到 **2400 A**——实际受寄生电感限制也远超器件承受能力，瞬间烧毁。

## 3. 死区效应

### 3.1 电压误差

死区时间内上下管均关断，输出端浮空，负载电流通过体二极管续流，导致输出电压偏离理想值：

$$\Delta V = \frac{t_{dead}}{T_{PWM}} \cdot V_{DC}$$

**方向**由电流极性决定：$V_{out,actual} = V_{out,ideal} - \text{sign}(i_{load}) \cdot \Delta V$

### 3.2 波形畸变

- **平台畸变**：理想方波的上升/下降沿被体二极管钳位"压缩"
- **过零畸变**：在电流过零附近畸变最严重——因为电流极性判断困难，死区效应方向不确定

### 3.3 死区占比敏感区间

死区影响与调制深度（$V_{out,ideal} / V_{DC}$）成反比：
- **高调制深度**（$D \approx 0.8–0.95$）：死区占比 < 5%，影响轻微
- **低调制深度**（$D < 0.2$，轻载低速）：死区占比可达 10–30%，严重恶化波形质量

## 4. 应用场景表

| 应用场景 | 拓扑结构 | 死区量级 | 关键考量 |
|------|------|:---:|------|
| 电机驱动（三相逆变桥） | 三个半桥 | 200 ns – 2 μs | 低速轻载时畸变最严重；参见 [[死区时间效应与补偿]] |
| 开关电源（同步整流 Buck/Boost） | 单半桥 | 20–100 ns | 高频（>500 kHz）下死区损耗占比显著 |
| D 类音频功放 | H 桥 / 半桥 | 10–50 ns | 死区引入交越失真 → THD 恶化 |
| H 桥（直流电机正反转） | 全 H 桥 | 100–500 ns | 换向时必须死区；制动模式下体二极管电流大 |
| 半桥 LLC 谐振变换器 | 半桥 | 100–300 ns | 谐振拓扑本身有 ZVS，死区内体二极管导通提供 ZVS 条件 |

## 5. 补偿方法

| 方法 | 原理 | 精度 | 复杂度 |
|------|------|:---:|:---:|
| **电流极性检测法** | 根据电流方向 ± 预补偿占空比 | 中 | 低 |
| **电压前馈法** | 在控制回路输出电压上叠加死区误差补偿量 | 中高 | 中 |
| **自适应法** | 在线辨识死区误差，动态调整补偿量 | 高 | 高 |

> 对于电机驱动中的死区补偿实现细节，参见 [[死区时间效应与补偿]]。

## 6. 硬件层面减死区

- **高速器件**：GaN HEMT（$t_{d,off} < 10$ ns，无体二极管反向恢复）可将死区压缩到 20–50 ns
- **栅极驱动互锁**：驱动 IC 内置硬件互锁，检测到一管导通时强制关闭另一管
- **紧凑布局**：缩短栅极驱动回路 → 缩短 $t_r, t_f$

## 7. 文献引用

**GB/T 7714 格式：**

[1] Murai Y, Watanabe T, Iwasaki H. Waveform distortion and correction circuit for PWM inverters with switching lag-times[J]. IEEE Transactions on Industry Applications, 1987, IA-23(5): 881-886.
[2] Choi J W, Sul S K. Inverter output voltage synthesis using novel dead time compensation[J]. IEEE Transactions on Power Electronics, 1996, 11(2): 221-227.
[3] Jeong S G, Park M H. The analysis and compensation of dead-time effects in PWM inverters[J]. IEEE Transactions on Industrial Electronics, 1991, 38(2): 108-114.

**APA 7th 格式：**

Murai, Y., Watanabe, T., & Iwasaki, H. (1987). Waveform distortion and correction circuit for PWM inverters with switching lag-times. *IEEE Transactions on Industry Applications*, *IA-23*(5), 881–886.
Choi, J. W., & Sul, S. K. (1996). Inverter output voltage synthesis using novel dead time compensation. *IEEE Transactions on Power Electronics*, *11*(2), 221–227.
Jeong, S. G., & Park, M. H. (1991). The analysis and compensation of dead-time effects in PWM inverters. *IEEE Transactions on Industrial Electronics*, *38*(2), 108–114.

## 8. 关联笔记

- PWM 基础 → [[PWM脉宽调制]]
- 功率器件 → [[MOSFET功率器件]]
- 电机驱动中的硬件载体 → [[无刷电调ESC工作原理]]
- 电机特化的死区补偿 → [[死区时间效应与补偿]]

<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - 直通电流估算公式基于欧姆定律简化，实际峰值受寄生电感限制，已注明"理论值"。
   - 关断延迟 > 开通延迟的陈述基于标准 MOSFET 数据手册（栅极电荷泄放慢于注入），工程事实。
2. 公式推导是否完整自洽？
   - 死区电压误差 ΔV 从占空比损失直接推导，与 Murai(1987) 一致。
   - 死区时间约束公式为工程最坏情况包络线。
3. 是否需要补充图表？
   - 应用场景表覆盖 5 类拓扑、补偿方法对比表、非理想动态参数表，结构化完整。
4. 哪些陈述可以更精确？
   - "10–30%" 是低速轻载典型范围，精确值取决于 f_PWM、t_dead、调制比。
5. 是否区分了已有引用和未引用来源？
   - Murai(1987) 死区畸变分析、Choi(1996) 死区补偿创新、Jeong(1991) 全面解析。
6. 哪些概念与相邻笔记存在交叉依赖？
   - PWM（上位概念）、MOSFET（器件级成因）、无刷电调（电机特化中的硬件载体）。
=================================================
-->
