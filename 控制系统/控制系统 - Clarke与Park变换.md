---
tags:
  - 控制系统
  - 坐标变换
  - Clarke变换
  - Park变换
  - 数学基础
  - 奠基论文
created: 2026-06-06
---

# 控制系统 - Clarke 与 Park 变换

## 为什么需要坐标变换

三相同步电机的定子绕组在空间上互差 120°，三相电流会产生一个合成的旋转磁场。但直接在三相静止坐标系中控制这个磁场极其困难——三个电流分量相互耦合，改变任意一相都会影响整个磁场的大小和方向。

坐标变换的本质是**换一个观察者的视角**：不是站在静止的地面上看旋转的磁场（耦合、时变），而是跳上旋转的转子，从磁场自身的视角看问题（解耦、恒定）。

这两次变换构成了 FOC 的数学骨架。

---

## 第一次变换：Clarke（abc → αβ）

### 历史

**Edith Clarke**（1883—1959），美国第一位女性电气工程师，MIT 首位女性电气工程硕士，长期任职于 General Electric。她在 1918—1929 年间发表的论文中提出了将三相系统变换为两相正交系统的方法，后被称为 Clarke 变换。

> Clarke, E. (1943). *Circuit Analysis of A-C Power Systems* (Vol. 1). Wiley.

### 数学

将三相静止坐标系 (a, b, c) 投影到两相静止坐标系 (α, β)：

**等幅值变换**（保持变换前后矢量幅值不变）：

$$
\begin{bmatrix} i_\alpha \\ i_\beta \end{bmatrix}
= \frac{2}{3}
\begin{bmatrix}
1 & -\frac{1}{2} & -\frac{1}{2} \\[4pt]
0 & \frac{\sqrt{3}}{2} & -\frac{\sqrt{3}}{2}
\end{bmatrix}
\begin{bmatrix} i_a \\ i_b \\ i_c \end{bmatrix}
$$

利用基尔霍夫电流定律（$i_a + i_b + i_c = 0$），只需采样两相电流：

$$
\begin{bmatrix} i_\alpha \\ i_\beta \end{bmatrix}
=
\begin{bmatrix}
1 & 0 \\[4pt]
\frac{1}{\sqrt{3}} & \frac{2}{\sqrt{3}}
\end{bmatrix}
\begin{bmatrix} i_a \\ i_b \end{bmatrix}
$$

### 物理意义

- **α 轴**：与 a 相绕组轴线重合
- **β 轴**：超前 α 轴 90°
- 变换后的 $i_\alpha$ 和 $i_\beta$ 仍然是**正弦交流量**——Clarke 变换只是降维，尚未实现直流化

### 逆 Clarke 变换

将 α-β 还原为三相参考值（用于 PWM 生成）：

$$
\begin{bmatrix} V_a \\ V_b \\ V_c \end{bmatrix}
=
\begin{bmatrix}
1 & 0 \\[4pt]
-\frac{1}{2} & \frac{\sqrt{3}}{2} \\[4pt]
-\frac{1}{2} & -\frac{\sqrt{3}}{2}
\end{bmatrix}
\begin{bmatrix} V_\alpha \\ V_\beta \end{bmatrix}
$$

---

## 第二次变换：Park（αβ → dq）

### 历史

**Robert H. Park**（1902—1994），同在 General Electric 工作（与 Clarke 同期），1929 年发表划时代论文：

> Park, R. H. (1929). Two-Reaction Theory of Synchronous Machines—Generalized Method of Analysis—Part I. *Transactions of the American Institute of Electrical Engineers*, 48(3), 716–727.

这篇论文提出的 d-q 坐标系成为此后近百年电机分析与控制的核心数学工具。有趣的是，Clarke 和 Park 在同一家公司、同一时期工作，两人的变换后来共同构成了 FOC 的基础。

### 数学

将两相静止坐标系 (α, β) 旋转至与转子磁场同步的 (d, q) 坐标系：

$$
\begin{bmatrix} i_d \\ i_q \end{bmatrix}
=
\begin{bmatrix}
\cos\theta & \sin\theta \\
-\sin\theta & \cos\theta
\end{bmatrix}
\begin{bmatrix} i_\alpha \\ i_\beta \end{bmatrix}
$$

其中 $\theta$ 是 d 轴与 α 轴之间的电角度（由编码器或观测器提供）。

### 物理意义

**这是整个 FOC 中最精妙的一步**：

在 α-β 坐标系中，电流矢量以同步速旋转——观察者站在地面上，看到一个旋转的矢量，其 α 和 β 分量是正弦波。

在 d-q 坐标系中，观察者跳上了旋转的转子。原本旋转的电流矢量现在静止了，d 和 q 分量变成了**恒定直流量**。

```
静止的观察者 (α-β)：      旋转的观察者 (d-q)：
    iα = I·cos(ωt)           id = 常数
    iβ = I·sin(ωt)           iq = 常数
```

两个常数！PI 控制器可以对常数做到完全无静差跟踪。

### 逆 Park 变换

将 PI 控制器输出的 $V_d$、$V_q$ 还原为 α-β 坐标系：

$$
\begin{bmatrix} V_\alpha \\ V_\beta \end{bmatrix}
=
\begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}
\begin{bmatrix} V_d \\ V_q \end{bmatrix}
$$

---

## 变换链总览

```
      Clarke               Park               PI 控制器           逆 Park            逆 Clarke → SVPWM
abc ──────────→ αβ ──────────→ dq ──────────→ Vd, Vq ──────────→ Vα, Vβ ──────────→ 三相 PWM
  (交流/耦合)    (交流/正交)    (直流/解耦)      (直流指令)         (交流/正交)         (开关信号)
```

三次数学变换的本质：

| 变换 | 方向 | 坐标系变化 | 信号类型变化 | 目的 |
|------|------|-----------|-------------|------|
| Clarke | abc → αβ | 3 → 2 维 | 耦合 → 正交 | 消除冗余维度 |
| Park | αβ → dq | 静止 → 旋转 | 交流 → **直流** | 实现 PID 无静差控制 |
| 逆 Park | dq → αβ | 旋转 → 静止 | 直流 → 交流 | 还原为物理可实现的电压 |
| 逆 Clarke | αβ → abc | 2 → 3 维 | 正交 → 三相 | 生成逆变器三相参考电压 |

---

## 角度 $\theta$ 的获取

Park 变换和逆 Park 变换都依赖精确的电角度 $\theta$。获取方式：

| 方法 | 传感器 | 精度 | 成本 | 适用场景 |
|------|--------|------|------|---------|
| 增量编码器 | 光电/磁编码器 | 高（1000+ 线） | 中 | 伺服系统 |
| 绝对编码器 | 磁/光电 | 极高 | 高 | 工业伺服 |
| 霍尔传感器 | 3 个霍尔 | 低（60° 分辨率） | 极低 | 低成本 BLDC |
| 无传感器观测器 | 无 | 中（依赖模型精度） | 零 | 风机、泵类负载 |
| 旋转变压器 | 旋变 | 极高（恶劣环境） | 高 | 汽车/航空 |

**角度误差是最致命的 FOC 故障源**。一个 5° 的角度偏差会使转矩输出减少约 8%（$\cos 5° \approx 0.996$），同时产生非预期的 d 轴电流，导致效率下降和退磁风险。

---

## 相关笔记

- [[控制系统 - 磁场定向控制(FOC)]] — 变换链在 FOC 中的具体应用
- [[控制系统 - SVPWM空间矢量调制]] — 逆 Clarke 变换后的下一步：电压矢量调制
- [[控制系统 - 传感器与反馈闭环]] — 电角度 $\theta$ 的获取依赖编码器和观测器
- [[奠基论文 - 控制理论]] — Park (1929) 和 Clarke (1943) 的历史位置
- [[控制系统 MOC]] — 控制系统知识体系主页