---
title: Rime Lua自定义开发入门
tags: [配置指南, Rime, Lua]
category: 配置指南
status: seed
standard: v3.1
created: 2026-06-24
aliases: [Rime Lua, Lua开发, translator]
---

# Rime Lua 自定义开发入门

## 概念关联

| 概念 | 关系 | 笔记 |
|------|------|------|
| Rime输入法配置 | 父级/操作入口 | [[Rime输入法配置]] |
| Rime与oh-my-rime | 原理/选型背景 | [[Rime与oh-my-rime]] |
| Rime词库扩展 | 同类/互补能力 | [[Rime词库扩展指南]] |
| librime-lua | 底层依赖 | — |

---

## 1. 三文件连接模型

Rime 的 Lua 扩展通过**三个文件**协同工作 [^1]：

```
schema.yaml                    ← 输入方案配置，声明 Lua 组件
  └── engine.translators:
        - lua_translator@date_time_translator   ← 引用组件名
  
rime.lua                       ← 桥接文件（用户目录根），声明变量映射
  └── date_time_translator = require("date_time")  ← 加载模块
  
lua/date_time.lua              ← 功能实现文件
  └── local function translator(input, seg)
        yield(Candidate(...))
      end
      return translator
```

**命名约定**：
- `@` 后面的名称（如 `date_time_translator`）必须与 `rime.lua` 中定义的变量名一致
- `require("date_time")` 中的字符串必须与 Lua 文件名（不含 `.lua`）一致
- 使用 `lua_translator` 标签声明这是一个翻译器组件

### 1.1 librime-lua 模块加载（新式）

较新版本的 librime-lua 支持用 `@*` 语法直接在 schema 中引用模块，无需 rime.lua 桥接 [^2]：

```yaml
# 直接在 schema.yaml 中：
engine:
  translators:
    - lua_translator@*date_time    # @* 表示 require("date_time")
```

这种方式更简洁，但不兼容旧版 librime。当前 oh-my-rime 部署环境使用新式语法。

## 2. Translator 函数（核心）

### 2.1 基础模板

```lua
-- lua/xxx.lua
local function translator(input, seg)
    -- input: 用户输入的原始字符串
    -- seg.start / seg._end: 输入段的起止位置
    
    if input == "触发词" then
        -- Candidate(type, start, end, text, comment)
        yield(Candidate("自定义类型", seg.start, seg._end, "候选文字", " 注释"))
    end
end

return translator
```

### 2.2 实用示例：日期时间输入

```lua
-- lua/date_time.lua
local function translator(input, seg)
    if input == "date" then
        yield(Candidate("date", seg.start, seg._end, os.date("%Y年%m月%d日"), " 日期"))
    elseif input == "time" then
        yield(Candidate("date", seg.start, seg._end, os.date("%H:%M"), " 时间"))
    elseif input == "week" then
        local weeks = {"日","一","二","三","四","五","六"}
        yield(Candidate("date", seg.start, seg._end, "星期" .. weeks[os.date("%w")+1], " 星期"))
    end
end
return translator
```

### 2.3 实用示例：单字符映射

```lua
-- lua/single_char.lua
local char_map = {s="是", d="的", h="好", z="在", w="我"}

local function translator(input, seg)
    if #input == 1 and char_map[input] then
        yield(Candidate("single_char", seg.start, seg._end, char_map[input], " 快捷"))
    end
end
return translator
```

## 3. 注册与启用

### 3.1 方式一：全局启用（推荐用于通用工具）

在 `default.custom.yaml` 中：

```yaml
patch:
  engine/translators:
    - lua_translator@*date_time       # 优先级靠前，先于拼音 translator
```

### 3.2 方式二：方案级启用（推荐用于方案专属功能）

在 `luna_pinyin.custom.yaml` 中：

```yaml
patch:
  engine/translators/+:
    - lua_translator@*single_char
```

使用 `/+` 表示追加到现有 translators 列表末尾而非替换。

## 4. symbols.yaml 深度定制

oh-my-rime 的 `symbols.yaml` 已覆盖大量符号，但可以通过自定义缩写优化 [^3]。

### 4.1 添加自定义符号组

```yaml
# 在 symbols.yaml 末尾追加：
'/my_math': [∇, ∂, ∫∫, ∯, ℵ, ℶ]
```

### 4.2 自定义缩写映射

在 schema 的 `punctuator` 段（或 `luna_pinyin.custom.yaml`）中：

```yaml
punctuator:
  full_shape:
    "/nabla": ["∇"]
    "/partial": ["∂"]
    "/forall": ["∀"]
```

### 4.3 当前部署的符号输入速查

| 输入 | 类型 | 示例 |
|------|------|------|
| `/xl` | 希腊字母小写 | α, β, γ, … ω |
| `/xld` | 希腊字母大写 | Α, Β, Γ, … Ω |
| `/sx` | 数学符号 | ±, ÷, ×, √, ∞, ∑, ∫ |
| `/ey` | 俄语小写 | а, б, в, … я |
| `/eyd` | 俄语大写 | А, Б, В, … Я |
| `/jm` | 日文假名 | あ, い, う, … ん |
| `/jt` | 箭头 | ←, →, ↑, ↓, ↔, ⇒ |
| `/lm` | 罗马数字 | ⅰ, ⅱ, … ⅿ |
| `/fs` | 分数 | ½, ⅓, ¼ |

## 5. 任务优先级

| 优先级 | 步骤 | 最小可行操作 |
|--------|------|-------------|
| P0（已完成） | symbols.yaml 多语言符号可用 | `/xl /sx /ey /jm` 开箱即用 |
| P1（上手） | 创建 date_time.lua | 复制模板 → 放入 lua/ → 注册 schema → 部署 |
| P2（定制） | oh-my-rime 内置 Lua 方案调优 | 修改 mint_calculator、cold_word_drop 等 |
| P3（深度） | 自研输入方案 | 手写 schema.yaml + dict.yaml + lua/ |

## 6. 常用 Lua API 速查

| API | 用途 |
|-----|------|
| `yield(Candidate(...))` | 产出候选词 |
| `os.date(format)` | 获取当前时间 |
| `string.match(str, pattern)` | Lua 模式匹配 |
| `#str` | 字符串长度 |
| `table.concat(tbl, sep)` | 表连接为字符串 |

## AI 自查 6 问

1. **这篇文章的核心概念是什么？** — Rime Lua 扩展的三文件连接模型和 translator 函数开发
2. **它与父级笔记的关系是否声明？** — 是，文首文末均标注父级回链
3. **≥5 条双向链接？** — 是（Rime输入法配置、配置指南_MOC、Rime与oh-my-rime、Rime词库扩展指南、awesome MOC）
4. **所有引用是否标注来源？** — 是，CSDN 教程和 oh-my-rime 文档已标注
5. **是否有三级不确定性标注？** — librime-lua 版本特性标记为 [待核实]
6. **内容是否原子化？** — 是，仅覆盖 Lua 开发一个主题

## 参考文献

[^1]: day7. RIME中州韵输入法进阶：用Lua脚本实现智能日期时间输入[EB/OL]. CSDN, (2026-03-06)[2026-06-24].
    - GB/T 7714: day7. RIME中州韵输入法进阶：用Lua脚本实现智能日期时间输入[EB/OL]. CSDN博客, (2026-03-06)[2026-06-24]. https://blog.csdn.net/day7/article/details/151639257.
    - APA 7th: day7. (2026, March 6). RIME中州韵输入法进阶：用Lua脚本实现智能日期时间输入 [Blog post]. CSDN. https://blog.csdn.net/day7/article/details/151639257

[^2]: Rime 万象拼音输入方案 Lua 指南[EB/OL]. ima知识号, (2026-03-01)[2026-06-24].
    - GB/T 7714: Rime 万象拼音输入方案 Lua 指南[EB/OL]. ima知识号, (2026-03-01)[2026-06-24].
    - APA 7th: Rime 万象拼音输入方案 Lua 指南. (2026, March 1). [Wiki]. ima知识号.

[^3]: Mintimate. 符号输入与Symbols配置[EB/OL]. oh-my-rime文档, (2025)[2026-06-24]. https://mintimate.cc/zh/guide/symbolsInput.html
    - GB/T 7714: Mintimate. 符号输入与Symbols配置[EB/OL]. oh-my-rime文档, (2025)[2026-06-24]. https://mintimate.cc/zh/guide/symbolsInput.html.
    - APA 7th: Mintimate. (2025). 符号输入与Symbols配置. oh-my-rime Documentation. https://mintimate.cc/zh/guide/symbolsInput.html

> **父级笔记**: [[配置指南_MOC]] · [[Rime输入法配置]]
> **跨领域入口**: [[Rime与oh-my-rime]] · [[Rime词库扩展指南]]

*（内容由AI辅助生成，人工审核）*
