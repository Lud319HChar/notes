---
tags: [飞行器设计, 气动布局, 尾翼]
category: 飞行器外形
created: 2026-05-30
---

# V型尾翼

**英文**: V-Tail / Butterfly Tail

**缩写**: —

## 定义

两个尾翼面呈 V 形布置、兼具水平安定面和垂直安定面功能的尾翼形式。通过混控逻辑，差动偏转产生偏航力矩，同向偏转产生俯仰力矩。

## 详细说明

V 型尾翼由 Jerzy Rudlicki 于 1930 年首次提出并应用于 Hanriot H-28 教练机。V 型尾翼的每个尾翼面在俯仰和偏航方向均有分量。

混控矩阵（标准 V 尾配置）：

$$
\begin{bmatrix} \delta_{left} \\ \delta_{right} \end{bmatrix} = 
\begin{bmatrix} \cos\Gamma & \sin\Gamma \\ \cos\Gamma & -\sin\Gamma \end{bmatrix}
\begin{bmatrix} \delta_{elevator} \\ \delta_{rudder} \end{bmatrix}
$$

其中 $\Gamma$ 为 V 尾上反角（尾翼面与水平面的夹角），通常 30°~45°。

优势：
- 减少浸润面积（两个面 vs. 三个面）→ 降低摩擦阻力
- 雷达隐身好（减少角反射器效应）
- 结构重量轻

劣势：
- 俯仰-偏航耦合效应 → 控制律复杂
- 大攻角下偏航控制能力下降

跨介质飞行器常采用 V 尾布局（如长弓1号/2号）以减少水下湿面积和折叠机构的复杂度。

## 相关概念

- [[飞翼布局]]
- [[鸭式布局]]
- [[跨介质航行器]]

## 参考资料

- 来源笔记：[[01-空气动力学与飞行器设计]]
- Raymer D.P. Aircraft Design. AIAA, 2018.
- 吕达等. DBFAUV. 兵器装备工程学报.
