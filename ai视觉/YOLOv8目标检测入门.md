---
tags: [深度学习, YOLO, 目标检测, 训练参数]
created: 2026-05-29
---

# YOLOv8目标检测入门

基于 `CHARP10/train.py` 和 `CHARP10/data.yaml` 的代码。

## YOLO 的基本思想

YOLO（You Only Look Once）将目标检测视为**回归问题**，一次性预测边界框和类别，速度极快。

---

## 训练流程

### 1. 数据集配置

来自 `CHARP10/data.yaml`：

```yaml
path: D:\PythonFile\chapter10\my_dataset
train: images/train
val: images/val
nc: 2                # 类别数
names: ['FFR_31MRD', 'ZHIJIA']   # 类别名称列表
```

### 2. 训练代码

```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')   # n=nano，最小版本

model.train(
    data='data.yaml',
    epochs=50,              # 训练轮数
    imgsz=640,              # 输入图像尺寸
    batch=2,                # batch size
    device='cpu',           # 训练设备
    resume=False
)
```

---

## YOLOv8 的关键训练参数

来自 `CHARP10/runs/detect/train/args.yaml` 的完整参数：

| 参数 | 默认值 | 含义 |
|------|--------|------|
| `lr0` | 0.01 | 初始学习率 |
| `momentum` | 0.937 | SGD 动量 |
| `weight_decay` | 0.0005 | L2 正则化 |
| `warmup_epochs` | 3.0 | 预热轮数（lr 从 0 线性增长到 lr0） |
| `warmup_momentum` | 0.8 | 预热期动量 |
| `hsv_h/s/v` | 0.015/0.7/0.4 | HSV 颜色空间数据增强 |
| `translate` | 0.1 | 平移数据增强 |
| `scale` | 0.5 | 缩放数据增强 |
| `fliplr` | 0.5 | 水平翻转概率 |
| `mosaic` | 1.0 | Mosaic 数据增强（4张图拼接为1张） |
| `mixup` | 0.0 | MixUp 数据增强 |
| `patience` | 100 | Early Stopping 耐心值 |

---

## YOLOv8 模型版本

| 版本 | 参数量 | 速度 | 精度 |
|------|--------|------|------|
| yolov8n (nano) | 3.2M | 最快 | 最低 |
| yolov8s (small) | 11.2M | 快 | 中 |
| yolov8m (medium) | 25.9M | 中 | 中高 |
| yolov8l (large) | 43.7M | 慢 | 高 |
| yolov8x (x-large) | 68.2M | 最慢 | 最高 |

---

## YOLO 训练 trick

1. **batch=2 且 device='cpu'**：这是实验性/学习性设置，实际训练应在 GPU 上用更大 batch
2. **预训练权重**：`yolov8n.pt` 包含在 COCO 数据集上的预训练权重
3. **数据增强**：YOLO 内置了大量增强策略，默认开启
4. **自动缓存**：首次训练会扫描并缓存数据集，之后训练速度更快

---

## 相关笔记
- [[VGG训练参数调优：batchsize、lr、epoch]]
- [[深度学习训练全流程与常见困难]]