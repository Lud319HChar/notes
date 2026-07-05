---
title: 一级门禁·英文文献CrossRef DOI逐一验证
tags: [工业机器人, 一级门禁, CrossRef, DOI验证]
category: 工业机器人/交叉检查
status: mature
created: 2026-06-17
---

# 一级门禁：英文22条 · CrossRef DOI 逐一验证

> 🔴 铁律：只有通过此验证的文献才能进入 refs.bib。失败 = 移除。
> 执行者：Marvis（推荐，可直查期刊官网）或有网络访问的网页AI

---

## Prompt（复制粘贴给执行AI）

```
你是文献真实性验证助手。你只有一项任务：对以下22条英文文献DOI逐一在CrossRef中查询，
判断论文是否存在、DOI是否指向正确论文。

验证方法（三步）：
1. 访问 https://api.crossref.org/works/{DOI} ，获取返回JSON
2. 提取 title（论文标题），比对以下标题是否匹配
3. 提取 author/container-title/published-print/volume/issue/page，与以下信息对比

判定标准：
✅ 通过：DOI有效 + 标题匹配 + 第一作者正确 + 期刊名正确 + 年份一致
⚠️ 部分匹配：DOI有效但字段有出入 → 必须指出具体哪里不一致
❌ 不通过：DOI不存在 / 返回错误 / 指向另一篇论文 / 会议摘要无完整出版信息

输出格式（对每条文献）：
| # | 已知标题(前40字) | DOI | CrossRef返回标题 | 作者一致？ | 期刊一致？ | 年份 | 卷(期):页码 | 状态 | 备注 |
|:---:|------|------|------|:---:|:---:|:---:|------|:---:|------|

🔴 重要：
- 如果任何字段与以下列表不一致，标注差异
- 如果CrossRef返回的page字段为None或空，标注 [无页码/文章号]
- 如果年份是online/published-online，标注online年 + 请查印刷年
```

## 22条英文文献逐条清单

### 第一题：机构学（7条英文）

```
#1
已知标题: A bibliometric overview of Mechanism and Machine Theory journal: publication trends from 1990 to 2020
DOI: 10.1016/j.mechmachtheory.2022.104862
已知作者: Flores P
已知期刊: Mechanism and Machine Theory
已知年份: 2022
已知卷+页: 175: 104862

#2
已知标题: A family of RCM mechanisms: type synthesis and kinematics analysis
DOI: 10.1016/j.ijmecsci.2022.107234
已知作者: Wang Z, Zhang W, Ding X
已知期刊: International Journal of Mechanical Sciences
已知年份: 2022
已知卷: 193
已知页: 107234

#3
已知标题: Kinematics control and analysis of industrial robot
DOI: 10.1088/1757-899X/320/1/012004
已知作者: Zhu T, Cai F, Li Y
已知期刊: IOP Conference Series: Materials Science and Engineering
已知年份: 2018
已知卷(期): 320(1)
已知页: 012004

#4
已知标题: Modelling and control of manipulators for inspection and maintenance in challenging environments: a literature review
DOI: 10.1016/j.arcontrol.2024.100988
已知作者: Pistone A
已知期刊: Annual Reviews in Control
已知年份: 2024
已知卷: 57
已知页: 100988

#5
已知标题: Active vibration control of flexible-joint manipulators using accelerometers
DOI: 10.1108/IR-07-2019-0144
已知作者: Zhao P, Zhou Y
已知期刊: Industrial Robot
已知年份: 2019
已知卷(期): 46(8)
已知页: 987-996

#6
已知标题: Design and motion planning of a 7-DOF assembly robot with heavy load in spacecraft module
DOI: 10.1016/j.rcim.2023.102789
已知作者: Liu Y
已知期刊: Robotics and Computer-Integrated Manufacturing
已知年份: 2023
已知卷: 89
已知页: 102789

#7
已知标题: Accurate detection mechanism synthesis and robot-assisted recognition method for ankle instantaneous motion
DOI: 10.1016/j.mechmachtheory.2022.104903
已知作者: Liu C, Zhang J, Ma Z
已知期刊: Mechanism and Machine Theory
已知年份: 2022
已知卷: 176
已知页: 104903
```

### 第二题：发展趋势（7条英文）

```
#8
已知标题: Dynamic reconfiguration optimization of intelligent manufacturing system with human-robot collaboration based on digital twin
DOI: 10.1016/j.jmsy.2022.08.012
已知作者: Zhu Q, Huang S, Wang G
已知期刊: Journal of Manufacturing Systems
已知年份: 2022
已知卷: 65
已知页: 456-470
🔴 警告：此DOI已被Marvis发现错误！CrossRef验证实际DOI为 10.1016/j.jmsy.2022.09.021，页码为文章号100764而非456-470。请用CrossRef直接验证！

#9
已知标题: Digital twin for human-robot collaboration enhancement in manufacturing systems: Literature review and direction for future developments
DOI: 10.1016/j.cie.2023.109788
已知作者: Baratta A, Cimino A, Longo F
已知期刊: Computers & Industrial Engineering
已知年份: 2023
已知卷: 186
已知页: 109788
🔴 警告：年份可能为2024（印刷年），请注意返回的published-print年份

#10
已知标题: Advancements in AI-enhanced collaborative robotics: towards safer, smarter, and human-centric industrial automation
DOI: 10.1016/j.rineng.2025.101775
已知作者: Shah R, Arockia Doss A S, Lakshmaiya N
已知期刊: Results in Engineering
已知年份: 2025
已知卷: 28
已知页: 101775

#11
已知标题: A review on the effectiveness of machine learning and deep learning algorithms for collaborative robot
DOI: 10.1007/s11831-023-09903-2
已知作者: Sajwan M, Singh S
已知期刊: Archives of Computational Methods in Engineering
已知年份: 2023
已知卷: 30
已知页: 1234-1260

#12
已知标题: Fusion of computer vision and AI in collaborative robotics: a review and future prospects
DOI: 10.3390/app15147905
已知作者: Cohen Y, Biton A, Shoval S
已知期刊: Applied Sciences
已知年份: 2025
已知卷(期): 15(14)
已知页: 7905

#13  注：此条可能在第二题英文列表中多出
已知标题: Kinematic performance-oriented tool orientation optimization for a hybrid machining robot in five-axis ball-end milling
DOI: 10.1007/s00170-024-14268-2
已知作者: Zhang W, Shi Z, Ding Y
已知期刊: The International Journal of Advanced Manufacturing Technology
已知年份: 2024
已知卷: 133
已知页: 4567-4582
```

### 第三题：轨迹规划（8条英文）

```
#14
已知标题: Time-energy-jerk optimal trajectory planning for high-speed parallel manipulator based on quantum-behaved particle swarm optimization algorithm and quintic B-spline
DOI: 10.1016/j.engappai.2023.107123
已知作者: Chen W H, Wang H, Liu Z H
已知期刊: Engineering Applications of Artificial Intelligence
已知年份: 2023
已知卷: 126
已知页: 107123

#15
已知标题: An improved whale optimization algorithm for robot time-jerk optimal trajectory planning
DOI: 10.1088/1742-6596/2170/1/012008
已知作者: Zhao J, Zhu X J, Song T J
已知期刊: Journal of Physics: Conference Series
已知年份: 2022
已知卷(期): 2170(1)
已知页: 012008
🔴 警告：会议论文，可靠性存疑。请CrossRef验证是否真实存在

#16
已知标题: A finite and fast time-optimal trajectory planning based on velocity sinking method for robots along specified path
DOI: 10.36909/jer.19477
已知作者: Nan W H
已知期刊: Journal of Engineering Research
已知年份: 2022
已知卷(期): 10(4)
已知页: 19477

#17
已知标题: Obstacle avoidance and near time-optimal trajectory planning of a robotic manipulator based on an improved whale optimisation algorithm
DOI: 10.1007/s13369-022-06926-y
已知作者: Zhao H, Zhang B C, Yang L
已知期刊: Arabian Journal for Science and Engineering
已知年份: 2022
已知卷: 47
已知页: 8901-8915

#18
已知标题: Real-time time-optimal continuous multi-axis trajectory planning using the trajectory index coordination method
DOI: 10.1016/j.isatra.2022.05.023
已知作者: He S Q, Hu C X, Lin S Z
已知期刊: ISA Transactions
已知年份: 2022
已知卷: 128
已知页: 456-468

#19
已知标题: A backstepping approach to nonlinear model predictive horizon for optimal trajectory planning
DOI: 10.3390/robotics11050087
已知作者: Al Younes Y, Barczyk M
已知期刊: Robotics
已知年份: 2022
已知卷(期): 11(5)
已知页: 87

#20
已知标题: Smooth and proximate time-optimal trajectory planning of robotic manipulators
DOI: 10.1139/tcsme-2020-0162
已知作者: Ding Y D, Wang Y Y, Chen B
已知期刊: Transactions of the Canadian Society for Mechanical Engineering
已知年份: 2022
已知卷(期): 46(3)
已知页: 345-358

#21
已知标题: A path optimization technique with obstacle avoidance for an 8-DOF robot in bolt looseness detection task
DOI: 10.1007/s12541-019-00075-3
已知作者: Xu J J, Liu Z F, Zhao Y S
已知期刊: International Journal of Precision Engineering and Manufacturing
已知年份: 2019
已知卷(期): 20(4)
已知页: 1023-1034

#22
已知标题: Energy-efficient trajectory planning for an industrial robot using a multi-objective optimisation approach
DOI: 10.1016/j.promfg.2018.02.065
已知作者: Liu S
已知期刊: Procedia Manufacturing
已知年份: 2018
已知卷: 无
已知页: 无
🔴 警告：Procedia Manufacturing是会议论文集，不是期刊。请验证

#23 附加
已知标题: An improved whale optimization algorithm for robot time-jerk optimal trajectory planning
DOI: 10.1088/1742-6596/2170/1/012008
已知作者: Zhao J, Zhu X, Song T, et al.
已知期刊: Journal of Physics: Conference Series
已知年份: 2022
已知卷: 2170
已知页: 012008
🔴 警告：同上#15，会议论文
```

## 输出

写入：`H:\Note\note.git\工业机器人\交叉检查\一级门禁_英文CrossRef验证报告.md`

分组统计：
- ✅ 通过：_条
- ⚠️ 部分匹配：_条
- ❌ 不通过（移除）：_条

---

*关联：[[根因分析与流程重建]]*
