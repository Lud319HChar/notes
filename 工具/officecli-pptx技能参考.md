---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_df660566658511f18b225254006c9bbf
    ReservedCode1: Lk2YGT1Dvfu57xWXEfY4rdnsPQtHJGYmFXdEKtOdEaaiWGSy/tWezhLM9Kutwqu5RyXasBzERSfa9zyTPVf8HstkUvMeH+Py3stt7j91EXwOBX4SEa9qhqqOccPX1ImDMTa2bgENTyYIqmlDNpYLliAy5fP18Ye1TsSeKfzyipRcyQ3Zsx1lJeIH6gk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_df660566658511f18b225254006c9bbf
    ReservedCode2: Lk2YGT1Dvfu57xWXEfY4rdnsPQtHJGYmFXdEKtOdEaaiWGSy/tWezhLM9Kutwqu5RyXasBzERSfa9zyTPVf8HstkUvMeH+Py3stt7j91EXwOBX4SEa9qhqqOccPX1ImDMTa2bgENTyYIqmlDNpYLliAy5fP18Ye1TsSeKfzyipRcyQ3Zsx1lJeIH6gk=
---



# officecli-pptx 技能参考

> 来源：DeepSeek 聊剪藏中的 officecli-pptx 官技文档精简。安装方式见 [[officecli-morph技能参考]]。

## 核心命令速查

| 命令 | 用途 |
|---|---|
| `officecli create "$FILE"` | 创建新 PPT |
| `officecli open "$FILE"` / `close "$FILE"` | 打开/关闭（resident 模式） |
| `officecli add "$FILE" / --type slide --prop layout=blank --prop background=XXX` | 添加幻灯片 |
| `officecli add "$FILE" /slide[N] --type shape --prop text="..."` | 添加形状文本 |
| `officecli add "$FILE" /slide[N] --type chart --prop chartType=column` | 添加图表 |
| `officecli add "$FILE" /slide[N] --type notes --prop text="..."` | 添加演讲者备注 |
| `officecli set "$FILE" "/slide[N]/shape[@name=X]" --prop animation=fade-entrance-400` | 设置动画 |
| `officecli view "$FILE" outline` | 查看大纲 |
| `officecli view "$FILE" html` | 生成 HTML 预览 |
| `officecli validate "$FILE"` | 结构校验 |
| `officecli query "$FILE" 'shape:contains("文本")'` | 跨幻灯片搜索 |

## 硬性规范

- **标题 ≥ 36pt** bold，正文 **≥ 18pt**，标题 ≥ 2× 正文
- **两字体上限**：一个标题字体 + 一个正文字体
- **每页必有非文本视觉元素**（形状/图表/图标/渐变带）
- **每页必配演讲者备注**

## 配色表（10 套主题）

| 主题 | Primary | Secondary | Accent | Text | Muted |
|---|---|---|---|---|---|
| Midnight Executive | `1E2761` | `CADCFC` | `FFFFFF` | `333333` | `8899BB` |
| Coral Energy | `F96167` | `F9E795` | `2F3C7E` | `333333` | `8B7E6A` |
| Forest & Moss | `2C5F2D` | `97BC62` | `F5F5F5` | `2D2D2D` | `6B8E6B` |
| Charcoal Minimal | `36454F` | `F2F2F2` | `212121` | `333333` | `7A8A94` |
| Warm Terracotta | `B85042` | `E7E8D1` | `A7BEAE` | `3D2B2B` | `8C7B75` |
| Berry & Cream | `6D2E46` | `A26769` | `ECE2D0` | `3D2233` | `8C6B7A` |
| Ocean Gradient | `065A82` | `1C7293` | `21295C` | `2B3A4E` | `6B8FAA` |
| Teal Trust | `028090` | `00A896` | `02C39A` | `2D3B3B` | `5E8C8C` |
| Sage Calm | `84B59F` | `69A297` | `50808E` | `2D3D35` | `7A9488` |
| Cherry Bold | `990011` | `FCF6F5` | `2F3C7E` | `333333` | `8B6B6B` |

选用原则：金融 → Midnight Executive，产品发布 → Coral Energy，安全/LOTO → Cherry Bold。

## 字体配对表

| 标题 | 正文 | 适用 |
|---|---|---|
| Georgia | Calibri | 正式商务/金融/高管报告 |
| Arial Black | Arial | 大胆营销/产品发布 |
| Calibri | Calibri Light | 简洁企业风 |
| Cambria | Calibri | 传统专业/法律/学术 |
| Trebuchet MS | Calibri | 友好科技/创业/SaaS |
| Impact | Arial | 粗体标题/活动/主题演讲 |
| Palatino | Garamond | 优雅编辑/奢侈/非营利 |
| Consolas | Calibri | 开发工具/技术工程 |

## 图表决策表

| 数据形态 | 用 | 不用 |
|---|---|---|
| 类别比较（A vs B vs C） | `column`（垂直）/ `bar`（≥6类水平） | pie（合并）、line（无时间轴） |
| 时间序列 1-3 系列 | `line` | area（遮挡）、bar（暗示离散） |
| 占比 2-5 切片 | `pie` / `doughnut` | 8+切片无法读 |
| 相关性/分布 | `scatter` | line（暗示排序） |
| 多类别×多指标密集 | stacked `column` 或 heatmap | 每指标一个图 |
| KPI 快照（单个大数） | **大文本 shape**（60-72pt + ≤5字副标签） | 仪表盘/小柱状图 |

## 常见工作流

```
open → slide+background → title → body → notes → close → validate
```

构建顺序：封面 → 目录 → 章节分隔页 → 章节内容 → 总结。

## Shell 引用陷阱

| 陷阱 | 正确做法 |
|---|---|
| 路径中的 `[N]` | 始终引号包裹：`"/slide[1]"` |
| `$` 在 text 中 | 单引号：`--prop text='$15M'` |
| `\n` / `\t` | CLI 不解析，用 batch heredoc 的 JSON `"\n"` |

## 相关笔记

- [[officecli-morph技能参考]] — Morph 动画过渡技能
*（内容由AI生成，仅供参考）*
