---
title: SCARA
tags: [工业机器人, 机构学, 原子笔记]
category: 工业机器人
status: seed
standard: v3.1
created: 2026-06-21
aliases: [SCARA机器人, Selective Compliance Assembly Robot Arm, 选择顺应性装配机械臂]
---

# SCARA

> 经典 4 自由度工业机器人构型：水平方向高刚性（装配力承受）、垂直方向柔顺（插入顺应性），运动学简洁直观。日本山梨大学牧野洋 1978 年发明，至今仍是电子制造主力。

## 定义

SCARA（Selective Compliance Assembly Robot Arm）是一种 4 自由度的串联工业机器人，关节配置为 **3 旋转 + 1 移动**（RRPR），由牧野洋（Hiroshi Makino）于 1978 年在日本山梨大学发明。其核心设计哲学是**选择顺应性**：

- **水平面（XY）**：两根平行旋转关节提供**高刚性**，承受装配过程中的反作用力
- **垂直方向（Z）**：末端移动关节**低刚性（柔顺）**，插入动作时能自然顺应孔轴对准偏差

## 运动学

### 构型与关节分工

| 关节 | 类型 | 符号 | 功能 |
|------|------|------|------|
| J1 | 旋转 | $\theta_1$ | 肩关节，决定 XY 平面极半径 |
| J2 | 旋转 | $\theta_2$ | 肘关节，决定 XY 平面方位角 |
| J3 | 移动 | $d_3$ | 垂直升降（Z 轴） |
| J4 | 旋转 | $\theta_4$ | 手腕旋转（末端工具朝向） |

SCARA 的运动学具有天然解耦优势：
- **XY 平面位置** 仅由 $\theta_1, \theta_2$ 决定（2 连杆平面机械臂），正逆运动学均为封闭解析解
- **Z 高度** 由 $d_3$ 独立控制
- **手腕旋转** $\theta_4$ 不影响 TCP 位置（仅姿态）

### 逆运动学（解析解）

给定目标 TCP 位置 $(x, y, z)$ 和手腕角 $\phi$，连杆长度 $L_1, L_2$：

$$\theta_2 = \pm \arccos\left(\frac{x^2 + y^2 - L_1^2 - L_2^2}{2L_1 L_2}\right) \quad \text{(肘上/肘下二解)}$$

$$\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}(L_2 \sin\theta_2,\; L_1 + L_2 \cos\theta_2)$$

$$d_3 = z_0 - z \quad (\text{向下为负})$$

$$\theta_4 = \phi - \theta_1 - \theta_2$$

## 机构特性

| 特性 | SCARA | 典型 6R 串联 | 对比意义 |
|------|-------|------------|---------|
| 自由度 | 4 | 6 | 专注平面装配，舍弃倾斜自由度 |
| 自重比 | 低 | 高 | 2、3 轴电机可置于基座，运动惯量小 |
| 循环时间 | 极快 (0.3–0.5 s) | 中等 | 低惯量 + 运动学解耦 → 高加减速 |
| 垂直刚性 | 低（柔顺） | 高 | **选择顺应性**是 SCARA 的灵魂 |
| 成本 | 低 | 中–高 | 关节少、结构简单 |

## 应用场景

- **PCB 装配**：插件、贴片、焊接——平面运动为主 + 垂直插入
- **电子元件拾放**：快速重复取放（如芯片分拣）
- **螺丝锁付**：Z 轴柔顺在旋入过程中吸收偏差
- **点胶/涂布**：平面轨迹 + 恒定高度

> SCARA 不适合需要倾斜姿态的作业（如侧面焊接、斜面装配），这些场景需用 6 轴串联或 [[Delta机器人]]。

## 链接网络

前置：[[正运动学]]、[[逆运动学]]、[[机构分类谱系]]
深入：[[改进D-H法]]（SCARA 的标准参数化方案）、[[SCARA逆运动学多解]]
同类：[[Delta机器人]]、[[Stewart平台]]、[[关节型6轴机器人]]
应用于：[[电子制造自动化]]、[[PCB装配工艺]]
但见：[[机构分类谱系#SCARA vs Delta 应用分野]]

## 来源标注

- Makino, H., & Furuya, N. (1980). Selective compliance assembly robot arm. *Proc. 1st Int. Conf. on Assembly Automation*, 77–86.
- Siciliano, B., Sciavicco, L., Villani, L., & Oriolo, G. (2010). *Robotics: Modelling, Planning and Control*. Springer. Ch. 2.
