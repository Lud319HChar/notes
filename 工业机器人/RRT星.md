---
title: RRT*
tags: [工业机器人, 运动规划, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [RRT Star, 最优RRT, Optimal RRT]
---

# RRT*

> [[RRT]] 的最优变体——在扩展步骤后增加重连（Rewire），使路径随采样数增加渐进收敛至最优解。采样点 $n \to \infty$ 时路径长度以概率 1 收敛到全局最优。

## 定义

RRT*（RRT Star）由 Karaman 和 Frazzoli 于 2011 年提出，在标准 RRT 的随机扩展框架上增加**局部重连（Local Rewiring）**机制，赋予算法**渐近最优性**（asymptotic optimality）。

与 RRT 的核心区别：RRT 只要找到一条可行路径即停止；RRT* 即使已找到路径，仍继续采样并优化路径质量，代价函数（通常为路径总长度）随采样数增加单调递减并向全局最优逼近。

## 算法

```
RRT*(q_start, q_goal, max_iter):
    T.init(q_start)
    for i = 1 to max_iter:
        q_rand ← RandomSample()
        q_near ← NearestNode(T, q_rand)
        q_new  ← Steer(q_near, q_rand, Δ)
        if CollisionFree(q_near, q_new):
            // —— Rewire 步骤 1：选择最优父节点 ——
            Q_near ← NearNodes(T, q_new, r)    // 半径 r 内的邻域
            q_parent ← argmin_{q∈Q_near} [cost(q) + dist(q, q_new)]
            T.add_node_with_parent(q_new, q_parent)

            // —— Rewire 步骤 2：反向更新 ——
            for q ∈ Q_near:
                if cost(q_new) + dist(q_new, q) < cost(q):
                    T.change_parent(q, q_new)   // 经过 q_new 到 q 更短则重连
    return PATH(T, q_start, closest_to_goal)
```

### 邻域半径的选择

邻域半径 $r$ 的选择是 RRT* 的关键参数，需要在探索性和连接性之间平衡：

$$r = \gamma \left( \frac{\log n}{n} \right)^{1/d}$$

其中 $n$ 为当前树节点数，$d$ 为配置空间维度，$\gamma$ 为与环境和采样域有关的常数。此公式保证在 $n \to \infty$ 时邻域球几乎肯定包含通往最优路径的连接节点，是渐近最优性的理论基础。

### 与 RRT 的对比

| 维度 | RRT | RRT* |
|------|-----|------|
| 最优性 | 无保证，路径可能弯绕 | 渐近最优 |
| 每次迭代 | 仅连接最近节点 | 连接 + 局部重连 |
| 每步计算开销 | $O(\log n)$ | $O(\log n + |Q_{near}|)$ |
| 收敛行为 | 找到解即停 | 持续优化 |
| 内存 | 树节点 | 树节点（同量级） |
| 适用场景 | 实时快速求解 | 离线一次性规划，对路径质量有要求 |

## 关键变体

- **Informed RRT***：找到初始解后，将采样域限制在以起点-终点为焦点、当前最优代价为长轴的超椭球内，大幅加速收敛。
- **RRT*-Smart**：对已找到路径做捷径优化（去除冗余节点），再将优化后的节点重新插回树中。
- **Batch Informed Trees (BIT*)***：结合图搜索和采样的混合方法，在渐近最优性前提下收敛更快。

## 应用场景

- 手术机器人路径预规划（术前一次规划，质量优先）
- 复杂装配序列离线验证
- 空间站机械臂操作规划（高维 + 高代价，需要接近最优解）
- 作为其他在线规划方法的基准/参考解

## 链接网络

前置：[[RRT]]、[[配置空间概念]]、[[碰撞检测]]
深入：[[Informed RRT*]]、[[RRT*-Smart]]、[[BIT*]]
同类：[[RRT]]、[[RRT-Connect]]、[[PRM]]
应用于：[[手术机器人路径规划]]、[[空间机械臂操作规划]]
但见：[[运动规划跨域对比#RRT vs RRT* 最优性权衡]]

## 来源标注

- Karaman, S., & Frazzoli, E. (2011). Sampling-based algorithms for optimal motion planning. *The International Journal of Robotics Research*, 30(7), 846–894.
- Gammell, J. D., Srinivasa, S. S., & Barfoot, T. D. (2014). Informed RRT*: Optimal sampling-based path planning focused via direct sampling of an admissible ellipsoidal heuristic. *Proc. IEEE/RSJ IROS*, 2997–3004.
