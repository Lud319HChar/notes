---
tags: [深度学习, VGG, 迁移学习, 从零实现, 对比]
created: 2026-05-29
---

# VGG16从零实现 vs 迁移学习对比

基于 `CHARP9/model.py`（从零实现）和 `CHARP9/VF_VGG16_PRO/model.py`（迁移学习）的代码对比。

---

## 从零实现 VGG（CHARP9/model.py）

### 特点

- 自己搭建完整的 VGG 网络结构
- 使用 Xavier 初始化权重
- 需要大量数据和长时间训练

### 网络构建方式

```python
# 用配置字典动态构建卷积层
cfgs = {
    'vgg16': [64, 64, 'M', 128, 128, 'M', 256, 256, 256, 'M', ...]
}

def make_features(cfg):
    layers = []
    in_channels = 3
    for v in cfg:
        if v == "M":
            layers += [nn.MaxPool2d(kernel_size=2, stride=2)]
        else:
            conv2d = nn.Conv2d(in_channels, v, kernel_size=3, padding=1)
            layers += [conv2d, nn.ReLU(True)]
            in_channels = v
    return nn.Sequential(*layers)
```

### 适用场景

- 学习 VGG 网络结构原理
- 数据集很大（>10万张）
- 需要修改网络结构

---

## 迁移学习 VGG（CHARP9/VF_VGG16_PRO/model.py）

### 特点

- 加载 ImageNet 预训练权重
- 冻结特征提取层（features）
- 只训练/替换最后的分类层
- 数据需求小，训练快

### 网络构建方式

```python
import torchvision.models as models

model = models.vgg16(weights='DEFAULT')   # 加载预训练权重

# 冻结特征层
for param in model.features.parameters():
    param.requires_grad = False

# 替换分类头
model.classifier[6] = nn.Linear(4096, num_classes)
```

### 适用场景

- 数据量小（几百~几千张）
- 快速验证想法
- 实际工程项目

---

## 核心对比

| 维度 | 从零实现 | 迁移学习 |
|------|----------|----------|
| 数据需求 | 大（>10万） | 小（几百即可） |
| 训练时间 | 长（数小时~数天） | 短（几分钟~几十分钟） |
| 性能上限 | 更高（针对任务优化） | 略低（受预训练限制） |
| 代码复杂度 | 高（需自己搭网络） | 低（torchvision 直接调用） |
| 推荐场景 | 学术研究、竞赛 | 工程落地、快速原型 |

---

## 迁移学习的两种策略

### 策略一：冻结特征层（本代码采用）

```python
for param in model.features.parameters():
    param.requires_grad = False
# 只训练 classifier
optimizer = optim.Adam(model.classifier.parameters(), lr=1e-4)
```

→ 适合**数据量很小**的情况

### 策略二：微调整个网络（Fine-tuning）

```python
# 不冻结，全部参数参与训练
# 但使用很小的学习率
optimizer = optim.Adam(model.parameters(), lr=1e-5)
```

→ 适合**数据量中等**的情况

---

## 相关笔记
- [[VGG网络架构详解]]
- [[VGG训练参数调优：batchsize、lr、epoch]]
- [[深度学习训练全流程与常见困难]]