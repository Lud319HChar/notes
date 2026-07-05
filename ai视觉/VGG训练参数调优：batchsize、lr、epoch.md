---
tags: [深度学习, 训练参数, batchsize, lr, epoch, VGG]
created: 2026-05-29
---

# VGG训练参数调优：batchsize、lr、epoch

## 三个核心参数分别控制什么？

### Batch Size（批大小）

**含义**：每次参数更新时，一次性喂给模型多少张图片。

| batch_size | 优点 | 缺点 |
|------------|------|------|
| 小（2~16） | 泛化好，内存占用小 | 梯度噪声大，收敛慢 |
| 中（32~64） | 平衡 | 平衡 |
| 大（128+） | 梯度稳定，GPU 利用率高 | 显存压力大，泛化可能变差 |

**代码中的设置**（来自 `CHARP9/VF_VGG16_PRO/train.py`）：
```python
batch_size = 16   # 小数据集建议 8~32
```

**经验法则**：
- GPU 显存 8GB → batch_size ≤ 32
- GPU 显存 16GB → batch_size ≤ 64
- 如果显存不够，用梯度累积（gradient accumulation）模拟大 batch

---

### Learning Rate（学习率，lr）

**含义**：每次参数更新的步长。

| lr | 效果 |
|----|------|
| 太大（>0.01） | 震荡不收敛，loss 爆炸 |
| 合适（1e-5 ~ 1e-3） | 稳定收敛 |
| 太小（<1e-6） | 收敛极慢，可能卡在局部最优 |

**代码中的设置**：
```python
learning_rate = 0.0001   # 1e-4，迁移学习常用
```

**不同场景的 lr 建议**：
| 场景 | 建议 lr |
|------|----------|
| 从零训练 VGG | 1e-3 ~ 1e-2 |
| 迁移学习（只训练分类头） | 1e-4 ~ 1e-3 |
| 微调全部层 | 1e-5 ~ 1e-4 |

**学习率调度器**（进阶）：
```python
from torch.optim import lr_scheduler
scheduler = lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)
# 每 5 个 epoch，lr 乘以 0.1
```

---

### Epoch（训练轮数）

**含义**：整个训练集被完整过一遍，算 1 个 epoch。

**代码中的设置**：
```python
epochs = 10   # 迁移学习通常 10~30 足够
```

**如何判断需要多少 epoch？**
- 观察 **train loss** 和 **val accuracy** 的变化曲线
- 如果 val accuracy 连续 5~10 个 epoch 不提升 → 可以提前停止（Early Stopping）

**Early Stopping 实现**：
```python
best_acc = 0.0
patience = 5
counter = 0

for epoch in range(epochs):
    # ... 训练代码 ...
    val_acc = evaluate(val_loader)
    
    if val_acc > best_acc:
        best_acc = val_acc
        counter = 0
        torch.save(model.state_dict(), 'best.pth')
    else:
        counter += 1
    
    if counter >= patience:
        print("Early stopping!")
        break
```

---

## 完整训练参数配置建议

```python
# 迁移学习（冻结特征层）
batch_size = 16
learning_rate = 1e-4
epochs = 10~30

# 从零训练
batch_size = 32
learning_rate = 1e-3
epochs = 50~100
```

---

## 相关笔记
- [[VGG网络架构详解]]
- [[深度学习训练全流程与常见困难]]
- [[YOLOv8训练参数详解]]