---
title: 非火箭发射系统 MOC
tags: [MOC, 空间工程, 非火箭发射, 太空运输]
category: 原子笔记/空间工程
status: growing
created: 2026-06-20
aliases: [Non-Rocket Launch, 非火箭航天发射, 替代发射方案, Non-Rocket Spacelaunch, NRS]
---

# 非火箭发射系统 MOC

> 本 MOC 汇总所有不依赖传统化学火箭的地球-轨道发射方案，按物理原理分类，覆盖从 TRL 2 概念研究到 TRL 7+ 亚轨道验证的各类系统。

## 什么是非火箭发射

**非火箭发射（Non-Rocket Spacelaunch）** 指不依赖纯化学火箭推进、通过替代物理机制将有效载荷从地球表面送入轨道的发射体系。核心理念由 前置：[[齐奥尔科夫斯基]] 火箭方程的内在限制驱动——化学火箭的绝大部分质量是推进剂，有效载荷占比通常仅 2–5%。非火箭发射试图通过**外部能量注入**（电磁/动能/结构）或**动量交换**降低推进剂占比。

本 MOC 隶属于 前置：[[空间工程]] 领域，是理解各类 同类：[[天钩 Skyhook 动量交换绳系]] 等概念的导航入口。

## 系统分类概览

非火箭发射系统可按物理原理分为五大类：

| 类别 | 物理原理 | 代表系统 |
|------|------|------|
| **动量交换** | 利用轨道天钩/缆绳的角动量"甩"载荷入轨 | 天钩、太空电梯 |
| **电磁发射** | 电磁力加速载荷至高速，在大气层顶或真空释放 | 质量加速器、发射环 |
| **动能/离心发射** | 旋转加速载荷至高速后释放 | SpinLaunch、Slingatron |
| **气动/轻气炮** | 压缩轻气体（H₂/He）加速弹丸 | SHARP、Green Launch |
| **结构支撑** | 大型基础设施从地面直达轨道 | 轨道环、太空喷泉 |

## 系统对比总表

| 系统名称 | 出口速度 | G 力 | 载人可行性 | TRL | 关键限制 |
|------|:---:|:---:|:---:|:---:|------|
| 同类：[[天钩 Skyhook 动量交换绳系]] | 旋转绳端增量~3–5 km/s | 数 G（可设计 < 3G） | 可能 | 2 | 高超声速对接精度；动量补充 |
| 同类：[[太空电梯 Space Elevator]] | 地面缓缓攀升，< 1 G | < 1 G | ✅ 最优 | 1–2 | 碳纳米管缆绳量产（> 100 GPa, > 35786 km） |
| 同类：[[发射环 Launch Loop]] | 8+ km/s | ~3 G | ✅ 理论可行 | 1 | $20–30B 基础设施；动力学稳定性未验证 |
| 同类：[[轨道环与太空喷泉 Orbital Ring and Space Fountain]] | 逐步攀升（电梯接入） | < 1 G | ✅ 理论可行 | 1 | 全球尺度基础设施；初始建设需火箭 |
| 同类：[[质量加速器 Mass Driver]] | ~8 km/s（真空管） | 极高（数千 G） | ❌ | 3–4 | 仅货物；大气出口冲击；导轨烧蚀 |
| 同类：[[光气炮 Light Gas Gun]] | 2.5–7 km/s | 30000 G | ❌ | 5–6 | 仅微型加固货物；需上级推进 |
| 同类：[[离心加速器 SpinLaunch]] | ~2.2 km/s | 10000 G | ❌ | 5–6 | 仅微型加固货物；需上级火箭 |

> **TRL 说明**：数值为系统级评估。部分子系统（如电磁轨道、轻气炮）TRL 较高但系统集成仍需验证。

## 按载人可行性分级

### 第一梯队：载人友好（< 5 G）
- 同类：[[太空电梯 Space Elevator]] — < 1 G，地面直达，最理想
- 同类：[[发射环 Launch Loop]] — ~3 G，可接受（航天飞机再入 ~1.7 G，发射 ~3 G）
- 同类：[[轨道环与太空喷泉 Orbital Ring and Space Fountain]] — < 1 G，通过电梯攀升

### 第二梯队：载人可能（需防护设计）
- 同类：[[天钩 Skyhook 动量交换绳系]] — 捕获/释放瞬态数 G，可设计在人体耐受范围

### 第三梯队：仅货物（高 G 不可载人）
- [[离心加速器 SpinLaunch]] — 10000 G
- [[光气炮 Light Gas Gun]] — 30000 G
- [[质量加速器 Mass Driver]] — 数千 G

## 按技术成熟度排序

| TRL | 系统 | 状态 |
|:---:|------|------|
| 5–6 | 光气炮（SHARP/Green Launch） | 亚轨道验证飞行 |
| 5–6 | SpinLaunch | 亚轨道旋转释放验证（2021–2022） |
| 3–4 | 质量加速器（电磁轨道/线圈炮） | 军用电磁炮已部署，航天应用概念 |
| 2 | 天钩（HASTOL） | NASA NIAC Phase I/II 完成，材料已有 |
| 1–2 | 太空电梯 | 碳纳米管长度差 5 个数量级 |
| 1 | 发射环 | Lofstrom 概念论文阶段 |
| 1 | 轨道环 | Birch 纯理论方案 |
| 1 | 太空喷泉 | Forward 概念，需持续能源输入 |

## 前置概念与核心指标

> 理解非火箭发射体系之前，必须先掌握两个基础原子笔记：

- **前置概念：[[化学火箭 Chemical Rocket]]** — 对照基线。理解化学火箭的 Isp 上限（~450 s）、结构比极限（~0.02–0.08）和火箭方程的对数惩罚，才能理解为什么需要非火箭发射。
- **核心指标：[[有效载荷 Payload]]** — 衡量一切发射系统的标尺。有效载荷比（化学火箭 1–5% vs 非火箭 5–100%）和每 kg 入轨成本是体系对比的核心维度。

## 语义链接网络

### 前置概念（理解本 MOC 前应先了解）
- 前置：[[化学火箭 Chemical Rocket]] — 非火箭发射之所以必要，源于化学火箭的三重物理天花板
- 前置：[[齐奥尔科夫斯基火箭方程]] — 化学火箭的物理极限驱动非火箭发射需求
- 前置：[[轨道力学基础]] — 所有方案共享的轨道速度需求（LEO ~7.8 km/s）
- 前置：[[有效载荷 Payload]] — 衡量一切发射系统的核心效率标尺

### 同类 MOC（平行导航入口）
- 同类：[[空间工程]] — 上级领域 MOC

### 深入专题（子领域的详细分析）
- 深入：[[天钩 Skyhook 动量交换绳系]] — 动量交换类代表方案
- 深入：[[太空电梯 Space Elevator]] — 静态缆绳极限变体
- 深入：[[发射环 Launch Loop]] — 电磁发射基础设施
- 深入：[[质量加速器 Mass Driver]] — 电磁发射概念方案（月球基地理想方案）
- 深入：[[轨道环与太空喷泉 Orbital Ring and Space Fountain]] — 全球尺度轨道基础设施
- 深入：[[离心加速器 SpinLaunch]] — 动能发射方案
- 深入：[[光气炮 Light Gas Gun]] — 气动发射方案

### 工具/资源
- 工具：[[Zylon/Spectra材料]] — 天钩/系留系统的关键使能材料
- 工具：[[碳纳米管]] — 太空电梯的关键使能材料

### 但见（对立/批判观点）
- 但见：[[化学火箭的成本下降趋势]] — SpaceX Starship 等可复用火箭是否使非火箭发射失去经济驱动力？
- 但见：[[天钩 Skyhook 动量交换绳系#技术挑战]] — 工程可行性现实的制约

---

## 引用格式

### 中文 GB/T 7714-2015

[1] LOFSTROM K H. The launch loop: A low cost Earth-to-high-orbit launch system[C]//*AIP Conference Proceedings*. 2002, 608(1): 93-100.

[2] BIRCH P. Orbital ring systems and Jacob's ladders - I[J]. *Journal of the British Interplanetary Society*, 1982, 35: 475-497.

[3] FORWARD R L. *Indistinguishable from magic*[M]. Riverdale: Baen Books, 1995.

### 英文 APA 7th

[1] Lofstrom, K. H. (2002). The launch loop: A low cost Earth-to-high-orbit launch system. In *AIP Conference Proceedings* (Vol. 608, No. 1, pp. 93–100). American Institute of Physics. https://doi.org/10.1063/1.1449713

[2] Birch, P. (1982). Orbital ring systems and Jacob's ladders - I. *Journal of the British Interplanetary Society*, *35*, 475–497.

[3] Forward, R. L. (1995). *Indistinguishable from magic*. Baen Books.

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
