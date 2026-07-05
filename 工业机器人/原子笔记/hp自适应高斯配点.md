---
title: hp自适应高斯配点
tags: [工业机器人, 轨迹规划, 最优控制, 数值方法, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [hp-Adaptive Gaussian Quadrature Collocation, hp自适应配点法, GPOPS-II, hp自适应伪谱法]
---

# hp自适应高斯配点 (hp-Adaptive Gaussian Quadrature Collocation)

## 定义与核心思想

**hp自适应高斯配点**是一种求解最优控制问题的数值方法，由 Darby, Hager & Rao（2011）在 GPOPS-II 中系统实现。其核心策略是：在网格细化过程中，根据局部误差估计**自动决定**是细分网格（h-细化）还是提升该段插值多项式的阶次（p-细化），从而以最少的变量数达到指定精度。

$$h\text{-细化}: \quad N_{\text{segments}} \uparrow, \quad \Delta t_i \downarrow$$
$$p\text{-细化}: \quad \text{polynomial degree } d_i \uparrow$$

与固定阶次的 **[[直接配点法]]**（如 [[Hermite-Simpson配点法]]）或纯 p-法的 **[[伪谱法]]** 不同，hp自适应策略为每个网格段独立选择最优的 h/p 组合——光滑段用高阶多项式（p 优），非光滑段（如 Bang-bang 切换点）加网格密度（h 优）。

> **一句话概括**：轨迹光滑的地方用高阶多项式一笔带过，不光滑的地方密集切网格——把数值算力花在刀刃上。

## 自适应策略

### 误差估计

在每个网格段 $$[t_{k-1}, t_k]$$ 内，用中点积分误差作为局部误差指示器：

$$e_k = \max_j \left| x_j(t_{\text{mid}}) - \hat{x}_j(t_{\text{mid}}) \right|$$

其中 $$x_j$$ 为第 j 个状态在当前网格段的配点解，$$\hat{x}_j$$ 为加密网格（检验网格）的解。

### 决策规则

| 条件 | 决策 | 说明 |
|------|------|------|
| $$e_k > \tau$$ 且曲率 > 阈值 | h-细化 | 非光滑段，网格加密 |
| $$e_k > \tau$$ 且曲率 < 阈值 | p-细化 | 光滑段，提升多项式阶次 |
| $$e_k \leq \tau$$ | 保持 | 已达精度 |

其中 $$\tau$$ 为用户指定的网格容差。

### 与传统方法的效率对比

| 方法 | 网格适应能力 | 典型节点数（同精度） |
|------|:---:|:---:|
| 均匀网格 [[直接配点法]] | 无 | ~200-500 |
| 纯 p-法（[[伪谱法]]） | 全局自适应 | ~80-150 |
| **hp自适应高斯配点** | **局部双策略自适应** | **~30-80** |

## 在机器人轨迹规划中的应用

机器人轨迹规划中 hp 自适应配点的适用场景：

- **Bang-bang 时间最优控制**：控制量在边界间跳变的位置天然需要 h-细化
- **避障轨迹优化**：障碍物附近约束强烈 → h-细化；自由运动段 → p-细化
- **多阶段任务**：如"接近→抓取→提升→放置"，每个阶段独立 h/p 配置
- **在线重规划**：hp 自适应可在在线阶段仅对变化段重新求解

与 GPOPS-II（MATLAB）和 CasADi + IPOPT 等现代最优控制工具链的配合使该方法成为学术界求解复杂轨迹优化问题的首选工具。

## 原始出处

**中文（GB/T 7714）**：
[1] DARBY C L, HAGER W W, RAO A V. GPOPS-II: A MATLAB software for solving multiple-phase optimal control problems using hp-adaptive Gaussian quadrature collocation[J]. ACM Transactions on Mathematical Software, 2011, 37(2): 1-39.

**英文（APA / IEEE）**：
[1] Darby, C. L., Hager, W. W., & Rao, A. V. (2011). GPOPS-II: A MATLAB software for solving multiple-phase optimal control problems using hp-adaptive Gaussian quadrature collocation. *ACM Transactions on Mathematical Software*, *37*(2), 1–39.

> 注：前身理论：Darby, Hager & Rao (2011). An hp-adaptive pseudospectral method for solving optimal control problems. *Optimal Control Applications and Methods*, 32(4), 476-502.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属轨迹规划 / 最优控制子领域
- **平行**：[[直接配点法]]（固定阶次对照）、[[Hermite-Simpson配点法]]（具体配点格式）、[[伪谱法]]（全局 p-法对照）、[[庞特里亚金极小值原理]]（最优性理论基础）
- **向下**：[[多项式插值]]（配点的插值基础）、[[S形速度曲线]]（轨迹平滑对照）
- **应用**：[[正运动学]]（状态方程约束）、[[Lagrange法]]（动力学约束嵌入）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 32 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
