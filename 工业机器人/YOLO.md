---
title: YOLO
tags: [工业机器人, 计算机视觉, 目标检测, 深度学习, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [You Only Look Once, YOLO检测器, 单阶段检测]
---

# YOLO

> 单阶段实时目标检测算法——将检测建模为回归问题，输入图像一次前向传播直接输出边界框坐标+类别概率。Redmon et al. 2016 提出，已成为实时视觉感知的标准工具。

## 定义

YOLO（You Only Look Once）由 Joseph Redmon 等人于 2016 年提出，核心创新在于**将目标检测重新定义为一个端到端回归问题**，摒弃两阶段检测器（如 R-CNN 系列）的"区域提议→分类"流水线。

### 基本流程

1. **网格划分**：将输入图像划分为 $S \times S$ 网格
2. **每格预测**：每个网格预测 $B$ 个边界框，每个框含 5 个参数 $(x, y, w, h, \text{confidence})$
3. **类别概率**：每格同时输出 $C$ 个类别条件概率 $\Pr(\text{class}_i \mid \text{object})$
4. **统一输出**：最终输出张量尺寸 $S \times S \times (5B + C)$，一次性完成检测与分类

置信度定义：

$$\text{confidence} = \Pr(\text{object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}$$

测试时将类别条件概率与框置信度相乘，得到每个框的类特定置信分：

$$\Pr(\text{class}_i) \times \text{IoU}_{\text{pred}}^{\text{truth}}$$

## 版本演化

| 版本 | 年份 | 核心改进 | 特点 |
|------|------|---------|------|
| **YOLOv1** | 2016 | 统一检测框架，端到端回归 | 快但定位粗糙，小目标差 |
| **YOLOv2** | 2017 | 引入 anchor box + 批量归一化 + 高分辨率分类器 | 速度精度双提升 |
| **YOLOv3** | 2018 | 多尺度特征金字塔（FPN）→ 3 个尺度预测 | 小目标检测大幅改善，Darknet-53 主干 |
| **YOLOv4** | 2020 | CSPDarknet53 + PANet + Mosaic 数据增强 | 精度优化，非 Redmon 维护 |
| **YOLOv5** | 2020 | PyTorch 实现，工程化友好 | 社区最广泛部署 |
| **YOLOv8** | 2023 | Anchor-free + 解耦头 + C2f 模块 | 统一检测/分割/姿态 |
| **YOLOv10** | 2024 | NMS-free 训练 + 轻量化设计 | 推理去除非极大值抑制，端到端部署 |

关键结构演变：YOLOv3 的**多尺度特征金字塔**（FPN）是分水岭——主干网络的不同层分别负责大/中/小目标，深层语义 + 浅层细节通过上采样拼接，显著提升多尺度目标的召回。

## 两阶段 vs 单阶段

| 维度 | 两阶段（Faster R-CNN） | 单阶段（YOLO） |
|------|----------------------|---------------|
| 流程 | RPN 区域提议 → RoI 分类回归 | **一次前向 → 直接回归** |
| 速度 | 慢（~5-10 FPS） | **快**（30-100+ FPS） |
| 精度 | 略高（同代） | 略低（但 v3 后差距大幅缩小） |
| 小目标 | 优（RoI 池化保留细节） | 弱（v1/v2）→ 改善（v3 FPN） |
| 部署 | 计算量大 | 轻量，适合嵌入式/边缘 |

> YOLO 的单阶段哲学：牺牲微小精度换取**数倍速度提升**，这对机器人实时感知至关重要。

## 损失函数

YOLO 的损失函数是多任务联合优化：

$$\mathcal{L} = \lambda_{\text{coord}} \sum \mathcal{L}_{\text{bbox}} + \lambda_{\text{obj}} \sum \mathcal{L}_{\text{obj}} + \lambda_{\text{cls}} \sum \mathcal{L}_{\text{class}}$$

- 边框损失：早期用 MSE（对尺度敏感），v3 后引入 IoU/GIoU/CIoU 损失
- 置信度损失：二值交叉熵（有目标/无目标）
- 分类损失：多类交叉熵

## 在机器人中的应用

- **料箱抓取视觉引导**：实时检测料箱中的工件位置与类别，为抓取规划提供目标框 → 结合 **[[6D位姿估计]]** 确定抓取姿态
- **AGV / AMR 障碍物检测**：车载摄像头实时检测行人、叉车、货架，帧率要求 30+ FPS，YOLO 是首选方案
- **视觉分拣**：传送带上高速识别与定位待分拣物品
- **人机协作安全**：检测人员进入协作空间并触发减速/停机

## 链接网络

前置：[[卷积神经网络]]、[[目标检测基础]]
深入：[[YOLOv3]]、[[YOLOv10]]、[[特征金字塔网络]]
同类：[[Faster R-CNN]]、[[SSD]]、[[DETR]]
应用于：[[机器人视觉引导]]、[[料箱抓取]]、[[AGV感知]]
但见：[[Faster R-CNN#两阶段 vs 单阶段]]

## 来源标注

- Redmon, J., Divvala, S., Girshick, R., & Farhadi, A. (2016). You only look once: Unified, real-time object detection. *Proc. CVPR*, 779–788.
- Redmon, J., & Farhadi, A. (2018). YOLOv3: An incremental improvement. *arXiv:1804.02767*.
- Wang, A., et al. (2024). YOLOv10: Real-time end-to-end object detection. *arXiv:2405.14458*.
