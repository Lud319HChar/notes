---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_a9cc868768a911f1aa625254006c9bbf
    ReservedCode1: W9wG5L4dcsD+pRtOY3QiZaSCzb4+GxXhOABQv6vt5W5lnEq7cEZBfIOa8/IQcB6tJVxbeHvj8Heq9iPvvOxfoioC6088bpKlSpEEdveptrxAVcMmoAhnUlIV4bY4ub+iFG7kpHkkhWf9rruDe7JoCrR0e43iSYMZSJOHXmUnxPZJc97LTfQgemcrpnU=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_a9cc868768a911f1aa625254006c9bbf
    ReservedCode2: W9wG5L4dcsD+pRtOY3QiZaSCzb4+GxXhOABQv6vt5W5lnEq7cEZBfIOa8/IQcB6tJVxbeHvj8Heq9iPvvOxfoioC6088bpKlSpEEdveptrxAVcMmoAhnUlIV4bY4ub+iFG7kpHkkhWf9rruDe7JoCrR0e43iSYMZSJOHXmUnxPZJc97LTfQgemcrpnU=
---



# Roadbook

Roadbook 是一个 **Web 地图标记与行程规划工具**，集成 AI 助手、多地图源、中国坐标系自动转换、以及携程购票/小红书探索等本地化功能。支持 Serverless（Cloudflare Workers）和 Docker 两种部署模式。

- **GitHub**：[chenxuan520/roadbook](https://github.com/chenxuan520/roadbook)

## 技术栈

| 层级 | 技术 |
|------|------|
| 部署方案 A | Cloudflare Workers（Serverless 一键部署，免费） |
| 部署方案 B | Docker 容器化 |
| 地图 | OpenStreetMap、高德、Google、ESRI 卫星图 |
| 搜索 | Photon、Nominatim、Overpass、高德、天地图 |

## 核心功能

### 地图操作
- **多地图源**：OSM / 高德 / Google / ESRI 卫星图
- **智能搜索**：集成 5+ 搜索服务
- **坐标转换**：自动处理 GCJ-02 / BD-09 → 标准 GPS

### 标记点管理
- 多样化标记（数字 / Emoji / 自定义图标和颜色）
- 时间规划：按日期分组显示
- 拖拽编辑、名称/标注/坐标详细信息

### 路线连接
- 多种交通方式（汽车/火车/地铁/飞机/步行）
- 智能距离计算、自动耗时估算
- 一键生成百度/高德/腾讯/Google 导航链接

### 本地化集成
- **携程购票**：火车票/机票查询
- **小红书探索**：发现目的地内容
- **Google 酒店**：查找和预订住宿

### 费用管理
- 按日期记录开销（金额 + 备注）
- 实时统计每日/总预算
- 双击编辑、回车保存

### 数据导出
- JSON 导入/导出
- **HTML 导出**（含完整地图信息）
- **长图 PNG 导出**（每日地图 + 时间轴，适合朋友圈/群聊分享）
- **ICS 日历导出**（iCalendar 标准，导入 Apple/Google/Outlook 日历）
- 分享链接生成

### AI 助手
- 右下角悬浮球唤起，自然语言与地图交互

## 部署

```bash
# Serverless（Cloudflare Workers）
# 一键部署前后端，免费无需维护

# Docker
docker run ...
```

## 与我相关

- 地图标记/轻量规划定位，与 [[a_basic_travel_planner]] 同属地图工具，Roadbook 功能更丰富（AI + 购票 + 导出）
- 中国本地化功能（坐标系转换、携程、小红书）是独特优势
- 与 [[OpenTripPlanner]] 可搭配：OTP 做后端路线引擎，Roadbook 做前端展示
- Serverless 部署模式与 [[TREK]] 的 Docker 自托管形成互补
*（内容由AI生成，仅供参考）*
