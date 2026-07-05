---
title: 质量加速器 Mass Driver
tags: [空间工程, 非火箭发射, 电磁发射, 质量加速器]
category: 原子笔记/空间工程
status: seed
created: 2026-06-21
aliases: [Mass Driver, 电磁弹射器, 线圈炮, Coilgun, 轨道炮, Railgun, 电磁质量加速器, EM Launcher]
---

# 质量加速器 Mass Driver

## 概念定义

**质量加速器（Mass Driver）** 是利用电磁力（洛伦兹力）沿导轨将载荷加速至超高速的发射装置。其核心优势在于出口速度理论上不受化学推进剂的声速极限约束，可达 **5–15 km/s**，远超任何化学火箭的喷气速度。

按电磁加速机制分为两大类：

- **轨道炮（Railgun）**：两条平行导电导轨 + 等离子体电枢（或固体电枢），脉冲大电流通过导轨-电枢-导轨回路产生洛伦兹力 $F = \frac{1}{2}L'I^2$（$L'$ 为导轨单位长度电感）推动电枢前进。结构相对简单，但导轨烧蚀严重、每发需更换电枢或导轨。
- **线圈炮（Coilgun / 高斯炮）**：多级驱动线圈沿管轴排列，依次脉冲通电，产生行波磁场，对弹丸中的磁通量压缩体（或导电环）施加轴向力。无物理接触、无导轨烧蚀，但时序控制复杂、效率低于轨道炮 [1][2]。

> 两种方案共同特征：**极高 G 力（≥1000 G）**，无法载人，仅适用于加固货物（燃料、水、原材料、结构件）。

## 关键技术参数

| 参数 | 典型值 / 现状 | 说明 |
|:---|:---:|------|
| **出口速度** | 5–15 km/s（理论）；~2.5 km/s（现有军用轨道炮） | LEO 入轨需 ~7.8 km/s，质量加速器需在真空/高海拔释放 + 上面级 |
| **加速度（G 力）** | 1000–10000 G | 导轨越长 G 力越低，月球环境可建数公里轨道 |
| **脉冲功率系统** | 电容器组 / 补偿脉冲发电机（Compulsator） | 需在毫秒级释放 GW 级脉冲功率 |
| **导轨烧蚀寿命** | 军用轨道炮 ~数十发/套导轨 | 每发等离子体电弧温度 ~20000 K，严重侵蚀导轨表面 |
| **弹丸质量** | 数克（军用）– 数吨（月球质量加速器概念） | Gerard O'Neill 1970s 提出月球质量加速器释放数吨采矿载荷 |

## 应用场景

### 月球/小行星表面发射

地球大气层使质量加速器面临严重的气动烧蚀——以 8 km/s 在海平面释放等效于弹道导弹再入的热环境。月球无大气层 + 低重力（1/6 g）完美适配：**直线轨道可行，无需克服气动阻力，轨道速度仅 ~1.7 km/s**。

### Gerard O'Neill 的太空殖民蓝图

O'Neill 在 1974 年《Physics Today》论文及 1977 年《The High Frontier》中，将**月球质量加速器**作为太空殖民基础设施建设的关键环节：月球采矿 → 质量加速器将原材料射入 L2 拉格朗日点 → 建设 O'Neill 圆柱体空间站 [3]。

### StarTram 概念

StarTram（磁悬浮管 + 质量加速器）：在地面建造磁悬浮管，管口延伸至大气层高处（Gen-1: ~7 km 山顶; Gen-2: ~22 km 悬浮管），载荷在管内电磁加速至 8 km/s，从薄层大气出口射出 [AI推断：速度数值]。Gen-1 载货、Gen-2 理论载人 [待核实]。

## 与其他系统对比

| 对比系统 | 共同点 | 差异 |
|:---|------|------|
| 化学火箭 | 均为入轨手段 | 质量加速器 G 力极高（≥1000 G vs 3–6 G），成本极低（电能 vs 推进剂），无需携带推进剂 |
| 光气炮 | 同为高 G 货物方案 | 电磁加速 vs 化学气体加速；光气炮无导轨烧蚀，但出口速度上限更低（~7 km/s） |
| 离心加速器 SpinLaunch | 同为高 G 非火箭发射 | 旋转动能储存 vs 电磁脉冲功率；SpinLaunch 已验证亚轨道，质量加速器航天应用仅概念 |
| 天钩 Skyhook | 非火箭方案两种路线 | 低 G（载人）vs 高 G（仅货物）；天钩依赖在轨基础设施，质量加速器完全地面/月球基 |

> 在 应用：[[非火箭发射系统 MOC]] 的框架中，质量加速器属于「电磁发射」类，与 同类：[[发射环 Launch Loop]] 共用电磁加速原理但一次发射 vs 连续运行的本质不同。

## 语义链接网络

- `前置：[[化学火箭 Chemical Rocket]]` — 质量加速器试图绕过的对照基线
- `同类：[[光气炮 Light Gas Gun]]` — 同为高 G 非火箭货物发射方案
- `同类：[[离心加速器 SpinLaunch]]` — 同为高 G 货物发射方案（电磁 vs 离心）
- `应用：[[非火箭发射系统 MOC]]` — 本笔记在 MOC 导航框架中的定位
- `相关：[[有效载荷 Payload]]` — G 力约束限制载荷类型（仅加固货物）
- `但见：[[StarTram 磁悬浮发射管]]` — 质量加速器与磁悬浮结合的大气层出口方案
- `相关：[[发射环 Launch Loop]]` — 电磁加速的连续运行变体

## 引用格式

### 中文 GB/T 7714-2015

[1] KOLM H, MONGEAU P, WILLIAMS F, et al. Electromagnetic launchers[J]. *IEEE Transactions on Magnetics*, 1980, 16(5): 719–721.

[2] MCNAB I R. Launch to space with an electromagnetic railgun[J]. *IEEE Transactions on Magnetics*, 2003, 39(1): 295–304.

[3] O'NEILL G K. The colonization of space[J]. *Physics Today*, 1974, 27(9): 32–40.

[4] O'NEILL G K. *The high frontier: Human colonies in space*[M]. New York: William Morrow, 1977.

[5] ZUBRIN R. *The case for space*[M]. New York: Prometheus Books, 2019.

### 英文 APA 7th

[1] Kolm, H., Mongeau, P., Williams, F., et al. (1980). Electromagnetic launchers. *IEEE Transactions on Magnetics*, *16*(5), 719–721. https://doi.org/10.1109/TMAG.1980.1060707

[2] McNab, I. R. (2003). Launch to space with an electromagnetic railgun. *IEEE Transactions on Magnetics*, *39*(1), 295–304. https://doi.org/10.1109/TMAG.2002.806385

[3] O'Neill, G. K. (1974). The colonization of space. *Physics Today*, *27*(9), 32–40. https://doi.org/10.1063/1.3128863

[4] O'Neill, G. K. (1977). *The high frontier: Human colonies in space*. William Morrow.

[5] Zubrin, R. (2019). *The case for space*. Prometheus Books.

---

*（内容由AI辅助生成，人工审核）*
