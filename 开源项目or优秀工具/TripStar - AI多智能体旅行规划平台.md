---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_a10a419668a911f18805525400d9a7a1
    ReservedCode1: t8xYlxo5b+DH8HXfFnKw/sqxWpAtz8JxqhMyNX2TLAuGRSswS/kjZx0wT8IsB3rA+d/qbw/YQsCijVNQ+ITGcejfYg8qEZGwfgvl97Sj8iMO24E39hU79pfRJMCWEat0xWbbaM0SOAPd8MYaw+yKyzoDxcOpSaKe16ittN+r+Wp5zmYgqRx9wtT7uak=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_a10a419668a911f18805525400d9a7a1
    ReservedCode2: t8xYlxo5b+DH8HXfFnKw/sqxWpAtz8JxqhMyNX2TLAuGRSswS/kjZx0wT8IsB3rA+d/qbw/YQsCijVNQ+ITGcejfYg8qEZGwfgvl97Sj8iMO24E39hU79pfRJMCWEat0xWbbaM0SOAPd8MYaw+yKyzoDxcOpSaKe16ittN+r+Wp5zmYgqRx9wtT7uak=
---



# TripStar（旅途星辰）

TripStar 是一款**AI 多智能体协作文旅规划平台**，基于 HelloAgents 智能体框架构建，通过四大 Agent 分工协作，将数小时的攻略制作压缩至几分钟。

- **GitHub**：[TripStarAgent/TripStar](https://github.com/TripStarAgent/TripStar)
- **定位**：替代传统手动整理攻略的低效模式

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue3 + 高德地图（暗黑玻璃拟物 UI） |
| 后端 | FastAPI（异步） |
| 智能体框架 | HelloAgents |
| 数据源 | 高德地图 POI、天气 API、住宿数据 |
| 特色 | 知识图谱行程结构展示、多语言 |

## 多智能体架构

四大 Agent 各司其职：

| Agent | 职责 |
|-------|------|
| 旅程总控 Agent | 意图拆解、结果整合 |
| 景点规划师 | 高德 POI 搜索 + 路线优化 |
| 天气管家 | 获取目标日期气象数据 |
| 机酒专员 | 按预算匹配住宿与交通方案 |

## 核心功能

- **一键生成可视化行程**：每日详细安排（景点、交通、住宿、餐饮、开放时间、预约提醒、门票价格）
- **精细化攻略**：减少模型幻觉，保证行程信息真实可落地
- **预算自动统计**
- **暗黑玻璃拟物 UI**、多语言切换
- **知识图谱行程结构展示**

## 与我相关

- 同为 AI 驱动旅行规划，与 [[Trip_Agents]] 共享 HelloAgents 框架（Trip_Agents 提供三种后端实现对比学习）
- 与 [[CrewAI Travel Planner]] 同属多 Agent 协作范式，但框架不同（HelloAgents vs CrewAI）
- 与 [[AI-TripPlanner]] 同用高德地图，但 TripStar 是多智能体架构，AI-TripPlanner 是基于 Gemini 的单模型 MERN 全栈
*（内容由AI生成，仅供参考）*
