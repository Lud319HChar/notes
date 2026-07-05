---
tags: [深度学习, VGG, 网络架构, CNN]
created: 2026-05-29
---

# VGG网络架构详解

## VGG 是什么？

VGG 是牛津大学 Visual Geometry Group 在 2014 年提出的卷积神经网络架构，核心思想是 **"用连续的 3×3 小卷积核替代大卷积核"**，通过增加深度提升性能。

## VGG 家族（从代码中理解）

来自 `CHARP9/model.py` 的网络配置字典：

```python
cfgs = {
    'vgg11': [64, 'M', 128, 'M', 256, 256, 'M', 512, 512, 'M', 512, 512, 'M'],
    'vgg13': [64, 64, 'M', 128, 128, 'M', 256, 256, 'M', 512, 512, 'M', 512, 512, 'M'],
    'vgg16': [64, 64, 'M', 128, 128, 'M', 256, 256, 256, 'M', 512, 512, 512, 'M', 512, 512, 512, 'M'],
    'vgg19': [64, 64, 'M', 128, 128, 'M', 256, 256, 256, 256, 'M', 512, 512, 512, 512, 'M', 512, 512, 512, 512, 'M'],
}
```

解读规则：
- 数字（64、128、256、512）：该层卷积核数量
- `M`：MaxPooling（最大池化，2×2，stride=2）
- **所有卷积核都是 3×3，padding=1（保持尺寸不变）**

## VGG16 的结构拆解

```
输入: 224×224×3 图像

Block1: Conv3-64 → Conv3-64 → MaxPool     → 112×112×64
Block2: Conv3-128 → Conv3-128 → MaxPool    → 56×56×128
Block3: Conv3-256 → Conv3-256 → Conv3-256 → MaxPool → 28×28×256
Block4: Conv3-512 → Conv3-512 → Conv3-512 → MaxPool → 14×14×512
Block5: Conv3-512 → Conv3-512 → Conv3-512 → MaxPool → 7×7×512

Classifier:
  FC-4096 → ReLU → Dropout(0.5)
  FC-4096 → ReLU → Dropout(0.5)
  FC-N_classes
```

## 关键设计理念

1. **只用 3×3 卷积**：两个 3×3 卷积的感受野等价于一个 5×5 卷积，但参数量更少且有更多非线性变换
2. **池化逐步缩小**：每次 MaxPool 后尺寸减半，通道数翻倍
3. **全连接层做分类**：最后用 FC 层 + Softmax 输出类别概率

## 迁移学习策略

来自 `CHARP9/VF_VGG16_PRO/model.py`：

```python
# 加载 ImageNet 预训练权重
model = models.vgg16(weights='DEFAULT')

# 冻结特征提取层（不更新参数）
for param in model.features.parameters():
    param.requires_grad = False

# 替换最后的分类层适配自己的任务
model.classifier[6] = nn.Linear(in_features, num_classes)
```

**冻结策略的核心价值**：预训练的卷积层已经学会提取通用特征（边缘、纹理、形状），只需要训练最后的分类层即可适配新任务，大大减少训练时间和所需数据量。

---

## 相关笔记
- [[VGG训练参数调优：batchsize、lr、epoch]]
- [[深度学习训练全流程与常见困难]]
- [[VGG16从零实现 vs 迁移学习对比]]