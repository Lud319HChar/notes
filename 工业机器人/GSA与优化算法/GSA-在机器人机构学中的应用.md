---
tags: [工业机器人, GSA, 机构学, 题目一]
status: seed
created: 2026-06-17
---

# GSA 在机器人机构学中的应用

> 题目一「机器人机构学研究综述」的 GSA 相关文献
> 相关笔记：[[MOC-GSA引力搜索算法]] | [[GSA-算法原理与变体]] | [[协作计划-工业机器人学期论文]]

## 一、文献概览

| # | 文献 | 年份 | 方法 | 核心发现 |
|---|------|:---:|------|------|
| 1 | Panda et al. — Optimum Design of 3R Manipulator Using Hybrid PSOGSA | 2021 | PSO-GSA 混合算法 | 最大化 3R 机械手工作空间体积 |
| 2 | Sheik Masthan et al. — e3GSA for Solving Inverse Kinematics | 2023 | e3GSA 混合算法 | 6/8/12 连杆逆运动学求解，计算时间更少 |
| 3 | Ghosh et al. — GSA-Based Framework for IK of 7DOF Robot | 2021 | GSA + survival boost | 优于标准 GSA、CGSA、PSO、ABC、DE |

## 二、逐篇详解

### 2.1 PSOGSA 混合算法 — 3R 机械手最优设计

- **来源**：Panda S, Mishra D, Biswal BB. *Int. J. Mechanisms and Robotic Systems*, 2021, 5(1/2): 111-142
- **方法**：PSO-GSA 混合算法最大化 3R 机械手工作空间体积
- **贡献**：
  - 混合算法获得的工作空间体积优于已有结果
  - 在两个工业机械手上案例验证
  - CPU 时间显著缩短
- **可归入论文位置**：题目一 §1.3（并联机器人机构设计与性能评价）或 §1.4（新型机器人机构与前沿方向）

### 2.2 e3GSA — n 连杆冗余机械手逆运动学

- **来源**：Sheik Masthan SAR, Kanagaraj G, Yu VF. *J. Computational Design and Engineering*, 2023, 10(5): 2019-2035
- **DOI**：`10.1093/jcde/qwad087`
- **期刊等级**：SCI, IF≈4.8，Scopus/WoS 收录
- **方法特点**：
  - 适应度函数含位置误差 + 方向误差 + 碰撞检测项
  - 6/8/12 连杆仿真验证，6 连杆实验验证
- **贡献**：收敛更快、计算时间更少，优于传统数值方法（Newton-Raphson）

### 2.3 GSA 框架 — 7DOF 机械手逆运动学

- **来源**：Ghosh A, Ray AK, Singh O. *Int. J. Modelling, Identification and Control*, 2021, 39(2): 159-171
- **方法**：GSA 改进框架 + **survival boost** 机制避免 early trap
- **对标**：优于标准 GSA、CGSA、PSO、ABC、DE 等主流算法
- **意义**：展示了 GSA 在高自由度（7DOF）机构中的可行性

## 三、写入论文的要点

1. GSA 在运动学逆解中展现出比传统数值方法（Newton-Raphson）更好的全局搜索能力
2. 混合 PSO-GSA 在机构最优设计中平衡了探索（exploration）与开发（exploitation）能力
3. e3GSA 的三合一适应度函数（位置+方向+碰撞）为逆运动学问题提供了一种统一求解框架
4. survival boost 机制有效解决了标准 GSA 的早熟收敛问题

## 四、研究缺口

- GSA 在**动力学参数辨识**中的应用文献稀缺
- GSA 在**并联机构**（vs 串联机械手）中的应用几乎空白
- GSA 在**工作空间分析**中的应用仅 PSOGSA 一篇，缺乏系统性对比
