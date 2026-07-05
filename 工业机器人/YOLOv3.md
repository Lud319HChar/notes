---
title: YOLOv3
tags: [工业机器人, 计算机视觉, 目标检测, YOLO系列, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [YOLO v3, YOLOv3目标检测, Darknet-53]
---

# YOLOv3（YOLO 系列关键升级版本）

> Redmon & Farhadi 2018。YOLO 系列从 v2 到 v3 的关键升级。三大创新：Darknet-53 残差主干网（精度接近 ResNet-152 但快 2×）；三尺度 FPN 预测（13×13 / 26×26 / 52×52，大尺度检测小物体）；独立逻辑回归替代 softmax 实现多标签分类。在机器人视觉中平衡精度与实时性。

## 定义

YOLOv3 是 YOLO（You Only Look Once）目标检测系列的第三代版本，由 Joseph Redmon 和 Ali Farhadi 于 2018 年提出。它在保留 YOLOv2 单阶段检测实时性优势的基础上，借鉴当时目标检测领域的最佳实践（残差网络、特征金字塔、多尺度预测），将精度推到接近两阶段检测器的水平。

## 三大创新

### 1. Darknet-53 主干网络

YOLOv3 自研的 Darknet-53 主干网络，融合残差连接设计：

| 层类型 | 数量 | 说明 |
|--------|:---:|------|
| 卷积层 (3×3 / 1×1) | 53 | 交替 1×1-3×3-1×1 |
| 残差块 | 23 | 每个包含 1×1→3×3 两卷积 + 跳跃连接 |
| 总层数 | 106 | 含 shortcut route 层 |

**残差块结构**：

$$\mathbf{y} = \mathbf{x} + F(\mathbf{x}, \{\mathbf{W}_i\})$$

其中 $F$ 是两个卷积层的复合函数（无池化，纯卷积 + stride 下采样）。

**性能对比**：

| 网络 | Top-1 精度 | Top-5 精度 | 每秒操作数 (BFLOP/s) | FPS |
|------|:---:|:---:|:---:|:---:|
| Darknet-19 (v2) | 74.1 | 91.8 | 5.56 | 171 |
| ResNet-101 | 77.1 | 93.7 | 7.60 | 53 |
| ResNet-152 | 77.6 | 93.8 | 11.30 | 37 |
| **Darknet-53 (v3)** | **77.2** | **93.8** | **6.57** | **78** |

> Darknet-53 用 ResNet-152 级别的精度 + ResNet-101 级别的速度 → 机器人实时推理的最优平衡点。

### 2. 三尺度特征金字塔预测

借鉴 FPN 思想，在三个尺度上独立预测边界框：

| 尺度 | 特征图尺寸 | 感受野 | 擅长检测 |
|------|:---:|------|------|
| 尺度 1 | 13 × 13 | 大 | 大型物体（整车、设备） |
| 尺度 2 | 26 × 26 | 中等 | 中型物体（工具、料箱） |
| 尺度 3 | 52 × 52 | 小 | 小型物体（螺丝、芯片） |

上采样路径：13×13 → 上采样 2× → 与 26×26 层拼接（route）→ 再次上采样 → 与 52×52 层拼接。拼接操作将深层语义和浅层空间细节融合——这是检测**小物体**能力提升的关键。

每个尺度的每个网格预测 3 个 anchor box，共 9 个 anchor（由 k-means 聚类 COCO 数据集的边界框尺寸得到）。

### 3. 独立逻辑回归 → 多标签分类

YOLOv3 将 softmax 分类器替换为**每个类别独立逻辑回归**（sigmoid）：

$$P(\text{class}_c \,|\, \text{object}) = \sigma(\mathbf{w}_c^{\mathsf{T}} \mathbf{x} + b_c) = \frac{1}{1 + e^{-(\mathbf{w}_c^{\mathsf{T}}\mathbf{x} + b_c)}}$$

**为什么**：softmax 假设各类互斥（一个框只能是一个类），但现实中的标签可能是"女性"和"人"同时存在（COCO 数据集存在层级标签）。独立 sigmoid 支持**多标签**（如一个框同时标记为"汽车"和"车辆"）。

**边界框预测**沿用 YOLOv2 的锚框偏移机制：

$$b_x = \sigma(t_x) + c_x, \quad b_y = \sigma(t_y) + c_y$$
$$b_w = p_w e^{t_w}, \quad b_h = p_h e^{t_h}$$

## 在机器人中的应用

| 场景 | 需求 | YOLOv3 优势 |
|------|------|------------|
| **AGV 障碍物检测** | 实时（≥30 FPS）+ 多类别 | 78 FPS + 80 类 COCO 预训练 |
| **分拣线上零件分类** | 小零件 + 多类别 | 52×52 小尺度专门捕捉小物体 |
| **人机协作安全区** | 低延迟 + 人体检测 | 端到端单阶段，延迟 < 35 ms |

## YOLOv3 在系列中的定位

| 版本 | 年份 | 核心贡献 | 在 [[YOLO]] 笔记中的位置 |
|------|------|---------|:--:|
| YOLOv1 | 2016 | 单阶段统一检测 | 起源 |
| YOLOv2 | 2017 | anchor + batch norm + 高分辨率训练 | 精细化 |
| **YOLOv3** | **2018** | **Darknet-53 + FPN 多尺度 + 多标签** | **深度化** |
| YOLOv4 | 2020 | CSPDarknet + PANet + Mosaic 数据增强 | 集成化 |
| YOLOv5 | 2020 | PyTorch 工程化 + 多尺寸部署 | 工程化 |
| YOLOv8 | 2023 | C2f 模块 + 无锚框 + 解耦头 | 现代化 |

## 链接网络

前置：[[YOLO]]、[[卷积神经网络]]、[[Darknet]]
深入：[[FPN特征金字塔]]、[[残差网络]]、[[YOLOv10]]
同类：[[Mask R-CNN]]、[[语义分割]]、[[Faster R-CNN]]
应用于：[[AGV视觉感知]]、[[分拣机器人视觉]]、[[人机协作安全]]
但见：[[Mask R-CNN#两阶段 vs 单阶段检测的精度-速度权衡]]

## 来源标注

- Redmon, J., & Farhadi, A. (2018). YOLOv3: An incremental improvement. *arXiv preprint arXiv:1804.02767*.
- Redmon, J., & Farhadi, A. (2017). YOLO9000: Better, faster, stronger. *Proc. IEEE CVPR*, 7263–7271.
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep residual learning for image recognition. *Proc. IEEE CVPR*, 770–778.
