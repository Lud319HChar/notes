---
title: sim-to-real迁移
tags: [工业机器人, AI, 仿真, 迁移学习, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Sim-to-Real Transfer, 仿真到真实迁移, Sim2Real]
---

# sim-to-real迁移 (Sim-to-Real Transfer)

## 定义与核心思想

**sim-to-real迁移**指将在仿真环境中训练好的机器人策略或视觉模型部署到真实物理世界中，克服仿真与真实之间的**域差距**（reality gap / sim-to-real gap）。

域差距的根源在于仿真器无法完美复现物理世界的复杂性——光照变化、纹理多样性、接触动力学（摩擦系数、弹性形变、碰撞恢复系数）、传感器噪声、执行器延迟等均存在模型误差。这导致"在仿真中 99% 成功率 → 真实世界完全崩溃"的典型失败模式。

> **一句话概括**：在游戏引擎里学会走路，出门不能摔——让仿真训练的策略在真实环境中也能工作。

## 核心方法分类

| 方法族 | 核心手段 | 代表工作 |
|--------|---------|---------|
| **域随机化** | 仿真时随机化视觉/物理参数，迫使策略不依赖特定视觉特征 | Tobin et al. (2017) |
| **域自适应** | 对齐仿真与真实数据的特征分布 | Tzeng et al. (2017) |
| **系统辨识** | 测量真实系统的物理参数并校准仿真器 | Tan et al. (2018) |
| **渐进网络** | 从仿真到真实逐层迁移 | Rusu et al. (2016) |
| **数据增强** | 在真实数据上进行视觉扰动 | Laskin et al. (2020) |

### 域随机化（最成功的 Sim2Real 策略）

在仿真器中随机改变以下参数，使策略学到**不依赖任何特定视觉/物理特征**的鲁棒行为：

| 随机化维度 | 具体参数 |
|-----------|---------|
| 视觉 | 纹理、光照、相机位置、背景、颜色 |
| 物理 | 摩擦系数、质量、关节阻尼、电机力矩 |
| 动力学 | 时延、传感器噪声、外力扰动 |

成功率关键：随机化范围必须**覆盖**真实世界的参数分布——太窄则领域外泛化失败，太宽则策略无法收敛。

## 原始出处

**中文（GB/T 7714）**：
[1] TOBIN J, FONG R, RAY A, et al. Domain randomization for transferring deep neural networks from simulation to the real world[C]//Proceedings of the 2017 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). Vancouver: IEEE, 2017: 23-30.

**英文（APA / IEEE）**：
[1] Tobin, J., Fong, R., Ray, A., Schneider, J., Zaremba, W., & Abbeel, P. (2017). Domain randomization for transferring deep neural networks from simulation to the real world. In *Proceedings of the 2017 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)* (pp. 23–30). IEEE.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属 AI / 仿真子领域
- **平行**：[[域随机化]]（核心方法，共享文献）、[[RT-2]]（真机部署的 Sim2Real 瓶颈）、[[DenseFusion]]（视觉模型迁移）
- **向下**：[[正运动学]]（仿真器运动学模型基础）、[[Lagrange法]]（动力学仿真）、[[碰撞检测]]（仿真碰撞引擎）
- **应用**：[[LfD]]（示教→仿真训练→真实部署）、[[导纳控制]]（力控策略的仿真验证）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 28 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
