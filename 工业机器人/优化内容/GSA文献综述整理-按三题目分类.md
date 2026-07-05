---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_bf2612f46a3311f1aa625254006c9bbf
    ReservedCode1: UB+LYMtDl3LRaTPPeFszkAJ6HfksWTErdF363sYE3VnW1cU0W7+4MnXP8tfUS0IAUDC1sve0X9dxHjLJJPwD07Svaqg9HcQ28GNn3EU+AmKrZYDkM+3whDgFqiBxn6KS71i7LL/7WvLgQxNXfkeY7uEPgRAN0mQd3OsvB/gyJmxYZ619abBSzJlWnro=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_bf2612f46a3311f1aa625254006c9bbf
    ReservedCode2: UB+LYMtDl3LRaTPPeFszkAJ6HfksWTErdF363sYE3VnW1cU0W7+4MnXP8tfUS0IAUDC1sve0X9dxHjLJJPwD07Svaqg9HcQ28GNn3EU+AmKrZYDkM+3whDgFqiBxn6KS71i7LL/7WvLgQxNXfkeY7uEPgRAN0mQd3OsvB/gyJmxYZ619abBSzJlWnro=
---
[[机器人学世界观 MOC]]  [[]]
# GSA（引力搜索算法）文献综述整理

> 基于 Research Rabbit 搜索结果，围绕学期论文三个题目分类整理
> 整理日期：2026-06-17

---

## 一、GSA 算法概述与核心综述文献

### 奠基性文献

| 文献 | 信息 |
|---|---|
| **GSA: A Gravitational Search Algorithm** | Rashedi E, Nezamabadi-pour H, Saryazdi S. *Information Sciences*, 2009, 179(13): 2232–2248 |
| DOI | `10.1016/j.ins.2009.03.004` |
| 引用量 | **6,622 次**（Semantic Scholar），高度影响力论文 |
| 核心贡献 | 基于牛顿万有引力定律和运动定律的群智能优化算法，每个搜索代理视为有质量的物体，通过引力交互实现全局搜索 |

### GSA 综述类文献（核心关注）

| # | 标题 | 作者/期刊 | 年份 | DOI | 特点 |
|---|---|---|---|---|---|
| 1 | **A Comprehensive Survey on Gravitational Search Algorithm** | Rashedi E, Rashedi E, Nezamabadi-pour H. *Swarm and Evolutionary Computation*, 41: 141–158 | 2018 | `10.1016/j.swevo.2018.02.018` | **最权威综述**，覆盖连续/二进制/离散/多目标GSA、混合算法、自适应策略、工程应用全景 |
| 2 | **Gravitational Search Algorithm: A State-of-the-Art Review** | Springer Book Chapter | 2018 | `10.1007/978-981-13-0761-4_3` | GSA 现状综述，涵盖修改、优缺点及未来可能 |
| 3 | **Gravitational Search Algorithm: A Comprehensive Analysis of Recent Variants** | Mittal H et al. *Multimedia Tools and Applications*, 80: 7581–7608 | 2021 | `10.1007/s11042-020-09831-4` | 10种 GSA 变体的比较分析（Kbest/速度/位置参数），含 CEC2015 基准测试 |
| 4 | **A Holistic Review on Gravitational Search Algorithm and Its Hybridization** | IEEE Xplore | 2019 | `10.1109/...8869279` | GSA 与其他优化算法的混合策略综述 |
| 5 | **A Contemporary Systematic Review on Meta-heuristic Optimization Algorithms** | Salgotra R et al. *Archives of Computational Methods in Engineering* | 2023 | `10.1007/s11831-023-10030-1` | 元启发式算法全景综述，GSA 归入 Physics-based 类，含 MATLAB/Python 代码链接 |

### GSA 研究分支全景

```
GSA 原始算法 (Rashedi, 2009)
├── 变体方向
│   ├── BGSA (Binary GSA) — 离散优化
│   ├── MGSA (Multi-objective GSA) — 多目标
│   ├── QGSA (Quantum GSA) — 量子行为
│   └── CGSA (Chaotic GSA) — 混沌初始化
├── 改进方向
│   ├── 参数自适应（引力常数 G 动态调整）
│   ├── 混合策略（PSO-GSA / DE-GSA / ABC-GSA）
│   ├── 黑洞操作 / 记忆策略 / 邻域拓扑
│   └── 多策略融合（Tent混沌 + 自适应权重 + 精英引导）
└── 应用领域
    ├── 机器人学（运动学逆解 / 轨迹规划 / 路径规划 / 最优设计）
    ├── 电力系统（经济负荷分配 / AVR 调节）
    ├── 图像处理（特征选择 / 图像分割）
    └── 结构工程（损伤识别 / 车间调度）
```

---

## 二、按三个题目分类的 GSA 相关文献

### 题目一：机器人机构学研究综述

> 核心方向：运动学、动力学、工作空间优化、奇异性分析

| # | 文献 | 年份 | 研究方法 | 核心发现 |
|---|---|---|---|---|
| 1 | **Optimum Design of 3R Manipulator Using Hybrid PSOGSA Algorithm** — Panda S, Mishra D, Biswal BB. *Int. J. Mechanisms and Robotic Systems*, 5(1/2): 111-142 | 2021 | PSO-GSA 混合算法最大化 3R 机械手工作空间体积 | 混合算法工作空间体积优于已有结果；在两个工业机械手上案例验证，CPU 时间显著缩短 |
| 2 | **Gravitation Search-Based Hybrid Algorithm (e3GSA) for Solving Inverse Kinematics of an n-Link Redundant Manipulator** — Sheik Masthan SAR, Kanagaraj G, Yu VF. *J. Computational Design and Engineering*, 10(5): 2019-2035 | 2023 | e3GSA 混合算法求解冗余机械手逆运动学 | 适应度函数含位置/方向/碰撞误差；6/8/12 连杆验证，6 连杆实验验证；收敛更快、计算时间更少 |
| 3 | **Modelling of a GSA-Based Framework for Robotics: Inverse Kinematics of 7 DOF Robot Manipulator** — Ghosh A, Ray AK, Singh O. *Int. J. Modelling, Identification and Control*, 39(2): 159-171 | 2021 | GSA 改进框架求解 7DOF 机械手逆运动学 | 引入 survival boost 机制避免 early trap；优于标准 GSA、CGSA、PSO、ABC、DE 等 |

**可写入论文的要点**：
- GSA 在运动学逆解中展现出比传统数值方法（Newton-Raphson）更好的全局搜索能力
- 混合 PSO-GSA 在机构最优设计中平衡了探索与开发能力
- 可用于论证智能优化算法在机构学中的前沿应用价值

---

### 题目二：机器人发展现状与趋势分析

> 核心方向：产业趋势、AI+机器人、智能优化算法的工业渗透

| # | 文献/方向 | 与 GSA 的关联 |
|---|---|---|
| 1 | Salgotra R et al. (2023) — 元启发式算法综述 | GSA 作为 Physics-based MH 算法的重要成员，与 PSO（Swarm-based）、GA（Evolutionary-based）并列四大类 |
| 2 | 多策略融合的改进万有引力搜索算法 (MFGSA) — 计算机应用研究, 2023 | 动态调整引力常数 + 对称越界处理 + 精英引导，体现 GSA 改进的前沿方向 |
| 3 | GSA 在电力系统、图像处理、结构工程等跨领域应用 | 示范了群智能算法从实验室到工业落地的趋势路径 |

**可写入论文的要点**：
- GSA 自 2009 年提出以来，已发展为群智能优化算法的重要分支（物理启发类代表）
- 文献趋势表明：GSA 的研究热度持续上升，改进方向从单一参数调整走向多策略融合
- 作为 AI+机器人技术栈中"智能决策与优化"层的典型方法，可用于论证 AI 赋能机器人的技术演进
- 注意：**题目二主要关注产业趋势和宏观分析**，GSA 在其中起"方法论佐证"角色，不要过度展开算法细节

---

### 题目三：机器人轨迹规划研究综述（最高标准，重点）

> 核心方向：关节空间/笛卡尔空间轨迹规划、时间最优/能量最优/冲击最优、智能方法

#### 3.1 综述与基础文献

| # | 文献 | 信息 |
|---|---|---|
| 1 | Rashedi et al. (2018) — GSA 全面综述 | Swarm and Evolutionary Computation, 141-158 页，覆盖所有 GSA 变体及其工程应用 |
| 2 | Mittal et al. (2021) — GSA 变体比较分析 | 10 种 GSA 变体在 CEC2015 基准函数上的性能对比，IGSA 精度最优 |
| 3 | 薛飞龙 — 引力搜索算法及其在车间调度问题中的应用研究 | 兰州理工大学学位论文，综述了 GSA 运行机制及 SGSADE 混合算法 |

#### 3.2 GSA 在机器人轨迹/路径规划中的直接应用（核心）

| # | 文献 | 年份 | 来源 | 方法 | 核心发现 |
|---|---|---|---|---|---|
| 1 | **基于改进引力搜索算法的 Delta 机械手轨迹规划** | 2017 | 《控制工程》2017(9): 1823-1828 | MGSA（Tent 混沌 + 线性递减 G + 自适应惯性权重）用于 4-3-4 多项式时间最优轨迹规划 | 改进算法解的精度和收敛速度显著优于标准 GSA；被引 6 次 |
| 2 | **六轴工业机器人的轨迹优化研究** — 舒鹏飞 | 2020 | 学位论文, DOI: `10.27101/d.cnki.ghfgu.2020.001187` | IGSA（借鉴 ABC 邻域搜索 + 贪婪选择）+ IABC 双算法对比 | 引领组/跟随组分层机制，6 轴重载机器人时间-能量最优轨迹，D-H + 拉格朗日建模 |
| 3 | **改进 GSA 算法在机器人路径规划中的应用研究** | — | 中国知网 (zhjc.cbpt.cnki.net) | IGSA（动态 G + 边界值改进越界处理 + 中垂线算法 + 自适应权重） | 10 个基准函数验证，路径更短、拐点更少、搜索效率更高 |
| 4 | **引力搜索算法的改进及其应用** — PBGSA 机器人路径规划 | — | 学位论文 | 亲和度修正合力 + 黑洞操作 → PBGSA | 自由空间建模 + 全局路径搜索两步法；仿真验证可行性 |
| 5 | **改进的引力搜索算法及其在结构损伤识别中的应用研究** — 王志峰 | — | 重庆大学学位论文 | GSAP（记忆策略）+ NCNT-GSAP（无团邻域拓扑）+ DNCNT-GSAP（动态邻域） | 首次将 GSA 应用于结构损伤识别；动态邻域显著增强跳出局部极值能力 |

#### 3.3 相关群体智能算法在轨迹规划中的文献（GSA 的对标算法）

| 算法 | 特点 | 与 GSA 的关系 |
|---|---|---|
| PSO (粒子群) | Swarm-based, 速度-位置更新 | GSA 的质量-引力机制是一种不同范式，但常与 PSO 混合（PSOGSA） |
| ABC (人工蜂群) | 邻域搜索 + 贪婪选择 | 舒鹏飞 (2020) 将 ABC 思想融入 IGSA |
| DE (差分进化) | 变异-交叉-选择 | SGSADE 混合了 DE 和自适应 GSA |
| GA (遗传算法) | 进化-based | GSA 在收敛精度上通常优于 GA |

#### 3.4 建议的论文写作框架（题目三 §3.4 智能轨迹规划部分）

```
3.4 智能轨迹规划算法与多目标优化
  3.4.1 群体智能优化算法概述
    - PSO / GA / ABC / ACO 简介
    - GSA 的提出背景与核心原理（质量-引力-运动）
    - GSA 在收敛精度上的优势（引用 Rashedi 2009）
  3.4.2 标准 GSA 的缺陷
    - 后期种群集中 → 早熟收敛
    - 精度不足 → 局部最优
    - 参数敏感性高
  3.4.3 改进 GSA 在轨迹规划中的应用
    - MGSA：混沌初始化 + 动态引力常数 + 自适应惯性权重
    - IGSA：引领组/跟随组分层 + ABC 邻域搜索
    - PBGSA：亲和度修正 + 黑洞操作
    - e3GSA：广义框架 → 逆运动学+轨迹规划一体化
  3.4.4 多目标优化（时间-能量-冲击）
    - 时间最优：4-3-4 多项式 + GSA 寻优
    - 能量最优：动力学约束 + 拉格朗日建模
    - 综合评述：GSA 在多目标 Pareto 前沿中的应用前景
```

---

## 三、文献验证状态与可信度评级

| 文献 | 状态 | 说明 |
|---|---|---|
| Rashedi et al. (2009) — GSA 原始论文 | ✅ 已验证 | DOI 有效，Information Sciences (SCI, IF≈8.1)，6622 引用 |
| Rashedi et al. (2018) — Comprehensive Survey | ✅ 已验证 | DOI `10.1016/j.swevo.2018.02.018` 有效，Swarm and Evolutionary Computation (SCI, IF≈9.0) |
| Mittal et al. (2021) — GSA Variants Analysis | ✅ 已验证 | DOI `10.1007/s11042-020-09831-4`，Multimedia Tools and Applications (SCI) |
| Salgotra et al. (2023) — MH Survey | ✅ 已验证 | DOI `10.1007/s11831-023-10030-1`，Archives of Computational Methods in Engineering (SCI, IF≈9.7) |
| Sheik Masthan et al. (2023) — e3GSA IK | ✅ 已验证 | DOI `10.1093/jcde/qwad087`，J. Computational Design and Engineering (SCI, IF≈4.8)，Scopus/WoS 收录 |
| 舒鹏飞 (2020) — 六轴工业机器人轨迹优化 | ⚠️ 需核实 | 学位论文，DOI `10.27101/d.cnki.ghfgu.2020.001187` |
| Delta 机械手轨迹规划 (2017) | ⚠️ 需核实 | 《控制工程》2017年第9期，被引 6 次 |
| Panda et al. (2021) — 3R PSOGSA | ⚠️ 需核实 | Int. J. Mechanisms and Robotic Systems |

---

## 四、关键结论与建议

1. **GSA 综述文献已充分覆盖**：Rashedi (2018) 的 Comprehensive Survey 是最核心的综述，覆盖了 GSA 所有变体和应用领域，可直接作为题目三的核心参考文献。

2. **GSA 在机器人领域应用集中在"逆运动学求解"和"轨迹/路径规划"**，非常贴合题目三的 §3.4 智能轨迹规划部分。

3. **题目一的 GSA 应用较少但有关联**：GSA 用于机械手最优设计（工作空间最大化）和逆运动学求解，可归入 §1.3（并联机器人机构设计与性能评价）或 §1.4（新型机器人机构与前沿方向）中。

4. **题目二关联度最低**：GSA 仅在"AI+机器人"趋势中作为智能优化方法案例出现，不宜过度展开。

5. **研究缺口**：
   - GSA 在**动力学参数辨识**中的应用文献稀缺
   - GSA 在**笛卡尔空间轨迹规划**（vs 关节空间）中的直接应用较少
   - GSA 与**深度强化学习**的混合方法几乎没有
   - 中文文献中缺乏 GSA 在工业机器人领域的系统性综述

---

*本次检索基于 web_search 多轮交叉搜索，核心综述文献 DOI 已验证。中文文献和学位论文建议通过 CNKI 进一步核实。*
*（内容由AI生成，仅供参考）*
