---
title: RRT
tags: [工业机器人, 运动规划, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [快速探索随机树, Rapidly-exploring Random Tree]
---

# RRT（快速探索随机树）

> 基于随机采样的运动规划算法，通过在自由空间中增量式构建搜索树来探索可达区域，天然适合高维空间和非完整约束。

## 定义

RRT（Rapidly-exploring Random Tree）是一种基于采样的单查询运动规划算法，由 LaValle 于 1998 年提出。与 [[PRM]] 的多查询路线图不同，RRT 针对**每次规划请求**从头构建一棵探索树，特别适合：

- **高维配置空间**（6+ 自由度机械臂）
- **非完整约束系统**（差分驱动、Ackermann 转向）
- **动态变化环境**（障碍物位置频繁变化）

RRT 的核心思想是利用随机采样将搜索偏向于未探索区域（Voronoi 偏向），因此探索速度极快。

## 核心算法

```
RRT(q_start, q_goal, max_iter):
    T.init(q_start)
    for i = 1 to max_iter:
        q_rand ← RandomSample()        // 在配置空间随机采样
        q_near ← NearestNode(T, q_rand) // 找树上最近节点
        q_new  ← Steer(q_near, q_rand, Δ) // 从 q_near 向 q_rand 扩展步长 Δ
        if CollisionFree(q_near, q_new):
            T.add_node(q_new)
            T.add_edge(q_near, q_new)
            if distance(q_new, q_goal) < ε:
                return PATH(T, q_start, q_new)
    return FAILURE
```

**四个关键步骤**：
1. **随机采样**：在配置空间中均匀随机采样（可加入目标偏向概率 $p_{goal}$，每次有一定概率直接向目标采样）
2. **最近节点**：在树中搜索与采样点欧氏距离最小的节点
3. **扩展一步**：从最近节点向采样方向前进固定步长 $\Delta$
4. **碰撞检测**：检查新路径段是否与障碍物干涉，通过则加入树

## 关键变体

### RRT*（最优 RRT）

在 RRT 的基础上增加**重连（Rewire）**步骤，使路径渐进收敛于最优解：

- 新节点 $q_{new}$ 添加后，在其半径 $r = \gamma(\log n / n)^{1/d}$ 内搜索所有节点，选择使代价最小的父节点
- 对邻域内其他节点，若经过 $q_{new}$ 能降低其代价则重连
- 代价函数通常为路径长度。**渐近最优性**：随采样次数 $n \to \infty$，路径长度以概率 1 收敛到全局最优

### RRT-Connect

双向扩展：起点和终点各维护一棵 RRT 树，交替向对方扩展，一棵树的新节点成为另一棵树的采样目标。相遇即合并路径。相比单向 RRT 速度显著提升，在狭窄通道环境效果更好。

**参见**：[[运动规划跨域对比#RRT vs PRM]]

## 优劣势

| 优势 | 劣势 |
|------|------|
| 不需显式建模障碍物 | 路径非最优（RRT 基础版） |
| 概率完备（采样充分必找到解） | 路径不够光滑，需后处理 |
| 适合高维空间 | 有随机性，结果不可复现 |
| 实现简单 | 狭窄通道收敛慢 |

## 应用场景

- **高自由度机械臂避障规划**（OMPL / MoveIt! 默认规划器）
- **无人车/无人机在线重规划**（动态障碍物环境）
- **复杂装配路径搜索**（汽车车身焊接、飞机管线布局）

## 链接网络

前置：[[配置空间概念]]、[[碰撞检测]]
深入：[[RRT*]]、[[Informed RRT*]]、[[PRM]]
同类：[[PRM]]、[[A*算法]]、[[人工势场法]]
应用于：[[MoveIt!运动规划框架]]、[[机械臂避障路径规划]]
但见：[[运动规划跨域对比#RRT vs PRM 适用场景]]

## 来源标注

- LaValle, S. M. (1998). Rapidly-exploring random trees: A new tool for path planning. *TR 98-11, Computer Science Dept., Iowa State University*.
- Karaman, S., & Frazzoli, E. (2011). Sampling-based algorithms for optimal motion planning. *The International Journal of Robotics Research*, 30(7), 846–894.
- Kuffner, J. J., & LaValle, S. M. (2000). RRT-Connect: An efficient approach to single-query path planning. *Proc. IEEE ICRA*, 995–1001.
