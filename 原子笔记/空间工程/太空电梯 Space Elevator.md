---
title: 太空电梯 Space Elevator
tags: [空间工程, 轨道力学, 非火箭发射, 碳纳米管, 太空运输]
category: 原子笔记/空间工程
status: growing
created: 2026-06-20
aliases: [Space Elevator, 轨道电梯, 同步轨道塔, Beanstalk, 天堂之泉, 天钩-静态变体]
---

# 太空电梯 Space Elevator

## 概述

**太空电梯（Space Elevator）** 是一种从地球表面延伸至地球同步轨道（GEO, 35786 km）的缆绳运输系统，利用地球自转离心力与重力平衡维持缆绳张力，通过机械升降舱沿缆绳往返天地间。概念可追溯至1895年 前置：[[齐奥尔科夫斯基]] 的"太空高塔"设想，1960年 Yuri Artsutanov 首次提出拉伸缆绳结构，1979年 Arthur C. Clarke 科幻小说《天堂之泉》（*The Fountains of Paradise*）将其推入大众视野。

> **核心区别**：太空电梯是 同类：[[天钩 Skyhook 动量交换绳系]] 的"静态极限变体"——天钩仅需100–600 km缆绳且可用现有材料，太空电梯需35786 km缆绳且依赖碳纳米管等未来材料。太空电梯提供地面直达（<1G），天钩需亚轨道飞行器（Mach 10–12）对接。

太空电梯属于 同类：[[非火箭发射系统 MOC]] 架构家族中概念影响力最大、工程可行性仍待材料突破的方案。

## 发展历史时间线

| 年份 | 人物/事件 | 贡献 |
|:---:|------|------|
| 1895 | 前置：[[齐奥尔科夫斯基]]（Konstantin Tsiolkovsky） | 受埃菲尔铁塔启发，提出从地面建塔直抵 GEO（35786 km）的"太空高塔"设想 |
| 1959 | Yuri Artsutanov（苏联工程师） | 首次提出拉伸结构——从 GEO 卫星向下发送缆绳，反直觉的"自上而下建造"思路 [4] |
| 1960 | Artsutanov 访谈发表于 *Komsomolskaya Pravda* | 首次向公众传播缆绳锥形截面设计（地面最细→GEO最粗，等应力剖面） |
| 1966 | Isaacs, Vine, Bradner & Bachus | 在 *Science* 杂志发表"卫星伸长形成真正天钩"论文，证明当时已知材料（石墨/石英/金刚石）强度不足2倍 [1] |
| 1975 | Jerome Pearson | 在 *Acta Astronautica* 发表"轨道塔"概念，完善锥形缆绳设计，配重延伸至144000 km [2] |
| 1979 | Arthur C. Clarke | 科幻小说 来源：[[《天堂之泉》]] 出版，将太空电梯概念推向全球公众 |
| 1990s | 碳纳米管（CNT）发现与量产 | 理论抗拉强度~100 GPa，比强度~46 MJ/kg，首次为太空电梯缆绳提供材料希望 |
| 2000 | Bradley C. Edwards | NASA NIAC 研究报告提出100000 km 碳纳米管复合材料薄带方案，截面为宽薄带状以抗微陨石 [3] |
| 2005 | NASA Centennial Challenges | 将太空电梯纳入世纪挑战项目（太空电梯缆绳竞赛/电梯舱攀爬竞赛） |
| 2012 | 日本大林组（Obayashi Corp.） | 宣布2050年建成太空电梯计划：96000 km 碳纳米管缆绳，30人升降舱，7天抵达 GEO 空间站 |
| 2017 | 中国航天运输系统发展路线图 | 明确太空电梯为远期规划方向，超高分子量聚乙烯纤维技术取得突破 |

## 结构组成

太空电梯由四大部分组成：

### 1. 基座（Anchor / Earth Port）
- 位置：赤道地区（赤道静止轨道要求），通常设想为海上移动平台
- 功能：固定缆绳底端、升降舱进出港、发电与能源管理
- 移动平台优势：可规避恶劣天气和轨道碎片

### 2. 缆绳（Tether / Ribbon）
- 长度：≥ 35786 km（GEO 高度），典型设计 100000 km（含配重段）
- 截面：等应力锥形剖面——地面最细（~1 cm²），GEO 最粗（张应力最大处）
- 材料需求：抗拉强度 ≥ 100 GPa（约需碳纳米管理论值的利用率 > 50%）
- Edwards 设计：宽薄带状截面（非圆形），提升抗微陨石/轨道碎片穿透概率
- **当前瓶颈**：实验室内最长 CNT 纤维约 0.5 m，量产连续 CNT 缆绳尚未实现

### 3. 电梯舱（Climber）
- 攀爬方式：机械滚轮夹持缆绳，电力驱动（激光传能或缆绳导电）
- 速度：~200 km/h（约7天抵达 GEO）
- 载人：<1G 加速度，完全载人友好
- 对缆绳的载荷：攀爬过程中对缆绳施加局部 Coriolis 力，需主动轨道修正

### 4. 配重（Counterweight）
- 位置：超出 GEO 一定距离，提供向外离心力以平衡缆绳重力
- Pearson 设计：配重延伸至 144000 km（近月球距离一半），下部缆绳建造时配重逐渐外移
- 替代方案：捕获小行星作为天然配重，或在顶点建造大型空间站
- 被动稳定性：配重必须足够远，使缆绳整体质心略高于 GEO

## 材料挑战

太空电梯的核心瓶颈是**缆绳材料的比强度**：

| 材料 | 抗拉强度 | 密度 | 比强度 | 是否满足？ |
|------|:---:|:---:|:---:|:---:|
| 碳纳米管（理论） | ~100 GPa | ~1300 kg/m³ | ~77 MJ/kg | ✅ 理论满足 |
| 碳纳米管（当前实验室纤维） | ~5–10 GPa [待核实] | ~1300 kg/m³ | ~4–8 MJ/kg | ❌ 不足 |
| 石墨烯（理论） | ~130 GPa | ~2200 kg/m³ | ~59 MJ/kg | ✅ 理论满足 |
| 碳纤维 T1000 | ~7 GPa | 1800 kg/m³ | ~3.9 MJ/kg | ❌ 不足 |
| Zylon PBO | 5.8 GPa | 1540 kg/m³ | ~3.8 MJ/kg | ❌ 不足 |
| Spectra 2000 | ~3.5 GPa | 970 kg/m³ | ~3.6 MJ/kg | ❌ 不足 |
| 钢（高强） | ~2 GPa | 7800 kg/m³ | ~0.26 MJ/kg | ❌ 差 100 倍+ |

> **等应力剖面原理**：理想的锥形缆绳使任意截面的张应力等于材料许用应力。地面端截面最小（只需支撑自身以下部分），GEO 处截面最大（支撑以下全部质量 + 承受最大张力）。Artsutanov 1960 首次提出此设计，Pearson 1975 完善数学推导。

**关键数据** [3]：Edwards (2000) 计算保守估计需要缆绳材料**特征长度** ≥ 4960 km（特征长度 = 比强度 / g₀）。碳纳米管理论特征长度 ≈ 4700–7800 km [AI推断：基于 100 GPa 抗拉强度 / 1.3 g/cm³]，刚好跨越可行性门槛，但安全系数极低。

## 与天钩的对比

| 维度 | 太空电梯 | 同类：[[天钩 Skyhook 动量交换绳系]] |
|------|------|------|
| **缆绳长度** | 35786 km（+配重延伸） | 100–600 km |
| **轨道高度** | 地面 → GEO | LEO（300–500 km） |
| **对接方式** | 地面基站直接搭乘 | 亚轨道飞行器 Mach 10–12 对接 |
| **加速度** | < 1 G（电梯舱缓慢攀升） | 捕获瞬间数 G（取决于旋转速率） |
| **材料需求** | 碳纳米管级别（> 100 GPa） | 现有材料（Zylon/Spectra，~3–6 GPa） |
| **建设方向** | 自上而下（GEO → 地面）或双向 | 在轨组装，部署后自旋 |
| **基础设施成本** | 极高（万亿美元级 [AI推断]） | 相对低（数十亿美元级） |
| **对地运输** | 双向均可 | 以下行载荷回收动量为主 |
| **TRL** | 1–2/9 | 2/9 |
| **关键瓶颈** | 材料科学突破 | 高超声速对接精度 + 动量补充 |

> **历史注记**：1966年 Isaacs 等人在 *Science* 发表的"Sky-hook"论文 [1]，其标题中的 "sky-hook" 本质上是描述**太空电梯的静态缆绳变体**——将卫星"拉长"为从 GEO 垂到地面的缆绳。这与 Moravec (1977) 的**旋转天钩**不同。术语 "Skyhook" 在历史上先后指代了两个不同概念，现代文献中通常将 Moravec 型称为 **Rotating Skyhook** 或 **Momentum Exchange Tether**，将 Artsutanov/Pearson 型称为 **Space Elevator** 或 **Space Ladder**。

## 知名书籍与科幻作品

| # | 作品 | 作者 | 贡献 |
|:---:|------|------|------|
| 1 | *The Fountains of Paradise* (1979) | Arthur C. Clarke | 科幻经典，将太空电梯建造过程与社会政治冲突交织，获雨果奖和星云奖 |
| 2 | *Indistinguishable From Magic* (1995) | 前置：[[Robert L. Forward]] | 同时讨论太空电梯和天钩概念，作为非火箭发射体系的一部分 |
| 3 | *The Web Between the Worlds* (1979) | Charles Sheffield | 与 Clarke 同年出版，巧合地同样描绘太空电梯建造 |
| 4 | *Entering Space* (1999) | Robert Zubrin | 将太空电梯列为太空文明关键基础设施之一 |

---

## 引用格式

### 中文 GB/T 7714-2015

[1] ISAACS J D, VINE A C, BRADNER H, et al. Satellite elongation into a true "sky-hook"[J]. *Science*, 1966, 151(3711): 682-683.

[2] PEARSON J. The orbital tower: A spacecraft launcher using the Earth's rotational energy[J]. *Acta Astronautica*, 1975, 2(9-10): 785-799.

[3] EDWARDS B C. Design and deployment of a space elevator[J]. *Acta Astronautica*, 2000, 47(10): 735-744.

[4] ARTSUTANOV Y. V kosmos na elektrovoze[N]. *Komsomolskaya Pravda*, 1960-07-31.

### 英文 APA 7th

[1] Isaacs, J. D., Vine, A. C., Bradner, H., & Bachus, G. E. (1966). Satellite elongation into a true "sky-hook". *Science*, *151*(3711), 682–683. https://doi.org/10.1126/science.151.3711.682

[2] Pearson, J. (1975). The orbital tower: A spacecraft launcher using the Earth's rotational energy. *Acta Astronautica*, *2*(9–10), 785–799. https://doi.org/10.1016/0094-5765(75)90021-1

[3] Edwards, B. C. (2000). Design and deployment of a space elevator. *Acta Astronautica*, *47*(10), 735–744. https://doi.org/10.1016/S0094-5765(00)00111-9

[4] Artsutanov, Y. (1960, July 31). V kosmos na elektrovoze [Into space on an electric train]. *Komsomolskaya Pravda*.

### 书籍引用（APA 7th）

Clarke, A. C. (1979). *The fountains of paradise*. Victor Gollancz.

Forward, R. L. (1995). *Indistinguishable from magic*. Baen Books.

Zubrin, R. (1999). *Entering space: Creating a spacefaring civilization*. TarcherPerigee.

Sheffield, C. (1979). *The web between the worlds*. Ace Books.

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
