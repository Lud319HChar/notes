---
title: DenseFusion
tags: [工业机器人, 计算机视觉, 位姿估计, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [DenseFusion 6D, DenseFusion位姿估计]
---

# DenseFusion (6D Object Pose Estimation)

## 定义与核心思想

**DenseFusion** 是 Wang et al.（2019）提出的 6D 物体位姿估计方法。给定单帧 RGB-D 图像和目标物体的 3D 模型，输出物体在相机坐标系下的 6D 位姿——即旋转矩阵 $$R \in SO(3)$$ 和平移向量 $$t \in \mathbb{R}^3$$ 构成的齐次变换矩阵：

$$T_{cam}^{obj} = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix} \in SE(3)$$

其核心创新在于**迭代稠密融合**：不是简单地拼接 RGB 和深度特征再预测全局位姿，而是为每个像素独立预测位姿后再做置信度加权融合——这使得遮挡场景下的位姿估计精度大幅提升。

> **一句话概括**：给每个像素各自猜一下物体位姿，再按可信度投票出最终结果——即使物体被遮住大半也能猜对。

## 关键机制

### 两阶段架构

**阶段一：异构特征提取与逐像素融合**
- RGB 分支：CNN（如 PSPNet）提取颜色纹理特征
- Depth 分支：PointNet 架构从点云提取几何特征
- 逐像素融合：在 embedding 空间中对齐 RGB 和几何特征，而非简单拼接

**阶段二：迭代位姿优化**
- 初始位姿由融合特征经全连接层回归
- 迭代精炼网络（Iterative Refinement Network）：每次迭代将当前位姿渲染的 3D 点云作为额外输入，输出位姿残差 $$\Delta R, \Delta t$$
- 损失函数：对每个密集像素计算 $$\mathcal{L}_i = \frac{1}{M}\sum_j \|(R x_j + t) - (\hat{R}_i x_j + \hat{t}_i)\|$$，其中 $$x_j$$ 为物体模型的 3D 点

### 与经典方法对比

| 方法 | 融合方式 | 遮挡鲁棒性 |
|------|---------|:---:|
| PoseCNN | 全局池化后融合 | 中 |
| DenseFusion | 像素级稠密融合 + 投票 | 高 |

## 原始出处

**中文（GB/T 7714）**：
[1] WANG C, XU D, ZHU Y, et al. DenseFusion: 6D object pose estimation by iterative dense fusion[C]//Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). Long Beach: IEEE, 2019: 3343-3352.

**英文（APA / IEEE）**：
[1] Wang, C., Xu, D., Zhu, Y., Martín-Martín, R., Lu, C., Fei-Fei, L., & Savarese, S. (2019). DenseFusion: 6D object pose estimation by iterative dense fusion. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 3343–3352). IEEE.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属视觉感知 / AI 子领域
- **平行**：[[RT-2]]（下游动作生成）、[[sim-to-real迁移]]（仿真训练 → 真实部署）
- **向下**：[[正运动学]]（相机→机器人基座标系变换）、[[逆运动学]]（位姿→关节角）
- **应用**：[[TAMP]]（抓取位姿输入）、[[Delta机器人]]（高速分拣视觉前端）、[[碰撞检测]]（抓取路径安全）
- **交叉**：[[旋量理论与POE]]（SE(3) 流形上的优化）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 25 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
