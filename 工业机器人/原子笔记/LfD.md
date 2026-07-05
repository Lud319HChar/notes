---
title: LfD
tags: [工业机器人, AI, 示教学习, 原子笔记]
category: 工业机器人
status: growing
created: 2026-06-21
aliases: [Learning from Demonstration, 示教学习, 模仿学习, Programming by Demonstration, PbD]
---

# LfD (Learning from Demonstration / 示教学习)

## 定义与核心思想

**示教学习**（Learning from Demonstration, LfD）是一种让机器人通过观察人类演示来获取技能的范式，避免了底层运动规划的显式编程。核心命题：给定 $$N$$ 组示教轨迹 $$\{\tau_1, \tau_2, ..., \tau_N\}$$，其中每条轨迹 $$\tau_i = \{s_0, a_0, s_1, a_1, ..., s_T\}$$，学习一个策略 $$\pi: S \rightarrow A$$ 使得在相似场景中复现示教行为并泛化到新场景。

LfD 与传统机器人编程的根本区别在于**知识传递方式**——操作者无需编写控制代码或定义约束方程，而是用"做给你看"的方式传授技能。这使非专业人员也能为机器人编程，是协作机器人和服务机器人普及的关键技术。

> **一句话概括**：人做一遍，机器人学会——从人类示教中提炼策略并泛化到新场景。

## 核心方法分类

| 方法族 | 核心机制 | 代表算法 |
|--------|---------|---------|
| 动态运动基元（DMP） | 用二阶动力系统编码运动 | Ijspeert et al. (2013) |
| 高斯混合模型（GMM/GMR） | 概率建模 + 回归泛化 | Calinon et al. (2007) |
| 任务参数化 GMM（TP-GMM） | 坐标系参数化 + 多视角 | Calinon (2016) |
| 行为克隆（BC） | 监督学习直接映射 | Pomerleau (1989) |
| 逆强化学习（IRL） | 从示教推断奖励函数 | Abbeel & Ng (2004) |

### 关键挑战

1. **分布偏移**：示教数据训练的策略在部署误差积累下迅速偏离熟悉区域。
2. **示教效率**：人类示教耗时，需要数据高效的少样本学习。
3. **多模态示教**：不同示教者的风格差异如何融合为一致的策略。
4. **力觉示教**：力/力矩信息难以通过视觉示教传达——需要**拖动示教**等物理交互方式。

## 原始出处

**中文（GB/T 7714）**：
[1] BILLARD A, CALINON S, DILLMANN R, et al. Robot programming by demonstration[M]//Siciliano B, Khatib O. Springer Handbook of Robotics. Berlin: Springer, 2008: 1371-1394.

**英文（APA / IEEE）**：
[1] Billard, A., Calinon, S., Dillmann, R., & Schaal, S. (2008). Robot programming by demonstration. In B. Siciliano & O. Khatib (Eds.), *Springer Handbook of Robotics* (pp. 1371–1394). Springer.

> 注：LfD 的现代框架奠基综述。算法起源：Schaal, S. (1997). Learning from demonstration. *NeurIPS 1997*.

## 语义链接

- **向上**：[[机器人学世界观 MOC]] — 归属 AI/具身智能子领域
- **平行**：[[TAMP]]（符号规划对照）、[[RT-2]]（知识迁移对照）、[[VLA]]（端到端对照）
- **向下**：[[逆运动学]]（示教轨迹需 IK 求解）、[[S形速度曲线]]（DMP 的基元运动形式）
- **应用**：[[导纳控制]]（力控示教）、[[碰撞检测]]（安全执行）
- **交叉**：[[正运动学]]（轨迹记录时的状态映射）

## 来源标注

- 原始出处取自：[[概念溯源-标准引用表]]，第 23 条
- 权重依据：[[专有名词覆盖扫描-权重排序]]

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
