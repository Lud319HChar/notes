---
title: Mask R-CNN
tags: [工业机器人, 计算机视觉, 实例分割, 感知, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [Mask RCNN, 掩膜区域卷积神经网络, 实例分割]
---

# Mask R-CNN（实例分割架构）

> Faster R-CNN + 平行掩膜分支 = 像素级实例分割。He et al. 2017 ICCV。核心贡献：RoIAlign 保留空间精度 + 分类/回归/掩膜三头并行输出。在机器人中用于无序料箱分拣——区分重叠的同类别零件个体。

## 定义

Mask R-CNN 是实例分割（Instance Segmentation）的里程碑架构，由何恺明等于 2017 年在 ICCV 发表。它在 [[Faster R-CNN]] 的两阶段检测框架上增加了一个并行的**全卷积掩膜预测分支**，将目标检测扩展为同时输出边界框和逐像素二值掩膜。

## 架构流程

```
输入图像 → Backbone(ResNet+FPN) → RPN → RoIAlign → ┬→ 分类头
                                                      ├→ 边界框回归头
                                                      └→ 掩膜预测头 (FCN)
```

### 1. Backbone + FPN（特征金字塔网络）

ResNet（通常 ResNet-50/101）提取多尺度特征图，FPN 从上至下融合深层语义和浅层空间信息，输出 $\{P_2, P_3, P_4, P_5\}$ 多层特征。每个 RoI 根据其尺度自动分配到最合适的 FPN 层：

$$k = \lfloor k_0 + \log_2(\sqrt{wh} / 224) \rfloor$$

### 2. RPN（区域提议网络）

与 Faster R-CNN 相同——在特征图上滑动 anchor，输出前景/背景二分类 + 边界框偏移回归，经 NMS 筛选得到候选区域（RoI）。

### 3. RoIAlign — 核心创新

**关键改进**：将 Faster R-CNN 的 RoIPool 替换为 RoIAlign。

- RoIPool 的两次量化取整（RoI 到 feature map → feature map 到固定尺寸 bin）造成空间错位，对检测框影响小，但对**像素级掩膜预测**致命
- RoIAlign 使用**双线性插值**计算每个采样点的精确特征值，取消所有量化步骤：

$$\text{采样点值} = \sum_{x,y} f(x,y) \cdot \max(0, 1-|x_s - x|) \cdot \max(0, 1-|y_s - y|)$$

效果：mask AP 提升约 3–5 个百分点（相比 RoIPool）。

### 4. 三头并行输出

| 头部 | 输出 | Loss |
|------|------|------|
| **分类** | $K+1$ 类 softmax（含背景） | 交叉熵 $L_{\text{cls}}$ |
| **边界框回归** | 每类 4 个偏移 $(t_x, t_y, t_w, t_h)$ | smooth L1 $L_{\text{box}}$ |
| **掩膜预测** | 每类 $28\times28$ 二值掩膜（sigmoid） | 逐像素二值交叉熵 $L_{\text{mask}}$ |

总损失：

$$L = L_{\text{cls}} + L_{\text{box}} + L_{\text{mask}}$$

> 掩膜分支输出 $K \times m \times m$（$K$ 个类各一张掩膜），推理时只取分类头预测类别对应的那张掩膜。使用 sigmoid + 逐像素二值交叉熵而非 softmax——**类间解耦掩膜**，避免了不同类掩膜之间的竞争。

## 实例分割 vs 语义分割

| 维度 | 语义分割 | 实例分割（Mask R-CNN） |
|------|---------|----------------------|
| 输出粒度 | 每个像素一个**类别**标签 | 每个像素一个**类别+个体**标签 |
| 同类别物体 | 无法区分（两个猫像素标记相同） | 区分个体（猫 A vs 猫 B 不同掩膜） |
| 架构范式 | 编码器-解码器（[[FCN]]/[[U-Net]]） | 检测+分割两阶段 |
| 典型模型 | [[DeepLab]], [[FCN]] | Mask R-CNN, [[YOLACT]], [[SOLO]] |

参见 [[语义分割]] 中"语义分割 vs 实例分割"的完整对比。

## 在机器人中的应用

### 无序料箱分拣（Bin Picking）

场景：料箱中多个同型号零件（螺栓、轴承）随意堆叠。需求：

- **语义分割**只能回答"这是螺栓"（所有螺栓一个标签）→ 无法确定抓哪个
- **Mask R-CNN** 输出每个零件的独立掩膜 → 排序：选暴露面积最大、无遮挡的那个先抓

典型流程：

```
RGB-D 相机 → Mask R-CNN 实例分割 → 逐个掩膜 → 
掩膜区域深度图提取 → 抓取位姿规划（[[6D位姿估计]] or 2D 抓取点）
```

### 其他应用

- **人机协作安全**：分割人体/手部掩膜 → 实时监控人机距离
- **自动化装配**：分割装配体上的各零件 → 识别当前装配状态
- **缺陷检测**：分割产品表面的缺陷区域 → 量化缺陷面积和位置

## 链接网络

前置：[[Faster R-CNN]]、[[卷积神经网络]]、[[YOLO]]
深入：[[RoIAlign]]、[[FPN特征金字塔]]、[[FCN全卷积网络]]
同类：[[语义分割]]、[[YOLO]]、[[6D位姿估计]]
应用于：[[无序料箱分拣]]、[[Bin Picking]]、[[缺陷检测]]
但见：[[语义分割#实例分割 vs 语义分割]]

## 来源标注

- He, K., Gkioxari, G., Dollár, P., & Girshick, R. (2017). Mask R-CNN. *Proc. IEEE ICCV*, 2961–2969.
- Ren, S., He, K., Girshick, R., & Sun, J. (2015). Faster R-CNN: Towards real-time object detection with region proposal networks. *NeurIPS*, 91–99.
- Lin, T.-Y., et al. (2017). Feature pyramid networks for object detection. *Proc. IEEE CVPR*, 2117–2125.
