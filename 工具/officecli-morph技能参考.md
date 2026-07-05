---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_e2113ff4658511f195cd525400d9a7a1
    ReservedCode1: ZWRbOeCokCnkwXQqOOcrRrkjRsafyv36Eu9qISsEB0BlQ2GsYKxth8M/HDq3z+J/XGxHT3BpsUJB08QQeJpAV0b9MqlgpYd7DkwQco+xXvTshFvsucAtwB8ZmHkpm0IGEviVHRBE9BikrR6HycfHkQzmLqtyDFbVitJVQ5zGVop8Qr6mVIC6wqdamfQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_e2113ff4658511f195cd525400d9a7a1
    ReservedCode2: ZWRbOeCokCnkwXQqOOcrRrkjRsafyv36Eu9qISsEB0BlQ2GsYKxth8M/HDq3z+J/XGxHT3BpsUJB08QQeJpAV0b9MqlgpYd7DkwQco+xXvTshFvsucAtwB8ZmHkpm0IGEviVHRBE9BikrR6HycfHkQzmLqtyDFbVitJVQ5zGVop8Qr6mVIC6wqdamfQ=
---



# officecli-morph 技能参考

> 来源：DeepSeek 聊剪藏中的 officecli morph-ppt 官技文档精简。基于 [[officecli-pptx技能参考]]，叠加 Morph 专属规则。

## Morph 核心机制

PowerPoint Morph 通过**相邻幻灯片间同名形状的插值**实现平滑过渡。

```
Slide 1: shape name="!!scene-ring" x=5cm  width=8cm
Slide 2: shape name="!!scene-ring" x=20cm width=12cm transition=morph
→ 结果：环形平滑移动、放大
```

**关键约束**：只有 slide N+1 设置了 `transition=morph` 才生效。

## 三前缀命名体系（非协商）

| 前缀 | 角色 | 生命周期 |
|---|---|---|
| `!!scene-*` | 背景/装饰 | 跨整份文档持久存在，极少 ghost |
| `!!actor-*` | 内容/前景 | 跨一个章节演变，退出时 ghost 到 `x=36cm` |
| `#sN-*` | 单页内容（标题/要点） | 添加在 slide N，ghost 在 slide N+1 |

**硬规则**：`!!scene-*` 和 `!!actor-*` 不得重名（如 `!!scene-card` + `!!actor-card` 冲突）。

## Ghost 规则

**永远不删除 `!!` 前缀的形状**——而是移到画布外 `x=36cm`（33.87cm 画布右侧外），使退出动画可见。

```bash
# Slide 3: ghost 掉 !!actor-metric（从 slide 2 可见 → slide 3 消失动画）
officecli add "$FILE" "/slide[3]" --type shape \
  --prop 'name=!!actor-metric' --prop text="42%" \
  --prop x=36cm --prop y=8cm --prop width=6cm --prop height=3cm
```

## 四种 Morph 模式

| 模式 | 说明 | 关键操作 |
|---|---|---|
| **(a) 单元素 Morph** | 标题从居中放大 → 左上角缩小，为新内容让位 | 同 `!!actor-headline`，slide 2 改 position+size |
| **(b) 多元素协调 Morph** | 3个场景装饰（环/点/带）跨3页重新定位，模拟镜头平移 | `!!scene-ring` + `!!scene-dot` + `!!scene-band`，每页改 x/y/width/opacity |
| **(c) 进入动画** | 新形状只在 slide B 出现（A无同名） | 目标页直接添加 `!!actor-*`，无 ghost 来源 |
| **(d) 退出动画（Ghost）** | slide A 可见 → slide B 搬到 `x=36cm` | 必须显式 ghost 到离屏位置 |

## Morph 配对规划表（编码前必填）

| 配对 | Slide A | Slide B | 参与 Actor | B 上 Ghost |
|---|---|---|---|---|
| 1→2 | ring 居中 5cm, #s1-title 可见 | ring 移至 x=20cm, #s2-subtitle 揭示 | `!!scene-ring` 演变 | `#s1-title` → x=36cm |
| 2→3 | `!!actor-feature-box` 大(14cm) | box 缩小(6cm), `!!actor-metric` 进入 | ring + feature-box + metric | `#s2-subtitle` → x=36cm |
| 3→4 | 内容章节A | 章节B分隔页 | — | `!!actor-feature-box` + `!!actor-metric` → x=36cm |

## 空间变化规则

相邻幻灯片必须满足 **位移 ≥ 5cm 或 旋转 ≥ 15° 或 尺寸变化 ≥ 30%**（至少3个 morph 配对形状），否则过渡退化为淡入淡出。

## 已知限制

- **图表不参与 morph**：`add --type chart` 不接受 `name`，只能淡入
- **`transition=morph` 自动给形状名加 `!!` 前缀**：之后必须用 `/slide[N]/shape[K]` 索引路径，`@name=` 选择器会失效
- **无独立 `transition` 元素**：`officecli help pptx transition` 返回错误，transition 是 slide 的属性
- **仅在 PowerPoint 365 / Keynote / WPS 中渲染**：LibreOffice 及多数 Web 查看器只显示为普通淡入

## 相关笔记

- [[officecli-pptx技能参考]] — PPT 基础技能（配色表/字体表/图表决策表）
*（内容由AI生成，仅供参考）*
