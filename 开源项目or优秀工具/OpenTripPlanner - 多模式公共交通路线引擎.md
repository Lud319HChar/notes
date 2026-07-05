---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_9efdaecb68a911f1aa625254006c9bbf
    ReservedCode1: 29oqQQUtuVLCVRF+ZGC3xLd9Qb33c4U1llOY7GSXefn0XnU0piBRRnzEcpTirMxSwcS9slsgUI3kmF9HrXXtECuS0DLIq7zpWuOsMSeQ097z36zE9qWIzxWJXn6C4qTAZXGxTz2tAs4BxCba8++vdb0oW9yYFboFuYEgiLVuwft+bMqpy8vsgjGPqNY=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_9efdaecb68a911f1aa625254006c9bbf
    ReservedCode2: 29oqQQUtuVLCVRF+ZGC3xLd9Qb33c4U1llOY7GSXefn0XnU0piBRRnzEcpTirMxSwcS9slsgUI3kmF9HrXXtECuS0DLIq7zpWuOsMSeQ097z36zE9qWIzxWJXn6C4qTAZXGxTz2tAs4BxCba8++vdb0oW9yYFboFuYEgiLVuwft+bMqpy8vsgjGPqNY=
---



# OpenTripPlanner

OpenTripPlanner（OTP）是一个**成熟的生产级多模式公共交通路线规划引擎**，由全球多个城市的交通机构使用。它支持步行、自行车、公交、驾车等多种交通方式的换乘规划。

- **GitHub**：[opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner)
- **Stars**：2,600 | **语言**：Java | **生态**：22 个仓库、90+ 个问题、1.1k Fork

## 定位

OTP 并非面向消费者的旅行 App，而是**面向机构和开发者的路线引擎**。全球多数城市的公共交通机构（包括欧洲、北美、澳洲多个城市）使用 OTP 作为其官方行程规划系统的后端。

## 核心能力

- **多模式换乘**：步行、自行车、公交（巴士/地铁/轻轨/火车）、驾车无缝组合
- **实时数据**：支持 GTFS（静态时刻表）和 GTFS-RT（实时到站/延误）
- **自行车规划**：专用自行车道、共享单车、安全偏好
- **无障碍路线**：轮椅可达路径规划
- **批量分析**：Travel Time Map（等时线）、可达性分析

## 技术生态

| 组件 | 说明 | 技术 |
|------|------|------|
| OpenTripPlanner（核心） | 路线规划引擎 | Java |
| otp-react-redux | 前端行程规划应用 | React + Redux |
| otp-ui | React 组件库 | TypeScript |
| otp-datastore | 查询日志与回放 | JavaScript |

## 适用场景

- 城市公共交通机构官方行程规划系统
- 交通可达性研究分析
- 多模式路线对比与评估
- 作为后端引擎嵌入其他旅游应用

## 与我相关

- 与 [[TREK]] 路线优化功能有交集，但 OTP 是底层引擎，TREK 是消费级应用
- 可与 [[Roadbook]] 等前端地图工具搭配使用
- 三者定位层次：OTP（引擎层）→ [[TREK]]（应用层）→ [[Roadbook]]（展示层）
*（内容由AI生成，仅供参考）*
