---
title: 发射环 Launch Loop
tags: [空间工程, 非火箭发射, 电磁发射, 基础设施]
category: 原子笔记/空间工程
status: seed
created: 2026-06-20
aliases: [Launch Loop, Lofstrom Loop, 洛弗斯特罗姆环, 磁悬浮发射环]
---

# 发射环 Launch Loop

## 概述

**发射环（Launch Loop）** 是一种磁悬浮加速的非火箭发射基础设施概念，由 前置：[[Keith Lofstrom]] 于1985年在 AIAA Paper 85-1368 中首次系统提出 [1]。其核心构思：建造一条长约 2000 km 的铁磁环，利用磁悬浮将载荷加速至 8+ km/s，在约 80 km 高度的大气顶层释放，以极低成本将有效载荷送入轨道。

发射环属于 同类：[[非火箭发射系统 MOC]] 中电磁发射类基础设施方案，介于天钩（动量交换）和太空电梯（静态缆绳）之间：比天钩更大规模但载人更友好，比太空电梯更可行但仍是数十年尺度的宏工程。

> **核心优势**：发射环不依赖任何"神奇材料"——使用已知的钢铁和磁性材料即可。载人友好（~3 G），单次发射能源成本仅 $1–3/kg。

## 工作原理

### 物理架构

发射环由两大部分组成：

1. **内部铁磁环（Rotor）**：封闭的铁磁带以远高于轨道速度（~14 km/s）循环运动，产生离心力维持整个环的悬浮。铁磁环本身不接触任何固体——由磁悬浮力支撑。
2. **外部静止鞘（Sheath / Stator）**：包裹铁磁环的静止结构，载荷在此鞘上加速。鞘通过磁力从高速铁磁环获取支撑和加速能量。

### 发射序列

```
载荷挂载至静止鞘加速段
    → 磁悬浮加速（线性同步电机原理）至 8+ km/s
        → 在 ~80 km 高度，载荷脱离发射环
            → 载荷惯性上升至 LEO（需小型上级推进圆化轨道）
```

### 动力学与能量

- **总长度**：~2000 km（东西走向，沿赤道）
- **发射端高度**：~80 km（高于绝大部分大气质量）
- **出口速度**：8+ km/s（接近 LEO 轨道速度 7.8 km/s）
- **加速度**：~3 G（载人完全可接受，航天飞机发射峰值 ~3 G）
- **单次能源成本**：$1–3/kg（仅为电能消耗，不含折旧） [2]
- **铁磁环储能**：内部铁磁环既是加速动力源也是结构支撑，储存动能约 10¹⁵–10¹⁶ J [AI推断]

## 关键技术指标

| 参数 | 数值 | 备注 |
|------|:---:|------|
| 总长度 | ~2000 km | 东西向赤道部署 |
| 发射高度 | ~80 km | 高于大气主体 |
| 出口速度 | 8+ km/s | 接近 LEO 轨道速度 |
| 加速度 | ~3 G | 载人友好 |
| 单次发射能源成本 | $1–3/kg | 仅为电能 |
| 预估建设成本 | $20–30B | 1985年美元 [1] |
| 发射频率 | 每小时数十次 | 理论最大 |
| 系统 TRL | 1/9 | 概念研究阶段 |

## 与同类系统对比

| 维度 | 发射环 | 同类：[[天钩 Skyhook 动量交换绳系]] | 同类：[[太空电梯 Space Elevator]] |
|------|------|------|------|
| 物理规模 | 2000 km 地面环 | 100–600 km 轨道缆绳 | 35786 km 缆绳 |
| 建设位置 | 地面+大气顶层 | LEO 轨道 | 地面→GEO |
| G 力 | ~3 G | 数 G（捕获瞬态） | < 1 G |
| 材料需求 | 常规（钢/磁性材料） | 现有（Zylon/Spectra） | 未来（碳纳米管） |
| 载人可行性 | ✅ | 可能 | ✅ 最优 |
| 基础设施成本 | $20–30B | 数十亿美元 [AI推断] | 万亿美元级 [AI推断] |
| TRL | 1 | 2 | 1–2 |

## 技术挑战

| 挑战 | 描述 | 严重程度 |
|------|------|:---:|
| **环的动力学稳定性** | 2000 km 磁悬浮环的主动稳定性控制——质量/刚度/阻尼分布的微扰可能激发不可控振荡 | 🔴 极高 |
| **材料疲劳** | 铁磁环以 ~14 km/s 循环数十亿次/年，材料疲劳寿命是关键瓶颈 | 🔴 极高 |
| **能源供应** | 加速段峰值功率需求极高（GW 级），需专用电站或脉冲储能系统 | 🟡 高 |
| **大气扰动** | 80 km 高空环段受大气密度波动、电离层扰动影响 | 🟡 中 |
| **太空碎片** | 80 km 高度段已进入微陨石/轨道碎片环境 | 🟡 中 |
| **建设后勤** | 2000 km 大洋/陆地基础设施建设的政治与工程挑战 | 🟡 中 |

> **稳定性问题**：Lofstrom 在其后续分析 [2] 中指出，铁磁环的被动稳定性可通过磁悬浮间隙的负刚度设计和主动反馈控制解决，但尚无全尺寸实验验证。这是整个概念的**第一性瓶颈**。

## 知名书籍中的相关内容

| # | 书籍 | 作者 | 相关内容 |
|:---:|------|------|------|
| 1 | *Indistinguishable From Magic* (1995) | 前置：[[Robert L. Forward]] | 将发射环列为非火箭发射体系的核心概念之一，与天钩、太空电梯并列讨论 |
| 2 | *Entering Space* (1999) | Robert Zubrin | 讨论发射环的经济可行性及其对太空工业化的重要意义 |
| 3 | *The Case for Space* (2019) | Robert Zubrin | 更新评估发射环在当前技术环境下的可行性 |

---

## 引用格式

### 中文 GB/T 7714-2015

[1] LOFSTROM K H. The launch loop[C]//*AIAA 18th Thermophysics Conference*. AIAA Paper 85-1368, 1985.

[2] LOFSTROM K H. The launch loop: A low cost Earth-to-high-orbit launch system[C]//*AIP Conference Proceedings*. 2002, 608(1): 93-100.

### 英文 APA 7th

[1] Lofstrom, K. H. (1985). The launch loop (AIAA Paper 85-1368). In *AIAA 18th Thermophysics Conference*. American Institute of Aeronautics and Astronautics. https://doi.org/10.2514/6.1985-1368

[2] Lofstrom, K. H. (2002). The launch loop: A low cost Earth-to-high-orbit launch system. In *AIP Conference Proceedings* (Vol. 608, No. 1, pp. 93–100). American Institute of Physics. https://doi.org/10.1063/1.1449713

### 书籍引用（APA 7th）

Forward, R. L. (1995). *Indistinguishable from magic*. Baen Books.

Zubrin, R. (1999). *Entering space: Creating a spacefaring civilization*. TarcherPerigee.

Zubrin, R. (2019). *The case for space: How the revolution in spaceflight opens up a future of limitless possibility*. Prometheus Books.

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
