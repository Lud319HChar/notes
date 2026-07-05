---
title: 天钩 Skyhook 动量交换绳系
tags: [空间工程, 轨道力学, 动量交换, 系留系统, 非火箭发射, 太空运输]
category: 原子笔记/空间工程
status: growing
created: 2026-06-20
aliases: [Skyhook, 太空天钩, 空间绳系, 旋转天钩, Momentum Exchange Tether, Space Ladder, Rotovator, HASTOL]
---

# 天钩 Skyhook 动量交换绳系

## 概述

**天钩（Skyhook）** 是一种动量交换绳系（前置：[[Momentum Exchange Tether]]）系统——位于低地球轨道（LEO）的旋转系留缆绳，下端以近乎零相对速度捕获亚轨道飞行器，利用旋转角动量将其"甩"入更高轨道。1977年由 前置：[[Hans Moravec]] 首次系统阐述 [1]。相比 同类：[[太空电梯]]，天钩仅需 100–600 km 缆绳，可用现有材料（工具：[[Zylon/Spectra材料]]，如 Zylon PBO、Spectra 2000）建造，属于 同类：[[非火箭发射]] 架构家族中最具工程可行性的方案之一。

> **核心优势**：不需要碳纳米管等"神奇材料"。Boeing HASTOL 研究报告明确指出："We don't need magic materials like Buckminster-Fuller-carbon-nanotubes to make the space tether facility. Existing materials will do."

## 工作原理

### 轨道与旋转参数

- **轨道高度**：300–500 km（LEO），缆绳在轨道平面内绕质心旋转
- **缆绳长度**：典型 100–600 km（HASTOL Phase I 设计 600 km，Phase II 缩短至约 200 km）
- **旋转方向**：与轨道运动方向相反（retrograde rotation），使下端相对地面速度趋近于零
- **旋转速度**：与轨道速度匹配，下端点形成 **心形轨迹（Cardioid，摆线）**——从地面观察者看，下端点近乎垂直下降 → 悬停 → 垂直上升

### 捕获-释放时序

```
高超声速飞行器（Mach 10–12） 
    → 在下端点（~100–150 km 大气顶层）对接（数秒窗口）
        → 随缆绳摆至质心上方端点
            → 释放，进入更高轨道或转移轨道（速度增量 ≈ 2 × 绳端旋转线速度）
```

### 动量补充机制

每次捕获将天钩的角动量转移给载荷，导致天钩轨道下降。动量必须持续补充：

| 补充方式 | 原理 | 成熟度 |
|---------|------|:---:|
| 但见：[[电动力绳系推进]] | 导电缆绳切割地球磁感线产生洛伦兹力，通电推进 | TRL 4–5（TSS-1R 在轨验证） |
| 离子推进 | 太阳能电池板供电，氙/氪离子推进器持续推高轨道 | TRL 9（已广泛使用） |
| 捕获下行载荷 | 将返回地球的载荷动量"回收"补充——双向操作是理想的长期方案 | 概念阶段 |

## 关键论文

| # | 论文 | 贡献 | 年份 |
|:---:|------|------|:---:|
| 1 | 来源：[[Moravec 1977 — A Non-Synchronous Orbital Skyhook]] | 首次系统阐述旋转天钩概念，推导锥形缆绳质量比，分析轨道稳定性 | 1977 |
| 2 | Colombo, G. et al. "The sky-hook: a shuttle-borne tool for low-orbital-altitude research." *Meccanica*, 10(1), 3–20 | 提出航天飞机搭载的非旋转天钩用于低轨道研究，Giuseppe Colombo 首次使用 "sky-hook" 术语 | 1975 |
| 3 | Boeing Phantom Works / NASA NIAC. *HASTOL Phase I* | 提出 Mach 10 拦截 + 600 km Spectra/Zylon 缆绳方案，载荷 14 吨，缆绳质量 1300 吨；预测成本降低 50–85%，$300–1000/kg 到 GTO | 2000 |
| 4 | Boeing Phantom Works / NASA NIAC. *HASTOL Phase II* | 将拦截速度提升至 Mach 15–17，拦截高度 150 km，缆绳质量降低 3 倍；使用可复用火箭级替代吸气式飞行器 | 2001 |
| 5 | 深入：[[Hoyt & Forward 1997 — Earth-Moon Momentum Exchange Tether]] | 提出地-月连续动量交换绳系运输系统，引入 **Lunavator**（月球天钩变体）概念 | 1997 |
| 6 | Cosmo, M. L. & Lorenzini, E. C. *Tethers in Space Handbook* (3rd ed.). NASA MSFC | 空间绳系权威技术手册，涵盖重力梯度稳定、电动力绳系、动量交换绳系的系统综述 | 1997 |
| 7 | Oldson, J. & Carroll, J. (1995). 绳系推进的势能提升研究 | 定量分析动量交换绳系的势能提升效率 | 1995 |

## 变种

| 变种 | 特点 | 优势 | 劣势 |
|------|------|------|------|
| **非旋转天钩（Non-rotating）** | 缆绳简单悬挂于轨道平台下方，重力梯度稳定 | 对接无时间限制，也可充当空间站 | 需要飞行器匹配更高对接速度 |
| **Rotovator** | 更短（数十 km）、更快旋转的变体 | 更高的速度增量 | 更大的 g 力负载（不适于载人） |
| **Cardio-rotovator** | 下端点走心形轨迹 | 地面观察者看它垂直下降→暂停→上升，对接窗口可预测 | 旋转控制更复杂 |
| 深入：[[Lunavator]] | 月球轨道的天钩变体 | 月球表面与轨道间运输，月球重力低（1/6 g），缆绳需求更低 | 需分别设计月球捕获和表面释放 |

## 材料要求

**核心结论：现有材料已能满足天钩需求，不需要等待碳纳米管等未来材料。**

| 材料 | 类型 | 抗拉强度 | 密度 | 比强度 | 应用部位 |
|------|------|:---:|:---:|:---:|------|
| **Zylon PBO** | 聚对苯撑苯并二噁唑 | 5.8 GPa | 1,540 kg/m³ | ~3.8 MJ/kg | 外层 20 km（耐原子氧侵蚀 + 耐热） |
| **Spectra 2000** | 超高分子量聚乙烯（UHMWPE） | ~3.5 GPa | 970 kg/m³ | ~3.6 MJ/kg | 缆绳主体 |
| **Dyneema** | UHMWPE（同类） | ~3.5 GPa | 970 kg/m³ | ~3.6 MJ/kg | 替代选项 |

> 对比：碳纳米管理论比强度可达 ~46 MJ/kg，但天钩不需要。HASTOL 作者强调："The primary message we want to leave with the Reader is: 'We don't need magic materials.'"

## 技术挑战

| 挑战 | 描述 | 当前状态 |
|------|------|:---:|
| **高超声速对接精度** | 数秒时间窗口内完成 Mach 10–17 速度下的亚轨道飞行器与缆绳下端点对接，导航精度要求极高 | TRL 2 |
| **大气拖拽与加热** | 每次旋转周期缆绳下端进入大气顶层（100–150 km），产生气动加热和结构载荷 | 需防护方案 |
| **轨道碎片碰撞** | 100–600 km 缆绳暴露在 LEO 碎片环境中，碰撞概率在运营生命周期内统计显著 | 需多层防护/冗余设计 |
| **原子氧侵蚀** | 裸 Spectra 2000 缆绳在原子氧环境中快速侵蚀——此项技术准备度仅 TRL 2 [4] | 外层 Zylon PBO 部分缓解 |
| **动量补充持续运行** | 电动力绳系或离子推进需持续可靠运作，任何中断都将导致天钩轨道衰减 | 在轨长期验证缺失 |
| **整体 TRL** | 系统级 TRL 2/9——基本原理已验证，但无在轨原型 | 概念/应用已制定 |

## 知名书籍中的相关概念

| # | 书籍 | 作者 | 相关内容 |
|:---:|------|------|------|
| 1 | *Indistinguishable From Magic* (1995) | 前置：[[Robert L. Forward]] | 详细探讨 Skyhook/Rotovator 概念，Forward 与 Moravec、Marvin Minsky、John McCarthy 等合作研究此概念 |
| 2 | *Entering Space: Creating a Spacefaring Civilization* (1999) | Robert Zubrin | 将天钩列为实现太空文明的关键基础设施之一 |
| 3 | *The Case for Space* (2019) | Robert Zubrin | 在非火箭发射技术章节讨论天钩作为降低太空访问成本的可行方案 |
| 4 | *Tethers in Space Handbook* (1997, 3rd ed.) | Cosmo & Lorenzini | NASA MSFC 出版的空间绳系权威技术手册，涵盖绳系动力学、材料和控制 |
| 5 | *Living Off the Land in Space: Green Roads to the Cosmos* (2007) | Matloff, Johnson & Bangs | 从原位资源利用角度讨论天钩等非火箭发射基础设施 |
| 6 | *Human Spaceflight: From Mars to the Stars* (2015) | Louis Friedman | 从载人航天长远发展视角评价天钩概念 |

---

## 引用格式

### 中文 GB/T 7714-2015

[1] MORAVEC H. A non-synchronous orbital skyhook[J]. *Journal of the Astronautical Sciences*, 1977, 25(4): 307-322.

[2] COLOMBO G, GAPOSCHKIN E M, GROSSI M D, et al. The sky-hook: a shuttle-borne tool for low-orbital-altitude research[J]. *Meccanica*, 1975, 10(1): 3-20.

[3] Boeing Phantom Works. Hypersonic airplane space tether orbital launch (HASTOL) study, Phase I[R]. NASA Institute for Advanced Concepts, 2000.

[4] Boeing Phantom Works. HASTOL study, Phase II[R]. NASA Institute for Advanced Concepts, 2001.

[5] HOYT R P, FORWARD R L. Earth-Moon momentum exchange tether transportation system[C]//*AIAA/ASME/SAE/ASEE Joint Propulsion Conference*. 1997.

[6] COSMO M L, LORENZINI E C. Tethers in space handbook[M]. 3rd ed. Huntsville: NASA Marshall Space Flight Center, 1997.

### 英文 APA 7th

[1] Moravec, H. (1977). A non-synchronous orbital skyhook. *Journal of the Astronautical Sciences*, *25*(4), 307–322.

[2] Colombo, G., Gaposchkin, E. M., Grossi, M. D., & Weiffenbach, G. C. (1975). The sky-hook: A shuttle-borne tool for low-orbital-altitude research. *Meccanica*, *10*(1), 3–20. https://doi.org/10.1007/BF02148284

[3] Boeing Phantom Works. (2000). *Hypersonic airplane space tether orbital launch (HASTOL) study, Phase I* (NIAC Grant Report). NASA Institute for Advanced Concepts.

[4] Boeing Phantom Works. (2001). *HASTOL study, Phase II* (NIAC Grant Report). NASA Institute for Advanced Concepts.

[5] Hoyt, R. P., & Forward, R. L. (1997). Earth-Moon momentum exchange tether transportation system. In *AIAA/ASME/SAE/ASEE Joint Propulsion Conference*.

[6] Cosmo, M. L., & Lorenzini, E. C. (1997). *Tethers in space handbook* (3rd ed.). NASA Marshall Space Flight Center.

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
