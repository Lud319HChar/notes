---
tags: [工业机器人, GSA, 引力搜索算法, 群智能优化, MOC]
status: seed
created: 2026-06-17
---

# MOC：GSA 引力搜索算法

> Gravitational Search Algorithm — 基于牛顿万有引力定律的群智能优化算法
> 此笔记为 GSA 在工业机器人学期论文中的知识导航入口。

## 一、GSA 算法概述

GSA（Gravitational Search Algorithm）由 **Rashedi, Nezamabadi-pour & Saryazdi** 于 2009 年在 *Information Sciences* 上发表（DOI: `10.1016/j.ins.2009.03.004`，引用量 6,622+），属于物理学启发的群智能优化算法（Physics-based Metaheuristic）。核心思想：每个搜索代理视为有质量的物体，通过万有引力交互实现全局寻优。

## 二、核心综述文献

| 文献 | 年份 | 期刊/会议 | 定位 |
|------|:---:|------|------|
| Rashedi et al. — GSA: A Gravitational Search Algorithm | 2009 | Information Sciences | 奠基论文 |
| Rashedi et al. — A Comprehensive Survey on GSA | 2018 | Swarm and Evolutionary Computation | **最权威综述** |
| Mittal et al. — GSA: Comprehensive Analysis of Recent Variants | 2021 | Multimedia Tools and Applications | 10种变体对比 |
| Salgotra et al. — Contemporary Systematic Review on MH Algorithms | 2023 | Archives of Comp. Methods in Eng. | 元启发式全景 |

## 三、在三个题目中的定位

| 题目 | 关联度 | GSA 角色 |
|------|:---:|------|
| [[协作计划-工业机器人学期论文\|题目一：机构学]] | ★★★ | 逆运动学求解（e3GSA）、工作空间优化（PSOGSA）、7DOF框架 |
| [[协作计划-工业机器人学期论文\|题目二：发展现状与趋势]] | ★★ | AI+机器人技术栈中智能优化方法的典型案例 |
| [[协作计划-工业机器人学期论文\|题目三：轨迹规划]] | ★★★★★ | **核心阵地**：MGSA/IGSA/PBGSA 在时间-能量最优轨迹规划中的应用 |

## 四、子笔记索引

- [[GSA-算法原理与变体]] — 原始算法、BGSA/MGSA/QGSA/CGSA 变体、改进方向
- [[GSA-在机器人轨迹规划中的应用]] — 题目三核心文献：MGSA Delta、IGSA六轴、PBGSA路径规划
- [[GSA-在机器人机构学中的应用]] — 题目一文献：PSOGSA 3R、e3GSA逆运动学、7DOF框架
- [[ResearchRabbit论文评估-8篇]] — ResearchRabbit 检索的 8 篇新论文评估

## 五、研究分支全景

```
GSA 原始算法 (Rashedi, 2009)
├── 变体方向: BGSA / MGSA / QGSA / CGSA
├── 改进方向: 参数自适应 / 混合策略(PSO-GSA, DE-GSA) / 黑洞操作 / 邻域拓扑
└── 应用领域: 机器人学 / 电力系统 / 图像处理 / 结构工程
```
