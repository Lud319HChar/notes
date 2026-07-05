---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_bdaf882663c411f18c3c5254007bceed
    ReservedCode1: S1nqo3TbfiiVSRf1CU9cK06vRqtcIj6AUUKomdNjO+bOe7zMInrjSjgVBM4XAroLvPkhisZOdTm3/UO3blgkxPqvL5kpwc5W/JE4ZJz/zMsfkaaKMyBRi0khp4GAVkjFcULZidgnH+OAit6/nVv4iM4aciUpRD9y0nLqk4V+neS6ezAR1yXLu41bLXs=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_bdaf882663c411f18c3c5254007bceed
    ReservedCode2: S1nqo3TbfiiVSRf1CU9cK06vRqtcIj6AUUKomdNjO+bOe7zMInrjSjgVBM4XAroLvPkhisZOdTm3/UO3blgkxPqvL5kpwc5W/JE4ZJz/zMsfkaaKMyBRi0khp4GAVkjFcULZidgnH+OAit6/nVv4iM4aciUpRD9y0nLqk4V+neS6ezAR1yXLu41bLXs=
---



# 系统工程与MDO

**英文**: Systems Engineering and Multidisciplinary Design Optimization

**缩写**: SE/MDO

## 定义

跨介质飞行器是一个典型的多学科强耦合系统。气动/水动、结构、控制、通信、能源等子系统之间存在双向耦合，传统的"分而治之"设计方法导致子系统局部最优但全局次优。MDO 通过数学优化框架协调各学科，寻找全局最优解。

## 详细说明

### 多学科耦合关系

跨介质飞行器的学科耦合矩阵：

| 学科 A → 学科 B | 耦合机制 |
|-----------------|----------|
| 外形 → 结构 | 外形决定载荷分布和结构重量 |
| 结构 → 外形 | 结构重量影响翼载和飞行性能 |
| 外形 → 推进 | 阻力决定推力需求 |
| 推进 → 能源 | 功率需求决定电池容量和重量 |
| 能源 → 结构 | 电池重量影响总体重量分配 |
| 控制 → 结构 | 控制面载荷影响结构设计 |
| 密封 → 散热 | 密封设计限制散热路径 |

### MDO 方法

| 方法 | 全称 | 原理 | 适用性 |
|------|------|------|--------|
| CO | Collaborative Optimization | 系统级 + 学科级两级优化 | 学科自治需求强 |
| CSSO | Concurrent Subspace Optimization | 各学科并行优化子空间 | 计算资源充足 |
| MDF | Multidisciplinary Feasible | 每次迭代做全学科分析 | 耦合强时收敛慢 |
| IDF | Individual Discipline Feasible | 解耦学科，引入一致性约束 | 小规模问题 |

跨介质飞行器推荐 CO 方法：系统级协调重量、气动、推进三学科，学科级独立优化各自子问题。

### 全局优化 vs 局部优化

传统设计流程（串行）：外形设计 → 结构设计 → 推进选型 → 能源匹配。缺陷：后期发现问题需返回修改前期 → 大量迭代 → 最终方案是妥协而非最优。

MDO 流程（并行）：所有学科同时设计，通过敏度分析 $\partial f_i / \partial x_j$ 量化耦合强度，驱动全局优化器寻优。

### MBSE 应用

基于模型的系统工程 (MBSE) 使用 SysML 建模：
- 需求图：追踪从用户需求到技术指标的映射
- 块定义图：子系统分解和接口定义
- 参数图：约束关系和性能指标绑定

跨介质飞行器 MBSE 的挑战：模型粒度的平衡——过细则模型维护成本高，过粗则失去分析价值。

## 数学公式

MDO 标准形式：

$$
\begin{aligned}
\min \quad & f(\mathbf{x}, \mathbf{y}) \\
\text{s.t.} \quad & g_i(\mathbf{x}, \mathbf{y}_i) \leq 0, \quad i = 1,\dots,N \\
& \mathbf{y}_i = \text{Discipline}_i(\mathbf{x}, \mathbf{y}_{j \neq i})
\end{aligned}
$$

其中 $\mathbf{x}$ 为共享设计变量，$\mathbf{y}_i$ 为学科 $i$ 的状态变量。

## 相关概念

- [[轻重矛盾分析]]
- [[气动水动外形矛盾]]
- [[推进系统矛盾]]
- [[能源与续航]]
- [[散热设计难点]]
- [[核心难点分析]]
- [[原子笔记/跨介质/跨介质航行器]]

## 参考资料

- J.R.R.A. et al. Multidisciplinary Design Optimization of a HAUAV. 2021.
- Wynn et al. Systems Engineering for Unmanned Underwater Vehicles. 2019.
*（内容由AI生成，仅供参考）*
