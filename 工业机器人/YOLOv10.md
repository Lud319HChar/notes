---
title: YOLOv10
tags: [工业机器人, 计算机视觉, 目标检测, YOLO系列, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [YOLO v10, YOLOv10目标检测]
---

# YOLOv10（YOLO 系列最新轻量版）

> Wang et al. 2024（清华）。YOLO 系列最新一代，以端到端无 NMS 部署和效率-精度协同设计为核心。六种尺度覆盖边缘到服务器。在 AGV/AMR 边缘端目标检测中实用性强。

## 定义

YOLOv10 是 YOLO 系列于 2024 年发布的最新版本，由清华大学团队提出。其设计哲学从"仅追精度"转向**精度-效率协同优化**，并首次在 YOLO 系列中实现**无需 NMS 后处理**的端到端部署——这对机器人边缘设备（Jetson/嵌入式 ARM）的实时推理尤为重要。

## 关键创新

### 1. 一致双重分配策略（Consistent Dual Assignments）

**问题**：传统 YOLO（v3–v8）训练阶段使用一对多（one-to-many）标签分配（一个 GT 框分配给多个 anchor/预测），但推理阶段使用一对一（端到端）预测——**训练-推理不一致**导致需要 NMS 消除冗余框。

**YOLOv10 方案**：双头训练策略

| 头部 | 标签分配 | 作用 |
|------|---------|------|
| **一对多头** | 一个 GT → 多个预测 | 提供丰富的监督信号，保证训练收敛 |
| **一对一** | 一个 GT → 一个最佳匹配预测 | 推理时直接使用，无需 NMS |

**训练时**：两个头同时训练，共享 backbone 和 neck

**推理时**：只使用一对一头的输出 → 每个物体恰好一个预测框 → **消除 NMS 延迟**

> 对 AGV 上的 Jetson Orin（30W 功耗限制），省掉 NMS 可节省 2–5 ms / 帧——在 30 FPS 流中意味着 15% 的总推理时间。

### 2. 效率-精度驱动模型设计

YOLOv10 在 architecture 层面系统优化效率瓶颈：

| 组件 | 传统方案 | YOLOv10 改进 | 效果 |
|------|---------|-------------|------|
| 主干卷积 | 标准 3×3 卷积 | **大核深度可分离卷积** (7×7) | 扩大感受野 + 减少计算量 |
| 注意力 | SE/CBAM 通道注意力 | **偏置自注意** (Positional Self-Attention) | 轻量全局建模 |
| Neck | PANet FPN | **紧凑倒置残差** + 逐点卷积 | 减少 neck 的 FLOPs |
| 分类头 | FC 全连接 | **轻量分类** (group conv) | 减少分类分支参数 |

### 3. 六种尺度全覆盖

| 变体 | 参数量 | FLOPs | COCO mAP | 适用场景 |
|------|:---:|:---:|:---:|------|
| **YOLOv10-N** (Nano) | 2.3M | 6.7G | 38.5 | MCU/超低功耗边缘 |
| **YOLOv10-S** (Small) | 7.2M | 21.6G | 46.3 | Jetson Nano/树莓派 5 |
| **YOLOv10-M** (Medium) | 15.4M | 59.1G | 51.1 | Jetson Orin NX/AGV 车载 |
| **YOLOv10-B** (Balanced) | 20.4M | 92.0G | 52.5 | 工业 IPC |
| **YOLOv10-L** (Large) | 25.4M | 120.3G | 53.2 | 服务器 GPU |
| **YOLOv10-X** (X-Large) | 29.5M | 160.4G | 54.4 | 云端高精度 |

## 对机器人部署的意义

| 特性 | 机器人场景受益 |
|------|-------------|
| **无 NMS** | 推理时延确定（无动态框数波动），实时控制友好 |
| **N/S 轻量版** | 可跑在 AGV 车载 Jetson 上，带宽 < 10W |
| **FPN 保留多尺度** | AGV 需同时检测近处障碍（大）和远处货架（小） |
| **端到端导出** | TensorRT / ONNX 一键量化部署，无需后处理插件 |

## YOLOv8 → YOLOv10 演进

| 维度 | YOLOv8 | YOLOv10 |
|------|--------|---------|
| 标签分配 | 一对一 + NMS 后处理 | **一对一直接推理，无需 NMS** |
| 主干网络 | CSPDarknet + C2f | 大核深度卷积 + PSA 注意力 |
| 模型设计理念 | 工程优化（PyTorch 易用） | **效率-精度协同设计** |
| 边缘部署友好度 | 一般（仍需 NMS） | **优秀（端到端单次前向）** |

## 链接网络

前置：[[YOLO]]、[[YOLOv3]]、[[卷积神经网络]]
深入：[[NMS非极大值抑制]]、[[深度可分离卷积]]、[[TensorRT部署]]
同类：[[YOLOv3]]、[[RT-DETR]]、[[EfficientDet]]
应用于：[[AGV视觉感知]]、[[边缘端目标检测]]、[[移动机器人实时感知]]
但见：[[Mask R-CNN#两阶段检测的精度优先 vs 单阶段的实时部署]]

## 来源标注

- Wang, A., Chen, H., Liu, L., et al. (2024). YOLOv10: Real-time end-to-end object detection. *arXiv preprint arXiv:2405.14458*.
- Glenn Jocher et al. (2023). ultralytics/yolov8. GitHub repository.
- Terven, J., & Cordova-Esparza, D. (2023). A comprehensive review of YOLO architectures in computer vision: From YOLOv1 to YOLOv8 and YOLO-NAS. *Machine Learning and Knowledge Extraction*, 5(4), 1680–1716.
