---
aliases: [MTPA, 最大转矩电流比, Maximum Torque Per Ampere]
tags: [无刷电机, 原子笔记, 最优控制, 高效驱动]
status: seed
standard: v3.1
category: 无刷电机
created: 2026-06-21
---

# MTPA 最大转矩电流比

## 1. 定义

**MTPA**（Maximum Torque Per Ampere，最大转矩电流比）是在给定定子电流幅值 $I_s = \sqrt{i_d^2 + i_q^2}$ 下，通过优化 $i_d$ 与 $i_q$ 的分配比例，使电磁转矩达到**最大**的控制策略。

$$(i_d^*, i_q^*) = \arg\max_{i_d^2 + i_q^2 = I_s^2} T_e(i_d, i_q)$$

MTPA 是 IPM 电机**低速区**的最优控制轨迹，对于 SPM 电机退化为简单的 $i_d = 0$ 控制。

## 2. 数学推导

### 2.1 目标函数

在定子电流幅值约束 $i_d^2 + i_q^2 = I_s^2$ 下，最大化：

$$T_e = \frac{3}{2} p [\psi_f i_q + (L_d - L_q) i_d i_q]$$

### 2.2 拉格朗日乘子法

构造拉格朗日函数 $L(i_d, i_q, \lambda) = T_e(i_d, i_q) - \lambda (i_d^2 + i_q^2 - I_s^2)$，求偏导并解得 MTPA 轨迹：

$$i_d = \frac{\psi_f}{2(L_q - L_d)} - \sqrt{\frac{\psi_f^2}{4(L_q - L_d)^2} + i_q^2}$$

> **关键结论**：$i_d$ 与 $i_q$ 存在唯一的非线性关系。当 $i_q$ 增加时，$i_d$ 负向加深，激发磁阻转矩 $(L_d-L_q)i_d i_q$——该磁阻转矩的增益超过永磁转矩 $\psi_f i_q$ 的损失。

### 2.3 SPM 退化

当 $L_d = L_q$（表贴式永磁），磁阻转矩项为零，$T_e = \frac{3}{2}p \psi_f i_q$。最大化 $T_e$ 等价于在 $i_d^2 + i_q^2 = I_s^2$ 下最大化 $i_q$——显然 $i_d = 0$，$i_q = I_s$。

> **SPM 的 MTPA 就是 $i_d = 0$ 控制**。

## 3. 物理直觉

| 分量 | $i_d = 0$（SPM标准） | MTPA（IPM） |
|------|:---:|:---:|
| 永磁转矩 $\psi_f i_q$ | 全部来自 $i_q$ | $i_d<0$ 损失部分 $\psi_f i_q$ |
| 磁阻转矩 $(L_d-L_q)i_d i_q$ | 零 | 显著（$i_d<0$，$i_q>0$ → 正） |
| 净转矩 | $\frac{3}{2}p \psi_f I_s$ | $> \frac{3}{2}p \psi_f I_s$（磁阻增益 > 永磁损失） |
| 电流幅值需求（相同转矩） | 大 | **小 5–15%** |

## 4. 效率优势量化

相同输出转矩下，MTPA 相比 $i_d=0$：

- 定子电流幅值降低 5–15%（取决于凸极比 $\rho = L_q/L_d$）
- 铜损降低 $10–30\%$（$P_{cu} \propto I_s^2$）
- 对效率的影响在轻载时最大（铜损占比高）；重载时优势缩小（铁损占比上升）

> **凸极比 $\rho$ 越大，MTPA 优势越显著**。IPM 典型 $\rho = 1.5-4$，对应电流节省 5-15%。

## 5. MTPA 与弱磁的关系——全速域轨迹

在 $i_d$-$i_q$ 平面内，全速域最优电流轨迹为：

```
     i_q ↑
        │  MTPA 轨迹
        │ ╱
        │╱   低速：沿 MTPA（电流极限圆内）
        ││
        ││   基速：到达电压极限椭圆
        ││
        │  ╲  弱磁 I 区：沿电压椭圆内移
        │   ╲
        │    │ 弱磁 II 区：沿 MTPV → 特征点
        └────────→ i_d (负)
```

- **低速**（$\omega < \omega_{base}$）：沿 MTPA 轨迹 → 最大化单位电流转矩
- **基速附近**：MTPA 轨迹与电压极限椭圆交汇，$i_d$ 开始负移
- **高速弱磁**：$i_d$ 沿电压椭圆向 MTPV 特征点移动，$i_q$ 被迫减小

## 6. 实现方式

| 方法 | 原理 | 优点 | 缺点 |
|------|------|------|------|
| **查表法 (LUT)** | 离线标定：在测功机上逐 $(\omega, T)$ 点测最优 $(i_d,i_q)$ → 固化二维表格 | 运行快（$O(1)$）、稳定、可覆盖饱和/温度效应 | 标定耗时、换电机需重标 |
| **公式法（在线求解）** | 已知 $L_d,L_q,\psi_f$ → Newton-Raphson 在线迭代求解 MTPA 方程组 | 无需标定、参数自适应性好 | 依赖参数准确度、$L_d,L_q$ 的饱和会引入误差 |
| **搜索法** | 在线小步长扰动 $i_d$、观察 $T_e/I_s$ 变化 → 梯度下降至最优 | 完全自适应 | 收敛慢、稳态有微小扰动 |

> **工程实践**：量产 ESC 多用查表法（离线标定），高性能伺服倾向公式法或在线搜索法。

## 7. 文献引用

**GB/T 7714 格式：**

[1] Morimoto S, Sanada M, Takeda Y. Wide-speed operation of interior permanent magnet synchronous motors with high-performance current regulator[J]. IEEE Transactions on Industry Applications, 1994, 30(4): 920-926.
[2] Consoli A, Scarcella G, Scelba G, et al. An efficient energy-saving scalar control for industrial IPM motor drives[J]. IEEE Transactions on Industrial Electronics, 2012, 59(10): 3658-3666.
[3] Preindl M, Bolognani S. Model predictive direct torque control with finite control set for PMSM drive systems, Part 1: MTPA operation[J]. IEEE Transactions on Industrial Informatics, 2013, 9(4): 1912-1921.

**APA 7th 格式：**

Morimoto, S., Sanada, M., & Takeda, Y. (1994). Wide-speed operation of interior permanent magnet synchronous motors with high-performance current regulator. *IEEE Transactions on Industry Applications*, *30*(4), 920–926.
Consoli, A., Scarcella, G., Scelba, G., & Testa, A. (2012). An efficient energy-saving scalar control for industrial IPM motor drives. *IEEE Transactions on Industrial Electronics*, *59*(10), 3658–3666.
Preindl, M., & Bolognani, S. (2013). Model predictive direct torque control with finite control set for PMSM drive systems, Part 1: MTPA operation. *IEEE Transactions on Industrial Informatics*, *9*(4), 1912–1921.

## 8. 关联笔记

- 低速最优 → 高速衔接：[[弱磁控制原理]]（MTPA → 弱磁的全速域轨迹切换）
- 效率延续：[[无刷电机效率优化策略]]（MTPA 基础上进一步考虑铁损）
- 数学模型：[[无刷电机dq轴数学模型]]（转矩方程的源头）
- 功率基础：[[电流电压功率与电机特性]]
- 总纲：[[无刷电机世界观 MOC]]
- FOC 框架内实现：[[FOC矢量控制原理]]

<!--
==================== AI 自查 6 问 ====================
1. 是否有事实性错误？
   - MTPA 轨迹公式与 Morimoto(1994) 推导一致。
   - SPM 退化为 id=0 控制，IPM 利用磁阻转矩，与标准教科书一致。
2. 公式推导是否完整自洽？
   - 拉格朗日乘子法 → 轨迹公式 → $i_d$-$i_q$ 关系，推导链闭合。
3. 是否需要补充图表？
   - 物理直觉对比表、全速域轨迹 ASCII 示意图、实现方式三方法对比表均已结构化。
4. 哪些陈述可以更精确？
   - "铜损降低 10-30%"和"电流节省 5-15%"为典型范围，具体取决于凸极比和运行点。
5. 是否区分了已有引用和未引用来源？
   - Morimoto(1994)为 MTPA 宽速运行奠基、Consoli(2012)为节能标量控制、Preindl(2013)为 MPC 实现 MTPA。
6. 哪些概念与相邻笔记存在交叉依赖？
   - 弱磁控制原理（MTPA→弱磁的连续轨迹）、无刷电机效率优化策略（MTPA→最小损耗的扩展）、dq轴数学模型（转矩方程）。
=================================================
-->
