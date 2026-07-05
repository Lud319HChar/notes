---
aliases: [Six-step vs FOC, 方波驱动vs矢量控制, 六步换相vs磁场定向]
tags: [无刷电机, 原子笔记, 驱动控制, 对比分析]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
---

# 六步换相与 FOC 对比

## 1. 引言

无刷电机的驱动策略分为两大流派：**六步换相**（方波驱动）和**FOC 矢量控制**（正弦波驱动）。二者在物理原理、实现复杂度、性能特征和成本上存在显著差异。本文从 10 个维度进行系统性对比，并给出选型决策框架。

## 2. 两种策略原理概要

### 2.1 六步换相

- **驱动波形**：梯形波（理想状态下电流为 120° 方波）
- **导通模式**：任意时刻仅两相导通，第三相悬空
- **换相依据**：3 个霍尔传感器提供 6 种位置编码，每 60° 电角度换相
- **电压控制**：PWM 斩波调节导通相的端电压
- **转矩产生**：$T = K_t \cdot I_{DC}$（直流模型）

参见：[[无刷直流电机基础原理]]

### 2.2 FOC 矢量控制

- **驱动波形**：正弦波（三相电流为三相对称正弦）
- **导通模式**：任意时刻三相同时导通，合成旋转磁场
- **换相依据**：编码器/旋变/观测器提供连续电角度 $\theta$
- **电压控制**：SVPWM 合成空间矢量，调制比连续可调
- **转矩产生**：$T = \frac{3}{2} \cdot \frac{p}{2} \cdot \psi_f \cdot i_q$

参见：[[FOC矢量控制原理]]

## 3. 十维度全面对比

| 维度 | 六步换相 | FOC 矢量控制 |
|------|------|------|
| **驱动波形** | 梯形波（两相 120° 方波电流） | 三相正弦波电流 |
| **三相导通状态** | 任意时刻仅两相导通 | 任意时刻三相同时导通 |
| **转矩脉动** | 高——换相瞬变可达 50%，稳态约 13% | 低——理想正弦电流下 < 5%，三次谐波注入可更低 |
| **效率** | 中——低速区因谐波铁损效率偏低；高速区效率接近 FOC | 高——全速域可优化电流矢量角；低速区可高 5–15% |
| **控制复杂度** | 低——仅需霍尔查表 + PWM 斩波，8 位 MCU 胜任 | 高——需 Clarke/Park/SVPWM/PI + 三角函数，32 位 MCU 标配 |
| **位置传感器** | 3 个霍尔（60° 或 120° 间隔） | 编码器/旋变/霍尔插值/无传感器观测器 |
| **听觉噪声** | 高——方波电流含丰富谐波，6 倍电频率啸叫显著 | 低——正弦磁动势，噪声能量集中在中低频 |
| **适用转速范围** | 中——低速换相脉动大，极高速换相延迟显著 | 宽——零速满转矩启动（高频注入）+ 弱磁扩速 |
| **成本** | 低——MCU $0.5–2、霍尔 $0.3、简单 PCB | 中高——MCU $3–15、电流传感器/采样电阻、多层 PCB |
| **典型应用** | 无人机动力、电动工具、风机、水泵、低成本电动自行车 | 伺服电机、机器人关节、电动汽车牵引、变频家电、高端电动自行车 |

### 3.1 转矩脉动定量分析

六步换相最严重的转矩脉动发生在**换相时刻**：当电流从一相换到另一相时，由于绕组电感的作用，电流不能突变。关断相电流衰减速率 $\propto V_{DC}/L$，开通相电流上升速率 $\propto V_{DC}/L$，两者不对称会导致短暂的三相同时导通（续流），转矩出现尖峰——严重时可达平均转矩的 50%。

FOC 通过电流闭环和 SVPWM，使三相电流始终跟踪正弦参考值，转矩脉动主要由 PWM 开关纹波贡献，典型值 < 5%。

### 3.2 效率对比深度解析

| 转速区间 | 六步换相效率 | FOC 效率 | 差异来源 |
|------|:---:|:---:|------|
| 0–30% 额定转速 | 70–80% | 80–90% | 六步低频换相时电流断续、铁损谐波占比大 |
| 30–80% 额定转速 | 82–90% | 88–95% | 六步已进入连续导通，差异缩小 |
| 80–120% 额定转速 | 88–93% | 90–97% | 接近额定点，差距最小；弱磁区 FOC 可优化电流角 |

## 4. 选型决策指南

```
是否需要：
  零速满转矩启动？
  极低转矩脉动（< 5%）？
  宽速域（> 5:1）运行？        → 任一「是」→ 选 FOC
  低噪声要求？
  精密力矩控制？

是否需要：
  成本压到极致（< $10 BOM）？
  极其简单的 MCU（8-bit）？    → 任一「是」→ 选六步换相
  对啸叫噪声不敏感？
  风机/泵类方波驱动已满足？

如果以上都不极端 → 六步用于高速段 + FOC 用于低速段（混合切换）
```

## 5. 混合方案：高低速切换

部分应用中采用**混合驱动**策略，在低速区使用 FOC 获得平稳启动和低噪声，在高速区切换到六步换相以降低 MCU 负载：

- **切换条件**：通常设在额定转速的 30–50%
- **切换过程**：FOC 最后输出的电压矢量角作为六步的初始相位；六步运行时持续监测霍尔/反电动势
- **风险**：切换瞬间可能出现电流冲击，需平滑过渡

> **发展趋势**：随着 32 位 MCU（STM32G4、ESP32-S3）成本持续下降，**纯 FOC 方案正在逐步替代混合方案**，在电动自行车、电动工具等成本敏感领域加速渗透。

## 6. 文献引用

**GB/T 7714 格式：**

[1] Singh B, Singh S. Comparison of BLDC and PMSM motor drives[C]//2015 Annual IEEE India Conference (INDICON). New Delhi: IEEE, 2015: 1-6.
[2] Sakunthala S, Kiranmayi R, Mandadi P N. A review on speed control of brushless DC motor using different control techniques[J]. International Journal of Advanced Research in Electrical, Electronics and Instrumentation Engineering, 2017, 6(9): 7038-7049.
[3] Pillay P, Krishnan R. Modeling, simulation, and analysis of permanent-magnet motor drives, Part II: The brushless DC motor drive[J]. IEEE Transactions on Industry Applications, 1989, 25(2): 274-279.

**APA 7th 格式：**

Singh, B., & Singh, S. (2015). Comparison of BLDC and PMSM motor drives. In *2015 Annual IEEE India Conference (INDICON)* (pp. 1–6). IEEE.
Sakunthala, S., Kiranmayi, R., & Mandadi, P. N. (2017). A review on speed control of brushless DC motor using different control techniques. *International Journal of Advanced Research in Electrical, Electronics and Instrumentation Engineering*, *6*(9), 7038–7049.
Pillay, P., & Krishnan, R. (1989). Modeling, simulation, and analysis of permanent-magnet motor drives, Part II: The brushless DC motor drive. *IEEE Transactions on Industry Applications*, *25*(2), 274–279.

## 7. 关联笔记

- 六步换相基础：[[无刷直流电机基础原理]]
- FOC 基础：[[FOC矢量控制原理]]
- 硬件承载：[[无刷电调ESC工作原理]]
- 调制技术：[[PWM调制与无刷电机]]、[[SVPWM空间矢量调制]]
- 电气特性：[[电流电压功率与电机特性]]
- 总纲：[[无刷电机世界观 MOC]]

<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - 六步换相换相转矩脉动数据（50%瞬态/13%稳态）为工程经验值，与 Pillay(1989) 仿真结果数量级一致。
   - FOC 转矩脉动 <5% 与 Singh(2015) 对比实验数据一致。
2. 公式推导是否完整自洽？
   - 六步$T=K_t I_{DC}$ vs FOC $T=(3/2)(p/2)\psi_f i_q$ 两个转矩公式的物理本质差异已阐明。
3. 是否需要补充图表？
   - 10 维度对比表、效率分段表、选型决策流程图均已结构化呈现。
4. 哪些陈述可以更精确？
   - "低速区FOC效率高5-15%"为统计范围，具体值与电机设计和PWM频率相关。
5. 是否区分了已有引用和未引用来源？
   - Singh(2015)为直接对比研究，Sakunthala(2017)为控制技术综述，Pillay(1989)为BLDC建模经典。
6. 哪些概念与相邻笔记存在交叉依赖？
   - 两篇基础笔记(无刷直流电机基础原理/FOC矢量控制原理)是本文的对比对象，ESC工作原理是两者的硬件承载。
=================================================
-->
