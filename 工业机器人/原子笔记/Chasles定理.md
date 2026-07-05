---
title: Chasles定理
tags: [工业机器人, 机构学, 数学基础, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Chasles' Theorem, 查斯尔定理, Chasles-Mozzi定理]
---

# Chasles定理 (Chasles' Theorem)

## 定义与核心思想

**Chasles定理**断言：**刚体的任意空间位移都可以表示为绕空间中某一直线的旋转与沿该直线的平移的复合**——这一组合运动即螺旋运动（screw motion）。该定理由法国数学家 Michel Chasles 于 1830 年在刚体运动学研究中首次阐述，并由 Ball (1900) 在其螺旋理论体系中系统深化。

用现代语言表述：任意 $$g \in SE(3)$$（刚体位移）均存在螺旋轴 $$l \subset \mathbb{R}^3$$、旋转角 $$\theta \in \mathbb{R}$$ 和螺距 $$h \in \mathbb{R}$$，使得：

$$g = \exp\left( \theta \cdot \begin{bmatrix} \hat{\omega} & v \\ 0 & 0 \end{bmatrix} \right)$$

其中 $$\hat{\omega}$$ 是旋转轴的反对称矩阵表示，$$v = -\hat{\omega} q + h\omega$$，$$q \in l$$ 为轴线上任意一点。

> **一句话概括**：任何刚体位移本质上都是一次"拧螺丝"——绕某根轴转一个角度，同时沿那根轴移动一段距离。

## 几何证明直觉

1. **平移消去法**：任意刚体位移可分解为纯旋转 $$R \in SO(3)$$ 加纯平移 $$t \in \mathbb{R}^3$$
2. 将 $$t$$ 分解为平行于旋转轴 $$\omega$$ 的分量 $$t_\parallel$$ 和垂直于轴的分量 $$t_\perp$$
3. $$t_\perp$$ 可通过调整旋转中心位置被"吸收"进旋转中——相当于把旋转轴平移到新位置
4. **残余分量** $$t_\parallel$$ 就是沿轴线的平移，即为螺旋运动的螺距分量

## 历史与重要性

| 时间线 | 人物 | 贡献 |
|--------|------|------|
| 1763 | Giulio Mozzi | 首次发现刚体瞬时运动是螺旋运动（Mozzi 轴） |
| 1830 | Michel Chasles | 证明**有限位移**（非瞬时）也是螺旋运动 |
| 1900 | Robert Ball | 将 Chasles 定理系统化为完整的螺旋理论体系 |
| 1994 | Murray, Li, Sastry | 将螺旋理论重新表述为现代机器人学的 POE 框架 |

> 注：因此 Chasles 定理有时与 Mozzi-Chasles 定理或 Mozzi 定理混用。Mozzi 针对的是瞬时运动（速度层面），Chasles 推广到了有限位移。

## 对机器人学的根本意义

Chasles 定理是以下机器人学核心概念的共同基础：

- **[[螺旋理论]]** 和 **[[旋量理论与POE]]** 的数学依据
- **[[指数积公式]]** 的几何解释——每个关节的 $$e^{[\mathcal{S}_i] q_i}$$ 都是一次螺旋运动
- **[[Paden-Kahan子问题]]** 的分解——将复杂螺旋运动拆分为简单子螺旋运动的组合
- 机构自由度的螺旋分析——约束螺旋系的互易性判定

## 原始出处

**中文（GB/T 7714）**：
[1] CHASLES M. Notes sur les propriétés générales du système de deux corps semblables entr'eux[J]. Bulletin des Sciences Mathématiques, Astronomiques, Physiques et Chimiques, 1830, 14: 321-326.

**英文（APA / IEEE）**：
[1] Chasles, M. (1830). Notes sur les propriétés générales du système de deux corps semblables entr'eux. *Bulletin des Sciences Mathématiques, Astronomiques, Physiques et Chimiques*, *14*, 321–326.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属机构学 / 数学基础子领域
- **平行**：[[螺旋理论]]（1900 年系统化著作）、[[旋量理论与POE]]（工程应用）
- **向下**：[[指数积公式]]（代数的螺旋运动实现）、[[Paden-Kahan子问题]]（螺旋运动分解）
- **应用**：[[正运动学]]（连续螺旋运动的合成）、[[Stewart平台]]（并联机构的螺旋约束分析）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 31 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
