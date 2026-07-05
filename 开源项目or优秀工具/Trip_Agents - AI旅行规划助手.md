---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_a38fa33b68a911f18805525400d9a7a1
    ReservedCode1: R4359ZZ1MVBP3umvEvW5be/07Sc3T4rqwuzDiSSu0JEsnNilAWVGdJYe6dN4MRrolNwCg/1e0DSXM/isv6Rkk3elDRgML//sQ7V7LLq85GWnkPnOM9rdCoxETPeXS2ISunOi70twOCVFDBbI/pvmYddlP6VMmiQe/7ytJCHfyLqGq/ZDv6pEy6O8NiQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_a38fa33b68a911f18805525400d9a7a1
    ReservedCode2: R4359ZZ1MVBP3umvEvW5be/07Sc3T4rqwuzDiSSu0JEsnNilAWVGdJYe6dN4MRrolNwCg/1e0DSXM/isv6Rkk3elDRgML//sQ7V7LLq85GWnkPnOM9rdCoxETPeXS2ISunOi70twOCVFDBbI/pvmYddlP6VMmiQe/7ytJCHfyLqGq/ZDv6pEy6O8NiQ=
---



# Trip_Agents

Trip_Agents 是一个前后端分离的 **AI 旅行规划助手**，独特之处在于保留了**三种后端实现**，方便对比学习不同 Agent 技术路线。

- **GitHub**：[Keep-Doing-guoguo/Trip_Agents](https://github.com/Keep-Doing-guoguo/Trip_Agents)

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue3 + TypeScript + Vite + Ant Design Vue + 高德地图 JS API |
| 后端（原始） | FastAPI + HelloAgents + MCPTool + amap-mcp-server |
| 后端（LangChain） | FastAPI + LangChain + 高德 Web API |
| 后端（LangGraph） | FastAPI + LangGraph + LangChain + 高德 Web API |
| 导出 | html2canvas / jsPDF（导出图片/PDF） |

## 三种后端对比

| 实现 | 技术路线 | 适用场景 |
|------|---------|---------|
| `backend` | HelloAgents + MCP | 学习 HelloAgents 和 MCP 协议 |
| `backend_langchain` | LangChain 链式调用 | 学习 LangChain 基础，流程简单直观 |
| `backend_langraph_chain` | LangGraph + LangChain | 学习多步骤 Agent 工作流、状态流转、节点编排 |

## 核心功能

- 根据城市、日期、天数、交通方式、住宿偏好生成旅行计划
- 推荐每日景点、酒店、餐饮和预算
- 查询高德地图 POI、天气等信息
- 前端展示行程、地图、天气、预算
- **支持编辑行程**和**导出 PDF/图片**

## 推荐学习顺序

```
backend → backend_langchain → backend_langraph_chain
```

## 与我相关

- 与 [[TripStar]] 共享 HelloAgents 框架和多智能体理念，Trip_Agents 更侧重**技术对比学习**
- 与 [[CrewAI Travel Planner]] 同属多 Agent 范式，Trip_Agents 后端 LangGraph 实现与 CrewAI 都是工作流编排，但框架不同
- 与 [[AI-TripPlanner]] 同为 AI 旅行规划，Trip_Agents 中国内生态更友好（高德地图）
*（内容由AI生成，仅供参考）*
