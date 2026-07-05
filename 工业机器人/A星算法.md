---
title: A*算法
tags: [工业机器人, 运动规划, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [A-Star Algorithm, A星算法, 启发式图搜索]
---

# A*算法

> 启发式图搜索算法，在 [[PRM]] / [[RRT]] 构建的路标图上搜索最优路径。$f(n) = g(n) + h(n)$，$h(n)$ 可采纳时保证最优性。

## 定义

A* 算法是一种结合了 Dijkstra 的确定性和贪心最佳优先搜索效率的图搜索算法。核心评估函数：

$$f(n) = g(n) + h(n)$$

- $g(n)$：从起点到节点 $n$ 的实际代价（已知）
- $h(n)$：从节点 $n$ 到目标节点的**启发式估计代价**（启发函数）
- $f(n)$：经过 $n$ 的估计总代价

算法维护一个优先队列（Open List），每步弹出 $f$ 值最小的节点扩展，直到目标节点被弹出。已扩展节点移入 Closed List 避免重复。

## 关键属性

### 可采纳性与一致性

- **可采纳（Admissible）**：$h(n) \leq h^*(n)$（不**高估**真实代价）→ A* 保证找到最优路径。例如欧氏距离 $h(n) = \|\mathbf{q}_n - \mathbf{q}_{goal}\|_2$ 在无障碍空间中是可采纳的。
- **一致性 / 单调（Consistent / Monotone）**：$h(n) \leq c(n, n') + h(n')$（三角不等式）→ 更强的条件，保证每个节点只被扩展一次，此时 A* 等价于 Dijkstra 在重加权图上的运行。
- 一致性蕴含可采纳性，但反过来不成立。

### 启发函数选择

在机器人运动规划中常用启发函数：

| 启发函数 | 表达式 | 可采纳 | 扩展效率 |
|---------|--------|:---:|:---:|
| 欧氏距离 | $\|\mathbf{q}_n - \mathbf{q}_g\|_2$ | ✓ | 低（不考虑障碍） |
| Dijkstra | $h=0$ | ✓ | 极低（蜕化为 Dijkstra） |
| 曼哈顿距离 | $\|\mathbf{q}_n - \mathbf{q}_g\|_1$ | ✓* | 网格地图常用 |
| 可行运动学距离 | RS 曲线 / Dubins 路径长度 | ✓ | 高（非完整约束） |

> *曼哈顿距离仅在 4-连通网格上可采纳，8-连通网格用 Chebyshev 距离。

**启发函数越接近真实代价（但不超），扩展的节点越少**——这是 A* 效率的核心来源。

### 在运动规划中的角色

A* 本身不建图，需要已有图结构。在机器人运动规划中，典型搭档：

- **[[PRM]] + A***：PRM 构建路标图，A* 执行在线查询（PRM 的查询阶段标配）
- **[[RRT]] + A***：RRT 建树后，在树上用 A* 回溯从起点到目标的路径
- **格图规划**：将配置空间离散为规则格网，直接在格图上跑 A*（如 2D 移动机器人）

## A* vs Dijkstra vs 贪心最佳优先

| 算法 | $f(n)$ 定义 | 最优性 | 搜索速度 |
|------|-----------|:---:|:---:|
| Dijkstra | $f = g$ | ✓ 全局最优 | 慢（均匀扩展） |
| 贪心最佳优先 | $f = h$ | ✗ | 快（目标导向） |
| **A*** | $f = g + h$ | ✓（$h$ 可采纳时） | 中等（平衡） |

## 应用场景

- PRM 查询阶段的最短路径求解
- 2D/3D 网格地图移动机器人全局路径规划
- 游戏 NPC 寻路
- 自动驾驶行为规划中的车道级图搜索

## 链接网络

前置：[[图搜索算法]]、[[Dijkstra算法]]
深入：[[Anytime Repairing A*]]、[[Weighted A*]]、[[D* Lite]]
同类：[[Dijkstra算法]]、[[贪心最佳优先搜索]]
应用于：[[PRM]]（查询阶段）、[[RRT]]（路径回溯）、[[格图规划]]
但见：[[运动规划跨域对比#基于搜索 vs 基于采样]]

## 来源标注

- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107.
- Choset, H., Lynch, K. M., Hutchinson, S., et al. (2005). *Principles of Robot Motion: Theory, Algorithms, and Implementations*. MIT Press. Ch. 4.
