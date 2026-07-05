---
title: 流体力学 MOC
tags: [流体力学, MOC, 原子笔记]
category: 原子笔记
status: mature
created: 2026-06-21
aliases: [流体力学 MOC]
---

# 流体力学 MOC

> Fluid Mechanics — 研究流体（液体和气体）在静止与运动状态下的力学行为，是经典连续介质力学的核心分支。

---

## 知识地图

```mermaid
graph TD
    A[流体力学 MOC] --> B[运动学基础]
    A --> C[控制方程]
    A --> D[涡与势流]
    A --> E[流动状态]
    A --> F[可压缩流动]
    A --> G[翼型与机翼]
    A --> H[高超声速与特殊流动]

    A --> TH[热力学 MOC]
    A --> CM[连续介质力学 MOC]

    B --> B1[物质导数]
    B --> B2[迹线流线脉线]
    B --> B3[控制体与流体单元]

    C --> C1[能量方程]
    C --> C2[伯努利方程]
    C --> C3[N-S方程]

    D --> D1[涡量]
    D --> D2[速度势]
    D --> D3[流函数]
    D --> D4[环量]
    D --> D5[势流理论]

    E --> E1[无黏流动与黏性流动]
    E --> E2[层流]

    F --> F1[马赫数]
    F --> F2[声速]
    F --> F3[等熵流动关系式]
    F --> F4[总温与静温]
    F --> F5[激波]

    G --> G1[二维翼型绕流]
    G --> G2[有限展长翼]

    H --> H1[高超声速流动]
    H --> H2[真实气体效应]
    H --> H3[化学反应流动]

    TH --> TF1[热力学第一定律]
    TH --> TF2[热力学第二定律]
    TH --> TF3[焓]
    TH --> TF4[内能]
    TH --> TF5[等熵过程]
    TH --> TF6[比热比]
    TH --> TF7[理想气体状态方程]
    TH --> TF8[绝热过程]
    TH --> TF9[热边界层]
    TH --> TF10[卡诺循环]
    TH --> TF11[Gibbs自由能]
    TH --> TF12[熵]
    TH --> TF13[传热学概述]

    CM --> CM1[应力与应变]
    CM --> CM2[本构关系]
    CM --> CM3[线弹性]

    TF1 -.-> C1
    TF2 -.-> C1
    TF3 -.-> C1
    TF5 -.-> F3
    TF6 -.-> F1
    TF6 -.-> F2
    TF7 -.-> F1
    TF7 -.-> F2
    TF5 -.-> F5
    CM1 -.-> C
    CM2 -.-> C
```

---

## 学科定位

| 层级 | 内容 |
|------|------|
| 父学科 | 经典力学（[[连续介质力学 MOC|连续介质力学]]的分支） |
| 核心分支 | 流体静力学 / 流体运动学 / 流体动力学 |
| 按流动状态 | 不可压缩 / 可压缩；层流 / 湍流；定常 / 非定常 |
| 工程应用 | 空气动力学、水动力学、液压系统、气象学、生物流体 |

---

## 概念速查（按权重）

| 概念 | 权重 | 一句话 | 对应笔记 |
|------|:---:|------|----------|
| N-S 方程 | **S** | 流体运动的完整描述，百万美元悬赏问题 | （待建） |
| 伯努利方程 | **S** | 沿流线能量守恒，工程中最常用公式 | （待建） |
| 边界层理论 | **S** | 壁面附近黏性主导的薄层，Prandtl 1904 | （待建） |
| 雷诺数 | **S** | 惯性力与黏性力之比，决定层流/湍流 | （待建） |
| 马赫数 | **A** | 流速与声速之比，可压缩性指标 | [[马赫数]] |
| 湍流 | **A** | 混沌、多尺度、统计描述，最后一个经典物理难题 | （待建） |
| 连续性方程 | **A** | 质量守恒的流体形式 | （待建） |
| 量纲分析 | **B** | Buckingham Π定理，风洞实验的理论基础 | （待建） |
| 势流理论 | **B** | 无旋无黏的理想化模型，普朗特-格劳尔变换的操作对象 | [[势流理论]] |
| 物质导数 | **A** | 跟随流体微团的物理量变化率，N-S方程的左端算子 | [[物质导数]] |
| 迹线/流线/脉线 | **A** | 流动可视化三线：粒子轨迹、瞬时方向场、时序注入标记 | [[迹线流线脉线]] |
| 控制体与流体单元 | **A** | Lagrange 跟随流体 vs Euler 固定空间，雷诺输运定理基础 | [[控制体与流体单元]] |
| 涡量 | **A** | 速度场的旋度，无旋流动的数学判据 | [[涡量]] |
| 速度势 | **A** | 无旋流动的标量势函数，梯度即速度 | [[速度势]] |
| 流函数 | **A** | 二维不可压流的标量函数，等值线即流线 | [[流函数]] |
| 环量 | **A** | 沿闭合曲线的速度线积分，Kutta-Joukowski 升力定理核心 | [[环量]] |
| 无黏流动与黏性流动 | **B** | Euler 方程 vs N-S 方程，从理想化到真实流体 | [[无黏流动与黏性流动]] |
| 层流 | **A** | 有序分层流动，临界 Re 判据与稳定性理论 | [[层流]] |
| 二维翼型绕流 | **B** | 薄翼理论与面元法，翼型升力与力矩的势流求解 | [[二维翼型绕流]] |
| 有限展长翼 | **B** | 升力线理论，下洗与诱导阻力 | [[有限展长翼]] |
| 声速 | **A** | $a = \sqrt{\gamma RT}$，可压缩性的门槛值 | [[声速]] |
| 等熵流动关系式 | **A** | $p/\rho^\gamma = const$，$T/T_0$ 与 Ma 的函数关系 | [[等熵流动关系式]] |
| 总温与静温 | **A** | 绝热滞止后的温度恢复，能量方程的积分形式 | [[总温与静温]] |
| 激波 | **S** | 超音速流动中的非等熵压缩突跃 | [[激波]] |
| 能量方程 | **S** | N-S方程组的第四个方程，热力学第一定律的连续介质表达 | [[能量方程]] |
| 高超声速流动 | **B** | Ma > 5，激波层薄、气动加热主导的非平衡流动 | [[高超声速流动]] |
| 真实气体效应 | **B** | 高温下分子离解与电离，比热比 γ 下降 | [[真实气体效应]] |
| 化学反应流动 | **B** | 多组份反应流，化学源项与流体动力学的耦合 | [[化学反应流动]] |

---

## 栽坑清单（S级）

| 易错点 | 栽坑后果 |
|--------|----------|
| 把伯努利方程当万能公式随处套 | 在有旋流、非定常流、黏性主导区中完全失效 |
| 忽略 Re 数的量级判断 | 用层流公式算湍流，误差可达一个数量级 |
| 混淆欧拉方程与 N-S 方程 | 欧拉方程无黏性项，无法预测阻力和分离 |
| 不区分不可压缩与可压缩伯努利 | Ma > 0.3 时必须用可压缩形式，否则密度变化引入巨大误差 |
| 认为 N-S 方程「能解一切」 | DNS 的计算量按 $Re^{9/4}$ 增长，工程上不可行，必须依赖湍流模型 |

---

## 子笔记索引

### 流体静力学

| 笔记 | 奠基论文 |
|------|----------|
| [[流体静力学]] | Archimedes ~250 BCE / Pascal 1663 |

### 水波与多相流

| 笔记 | 奠基论文 |
|------|----------|
| [[水波理论]] | Airy 1845 / Stokes 1847 / Boussinesq 1871 |
| [[多相流基础]] | Stokes 1851 / Baker 1954 / Maxey & Riley 1983 |

### 运动学基础

| 笔记 | 奠基论文 |
|------|----------|
| [[物质导数]] | — |
| [[迹线流线脉线]] | — |
| [[控制体与流体单元]] | — |

### 涡与势流

| 笔记 | 奠基论文 |
|------|----------|
| [[涡量]] | Helmholtz 1858 |
| [[速度势]] | — |
| [[流函数]] | Lagrange 1781 |
| [[环量]] | Kutta 1902 / Joukowski 1906 |
| [[势流理论]] | Euler 1757 / Lagrange 1781 |

### 流动状态

| 笔记 | 奠基论文 |
|------|----------|
| [[无黏流动与黏性流动]] | Euler 1757 / Navier 1822 |
| [[层流]] | Reynolds 1883 |
| [[非定常流动]] | von Kármán 1911 / Boussinesq 1903 |
| [[流动稳定性与转捩]] | Orr 1907 / Sommerfeld 1908 / Reynolds 1883 |

### 可压缩流动

| 笔记 | 奠基论文 |
|------|----------|
| [[马赫数]] | Mach 1887 |
| [[声速]] | — |
| [[等熵流动关系式]] | — |
| [[总温与静温]] | — |
| [[激波]] | Rankine 1870 / Hugoniot 1889 |
| [[激波理论与Rankine-Hugoniot关系]] | Rankine 1870 / Hugoniot 1887, 1889 |
| [[Prandtl-Meyer膨胀波]] | Meyer 1908 |
| [[可压缩一维流动]] | Shapiro 1953 / Saint-Venant 1839 |
| [[能量方程]] | — |

### 翼型与机翼

| 笔记 | 奠基论文 |
|------|----------|
| [[二维翼型绕流]] | — |
| [[有限展长翼]] | Prandtl 1918 |
| [[超声速翼型理论]] | Ackeret 1925 / Busemann 1935 |

### 高超声速与特殊流动

| 笔记 | 奠基论文 |
|------|----------|
| [[高超声速流动]] | Hayes & Probstein 1959 |
| [[真实气体效应]] | — |
| [[化学反应流动]] | — |

### 湍流与数值模拟

| 笔记 | 奠基论文 |
|------|----------|
| [[Reynolds平均Navier-Stokes(RANS)方程]] | Reynolds 1895 |
| [[直接数值模拟与大涡模拟]] | Orszag & Patterson 1972 / Smagorinsky 1963 |

---

## 奠基论文时间线（1738–1959）

| 年份 | 作者 | 贡献 | 参考文献 |
|:----:|------|------|----------|
| 1738 | Daniel Bernoulli | 流体运动中的压力-速度关系（伯努利原理） | Bernoulli D. *Hydrodynamica, sive de viribus et motibus fluidorum commentarii*[M]. Strasbourg: Johann Reinhold Dulsecker, 1738. |
| 1757 | Leonhard Euler | 无黏流体运动方程（欧拉方程） | Euler L. Principes généraux du mouvement des fluides[J]. *Mémoires de l'Académie des Sciences de Berlin*, 1757, 11: 274-315. |
| 1781 | Joseph-Louis Lagrange | 流函数概念与速度势 | Lagrange J L. Mémoire sur la théorie du mouvement des fluides[J]. *Nouveaux Mémoires de l'Académie Royale des Sciences et Belles-Lettres de Berlin*, 1781. |
| 1822 | Claude-Louis Navier | 黏性流体运动方程（纳维方程） | Navier C L M H. Mémoire sur les lois du mouvement des fluides[J]. *Mémoires de l'Académie des Sciences de l'Institut de France*, 1822, 6: 389-440. |
| 1845 | George Gabriel Stokes | 黏性流体运动方程的完善表述（纳维-斯托克斯方程） [^stokes-note] | Stokes G G. On the theories of the internal friction of fluids in motion[J]. *Transactions of the Cambridge Philosophical Society*, 1845, 8: 287-319. |
| 1858 | Hermann von Helmholtz | 涡量守恒定理与涡线动力学 | Helmholtz H. Über Integrale der hydrodynamischen Gleichungen, welche den Wirbelbewegungen entsprechen[J]. *Journal für die reine und angewandte Mathematik*, 1858, 55: 25-55. |
| 1870 | W.J.M. Rankine | 激波的热力学关系（Rankine-Hugoniot 条件的前半） | Rankine W J M. On the thermodynamic theory of waves of finite longitudinal disturbance[J]. *Philosophical Transactions of the Royal Society of London*, 1870, 160: 277-288. |
| 1883 | Osborne Reynolds | 层流到湍流的转捩判据（雷诺数） | Reynolds O. An experimental investigation of the circumstances which determine whether the motion of water shall be direct or sinuous, and of the law of resistance in parallel channels[J]. *Philosophical Transactions of the Royal Society of London*, 1883, 174: 935-982. |
| 1887 | Ernst Mach | 超音速流动的纹影可视化与马赫数概念 | Mach E, Salcher P. Photographische Fixirung der durch Projectile in der Luft eingeleiteten Vorgänge[J]. *Annalen der Physik*, 1887, 268(10): 277-291. |
| 1889 | Pierre-Henri Hugoniot | 激波间断关系的完整表述（Rankine-Hugoniot 条件） | Hugoniot P H. Mémoire sur la propagation des mouvements dans les corps et spécialement dans les gaz parfaits[J]. *Journal de l'École Polytechnique*, 1889, 58: 1-125. |
| 1895 | Osborne Reynolds | 湍流的统计描述与雷诺平均方法（RANS） | Reynolds O. On the dynamical theory of incompressible viscous fluids and the determination of the criterion[J]. *Philosophical Transactions of the Royal Society of London A*, 1895, 186: 123-164. |
| 1902 | Martin Wilhelm Kutta | 二维翼型环量升力条件 | Kutta M W. Auftriebskräfte in strömenden Flüssigkeiten[J]. *Illustrierte Aeronautische Mitteilungen*, 1902, 6: 133-135. |
| 1904 | Ludwig Prandtl | 边界层理论 | Prandtl L. Über Flüssigkeitsbewegung bei sehr kleiner Reibung[C]. *Verhandlungen des III. Internationalen Mathematiker-Kongresses*, Heidelberg, 1904: 484-491. |
| 1906 | Nikolai Joukowski | 二维升力定理的严格证明（Kutta-Joukowski 定理） | Joukowski N E. De la chute dans l'air de corps légers de forme allongée, animés d'un mouvement rotatoire[J]. *Bulletin de l'Institut Aérodynamique de Koutchino*, 1906, 1: 38-45. |
| 1914 | Edgar Buckingham | 量纲分析 Π 定理 | Buckingham E. On physically similar systems; illustrations of the use of dimensional equations[J]. *Physical Review*, 1914, 4(4): 345-376. |
| 1918 | Ludwig Prandtl | 有限展长机翼升力线理论 | Prandtl L. Tragflügeltheorie[J]. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen*, 1918: 451-477. |
| 1925 | Jakob Ackeret | 超音速翼型线性化理论（Ackeret 公式） | Ackeret J. Über Luftkräfte auf Flügel, die mit größerer als Schallgeschwindigkeit bewegt werden[J]. *Zeitschrift für Flugtechnik und Motorluftschiffahrt*, 1925, 16: 72-74. |
| 1928 | Hermann Glauert | 普朗特-格劳尔变换（可压缩流动修正） | Glauert H. The effect of compressibility on the lift of an aerofoil[J]. *Proceedings of the Royal Society of London A*, 1928, 118(779): 113-119. |
| 1941 | A.N. Kolmogorov | 湍流的局部各向同性理论与 K41 能谱 | Kolmogorov A N. The local structure of turbulence in incompressible viscous fluid for very large Reynolds numbers[J]. *Doklady Akademii Nauk SSSR*, 1941, 30(4): 301-305. |
| 1959 | M.J. Lighthill | 磁气体动力学引论与 Saha 方程 | Lighthill M J. Introductory discussion on magnetogasdynamics and the Saha equation[J]. *The Aeronautical Journal*, 1959, 63(585): 511-518. |
| 1959 | Wallace D. Hayes & Ronald F. Probstein | 高超声速流动的系统理论框架 | Hayes W D, Probstein R F. *Hypersonic Flow Theory*[M]. New York: Academic Press, 1959. |

[^stokes-note]: **Stokes 编年注**：Stokes 1854 为 Smith's Prize 考试题，非正式发表论文；黏性流动问题首个严格数学证明出自 Hankel 1861。上表以 Stokes 1845 正式论文为准，页码 287–319。

---

## 热力学交叉区域

> 流体力学与[[热力学 MOC|热力学]]通过**能量方程**、**等熵流动**和**气动加热**紧密关联。以下热力学笔记与本 MOC 下的流体力学笔记存在双向引用。

| 热力学笔记 | 交叉概念 | 主要关联的流体力学笔记 |
|------------|----------|----------------------|
| [[热力学第一定律]] | 能量守恒的宏观形式 | [[能量方程]] |
| [[热力学第二定律]] | 熵增与不可逆过程 | [[激波]]、[[能量方程]] |
| [[焓]] | 总焓 $h_0$ 守恒 | [[能量方程]]、[[总温与静温]] |
| [[内能]] | $e = c_v T$ | [[能量方程]]、[[总温与静温]] |
| [[比热比]] | $\gamma = c_p/c_v$ | [[马赫数]]、[[声速]]、[[等熵流动关系式]] |
| [[等熵过程]] | $p/\rho^\gamma = const$ | [[等熵流动关系式]]、[[激波]] |
| [[理想气体状态方程]] | $p = \rho R_s T$ | [[马赫数]]、[[声速]]、[[总温与静温]] |
| [[绝热过程]] | $Q = 0$ 无热交换 | [[能量方程]]、[[总温与静温]] |
| [[热边界层]] | 速度与温度边界层的类比 | [[层流]] |
| [[熵]] | 激波前后的熵增 | [[激波]] |

---

## 连续介质力学交叉区域

> 流体力学是[[连续介质力学 MOC|连续介质力学]]在流体本构下的具体实现。连续介质力学提供了应力张量、变形率张量和本构关系的统一框架。

| 连续介质力学笔记 | 交叉概念 | 主要关联的流体力学笔记 |
|------------------|----------|----------------------|
| [[应力与应变]] | 应力张量 $\sigma_{ij}$，变形率张量 $D_{ij}$ | [[无黏流动与黏性流动]]、[[能量方程]] |
| [[本构关系]] | 牛顿流体本构：$\tau_{ij} = 2\mu D_{ij} + \lambda D_{kk}\delta_{ij}$ | [[无黏流动与黏性流动]] |
| [[线弹性]] | 固体本构 vs 流体本构的对比 | [[无黏流动与黏性流动]] |

---

## 学习路线

```
大学物理（力学 + 热力学）→ 高等数学（PDE + 矢量分析）
    ↓
运动学基础（物质导数 → 迹线流线脉线 → 控制体与流体单元）
    ↓
涡与势流（涡量 → 速度势 → 流函数 → 环量）→ 势流理论
    ↓
流动状态（无黏/黏性 → 层流）
    ↓
翼型与机翼（二维翼型绕流 → 有限展长翼）
    ↓
可压缩流动（马赫数 → 声速 → 等熵流动关系式 → 总温与静温 → 激波 → 能量方程）
    ↓
高超声速与特殊流动（高超声速流动 → 真实气体效应 → 化学反应流动）
    ↓
湍流 → CFD
```

---

## 相关 MOC

- [[热力学 MOC]] — 姊妹学科，能量方程是桥梁
- [[连续介质力学 MOC]] — 父级框架，提供应力张量与本构关系基础

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
