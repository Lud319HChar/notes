---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_737ea04567a911f1aa625254006c9bbf
    ReservedCode1: g6XBHsIMIVYA0/HPO7xgMbMBO9TpcyGyiH8Zlx9NF/RWhVzcNLIDloddHoVZcj3aPMVfYvZJ3c6nmGrLKV7gYbe8aES5gVHeMa2lO2OQ8Ljt18CBnD9wPDvyH3AsJVk+73ezZN5aafuMd1Bh0lWLBtnbZvjpKKn+ey0VLRlNSYQmytkBJDphVwqKhLQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_737ea04567a911f1aa625254006c9bbf
    ReservedCode2: g6XBHsIMIVYA0/HPO7xgMbMBO9TpcyGyiH8Zlx9NF/RWhVzcNLIDloddHoVZcj3aPMVfYvZJ3c6nmGrLKV7gYbe8aES5gVHeMa2lO2OQ8Ljt18CBnD9wPDvyH3AsJVk+73ezZN5aafuMd1Bh0lWLBtnbZvjpKKn+ey0VLRlNSYQmytkBJDphVwqKhLQ=
---



# 普朗特-格劳尔奇点 MOC

> Prandtl–Glauert singularity —— 可压缩流动线性理论在 Ma→1 处的数学奇点。

---

## 知识地图

```mermaid
graph TD
    A[普朗特-格劳尔奇点 MOC] --> B[普朗特-格劳尔变换]
    A --> C[普朗特-格劳尔奇点]
    A --> D[普朗特-格劳厄凝结云]
    A --> E[可压缩流动 - 前置知识体系]
    
    B --> F[压力系数变换公式]
    B --> G[亚音速可压缩修正]
    
    C --> H[Ma→1 数学发散]
    C --> I[Karman-Tsien修正]
    C --> J[线性理论适用边界]
    
    D --> K[音爆云/冷凝云现象]
    D --> L[与PG奇点的概念澄清]
    
    E --> M[数学基础]
    E --> N[流体力学基础]
    E --> O[可压缩流动]
    E --> P[学习路线图]
```

---

## 奠基论文

| 作者 | 年份 | 论文 | 出处 |
|------|------|------|------|
| **Hermann Glauert** | 1928 | *The Effect of Compressibility on the Lift of an Aerofoil* | Proc. Royal Society A, Vol.118, pp.113–119 |
| Ludwig Prandtl | 1904 | *Über Flüssigkeitsbewegung bei sehr kleiner Reibung* | Heidelberg数学物理大会 |
| Theodore von Kármán & 钱学森 (H.S. Tsien) | 1947 | Karman–Tsien 修正（PG奇点消除） | — |

> **关键澄清**：Prandtl–Glauert singularity 作为术语在文献中首次明确使用，多见于 20 世纪中期以后的空气动力学教科书和综述。1928 年 Glauert 论文提出的是普朗特-格劳尔**变换**，奇点是该变换公式在 Ma→1 时自然导出的数学结果。

---

## 子笔记索引

| 笔记 | 内容 | 类型 |
|------|------|:--:|
| [[普朗特-格劳尔变换]] | 核心变换公式、压力系数变换、推导与应用 | 原子卡 |
| [[普朗特-格劳尔奇点]] | Ma→1 数学发散、奇点定义、Karman-Tsien修正、物理意义 | 原子卡 |
| [[普朗特-格劳厄凝结云]] | 音爆云现象、物理机制、与PG奇点的概念澄清 | 原子卡 |
| [[可压缩流动 - 前置知识体系]] | 学习路线图（四层递进）、推荐教材 | 原子卡 |

---

## 所属学科定位

| 层级 | 领域 |
|------|------|
| 一级学科 | 流体力学 |
| 二级学科 | 可压缩流体动力学 / 气体动力学 |
| 三级方向 | 跨音速流动理论 |
| 交叉领域 | 应用数学（奇异摄动理论）、航空航天工程 |

---

## 概念速查

| 概念 | 一句话 | 对应笔记 |
|------|--------|----------|
| PG变换 | 将不可压缩流场结果推广到亚音速可压缩流的线性变换 | [[普朗特-格劳尔变换]] |
| PG奇点 | 变换公式在 Ma→1 时分母趋零，压力系数预测发散至无穷 | [[普朗特-格劳尔奇点]] |
| 音爆云/冷凝云 | 跨音速飞行时水汽凝结形成的锥形云雾，**非**数学奇点 | [[普朗特-格劳厄凝结云]] |
| Karman-Tsien修正 | 1947年提出的非线性修正，消除PG奇点，预测更接近实验 | [[普朗特-格劳尔奇点]] |

---

## 相关笔记

- [[可压缩流动 - 前置知识体系]]
- 跨介质无人机项目（气动设计相关）
*（内容由AI生成，仅供参考）*
