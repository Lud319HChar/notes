---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_a7bc014068a911f18805525400d9a7a1
    ReservedCode1: srrG22xEvE83poFYXpWypH7ZH0kFaPyr0ofz9mTVf0qE5yS0ZvTMeC78xS4PRaPcZ82lSw3Nt3Uji5Wt+5BzxGDBK1U3PyPovhfu5a1Zir4/pJtx36CoAtOcsBMRZQ4trc7Ruu8T64sn0T/Ql09D660LxCA+qhV3TZUuHwQNp7DrI4A8eQuMCIwCyeg=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_a7bc014068a911f18805525400d9a7a1
    ReservedCode2: srrG22xEvE83poFYXpWypH7ZH0kFaPyr0ofz9mTVf0qE5yS0ZvTMeC78xS4PRaPcZ82lSw3Nt3Uji5Wt+5BzxGDBK1U3PyPovhfu5a1Zir4/pJtx36CoAtOcsBMRZQ4trc7Ruu8T64sn0T/Ql09D660LxCA+qhV3TZUuHwQNp7DrI4A8eQuMCIwCyeg=
---



# CrewAI Travel Planner

CrewAI Travel Planner 是一个基于 **CrewAI 多 Agent 框架**的 AI 旅行规划工具，通过 Streamlit 提供交互式 Web UI，调用 Serper API 实时搜索 + Google Gemini 生成 3 日行程与预算方案。

- **GitHub**：[swagat2001/Itenary-travel-planner](https://github.com/swagat2001/Itenary-travel-planner)
- **License**：MIT

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 UI | Streamlit |
| AI 框架 | CrewAI（多 Agent 编排） |
| 搜索 | Serper API（实时旅行信息） |
| LLM | Google Gemini-1.5-Flash |
| 公开访问 | Ngrok |
| 语言 | Python |

## 三 Agent 工作流

| Agent | 职责 |
|-------|------|
| Travel Researcher | 获取旅游景点、天气、交通信息 |
| Budget Planner | 查找酒店、航班、费用估算 |
| Itinerary Planner | 整合数据生成 3 日旅行计划 |

工作流程：用户输入目的地和预算 → 点击生成 → Researcher 采集信息 → Budget Planner 估算费用 → Itinerary Planner 输出计划。

## 核心功能

- 实时旅行研究（景点、天气、交通）
- 预算规划（酒店、航班、费用明细）
- **3 日行程生成**（AI 驱动推荐）
- Streamlit 交互式 Web UI
- 通过 Ngrok 公开访问

## 可扩展方向

README 规划的未来增强：
- 多日自定义行程
- 航班比价集成（Skyscanner API）
- Google Maps API 导航
- GPT-4 备选模型
- Booking.com API 酒店预订

## 项目结构

```
Travel-Planner/
├── app.py              # 主应用
├── requirements.txt    # 依赖
└── README.md
```

## 与我相关

- 与 [[TripStar]] 和 [[Trip_Agents]] 同为多 Agent 旅行规划，但使用 CrewAI 框架（vs HelloAgents / LangGraph）
- 三 Agent 分工模式与 [[TripStar]] 四大 Agent 架构类似，CrewAI Travel Planner 更轻量
- 与 [[AI-TripPlanner]] 同用 Gemini，但 CrewAI Travel Planner 通过 CrewAI 编排多 Agent，AI-TripPlanner 为单模型推理
- Streamlit 快速原型方式可对比 [[Trip_Agents]] 的 Vue3 重前端方案
*（内容由AI生成，仅供参考）*
