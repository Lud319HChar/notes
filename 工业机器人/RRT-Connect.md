---
title: RRT-Connect
tags: [工业机器人, 运动规划, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [RRT Connect, 双向RRT, Bi-directional RRT]
---

# RRT-Connect

> [[RRT]] 的高效双向变体——从起点和目标同时生长两棵树，交替扩展并贪婪连接，显著减少高维/窄通道环境中的探索时间。

## 定义

RRT-Connect 由 Kuffner 和 LaValle 于 2000 年提出，是 RRT 族中**工程实用性最强**的变体之一。核心思想是维护两棵 RRT 树——$T_a$（从起点生长）和 $T_b$（从目标生长）——交替扩展，并通过贪婪的 **Connect** 步骤加速两棵树的汇合。

标准 RRT 每次仅扩展**一个步长**（EXTEND），RRT-Connect 引入 **CONNECT**：从当前节点向其目标方向**重复扩展多个步长**，直到碰撞或到达。这一贪婪策略在空旷区域能一次跨越很长距离，在狭窄通道中也能连续试探穿透。

## 算法

```
RRT-Connect(q_start, q_goal, max_iter):
    T_a.init(q_start)
    T_b.init(q_goal)
    for i = 1 to max_iter:
        q_rand ← RandomSample()
        if EXTEND(T_a, q_rand) ≠ Trapped:       // T_a 向 q_rand 扩展一步
            if CONNECT(T_b, q_new_from_T_a) == Reached:   // T_b 贪婪朝向 T_a 的新节点
                return PATH(T_a, T_b)           // 两树相遇，合并路径
        SWAP(T_a, T_b)                          // 互换角色，对称探索
    return FAILURE

EXTEND(T, q_target):
    q_near ← NearestNode(T, q_target)
    q_new  ← Steer(q_near, q_target, Δ)
    if CollisionFree(q_near, q_new):
        T.add_node(q_new); T.add_edge(q_near, q_new)
        if q_new == q_target: return Reached
        else: return Advanced
    return Trapped

CONNECT(T, q_target):
    repeat:
        result ← EXTEND(T, q_target)
    until result ≠ Advanced
    return result    // Reached 或 Trapped
```

CONNECT 的关键在于：它在单次调用中循环 EXTEND，直到无法前进或到达目标——这相当于沿着直线方向"冲刺"，在开放空间中极快，在窄通道中也能做多步试探。

## 与 RRT 的性能对比

| 维度 | RRT | RRT-Connect |
|------|-----|------------|
| 树的数量 | 1 | 2（双向） |
| 每步扩展 | 固定 1 个步长 | CONNECT 连续多步 |
| 窄通道探索 | 慢（每个步长后需轮空） | 快（连续试探穿透） |
| 采样利用率 | 低 | 高（两树各自探索互补空间） |
| 路径质量 | 一般 | 一般（不计代价优化，与 RRT* 互补） |
| 实现复杂度 | 低 | 中 |

> 注意：RRT-Connect 追求的是**找到解的速度**而非**解的质量**。与 [[RRT*]] 互补——前者负责快速求解，后者负责优化质量。实际工程常先用 RRT-Connect 快速获取可行解，再用路径简化/平滑后处理。

## 双向搜索的启发式

RRT-Connect 双向策略的隐含启发式：一棵树的随机探索覆盖起始区域，另一棵树覆盖目标区域，两树各自探索的空间**对称互补**。当环境存在对称瓶颈（如门框）时，两树从两侧同时朝向窄通道生长，比单树从一侧硬穿效率高得多。

## 应用场景

- 高自由度机械臂避障快速求解（OMPL 中默认规划器之一）
- 动态环境中的在线重规划（需要毫秒级求解）
- 狭窄/复杂三维空间中的管线布局搜索
- 人形机器人全身运动规划

## 链接网络

前置：[[RRT]]、[[配置空间概念]]、[[碰撞检测]]
深入：[[RRT*]]、[[双向搜索策略]]、[[路径平滑与简化]]
同类：[[RRT]]、[[RRT*]]、[[PRM]]
应用于：[[OMPL运动规划库]]、[[高自由度机械臂避障]]
但见：[[运动规划跨域对比#RRT-Connect vs 其他RRT变体]]

## 来源标注

- Kuffner, J. J., & LaValle, S. M. (2000). RRT-Connect: An efficient approach to single-query path planning. *Proc. IEEE ICRA*, 995–1001.
- LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press. Ch. 14.
