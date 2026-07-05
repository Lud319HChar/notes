---
tags: [飞行器设计, 参数化建模, 水下外形]
category: 飞行器外形
created: 2026-05-30
---

# Myring方程

**英文**: Myring Equation / Myring Profile

**缩写**: —

## 定义

由 Myring 于 1976 年提出的水下回转体外形参数化方程，通过解析函数同时定义头段、中段和尾段轮廓。是最常用的水下航行器（AUV/ROV/UUV）外壳数学描述方法之一。

## 详细说明

Myring 方程将水下回转体分为三段：

- **头段**（$0 \le x \le a$）：修正椭圆曲线，由头部长细比 $a/D$ 控制
- **中段**（$a \le x \le a+b$）：圆柱段，直径恒为 D
- **尾段**（$a+b \le x \le a+b+c$）：三次收缩曲线，由尾部长细比 $c/D$ 控制

关键参数：
- $D$：中段直径
- $a/D$：头部长度/直径比（典型值 2~5）
- $c/D$：尾部长度/直径比（典型值 3~5）
- $n$：头部形状指数（越大头越尖，典型值 1.5~2.5）

与 NACA 翼型的区别：NACA 翼型描述二维截面，Myring 方程直接生成三维回转体曲面，更适合水下航行器 fuselage 设计。

## 数学公式

**头段**（修正椭圆曲线）：

$$
r(x) = \frac{D}{2}\left[1 - \left(\frac{x-a}{a}\right)^2\right]^{\frac{1}{n}}
$$

**尾段**（三次收缩）：

$$
r(x) = \frac{D}{2}\left[1 - \left(\frac{3D}{2c^2} - \frac{\tan\theta}{c}\right)(x - a - b) + \cdots\right]
$$

## 相关概念

- [[长细比]]
- [[NACA翼型系列]]
- [[翼型]]
- [[水动力系数]]

## 参考资料

- 来源笔记：[[04-水下无人系统]]、[[鱼类外形仿生与Fuselage设计]]
- Myring D.F. A Theoretical Study of Body Drag in Subcritical Axisymmetric Flow. Aeronautical Quarterly, 1976.
