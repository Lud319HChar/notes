---
title: 离心加速器 SpinLaunch
tags: [空间工程, 非火箭发射, 离心发射, 动能发射, SpinLaunch]
category: 原子笔记/空间工程
status: seed
created: 2026-06-21
aliases: [SpinLaunch, 旋转弹射器, 离心发射系统, Kinetic Launch, 动能发射器]
---

# 离心加速器 SpinLaunch

## 概念定义

**SpinLaunch** 是由 Jonathan Yaney 于 2014 年创立的新型航天发射系统，核心原理为：在真空旋转舱内将载荷加速至超高速（~2.2 km/s），释放后载荷穿透薄膜窗口飞向大气层，到达弹道顶点后由小型上面级火箭完成轨道圆化。其物理基础与链球运动相同——将旋转动能转化为线速度，但规模放大至工业级。

2021 年 10 月，SpinLaunch 在美国新墨西哥州 Spaceport America 完成首次亚轨道测试发射，验证了真空旋转加速→薄膜释放→弹道飞行的全链可行性。后续多次测试将弹丸送至数万米高空 [1]。

### 核心原理

$$\text{出口速度 } v = \omega R$$

其中 $\omega$ 为角速度（rad/s），$R$ 为旋转臂有效半径。全尺寸目标 $R$ ≈ 150 m、$\omega$ ≈ 450 RPM（47 rad/s）→ $v$ ≈ 7.1 km/s。当前缩比测试器 $R$ ≈ 33 m → 2.2 km/s 出口速度。系统在真空舱内旋转，消除大气阻力与摩擦热；仅释放瞬间薄膜破开，弹丸承受瞬时气动冲击。

## 关键参数

| 参数 | 当前缩比测试器 | 全尺寸目标 |
|:---|:---:|:---:|
| 旋转舱直径 | ~33 m | ~100–300 m [AI推断：不同来源差异] |
| 转速 | — | ~450 RPM |
| 出口速度 | ~2.2 km/s | ~Mach 6（~2 km/s，亚轨道）；远期 ~7 km/s |
| 峰值 G 力 | ~10,000 G | ~10,000 G |
| 单次载荷质量 | 数 kg（测试） | ~200 kg |
| 每发预估成本 | — | $250,000–500,000 |
| 对比 Falcon 9 | — | F9 ~$67M/发 → SpinLaunch 成本约 1/100–1/200 |
| 发射频率 | — | 高频（数小时一发），无推进剂加注等待 |

> 成本数据来自 SpinLaunch 公开声明及行业分析 [2] [AI推断：实际运营成本需规模化后验证]。

## 技术挑战

| 挑战 | 详情 |
|:---|------|
| **G 力巨大（10,000 G）** | 仅加固货物可用。SpinLaunch 已演示商用电子设备经封装加固后在 10,000 G 下存活 [3]。无法载人、不适合精密光学仪器。 |
| **真空-大气过渡** | 旋转舱内真空（<0.01 atm），弹丸以超高速穿透薄膜进入大气层瞬间承受冲击波与气动加热。薄膜材料、破口动力学、弹丸姿态稳定性是关键工程问题。 |
| **弹丸结构完整性** | 旋转加速 → 释放时角速度方向瞬时变化 → 弹丸内部应力重新分布。SpinLaunch 已通过多次亚轨道飞试验证弹丸无解体。 |
| **旋转臂材料疲劳** | 碳纤维复合材料旋转臂承受数千 G 离心力 + 周期性应力循环，疲劳寿命是关键限制。 |
| **上面级火箭** | 出口速度 2.2 km/s 远低于 7.8 km/s 轨道速度，需小型上面级提供剩余 ΔV ≈ 5.5–6 km/s。这使 SpinLaunch 本质上是一个"零级"而非完全替代火箭。 |
| **载荷质量上限** | 旋转臂离心力与弹丸质量成正比，全尺寸 ~200 kg 远低于 Falcon 9 的 17+ 吨，适用于小卫星/星座发射市场。 |

## 与其他系统对比

| 对比维度 | SpinLaunch | 化学火箭 | 光气炮 | 质量加速器 |
|:---|:---:|:---:|:---:|:---:|
| 加速原理 | 真空旋转动能 | 化学推进 | 压缩轻气 | 电磁洛伦兹力 |
| G 力 | ~10,000 G | 3–6 G | ~30,000 G | ≥1,000 G |
| 出口速度 | ~2.2 km/s（当前） | 逐步加速至入轨 | 2.5–7 km/s | 5–15 km/s（理论） |
| 载人 | ❌ | ✅ | ❌ | ❌ |
| 每发成本 | ~$250K–500K | ~$67M（F9） | 未公布 | 理论极低（仅电费） |
| TRL | 5–6（亚轨道） | 9（成熟） | 5–6（亚轨道） | 3–4（航天概念） |

> SpinLaunch 在 TRL 和成本间取得了独特的平衡：技术成熟度高于天钩/发射环等概念方案，同时成本远低于化学火箭。其最大限制是**载荷质量上限**——200 kg 量级注定了它是小卫星/星座市场方案而非重型发射替代。

## 语义链接网络

- `前置：[[化学火箭 Chemical Rocket]]` — SpinLaunch 试图部分替代的对照基线
- `同类：[[质量加速器 Mass Driver]]` — 同为高 G 非火箭货物发射方案（电磁加速 vs 旋转动能）
- `同类：[[光气炮 Light Gas Gun]]` — 同为高 G 货物方案（压缩气体 vs 旋转动能）
- `应用：[[非火箭发射系统 MOC]]` — 本笔记在 MOC 导航框架中的定位（动能/离心发射类）
- `相关：[[有效载荷 Payload]]` — 载荷质量上限 ~200 kg、G 力 ~10,000 G 决定仅加固小载荷
- `但见：[[Slingatron 螺旋加速器]]` — 另一种离心/动能发射概念，螺旋轨道替代旋转臂

---

## 引用格式

### 中文 GB/T 7714-2015

[1] WALL M. SpinLaunch's suborbital accelerator completes first test flight[EB/OL]. Space.com, 2021-11-09[2026-06-21]. https://www.space.com/spinlaunch-first-test-flight-success.

[2] BERGER E. SpinLaunch wants to radically redesign rocketry. Will it work?[EB/OL]. Ars Technica, 2022-05-12[2026-06-21]. https://arstechnica.com/science/2022/05/spinlaunch-wants-to-radically-redesign-rocketry-will-it-work/.

[3] SPINLAUNCH. Technology overview[EB/OL]. [2026-06-21]. https://www.spinlaunch.com/technology.

[4] GREEN LAUNCH. Non-rocket space launch systems: A complete guide[EB/OL]. [2026-06-21]. https://greenlaunch.space/feeds/blog/non-rocket-space-launch-systems.

### 英文 APA 7th

[1] Wall, M. (2021, November 9). *SpinLaunch's suborbital accelerator completes first test flight*. Space.com. https://www.space.com/spinlaunch-first-test-flight-success

[2] Berger, E. (2022, May 12). *SpinLaunch wants to radically redesign rocketry. Will it work?* Ars Technica. https://arstechnica.com/science/2022/05/spinlaunch-wants-to-radically-redesign-rocketry-will-it-work/

[3] SpinLaunch. (n.d.). *Technology overview*. Retrieved June 21, 2026, from https://www.spinlaunch.com/technology

[4] Green Launch. (n.d.). *Non-rocket space launch systems: A complete guide*. Retrieved June 21, 2026, from https://greenlaunch.space/feeds/blog/non-rocket-space-launch-systems

[5] Zubrin, R. (2019). *The case for space*. Prometheus Books.

---

*（内容由AI辅助生成，人工审核）*
