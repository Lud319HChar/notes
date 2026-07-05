---
title: 连续介质力学 MOC
tags: [连续介质力学, MOC, 原子笔记]
category: 原子笔记
standard: v3.1
status: mature
created: 2026-06-22
aliases: [连续介质力学 MOC]
---

# 连续介质力学 MOC

> Continuum Mechanics — 从连续假设出发，统一描述固体与流体力学行为的普适框架。三大守恒律 + 本构关系是其理论核心。

---

## 知识地图

```mermaid
graph TD
    A[连续介质力学 MOC] --> B[运动学]
    A --> C[应力分析]
    A --> D[本构关系]
    A --> E[守恒律]
    A --> F[固体分支]
    A --> G[流体分支]

    A --> FM[流体力学 MOC]
    A --> TH[热力学 MOC]

    B --> B1[变形梯度]
    B --> B2[应变张量]
    B --> B3[变形率张量]
    B --> B4[小应变与有限应变]

    C --> C1[Cauchy应力原理]
    C --> C2[应力张量分解]
    C --> C3[主应力与不变量]

    D --> D1[线弹性]
    D --> D2[牛顿流体]
    D --> D3[塑性]

    E --> E1[质量守恒]
    E --> E2[动量守恒]
    E --> E3[能量守恒]

    F --> F1[弹性动力学]
    F --> F2[塑性力学]

    G --> G1[N-S方程]
    G --> G2[边界层]

    C1 --> D
    B2 --> D
    D1 --> F1
    D3 --> F2
    D2 --> G1
```

---

## 学科定位

| 层级 | 内容 |
|------|------|
| 父学科 | 经典力学 |
| 核心分支 | 固体力学（以应变为运动学量）/ 流体力学（以应变率为运动学量） |
| 理论支柱 | 三大守恒律（质量 / 动量 / 能量）+ 本构关系 |
| 工程应用 | 结构分析、有限元法、空气动力学、材料科学、生物力学 |

---

## 概念速查（按权重）

| 概念 | 权重 | 一句话 | 对应笔记 |
|------|:---:|------|----------|
| Cauchy 应力原理 | **S** | 截面应力矢量与法向的线性关系 $\mathbf{t} = \boldsymbol{\sigma} \cdot \mathbf{n}$ | [[应力与应变|连续介质]] |
| 应力张量分解 | **A** | 静水压力（球量）+ 偏应力（偏量），分别对应体积变化与形状变化 | [[应力与应变|连续介质]] |
| 本构关系 | **S** | 连接应力与运动学量的方程，是区分材料的核心 | [[本构关系|连续介质]] |
| 线弹性 | **A** | 应力-应变正比，2个独立常数，卸载完全恢复 | [[线弹性|连续介质]] |
| 牛顿流体本构 | **S** | $\boldsymbol{\tau} = \mu(\nabla\mathbf{u} + \nabla\mathbf{u}^T)$，Navier-Stokes方程的来源 | [[本构关系|连续介质]] |
| 小应变张量 | **A** | $\varepsilon_{ij} = \frac{1}{2}(\partial u_i/\partial x_j + \partial u_j/\partial x_i)$ | [[应力与应变|连续介质]] |
| 应变率张量 | **A** | $D_{ij} = \frac{1}{2}(\partial u_i/\partial x_j + \partial u_j/\partial x_i)$，流体的运动学量 | [[应力与应变|连续介质]] |
| Lamé 常数 | **A** | $\lambda, \mu$ — 各向同性线弹性的两种独立常数体系之一 | [[线弹性|连续介质]] |
| Hooke 定律（张量形式） | **A** | $\sigma_{ij} = \lambda\varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij}$ | [[线弹性|连续介质]] |
| 弹性模量与泊松比 | **A** | $E, \nu$ — 工程中最常用的材料常数对 | [[线弹性|连续介质]] |
| 非牛顿流体 | **B** | 幂律、Bingham塑性、粘弹性等偏离线性关系的流体模型 | [[本构关系|连续介质]] |
| 变形梯度 | **B** | 参考构型到当前构型的映射，有限应变理论的基础 | （待建） |
| Green 应变 | **B** | 有限变形下的应变度量 | （待建） |
| 质量守恒（连续性方程） | **S** | $\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{u}) = 0$ | （待建） |
| 动量守恒（Cauchy运动方程） | **S** | $\rho D\mathbf{u}/Dt = \nabla\cdot\boldsymbol{\sigma} + \rho\mathbf{b}$ | （待建） |
| 能量守恒 | **S** | 热力学第一定律的连续介质形式 | （待建） |
| von Mises 屈服准则 | **A** | $f = \sqrt{3J_2} - \sigma_y \leq 0$，塑性起始判据 | （待建） |

---

## 栽坑清单（S级）

| 易错点 | 栽坑后果 |
|--------|----------|
| 混淆应力张量的球量与偏量 | 将体积变化与形状变化混为一谈，无法理解塑性不可压缩性 |
| 不区分应变与应变率 | 用固体的 $\varepsilon$ 去分析流体，或反之，导致本构关系完全错误 |
| 忽略本构关系对守恒律的封闭作用 | 方程组不封闭，无法求解 |
| 混淆各向同性与各向异性本构 | 用2个常数去描述需要21个常数的三斜晶体 |
| 认为线弹性适用于所有小变形 | 橡胶小变形仍是非线性弹性（超弹性），需要完全不同的本构框架 |

---

## 子笔记索引

### 已完成

| 笔记 | 奠基论文 | 核心内容 |
|------|----------|----------|
| [[应力与应变|连续介质]] | Cauchy 1823/1827 | Cauchy应力原理、应力张量分解、小应变与应变率 |
| [[本构关系|连续介质]] | Hooke 1678 / Navier 1822 | 流体与固体的本构统一框架、牛顿/非牛顿流体、线弹性/塑性 |
| [[线弹性|连续介质]] | Hooke 1678 | 各向同性线弹性、常数转换、Hooke定律张量形式、弹性动力学 |

### 待建

| 笔记 | 奠基论文 | 所属方向 |
|------|----------|----------|
| [[变形梯度]] | — | 运动学 |
| [[Green应变]] | Green 1839 | 运动学 |
| [[质量守恒（连续介质）]] | — | 守恒律 |
| [[动量守恒（Cauchy方程）]] | Cauchy 1827 | 守恒律 |
| [[能量守恒（连续介质）]] | — | 守恒律 |
| [[塑性]] | von Mises 1913 / Tresca 1864 | 固体分支 |
| [[超弹性]] | Mooney 1940 / Rivlin 1948 | 固体分支 |
| [[粘弹性]] | Maxwell 1867 / Kelvin 1875 | 固体-流体交叉 |

---

## 奠基论文时间线（1678–1965）

| 年份 | 作者 | 贡献 | 参考文献 |
|:----:|------|------|----------|
| 1678 | Robert Hooke | 弹簧定律（"ut tensio, sic vis"），线弹性的原始表述 | Hooke R. *De Potentia Restitutiva*[M]. London: John Martyn, 1678. |
| 1822 | Claude-Louis Navier | 黏性流体运动方程，分子假说推导 | Navier C L M H. Mémoire sur les lois du mouvement des fluides[J]. *Mémoires de l'Académie des Sciences de l'Institut de France*, 1822, 6: 389-440. |
| 1823 | Augustin-Louis Cauchy | Cauchy 应力原理：截面应力矢量与法向的线性关系 | Cauchy A L. Recherches sur l'équilibre et le mouvement intérieur des corps solides ou fluides, élastiques ou non élastiques[J]. *Bulletin de la Société Philomathique*, 1823: 9-13. |
| 1827 | Augustin-Louis Cauchy | Cauchy 运动方程，连续介质力学动量守恒的数学表述 | Cauchy A L. De la pression ou tension dans un corps solide[J]. *Exercices de Mathématiques*, 1827, 2: 42-56. |
| 1839 | George Green | Green 应变张量，有限变形理论的奠基 | Green G. On the propagation of light in crystallized media[J]. *Transactions of the Cambridge Philosophical Society*, 1839, 7: 121-140. |
| 1845 | George Gabriel Stokes | 黏性流体本构的 Stokes 假设与 Navier-Stokes 方程完善 | Stokes G G. On the theories of the internal friction of fluids in motion[J]. *Transactions of the Cambridge Philosophical Society*, 1845, 8: 287-319. |
| 1852 | Gabriel Lamé | Lamé 常数 ($\lambda, \mu$) — 各向同性线弹性的双参数体系 | Lamé G. *Leçons sur la théorie mathématique de l'élasticité des corps solides*[M]. Paris: Bachelier, 1852. |
| 1864 | Henri Tresca | 最大切应力屈服准则（Tresca 准则） | Tresca H. Mémoire sur l'écoulement des corps solides soumis à de fortes pressions[J]. *Comptes Rendus de l'Académie des Sciences*, 1864, 59: 754-758. |
| 1913 | Richard von Mises | von Mises 屈服准则：基于偏应力第二不变量的塑性判据 | von Mises R. Mechanik der festen Körper im plastisch-deformablen Zustand[J]. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen*, 1913: 582-592. |
| 1940 | Melvin Mooney | 橡胶弹性的大变形理论（Mooney-Rivlin 模型的前半） | Mooney M. A theory of large elastic deformation[J]. *Journal of Applied Physics*, 1940, 11(9): 582-592. |
| 1965 | Clifford Truesdell & Walter Noll | 非线性连续介质力学的公理化体系 | Truesdell C, Noll W. *The Non-Linear Field Theories of Mechanics*[M] // Flügge S. *Encyclopedia of Physics*, Vol. III/3. Berlin: Springer, 1965. |

---

## 流体力学交叉区域

> 连续介质力学是[[流体力学 MOC|流体力学]]的理论基础。流体力学在连续介质框架中选择了**牛顿流体本构**，以**应变率**（而非应变）为运动学量。

| 连续介质力学笔记 | 交叉概念 | 主要关联的流体力学笔记 |
|------------------|----------|----------------------|
| [[应力与应变|连续介质]] | 应力张量 $\sigma_{ij}$，变形率张量 $D_{ij}$ | [[无黏流动与黏性流动|流体]]、[[能量方程|CFD]] |
| [[本构关系|连续介质]] | 牛顿流体本构：$\tau_{ij} = 2\mu D_{ij} + \lambda D_{kk}\delta_{ij}$ | [[无黏流动与黏性流动|流体]] |
| [[线弹性|连续介质]] | 固体本构 vs 流体本构的对比 | [[无黏流动与黏性流动|流体]] |

---

## 学习路线

```
高等数学（PDE + 张量分析）→ 大学物理（力学 + 热力学）
    ↓
运动学（变形梯度 → 应变张量 → 应变率张量 → 小应变/有限应变）
    ↓
应力分析（Cauchy应力原理 → 应力张量分解 → 主应力与不变量）
    ↓
本构关系（线弹性 → 牛顿流体 → 塑性 → 超弹性 → 粘弹性）
    ↓
守恒律（质量守恒 → 动量守恒 → 能量守恒）
    ↓
    ├─ 固体分支 → 弹性动力学 → 塑性力学 → 有限元法
    └─ 流体分支 → N-S 方程 → 边界层理论 → CFD
```

---

## 相关 MOC

- [[流体力学 MOC|MOC]] — 子领域，以应变率为运动学量的连续介质力学
- [[热力学 MOC|MOC]] — 姊妹学科，提供能量守恒的宏观框架

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
