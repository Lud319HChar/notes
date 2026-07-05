---
title: PSO
tags: [工业机器人, 元启发式优化, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [粒子群优化, Particle Swarm Optimization, 粒子群算法]
---

# PSO（粒子群优化）

> 受鸟群觅食行为启发的群体智能算法。每个粒子记忆自身历史最优和全局最优，速度更新由惯性 + 认知 + 社会三项加权合成。收敛快、参数少，常用于机器人关节轨迹的参数整定。

## 定义

粒子群优化（Particle Swarm Optimization, PSO）由 Kennedy 和 Eberhart 于 1995 年提出，属于群体智能（Swarm Intelligence）大类。与 [[GA]] 不同，PSO 没有交叉/变异/选择等进化算子，而是每个个体（粒子）在搜索空间中**飞行**，速度受三股力量引导。

核心机制：粒子 $i$ 的位置 $\mathbf{x}_i$ 和速度 $\mathbf{v}_i$ 更新规则：

$$\mathbf{v}_i^{k+1} = \underbrace{w \cdot \mathbf{v}_i^k}_{\text{惯性项}} + \underbrace{c_1 r_1 (\mathbf{p}_i - \mathbf{x}_i^k)}_{\text{认知项（向自身最优学习）}} + \underbrace{c_2 r_2 (\mathbf{g} - \mathbf{x}_i^k)}_{\text{社会项（向全局最优学习）}}$$

$$\mathbf{x}_i^{k+1} = \mathbf{x}_i^k + \mathbf{v}_i^{k+1}$$

## 参数解释

| 参数 | 符号 | 典型值 | 作用 |
|------|------|--------|------|
| 惯性权重 | $w$ | 0.4–0.9（线性递减） | 平衡全局探索（$w$ 大）与局部开发（$w$ 小） |
| 认知加速系数 | $c_1$ | 1.5–2.0 | 粒子向自身历史最优 $\mathbf{p}_i$ 的学习强度 |
| 社会加速系数 | $c_2$ | 1.5–2.0 | 粒子向全局最优 $\mathbf{g}$ 的学习强度 |
| 随机因子 | $r_1, r_2$ | $U(0,1)$ | 为搜索注入随机性，防止确定性收敛 |

**$w$ 的惯性递减策略**（Shi & Eberhart, 1998）是标准 PSO 的最常用变体：

$$w_k = w_{\max} - \frac{k}{K}(w_{\max} - w_{\min})$$

迭代前期 $w$ 大 → 粒子大范围探索；后期 $w$ 小 → 在最优附近精细搜索。

## 关键特性

### 信息拓扑

粒子间的信息共享方式决定算法行为：

| 拓扑 | 结构 | $g$ 含义 | 特点 |
|------|------|---------|------|
| **全局 PSO（Gbest）** | 全连接 | 整个种群的历史最优 | 收敛快，易早熟 |
| **局部 PSO（Lbest）** | 环形/网格 | 邻域内最优 | 收敛慢但多样性强，避免早熟 |
| **von Neumann 拓扑** | 4-邻域网格 | 上下左右邻居最优 | 折中方案 |

### 速度限制

为防止粒子飞出可行域，通常对速度施加边界约束 $\mathbf{v}_{\max}$。$v_{\max}$ 过小 → 收敛慢；$v_{\max}$ 过大 → 粒子振荡不收敛。经验取 $v_{\max} = \gamma(x_{ub} - x_{lb})$，$\gamma \in [0.1, 0.5]$。

## 在机器人学中的应用

| 场景 | 粒子编码 | 适应度函数 |
|------|---------|-----------|
| **关节轨迹多项式系数** | $[a_0, a_1, \dots, a_n]$（多项式的 $n+1$ 个系数） | 总运动时间 + 加速度峰值 |
| **轨迹插值参数** | B样条控制点 / Hermite 样条节点 | 时间 + 能量 + 力矩约束违反 |
| **PID 控制增益整定** | $[K_p, K_i, K_d]$ × 关节数 | 跟踪误差 ITAE/ISE |
| **逆运动学最优解选择** | 关节配置编号 / 权重 | 灵巧度 × 关节行程 × 避障距离 |
| **机器人标定参数辨识** | D-H 参数偏差 $[\Delta a, \Delta \alpha, \Delta d, \Delta \theta]$ | 标定点的定位残差均方根 |

## PSO vs GA

| 维度 | [[GA]] | PSO |
|------|--------|-----|
| 搜索机制 | 选择+交叉+变异（进化算子） | 惯性+认知+社会（速度更新） |
| 参数数量 | 多（种群、交叉率、变异率、选择压力） | 少（$w, c_1, c_2$，3 个核心参数） |
| 连续空间收敛速度 | 中 | **快** |
| 离散/组合问题 | **强**（二进制/排列编码） | 弱（需专门的离散 PSO 变体） |
| 早熟风险 | 中等（变异维持多样性） | 较高（全连接 Gbest 易早熟） |
| 数学分析 | 难 | 相对容易（速度更新式为线性递推） |

> 经验选择：连续参数优化 → PSO；含离散决策 → GA；收敛速度优先 → PSO + 惯性权重递减；并行化 → GA（个体独立评估天然并行）。

## 链接网络

前置：[[优化基础概念]]、[[群体智能]]
深入：[[自适应PSO]]、[[量子粒子群]]、[[多目标PSO]]
同类：[[GA]]、[[GSA-算法原理与变体]]、[[差分进化]]
应用于：[[轨迹参数整定]]、[[PID自整定]]、[[机器人标定]]
但见：[[GA#PSO vs GA]]

## 来源标注

- Kennedy, J., & Eberhart, R. (1995). Particle swarm optimization. *Proc. IEEE Int. Conf. on Neural Networks*, 1942–1948.
- Shi, Y., & Eberhart, R. (1998). A modified particle swarm optimizer. *Proc. IEEE Int. Conf. on Evolutionary Computation*, 69–73.
- Clerc, M., & Kennedy, J. (2002). The particle swarm — explosion, stability, and convergence in a multidimensional complex space. *IEEE Trans. on Evolutionary Computation*, 6(1), 58–73.
