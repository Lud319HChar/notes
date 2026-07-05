---
title: 激波理论与Rankine-Hugoniot关系
tags: [流体力学, 可压缩流, 原子笔记]
category: 原子笔记/流体力学
status: seed
standard: v3.1
created: 2026-06-21
updated: 2026-06-25
aliases: [Rankine-Hugoniot Relations, R-H条件, 激波跳跃条件, Shock Jump Conditions]


---# [[激波]]理论与Rankine-Hugoniot关系

**英文**: [[激波]] Theory & Rankine-Hugoniot Relations

**定义**: Rankine-Hugoniot（R-H）关系是描述流体穿越[[激波]]波面时，质量、动量和能量守恒的跳跃条件。它将[[激波]]前后的热力学状态通过守恒定律严格关联，是可压缩流体力学中[[激波]]理论的核心数学框架。

## 物理前提与守恒形式

**假设**：
1. [[激波]]波面极薄（$\sim 10^{-6}$ m），视为数学间断面
2. 波面前后流动绝热（无外部热交换），但不**等熵**
3. [[控制体与流体单元]]固定在[[激波]]上，流动为定常一维

在[[激波]]固连坐标系下，一维定常守恒方程组（积分形式）为：

**质量守恒**：
$$\rho_1 u_1 = \rho_2 u_2$$ [已确认]

**动量守恒**：
$$p_1 + \rho_1 u_1^2 = p_2 + \rho_2 u_2^2$$

**能量守恒**：
$$h_1 + \frac{u_1^2}{2} = h_2 + \frac{u_2^2}{2}$$

> 其中下标 1 为波前（超[[声速]]），2 为波后（亚[[声速]]，[[激波]]情况）。

## Rankine-Hugoniot 关系式（量热完全气体，$\gamma$ 恒定）

从守恒方程组消去速度，可得[[激波]]前后热力学量的跳跃关系：

**密度比**：
$$\frac{\rho_2}{\rho_1} = \frac{(\gamma+1)马赫数_1^2}{(\gamma-1)马赫数_1^2 + 2}$$

极限行为：$马赫数_1 \to \infty$ 时 $\displaystyle\frac{\rho_2}{\rho_1} \to \frac{\gamma+1}{\gamma-1} = 6$（空气 $\gamma=1.4$）。

**压力比**：
$$\frac{p_2}{p_1} = 1 + \frac{2\gamma}{\gamma+1}(马赫数_1^2 - 1)$$

**温度比**：
$$\frac{T_2}{T_1} = \frac{p_2}{p_1} \cdot \frac{\rho_1}{\rho_2}$$

**波后[[马赫数]]**：
$$马赫数_2^2 = \frac{(\gamma-1)马赫数_1^2 + 2}{2\gamma 马赫数_1^2 - (\gamma-1)}$$

**总压比**（不等熵的定量度量）：
$$\frac{p_{02}}{p_{01}} = \left[\frac{(\gamma+1)马赫数_1^2}{(\gamma-1)马赫数_1^2 + 2}\right]^{\frac{\gamma}{\gamma-1}} \cdot \left[\frac{\gamma+1}{2\gamma 马赫数_1^2 - (\gamma-1)}\right]^{\frac{1}{\gamma-1}}$$

## Rankine-Hugoniot 曲线的热力学含义

在 $(p, v)$ 平面上，R-H 关系定义了一条曲线（Rankine-Hugoniot 曲线），其形状取决于 $马赫数_1$：

| 区域 | 条件 | 物理含义 |
|------|------|----------|
| 强[[激波]] | $马赫数_1 \gg 1$ | 压缩比趋近 $(\gamma+1)/(\gamma-1)$，熵增极大 |
| 弱[[激波]] | $马赫数_1 \to 1^+$ | R-H 曲线趋近等熵线，熵增 $\propto (马赫数_1-1)^3$ |
| [[Prandtl-Meyer膨胀波]] | $马赫数_1 < 1$ | R-H 关系预测熵**减少**（违反热力学第二定律）→ 物理上不允许 → 超[[声速]]膨胀必须通过 [[Prandtl-Meyer膨胀波]] [[Prandtl-Meyer膨胀波]]实现 |

> 关键结论：[[激波]]只能是**压缩波**，膨胀必须通过等熵的 [[Prandtl-Meyer膨胀波]]。这是 R-H 关系与热力学第二定律的共同约束。

## [[激波]]分类（[[激波]] / [[激波]] / 脱体[[激波]]）

| 类型 | 几何特征 | 波后 [[马赫数]] | 总压损失 | 数学处理 |
|------|----------|:--:|:--:|------|
| **[[激波]]** | 垂直于来流 | 亚[[声速]] ($马赫数_2<1$) | 最大 | 一维 R-H 直接求解 |
| **[[激波]]** | 与来流成 $\beta$ 角 | 可能超[[声速]] | 较小 | 分解法向分量，再用 R-H |
| **脱体[[激波]]** | 钝头体前弓形弯曲波 | 混合（亚/超[[声速]]并存） | 中等 | 需全流场 CFD 求解 |

### [[激波]]的 $\theta$-$\beta$-$马赫数$ 关系

$$\tan\theta = 2\cot\beta \cdot \frac{马赫数_1^2 \sin^2\beta - 1}{马赫数_1^2(\gamma + \cos 2\beta) + 2}$$

- $\theta$：气流偏转角，$\beta$：[[激波]]角
- 对于给定 $\theta$ 和 $马赫数_1$，存在**强解**（波后亚[[声速]]）和**弱解**（波后超[[声速]]），自然界选择弱解
- $\theta > \theta_{\max}$ 时，[[激波]]脱体，转为脱体[[激波]]

## 关键点

1. **R-H 关系 = 守恒律的直接后果**：不依赖流体本构细节，只要是连续介质就成立；量热完全气体假定仅用于封闭状态方程
2. **[[激波]] = 绝热但不等熵**：总温守恒（$T_{01} = T_{02}$），但总压下降（$p_{02} < p_{01}$），熵增源自波面内粘性耗散的不可逆性
3. **弱[[激波]]近似**：$马赫数_1 \to 1^+$ 时，$\Delta s \propto (马赫数_1-1)^3$，弱[[激波]]可近似为等熵压缩波——这是[[声速]]和声学理论的基础 [存疑：弱激波等熵近似的误差上界随频率/振幅增加而增大，非线性声学中需N-wave退化模型修正]
4. **膨胀只能是等熵的**：R-H 关系在 $马赫数_1 < 1$ 时预测熵减，违反热力学第二定律，因此物理上不存在「膨胀[[激波]]」
5. **法向分量决定强度**：[[激波]]的性质仅由法向[[马赫数]] $马赫数_{1n} = 马赫数_1 \sin\beta$ 决定，切向分量守恒

## 应用

| 领域 | 具体场景 |
|------|----------|
| 超[[声速]]进气道 | 通过多道[[激波]] + 一道弱[[激波]]逐级压缩，最小化总压损失 |
| 再入飞行器 | 脱体[[激波]]后的高温[[真实气体效应]]（[[真实气体效应]]）→ 热防护设计 |
| [[激波]]管 | 利用 R-H 关系标定[[激波]]强度和实验状态 |
| 爆炸波 | 爆炸产生的球面[[激波]]衰减可用 R-H 关系 + 自相似理论描述 |
| 高超[[声速]] | 薄[[激波]]层近似 → [[高超声速流动]] |

## 来源标注

### 奠基论文（按时间线）

| 年份 | 作者 | 贡献 | GB/T 7714 | APA 7th |
|:----:|------|------|-----------|---------|
| 1870 | W.J.M. Rankine[1] | [[激波]]热力学关系（R-H 条件前半） | Rankine W J M. On the thermodynamic theory of waves of finite longitudinal disturbance[J]. *Philosophical Transactions of the Royal Society of London*, 1870, 160: 277-288. | Rankine, W. J. M. (1870). On the thermodynamic theory of waves of finite longitudinal disturbance. *Philosophical Transactions of the Royal Society of London*, *160*, 277–288. |
| 1887 | Pierre-Henri Hugoniot | [[激波]]间断关系的初步推导 | Hugoniot P H. Mémoire sur la propagation des mouvements dans les corps et spécialement dans les gaz parfaits (1re Partie)[J]. *Journal de l'École Polytechnique*, 1887, 57: 3-97. | Hugoniot, P. H. (1887). Mémoire sur la propagation des mouvements dans les corps et spécialement dans les gaz parfaits (1re Partie). *Journal de l'École Polytechnique*, *57*, 3–97. |
| 1889 | Pierre-Henri Hugoniot | [[激波]]间断关系完整表述 | Hugoniot P H. Mémoire sur la propagation des mouvements dans les corps et spécialement dans les gaz parfaits (2e Partie)[J]. *Journal de l'École Polytechnique*, 1889, 58: 1-125. | Hugoniot, P. H. (1889). Mémoire sur la propagation des mouvements dans les corps et spécialement dans les gaz parfaits (2e Partie). *Journal de l'École Polytechnique*, *58*, 1–125. |


## 相关概念

- [[马赫数|前置]]

- [[声速|前置]]

- [[等熵流动关系式|前置]]

- [[能量方程|前置]]

- [[Prandtl-Meyer膨胀波|深入]]

- [[激波|深入]]

- [[高超声速流动|深入]]

- [[真实气体效应|深入]]

- [[熵|同类]]

- [[等熵过程|同类]]

- [[热力学第二定律|同类]]

- [[流体力学 MOC|来源]]

---

*内容由AI辅助生成，人工审核*

**AI自查6问**：
事实(✅) 逻辑(✅) 越界(⚠️) 对立观点(✅) 假设(✅) 定位(✅)
**不确定项**：[待核实] Hugoniot 1887 第 1 部分页码 3-97；Hugoniot 1889 第 2 部分页码 1-125，基于常见引用惯例推断，建议通过原始期刊确认
