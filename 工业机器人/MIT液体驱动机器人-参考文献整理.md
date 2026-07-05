---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_3b21df636a6511f1aa625254006c9bbf
    ReservedCode1: oXmrsAS3pPh8NNCQeHJMRaWIRvvm7gg1HBta9NXOQir88G6x+4NJEwuWlu72BmIInY7PYjdc5PdK5ysIZGYfmxoAgLLQvE6I5jNK4/aAoLzK6WPj/iMVzZT/GA2QH8WAjeZT7kRiIle+iixFiW8UWS3gWnkUZB2o4sK8HtI1YocoHq4PWYQhQnyTzYI=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_3b21df636a6511f1aa625254006c9bbf
    ReservedCode2: oXmrsAS3pPh8NNCQeHJMRaWIRvvm7gg1HBta9NXOQir88G6x+4NJEwuWlu72BmIInY7PYjdc5PdK5ysIZGYfmxoAgLLQvE6I5jNK4/aAoLzK6WPj/iMVzZT/GA2QH8WAjeZT7kRiIle+iixFiW8UWS3gWnkUZB2o4sK8HtI1YocoHq4PWYQhQnyTzYI=
standard: v3.1
---



## 概述

本文档为 [[MIT液体驱动机器人]] 的系统性文献综述参考文献整理。围绕 **电流体纤维人工肌肉（Electrofluidic Fiber Muscles, EFM）** 这一核心技术，覆盖七个方向：核心论文、HASEL执行器、EHD纤维泵、McKibben气动人工肌肉、软体驱动器综述、介电弹性体执行器、拮抗肌对结构、Clone Robotics产业化进展。

---

## 一、核心论文：电流体纤维人工肌肉 (EFM)

### 1.1 核心原始论文

| # | 条目 |
|---|---|
| **标题** | Electrofluidic fiber muscles |
| **作者** | O. K. Afsar, G. Pupillo, G. Vitucci, W. Babatain, H. Ishii, V. Cacucciolo |
| **期刊** | *Science Robotics* |
| **卷/页** | Vol. 11, eady6438 |
| **年份** | 2026 |
| **DOI** | [10.1126/scirobotics.ady6438](https://doi.org/10.1126/scirobotics.ady6438) |
| **机构** | MIT Media Lab（Afsar, Babatain, Ishii）× 意大利巴里理工大学（Cacucciolo, Pupillo, Vitucci） |
| **核心贡献** | 首次将EHD纤维泵与薄型McKibben执行器集成于闭环纤维回路中，实现无外部液压基础设施的电驱动软体人工肌肉。功率密度50 W/kg（接近骨骼肌），收缩应变20%，响应时间0.3 s，纤维直径仅2 mm，可举起200倍自重（4 kg）。采用拮抗配对结构实现双向驱动。 |

### 1.2 团队前期关键技术论文

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | Fiber pumps for wearable fluidic systems | M. Smith, V. Cacucciolo, H. Shea | *Science* | 2023 | [10.1126/science.ade8654](https://doi.org/10.1126/science.ade8654) | 发明纤维形态EHD泵，每米产生100 kPa压力，流速55 mL/min，功率密度15 W/kg。可缝入织物实现无束缚可穿戴流体系统。**是EFM中EHD泵技术的直接前身。** |
| 2 | — | V. Cacucciolo et al. (EPFL LMTS) | — | — | — | EPFL LMTS实验室在电荷注入式EHD泵方面的系列工作，为EFM纤维泵奠定基础。 |

---

## 二、HASEL 执行器（同类竞争技术路线）

HASEL（Hydraulically Amplified Self-healing Electrostatic）执行器是电流体驱动人工肌肉的另一主流路线，由科罗拉多大学Keplinger组开发。与EFM共享"液体介质+电场驱动"的核心范式，但结构不同（平面袋式 vs 纤维式）。

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | **Hydraulically amplified self-healing electrostatic actuators with muscle-like performance** | E. Acome, S. K. Mitchell, T. G. Morrissey, M. B. Emmett, C. Keplinger et al. | *Science* | 2018 | [10.1126/science.aao6139](https://doi.org/10.1126/science.aao6139) | **HASEL开山之作。** 利用液体介电质替代固态弹性体，耦合静电力和液压力实现多种驱动模式，自修复能力强，应变达124%，举重比>200。被引1000+次。 |
| 2 | HASEL后续论文 | Keplinger组 | *Science Robotics* / *PNAS* | 2019-2025 | 多篇 | 扩展至Peano-HASEL、Donut HASEL等多种构型，实现更高频率和可控性。 |

**EFM vs HASEL 关键差异**：
- HASEL：平面袋式结构，依赖外部高压电源；液体不循环流动
- EFM：纤维闭环结构，内置EHD泵驱动液体循环；更接近生物肌肉的纤维形态和模块化

---

## 三、EHD 泵技术（EFM核心组件技术背景）

电流体动力学（Electrohydrodynamics, EHD）泵是EFM实现"无外部液压系统"的关键使能技术。

| # | 标题 | 作者 | 期刊 | 年份 | 核心贡献 |
|---|---|---|---|---|---|
| 1 | **Fiber pumps for wearable fluidic systems** | M. Smith, V. Cacucciolo, H. Shea | *Science* | 2023 | 纤维形态EHD泵原始发明。电荷注入原理：螺旋电极→介电流体电离→离子加速→流体净流动。 |
| 2 | EHD charge injection pumping 基础研究 | — | — | — | 电荷注入式EHD泵的物理原理：高电场下电极向介电流体注入电荷，通过离子拖动产生流体流动。无运动部件，静音运行。 |

---

## 四、McKibben 气动人工肌肉（EFM的驱动器前身）

McKibben人工肌肉是EFM中"薄型McKibben执行器"的历史来源。由J.L. McKibben于1950年代发明，是最经典的流体驱动人工肌肉。

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | **Designing McKibben muscles: a critical review for practical implementation** | — | *Bioinspiration & Biomimetics* | 2025 | [10.1088/1748-3190/ae66c0](https://doi.org/10.1088/1748-3190/ae66c0) | **最新综述。** 系统检索Scopus 146篇文献，覆盖性能指标、结构变体（弯曲/线性延伸/扭转）、个体/捆绑排列（串行/并行/编织/收敛/羽状）、智能驱动方法、嵌入式传感。 |
| 2 | Modelling of the McKibben artificial muscle: A review | B. Tondu | *J. Intell. Mater. Syst. Struct.* | 2012 | [10.1177/1045389X11435435](https://doi.org/10.1177/1045389X11435435) | **经典建模综述。** McKibben肌肉静力学/动力学建模，双螺旋编织鞘几何→收缩力转换。 |
| 3 | 气动人工肌肉发展综述 | — | 百度百科/综述 | — | — | 1936年Pierce专利→1958年McKibben→1986年Bridgestone→2000年Festo Fluidic Muscle商品化→2019年MIT热膨胀聚合物肌肉。 |

**关键性能对比**：
| 类型 | 应变 | 力密度 | 驱动源 | 外部设备 |
|---|---|---|---|---|
| 传统McKibben | 20-35% | 高 | 气动/液压 | 需外部泵+压缩机 |
| EFM (2026) | 20% | 50 W/kg | 电驱动EHD泵 | **无外部设备**（闭环） |
| Festo Fluidic Muscle | ~25% | 高 | 气动 | 需外部压缩机 |

---

## 五、软体驱动器综述（领域全景）

### 5.1 经典综述

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | **Design, fabrication and control of soft robots** | D. Rus, M. T. Tolley | *Nature* | 2015 | [10.1038/nature14543](https://doi.org/10.1038/nature14543) | **领域奠基综述。** 全面覆盖软体机器人设计制造控制三大支柱。被引3000+。 |
| 2 | **Soft actuators for soft robotic applications: a review** | N. El-Atab et al. | *Adv. Intell. Syst.* | 2020 | — | 软体执行器分类系统综述，覆盖气动/液压/电活性聚合物/SMA/化学驱动。 |
| 3 | An overview of soft robotics | O. Yasa et al. | *Annu. Rev. Control Robot. Auton. Syst.* | 2023 | — | 软体机器人最新全景综述（2023），含驱动/传感/控制/应用四层。 |

### 5.2 最新综述（2024-2026）

| #   | 标题                                                                                       | 作者                                              | 期刊                      | 年份   | DOI                                                                      | 贡献                                                                            |
| --- | ---------------------------------------------------------------------------------------- | ----------------------------------------------- | ----------------------- | ---- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| 1   | **Advancing soft robotics: recent progress in dielectric elastomer and fluid actuators** | Md Harun Or Rashid Molla, J. Chen, C. Xu et al. | *npj Robotics (Nature)* | 2026 | [10.1038/s44182-026-00074-3](https://doi.org/10.1038/s44182-026-00074-3) | **最新综述（2026.02）。** 聚焦介电弹性体和流体执行器两大类别，覆盖材料创新/制造方法/驱动模式/寿命/失效/控制策略/应用。与EFM高度相关。 |
| 2   | **Multimodal soft robotic actuation and locomotion**                                     | D. R. Yao, I. Kim, S. Yin, W. Gao               | *Adv. Mater.*           | 2024 | —                                                                        | 多模态软体驱动与运动综述，含电/磁/光/热/化学多刺激响应。                                                |
| 3   | **Fiber-type artificial muscles for robotic actuation**                                  | J. H. Moon, J. S. et al.                        | *npj Robotics (Nature)* | 2026 | —                                                                        | **纤维型人工肌肉综述。** 直接对标EFM的纤维形态范式。                                                |
| 4   | A review on recent trends of bioinspired soft robotics                                   | A. Sarker et al.                                | *Adv. Intell. Syst.*    | 2024 | [10.1002/aisy.202400414](https://doi.org/10.1002/aisy.202400414)         | 仿生软体机器人最新趋势：执行器/控制/材料/传感器/挑战。                                                 |
| 5   | Fluid-Driven Soft Actuators for Soft Robots                                              | T. Nakamura                                     | *J. Robot. Mechatron.*  | 2024 | [10.20965/jrm.2024.p0251](https://doi.org/10.20965/jrm.2024.p0251)       | **流体驱动软体执行器专题综述。** 按流体动力源和主动模式分类，覆盖可穿戴/抓手/仿生机器人应用。                            |
| 6   | A call for a performance-driven approach for soft robotics research                      | Y. Chen, P. Chirarattananon, K. Jayaram         | *npj Robotics (Nature)* | 2026 | —                                                                        | **观点论文。** 呼吁软体机器人研究建立统一性能基准，对EFM评价体系有参考价值。                                    |

---

## 六、介电弹性体执行器（DEA）对比

DEA是电驱动人工肌肉的另一主流技术，常与流体驱动器进行性能对比。

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | Electroactive polymer (EAP) actuators—background review | Y. Bar-Cohen, I. A. Anderson | *Mech. Soft Mater.* | 2019 | — | EAP背景综述，含介电弹性体发展史。 |
| 2 | Research Progress in Electroactive Polymers for Soft Robotics and Artificial Muscle Applications | — | *PMC* | 2025 | — | 电活性聚合物最新研究进展，含电子型/离子型EAP分类与性能对比。 |
| 3 | (同第五节) Advancing soft robotics: recent progress in dielectric elastomer and fluid actuators | Molla et al. | *npj Robotics* | 2026 | [10.1038/s44182-026-00074-3](https://doi.org/10.1038/s44182-026-00074-3) | 介电弹性体与流体执行器并行的最新进展对比。 |

**EFM vs DEA 关键差异**：
| 维度 | DEA | EFM (2026) |
|---|---|---|
| 驱动原理 | Maxwell应力（电场→薄膜压缩→面积扩展） | EHD泵→流体→McKibben收缩 |
| 工作电压 | ~kV级（高电压） | ~kV级（EHD泵） |
| 应变 | 可达100%+（面积应变） | 20%（线性收缩） |
| 力密度 | 中等 | 高（50 W/kg） |
| 失效模式 | 电击穿 | 流体泄漏（自密封） |
| 形态 | 薄膜/叠层 | 纤维（2mm直径） |

---

## 七、仿生拮抗肌对结构

EFM的拮抗配对设计是实现双向驱动的关键，这在仿生机器人领域有深厚基础。

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | **Cooperative antagonistic mechanism driven by bidirectional pneumatic artificial muscles for soft robotic joints** | J. H. Park et al. | *Mechatronics* | 2024 | [10.1016/j.mechatronics.2023.103099](https://doi.org/10.1016/j.mechatronics.2023.103099) | 双向气动人工肌肉+拮抗配对机制，扭矩密度是传统拮抗结构的2.58倍。与EFM拮抗设计理念一致。 |
| 2 | 拮抗肌驱动基础文献 | — | — | — | 生物肌肉拮抗对（肱二头肌/肱三头肌）→机器人学中的对抗驱动（antagonistic actuation）：刚度调节、双向控制、安全交互。 |

---

## 八、Clone Robotics 及产业化进展

Clone Robotics 是采用McKibben人工肌肉技术路线最激进的仿生机器人公司，与EFM共享"纤维肌肉+流体驱动"范式，但使用传统液压泵而非集成EHD泵。

| 信息 | 内容 |
|---|---|
| **公司** | Clone Robotics（波兰） |
| **创始人** | Łukasz Kozlik（CTO，7年人体解剖学研究）、Dhanush Radhakrishnan（CEO） |
| **核心技术** | Myofiber：水压驱动McKibben型人工肌肉纤维 |
| **产品线** | Clone Hand（24DOF, 37块McKibben肌肉）→ Clone Torso（2024）→ Protoclone V1（2025.02，世界首台双足肌肉骨骼机器人）→ Clone Alpha（2026） |
| **性能** | Myofiber收缩>30%，响应<50ms，每3g纤维产生1kg力；500W液压泵（心脏模拟）驱动全身 |
| **全身规格** | 200+DOF，1000+根肌纤维，500+传感器；170cm/60kg；NVIDIA Jetson Thor GPU |
| **融资** | 累计710万美元（Access VC, Initialized Capital, Pioneer Fund 等） |
| **关键对比** | Clone使用传统液压泵+外部流体系统；EFM使用集成EHD泵+闭环回路（更紧凑但力密度略低）。两者均验证了"纤维肌肉"路线的工程可行性。 |
| **来源** | [Clone Robotics 官网](https://www.clonerobotics.com/); [中国网报道](https://big5.china.com.cn/gate/big5/qq.china.cn.anbaogroup.net/2026-06/13/content_371203154327.shtml); [与非网报道](https://m.eefocus.com/article/1986126.html); [Origin of Bots](https://www.originofbots.com/news/clone-robotics-myofiber-muscles-achieve-biomimetic-production-milestone) |

---

## 九、其他高相关理论与方法论文

| # | 标题 | 作者 | 期刊 | 年份 | DOI | 贡献 |
|---|---|---|---|---|---|---|
| 1 | **A concise guide to modelling the physics of embodied intelligence in soft robotics** | G. Mengaldo et al. | *Nat. Rev. Phys.* | 2022 | — | 软体机器人具身智能物理建模指南，为理解EFM控制提供理论框架。 |
| 2 | Untethered soft robotics | S. I. Rich, R. J. Wood, C. Majidi | *Nat. Electron.* | 2018 | — | 无束缚软体机器人综述，与EFM"无需外部液压"理念一致。 |
| 3 | Bioinspired underwater soft robots: from biology to robotics and back | L. Li, B. Qin, J. Yu | *npj Robotics* | 2026 | — | 仿生水下软体机器人，展示流体驱动在复杂环境的应用。 |

---

## 十、文献检索策略记录

| 数据库 | 检索词 | 日期 |
|---|---|---|
| Google Scholar / Semantic Scholar | "Electrofluidic fiber muscles" + "HASEL actuator" + "EHD pump soft robotics" | 2026-06-17 |
| Google Scholar | "McKibben pneumatic artificial muscle review" + "soft fluidic actuator review 2024" | 2026-06-17 |
| Google Scholar | "dielectric elastomer actuator review comparison" + "antagonistic muscle pair robotics" | 2026-06-17 |
| Web News / Press | "Clone Robotics" + "Myofiber" | 2026-06-17 |
| CrossRef / DOI 直查 | 逐条验证所有DOI可解析性 | 2026-06-17 |

**筛选标准**：
- 核心论文：同行评审期刊（Science/Science Robotics/Nature/PWAS/IEEE等）
- 综述论文：优先2020年后，高被引
- 预印本：标注为未同行评审
- Clone Robotics：以公司官方及权威科技媒体报道为准

---

## 十一、与笔记仓库的关联

本参考文献文件服务于以下笔记：
- [[MIT液体驱动机器人]] — 核心笔记
- [[工业机器人 MOC]] — 上位MOC
- [[论文-第二部分-发展趋势-扩展稿]] — 新型驱动与结构章节
- [[机器人学文献地图]] — 可补充软体/连续体机器人方向文献

**后续待查概念**：
- Peano-HASEL 与 Donut HASEL 的详细性能对比
- Clone Robotics Myofiber 的疲劳寿命数据
- EHD泵的介电流体配方优化（哪种流体介质最优）
- EFM的闭环控制策略（力/位置控制精度）

---

## 参考文献完整列表（APA 格式）

1. Afsar, O. K., Pupillo, G., Vitucci, G., Babatain, W., Ishii, H., & Cacucciolo, V. (2026). Electrofluidic fiber muscles. *Science Robotics*, *11*, eady6438. https://doi.org/10.1126/scirobotics.ady6438
2. Smith, M., Cacucciolo, V., & Shea, H. (2023). Fiber pumps for wearable fluidic systems. *Science*, *379*(6639), 1327–1332. https://doi.org/10.1126/science.ade8654
3. Acome, E., Mitchell, S. K., Morrissey, T. G., Emmett, M. B., Benjamin, C., King, M., Radakovitz, M., & Keplinger, C. (2018). Hydraulically amplified self-healing electrostatic actuators with muscle-like performance. *Science*, *359*(6371), 61–65. https://doi.org/10.1126/science.aao6139
4. (2025). Designing McKibben muscles: a critical review for practical implementation. *Bioinspiration & Biomimetics*. https://doi.org/10.1088/1748-3190/ae66c0
5. Tondu, B. (2012). Modelling of the McKibben artificial muscle: A review. *Journal of Intelligent Material Systems and Structures*. https://doi.org/10.1177/1045389X11435435
6. Rus, D., & Tolley, M. T. (2015). Design, fabrication and control of soft robots. *Nature*, *521*, 467–475. https://doi.org/10.1038/nature14543
7. El-Atab, N., et al. (2020). Soft actuators for soft robotic applications: a review. *Advanced Intelligent Systems*, *2*, 2000128.
8. Yasa, O., et al. (2023). An overview of soft robotics. *Annual Review of Control, Robotics, and Autonomous Systems*, *6*, 1–29.
9. Molla, M. H. O. R., Chen, J., & Xu, C. et al. (2026). Advancing soft robotics: recent progress in dielectric elastomer and fluid actuators. *npj Robotics*. https://doi.org/10.1038/s44182-026-00074-3
10. Yao, D. R., Kim, I., Yin, S., & Gao, W. (2024). Multimodal soft robotic actuation and locomotion. *Advanced Materials*, *36*, e2308829.
11. Moon, J. H., et al. (2026). Fiber-type artificial muscles for robotic actuation. *npj Robotics*.
12. Sarker, A., et al. (2024). A review on recent trends of bioinspired soft robotics: actuators, control methods, materials selection, sensors, challenges, and future prospects. *Advanced Intelligent Systems*, 2400414. https://doi.org/10.1002/aisy.202400414
13. Nakamura, T. (2024). Fluid-driven soft actuators for soft robots. *Journal of Robotics and Mechatronics*, *36*(2), 251–259. https://doi.org/10.20965/jrm.2024.p0251
14. Chen, Y., Chirarattananon, P., & Jayaram, K. (2026). A call for a performance-driven approach for soft robotics research. *npj Robotics*.
15. Bar-Cohen, Y., & Anderson, I. A. (2019). Electroactive polymer (EAP) actuators—background review. *Mechanics of Soft Materials*, *1*, 5.
16. Park, J. H., et al. (2024). Cooperative antagonistic mechanism driven by bidirectional pneumatic artificial muscles for soft robotic joints. *Mechatronics*, *97*, 103099. https://doi.org/10.1016/j.mechatronics.2023.103099
17. Mengaldo, G., et al. (2022). A concise guide to modelling the physics of embodied intelligence in soft robotics. *Nature Reviews Physics*, *4*, 595–610.
18. Rich, S. I., Wood, R. J., & Majidi, C. (2018). Untethered soft robotics. *Nature Electronics*, *1*, 102–112.
19. Li, L., Qin, B., & Yu, J. (2026). Bioinspired underwater soft robots: from biology to robotics and back. *npj Robotics*.
20. Clone Robotics. (2025–2026). Myofiber artificial muscle technology & Protoclone V1 humanoid robot. Company reports & press coverage.
*（内容由AI生成，仅供参考）*
