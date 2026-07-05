---
tags: [图像处理, 边缘检测, Sobel, Laplacian, 零交叉]
created: 2026-05-29
---

# 边缘检测：Sobel与Laplacian

本笔记综合 `CHARP2/锐化/任务一.py` 和 `CHARP2/锐化/任务二.py` 的代码。

## 边缘是什么？

在图像中，**边缘 = 像素值突变的位置**。检测边缘就是找到这些突变位置。

---

## 一阶微分算子：Sobel

### 原理

Sobel 使用两个 3×3 卷积核分别检测水平边缘和垂直边缘：

```python
Gx = [[-1, 0, +1],      # 水平梯度（检测垂直边缘）
      [-2, 0, +2],
      [-1, 0, +1]]

Gy = [[-1,-2,-1],       # 垂直梯度（检测水平边缘）
      [ 0, 0, 0],
      [+1,+2,+1]]
```

最终梯度幅值: `G = sqrt(Gx² + Gy²)`
梯度方向: `θ = arctan(Gy / Gx)`

### 代码实现

来自任务一：
```python
from scipy.ndimage import sobel
grad_x = sobel(image, axis=0)
grad_y = sobel(image, axis=1)
gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
gradient_direction = np.arctan2(grad_y, grad_x)
```

### 简单梯度法 vs Sobel

| 方法 | 核大小 | 抗噪性 | 计算量 |
|------|--------|--------|--------|
| 简单梯度（1×2） | 极小 | 差 | 低 |
| Sobel（3×3） | 中等 | 较好 | 中等 |

---

## 二阶微分算子：Laplacian

### 原理

Laplacian 检测变化率的变化，即"突变的突变"——边缘位置梯度最大，所以 Laplacian 的过零点就是精确边缘位置。

### 四邻域 Laplacian

```
[[ 0, -1,  0],
 [-1,  4, -1],
 [ 0, -1,  0]]
```
只考虑上下左右四个方向。

### 八邻域 Laplacian

```
[[-1, -1, -1],
 [-1,  8, -1],
 [-1, -1, -1]]
```
考虑所有八个方向（含对角线），**对斜向边缘更敏感**。

### 零交叉检测（Zero Crossing）

边缘的精确定位算法：

```python
def zero_crossing_detection(laplacian):
    """检测 Laplacian 响应从正变负或从负变正的像素位置"""
    zero_cross = np.zeros_like(laplacian)
    for i in range(1, h-1):
        for j in range(1, w-1):
            neighbors = [8邻域的值]
            if laplacian[i,j] > 0 and any(n < 0 for n in neighbors):
                zero_cross[i,j] = 1   # 正→负 = 边缘
            elif laplacian[i,j] < 0 and any(n > 0 for n in neighbors):
                zero_cross[i,j] = 1   # 负→正 = 边缘
    return zero_cross
```

---

## Sobel vs Laplacian 对比

| 特性 | Sobel（一阶） | Laplacian（二阶） |
|------|--------------|-------------------|
| 边缘定位精度 | 一般 | **更精确**（零交叉） |
| 噪声敏感度 | 较低 | **更高** |
| 计算量 | 中等 | 低（单个核） |
| 适用场景 | 通用边缘检测 | 精细定位 |

---

## 相关笔记
- [[图像滤波：线性与非线性]]
- [[图像锐化方法]]