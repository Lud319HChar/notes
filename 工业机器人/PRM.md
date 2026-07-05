---
title: PRM
tags: [工业机器人, 运动规划, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [概率路线图, Probabilistic Roadmap]
---

# PRM（概率路线图）

> 离线构建自由空间的路标图（Roadmap），在线查询时用图搜索算法快速求解路径。适合多查询静态环境，与 RRT 互补。

## 定义

PRM（Probabilistic Roadmap）是一种基于采样的**多查询**运动规划算法，由 Kavraki 等人于 1996 年提出。与 [[RRT]] 的单查询模式不同，PRM 将规划分为两个阶段：

1. **学习阶段（Learning Phase / Roadmap Construction）**：在配置空间中随机采样并保留自由空间中的采样点（路标），用局部规划器连接邻近节点形成无向图
2. **查询阶段（Query Phase）**：在线给定起点和终点，将其接入已有图，然后用图搜索算法（A* / Dijkstra）求解最短路径

PRM 的核心哲学是**一次性建图，多次复用**——同一环境中不同起止点的规划请求共享同一张路线图。

## 学习阶段详解

```
BuildPRM(N, k):
    G.init()
    for i = 1 to N:
        q_rand ← RandomSample()           // 在配置空间随机采样
        if CollisionFree(q_rand):         // 只保留自由空间中的点
            G.add_node(q_rand)
            neighbors ← k-NearestNeighbors(G, q_rand, k)
            for q_near in neighbors:
                if CollisionFreePath(q_near, q_rand):  // 局部规划器
                    G.add_edge(q_near, q_rand, dist)
    return G
```

**关键参数**：
- $N$：总采样数。决定图的密度与覆盖完整性（尤其是狭窄通道区域）
- $k$：每个节点的最近邻连接数。太小图不连通，太大建图开销高

### 局部规划器

用于检查两个邻近路标之间能否直线连接（无碰撞）。最简单的局部规划器是等距采样路径段并逐点做碰撞检测。更复杂的可用于处理非完整约束。

### 狭窄通道问题

PRM 在狭窄通道区域的采样概率极低，导致路线图在该处断裂。改进方案：
- **障碍物边缘采样**（OBPRM）：在障碍物边界面附近增加采样
- **高斯采样**（Gaussian PRM）：两阶段采样——第一枪击中障碍物，第二枪在附近调整到自由空间
- **中间点桥接**：检测到图不连通后主动在断连区域插入桥接节点

## 查询阶段

起点 $q_s$ 和终点 $q_g$ 接入现有路线图：
1. 分别找到 $q_s$、$q_g$ 在路线图中的 $k$ 近邻
2. 若能无碰撞连接则添加临时边
3. 在图 $G$ 上用 **A* 或 Dijkstra** 搜索最短路径

## 与 RRT 的对比

| 维度 | PRM | [[RRT]] |
|------|-----|---------|
| 查询模式 | 多查询（一次建图，多次查询） | 单查询（每次从零建树） |
| 环境假设 | 静态环境（障碍物不变） | 动态环境友好 |
| 最优性 | PRM* 可渐近最优 | RRT* 可渐近最优 |
| 预处理开销 | 高（建图） | 无 |
| 在线查询速度 | 快（图搜索） | 中等 |
| 典型环境 | 工厂固定产线、手术路径库 | 自动驾驶实时避障 |

参见：[[运动规划跨域对比#PRM vs RRT]]

## 应用场景

- **固定产线机器人路径库**：产线布局不变，一次建图后所有取放动作共用
- **手术机器人路径模板**：术前 CT 建模 → PRM 建图 → 术中多方案快速查路
- **虚拟装配验证**：车身/飞机结构固定，多零件装配路径可共享路线图

## 链接网络

前置：[[配置空间概念]]、[[碰撞检测]]、[[图搜索算法]]
深入：[[PRM*]]、[[Lazy PRM]]、[[窄通道采样策略]]
同类：[[RRT]]、[[A*算法]]、[[快速行进法]]
应用于：[[手术机器人路径规划]]、[[虚拟装配路径验证]]
但见：[[运动规划跨域对比#PRM vs RRT 适用场景]]

## 来源标注

- Kavraki, L. E., Svestka, P., Latombe, J. C., & Overmars, M. H. (1996). Probabilistic roadmaps for path planning in high-dimensional configuration spaces. *IEEE Transactions on Robotics and Automation*, 12(4), 566–580.
- Amato, N. M., & Wu, Y. (1996). A randomized roadmap method for path and manipulation planning. *Proc. IEEE ICRA*, 113–120.
- Choset, H., Lynch, K. M., Hutchinson, S., et al. (2005). *Principles of Robot Motion: Theory, Algorithms, and Implementations*. MIT Press. Ch. 7.
