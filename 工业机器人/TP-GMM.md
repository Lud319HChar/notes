---
title: TP-GMM
tags: [工业机器人, 示教学习, 概率模型, 运动生成, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Task-Parameterized GMM, 任务参数化高斯混合模型, Task-Parameterized Gaussian Mixture Model]
---

# TP-GMM（任务参数化高斯混合模型）

> 示教学习的概率运动模型。核心创新：GMM 参数不再绑定世界坐标系，而是与多个**任务坐标系**关联——通过线性变换动态调节。单一模型泛化到不同物体位置，无需重新示教。Calinon 2016。

## 定义

任务参数化高斯混合模型（Task-Parameterized GMM, TP-GMM）是一种将运动技能编码为概率分布的学习方法。其与标准 GMM 的本质区别在于：每个高斯分量的均值和协方差不定义在固定的全局坐标系中，而是**参数化地依赖于一组任务坐标系**（如物体位置/姿态）。当目标物体位置变化时，模型自动将运动轨迹变换到新的任务场景。

## 核心思想

### 标准 GMM 的限制

标准 GMM 直接对示教轨迹点在世界坐标系 $[x, y, z]^{\mathsf{T}}$ 建模：

$$p(\boldsymbol{\xi}) = \sum_{k=1}^{K} \pi_k \, \mathcal{N}(\boldsymbol{\xi} \,|\, \boldsymbol{\mu}_k, \boldsymbol{\Sigma}_k)$$

当目标物体从位置 A 移到位置 B，模型失效——需要重新采集所有示教数据。

### TP-GMM 的框架

为任务定义 $P$ 个坐标系（frame），每个坐标系由一个仿射变换 $(\mathbf{b}_j, \mathbf{A}_j)$ 描述：

$$\mathbf{b}_j: \text{原点位置} \quad \mathbf{A}_j: \text{旋转矩阵（基向量）}$$

**示教阶段**：每个示教轨迹 $\boldsymbol{\xi}_t$ → 观测到该时刻的 $P$ 个坐标系 → 将轨迹点转换到每个坐标系视角：

$$\boldsymbol{\xi}_t^{(j)} = \mathbf{A}_j^{-1} (\boldsymbol{\xi}_t - \mathbf{b}_j)$$

对 $P$ 个坐标系的转换数据联合建模——每个高斯分量 $k$ 对应 $P$ 组局部参数 $\{ \boldsymbol{\mu}_k^{(j)}, \boldsymbol{\Sigma}_k^{(j)} \}_{j=1}^{P}$，通过 EM 算法学习。

**推理阶段**：给定新的任务坐标系位置（物体移动后的新位置），混合各坐标系视角计算全局 GMM。第 $k$ 个高斯分量的全局均值和协方差通过**高斯乘积**融合各坐标系：

$$\mathcal{N}(\boldsymbol{\xi} \,|\, \hat{\boldsymbol{\mu}}_k, \hat{\boldsymbol{\Sigma}}_k) \propto \prod_{j=1}^{P} \mathcal{N}\left( \mathbf{A}_j \boldsymbol{\xi} + \mathbf{b}_j \,|\, \boldsymbol{\mu}_k^{(j)}, \boldsymbol{\Sigma}_k^{(j)} \right)$$

**封闭解**：

$$\hat{\boldsymbol{\Sigma}}_k = \left( \sum_{j=1}^{P} \mathbf{A}_j^{\mathsf{T}} \left[ \boldsymbol{\Sigma}_k^{(j)} \right]^{-1} \mathbf{A}_j \right)^{-1}$$

$$\hat{\boldsymbol{\mu}}_k = \hat{\boldsymbol{\Sigma}}_k \sum_{j=1}^{P} \mathbf{A}_j^{\mathsf{T}} \left[ \boldsymbol{\Sigma}_k^{(j)} \right]^{-1} \left( \boldsymbol{\mu}_k^{(j)} - \mathbf{b}_j \right)$$

## 典型坐标系设置

| 坐标系 | 附着对象 | 作用 |
|--------|---------|------|
| Frame 1 | 起始位置（抓取点） | 约束轨迹起点 |
| Frame 2 | 目标物体（放置点） | 约束轨迹终点 |
| Frame 3 | 障碍物 | 避障参考 |
| Frame 4 | 全局世界 | 兜底参考框架 |

**标准二坐标系场景**：起始点 frame + 目标点 frame。示教时记录两个 frame 的位姿；推理时物体位置变了，GMM 自动拉伸/旋转运动轨迹到新场景。

## 优势

| 维度 | 标准 GMM / [[DMP]] | TP-GMM |
|------|------------------|--------|
| 泛化到新物体位置 | 需要重新示教 | **自动适应** |
| 多坐标系融合 | 不支持 | 高斯乘积自然融合 |
| 不确定性量化 | GMM 有，DMP 无 | GMM 有 + **任务参数化** |
| 多示教合成 | DMP 需加权平均 | EM 自动学习 |

## 在机器人中的应用

- **物体搬运**：抓取位置不同 → 目标位置不同，TP-GMM 泛化到任意 start-goal 组合
- **装配操作**：工件在台面上位置随机，TP-GMM 以工件坐标系为 frame → 只示教一次
- **双臂协作**：以左手工具和右手工具为两个 frame，自动调整相对运动
- **HRI 人机交接**：以人手位置为 frame → 机器人自动调节递交运动

## 链接网络

前置：[[LfD]]、[[GMM]]、[[EM算法]]
深入：[[HSMM]]、[[DMP]]、[[概率运动基元]]
同类：[[DMP]]、[[ProMP]]、[[KMP]]
应用于：[[物体搬运技能泛化]]、[[装配示教泛化]]、[[人机交接]]
但见：[[DMP#DMP vs TP-GMM 泛化能力对比]]

## 来源标注

- Calinon, S. (2016). A tutorial on task-parameterized movement learning and retrieval. *Intelligent Service Robotics*, 9(1), 1–29.
- Calinon, S., Guenter, F., & Billard, A. (2007). On learning, representing, and generalizing a task in a humanoid robot. *IEEE Trans. SMC-B*, 37(2), 286–298.
