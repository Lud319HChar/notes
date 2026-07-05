---
title: 光气炮 Light Gas Gun
tags: [空间工程, 非火箭发射, 气动发射, 高G发射]
category: 原子笔记/空间工程
status: seed
created: 2026-06-21
aliases: [Light Gas Gun, 轻气炮, LGG, SHARP, Green Launch, 氢气炮, 两级光气炮]
---

# 光气炮 Light Gas Gun

## 概念定义

**光气炮（Light Gas Gun, LGG）** 是通过压缩轻质气体（氢气 H₂ 或氦气 He）作为推进工质，将弹丸加速至超高速（2–8 km/s）的发射装置。其核心物理学原理在于：**气体声速上限**——推进工质声速越高，弹丸可达到的理论出口速度越高。

气体中的声速公式：

$$c = \sqrt{\frac{\gamma RT}{M}}$$

其中 $\gamma$ 为比热比，$R$ 为普适气体常数，$T$ 为绝对温度，$M$ 为分子摩尔质量。氢气的 $M$ = 2 g/mol（空气 ~29 g/mol），同等温度下氢气声速 ≈ 1300 m/s，约为空气的四倍。光气炮利用这一物理特性实现远超传统火药炮（~2 km/s）的出口速度 [1]。

### 两级光气炮工作流程

1. **第一级（火药/压缩气体）**：点燃火药或释放高压气体，驱动重活塞沿泵管高速运动。
2. **泵管压缩段**：活塞压缩管内轻气（H₂/He），压力与温度急剧升高至数千 atm、数千 K。
3. **破膜释放**：达到设计压力后，爆破膜片破裂，高温高压轻气进入发射管。
4. **弹丸加速**：轻气在发射管内持续膨胀，将弹丸推至超高速。

> 核心工程权衡：弹丸速度受限于轻气声速、管长（加速距离）、弹丸质量。管越长速度越高，但 $成本 ∝ 长度³$ [2]。

## 项目案例

### SHARP（Super High Altitude Research Project）

美国劳伦斯利弗莫尔国家实验室（LLNL）1990 年代项目：

| 参数 | 数值 |
|:---|:---|
| 类型 | 两级光气炮 |
| 发射管长度 | 122 m |
| 最高出口速度 | ~7 km/s |
| 弹丸质量 | ~5 kg |
| 工质 | 氢气 |
| 目标 | 高超声速气动物理研究 + 航天发射概念验证 |
| 状态 | 项目结束，数据积累阶段 |

SHARP 是全球迄今为止速度最高的光气炮，证明了 7 km/s 实验室可及，但距入轨（7.8 km/s + 气动损失 ~1.5–2 km/s）仍有差距 [3]。

### Green Launch

商业公司，提出 1.1 km 长氢气驱动发射管概念：

| 参数 | 目标值 |
|:---|:---|
| 出口速度 | 2.5–3.1 km/s（亚轨道） |
| 弹丸质量 | 数 kg–数十 kg |
| 入轨策略 | 亚轨道弹道顶点由小型上面级火箭完成圆化 |
| 成本目标 | 远低于传统火箭 |

2020 年代已进行缩比验证测试 [AI推断：测试细节未公开核实]。

## 技术瓶颈

| 瓶颈 | 说明 |
|:---|------|
| **极高 G 力** | 典型 ~30,000 G。仅加固货物（固封电子设备、推进剂贮箱需特殊加固），不适用于生物载荷或精密仪器 |
| **大气烧蚀** | 出口速度 7 km/s 穿越海平面大气 → 表面温度 >10000 K，弹丸需厚重热防护，侵蚀有效载荷质量 |
| **管长与加速距离** | 出口速度 ∝ √(管长)，7 km/s 需 100+ m 管，成本与压力容器安全风险随管长剧增 |
| **氢气安全** | 氢气极低分子量导致泄漏风险大；高温高压氢致金属氢脆（Hydrogen Embrittlement），对管道材质要求苛刻 |
| **出口冲击波** | 弹丸以超高速冲出管口瞬间，轻气紧随喷出形成冲击波，可能干扰弹丸姿态 |

这些约束综合决定了光气炮最现实的场景是**亚轨道加速 + 小上面级入轨**，而非直接入轨 [AI推断]。

## 语义链接网络

- `前置：[[化学火箭 Chemical Rocket]]` — 光气炮试图替代的化学发射基线
- `同类：[[质量加速器 Mass Driver]]` — 同为高 G 非火箭货物发射方案（气动加速 vs 电磁加速）
- `同类：[[离心加速器 SpinLaunch]]` — 同为高 G 货物方案（压缩气体驱动 vs 旋转动能释放）
- `应用：[[非火箭发射系统 MOC]]` — 本笔记在 MOC 导航框架中的定位（气动/轻气炮类）
- `相关：[[有效载荷 Payload]]` — G 力 30000 G 决定仅加固弹丸可用
- `相关：[[空气阻力与气动加热]]` — 大气出口速度限制的根本物理原因

---

## 引用格式

### 中文 GB/T 7714-2015

[1] SWIFT H F. Light-gas gun technology[M]//*Impact dynamics*. New York: John Wiley & Sons, 1982: 1–49.

[2] LAWRENCE LIVERMORE NATIONAL LABORATORY. SHARP: Super High Altitude Research Project[R]. LLNL Report, 1994.

[3] CANNING T N, SEIFF A, JAMES C S. Ballistic range technology[M]. Neuilly-sur-Seine: NATO AGARD, 1970.

[4] GREEN LAUNCH. Green Launch concept overview[EB/OL]. [2026-06-21]. https://greenlaunch.space/.

### 英文 APA 7th

[1] Swift, H. F. (1982). Light-gas gun technology. In *Impact dynamics* (pp. 1–49). John Wiley & Sons.

[2] Lawrence Livermore National Laboratory. (1994). *SHARP: Super High Altitude Research Project* [Report]. LLNL.

[3] Canning, T. N., Seiff, A., & James, C. S. (1970). *Ballistic range technology*. NATO AGARD.

[4] Green Launch. (n.d.). *Green Launch concept overview*. Retrieved June 21, 2026, from https://greenlaunch.space/

---

*（内容由AI辅助生成，人工审核）*
