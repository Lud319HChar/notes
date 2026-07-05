---
title: Obsidian Dataview 使用说明
tags: [Obsidian, Dataview, 插件, 知识管理, 查询]
category: 配置指南
status: done
created: 2026-06-25
standard: v3.1
aliases: [Dataview指南, Dataview教程]
---

# Obsidian Dataview 使用说明

## 一、Dataview 简介

Dataview 是 Obsidian 社区插件，它将你的笔记库视为一个**可查询的数据库**。通过 Dataview，你可以用类似 SQL 的查询语言（Dataview Query Language, DQL）从笔记的元数据（Frontmatter、标签、内联字段等）中动态提取、筛选、排序和展示信息。

**核心理念**：不依赖固定的文件夹层级，而是通过元数据索引实现灵活的多维度检索。

## 二、安装方法

1. 打开 Obsidian → 设置（齿轮图标）→ 社区插件
2. 点击「浏览」，搜索 `Dataview`
3. 找到 "Dataview"（作者：Michael Brenan），点击安装
4. 安装完成后点击「启用」
5. 建议同时在「社区插件」→ Dataview 设置中开启：
   - **Enable JavaScript Queries**（如需使用 DataviewJS）
   - **Enable Inline JavaScript Queries**（如需行内动态表达式）

## 三、两种元数据方式

### 3.1 YAML Frontmatter（推荐）

在文件顶部的 `---` 包裹的 YAML 块中定义字段，结构清晰、类型明确：

```yaml
---
title: 线性代数第一讲
tags: [数学, 线性代数]
status: done
created: 2026-06-25
type: lecture
lecture: 1
---
```

在 DQL 查询中直接引用字段名即可（如 `type`、`lecture`、`status` 等）。

### 3.2 Inline Fields（内联字段）

在正文中直接标注，格式为 `[字段名:: 值]`：

```markdown
今天读了《1984》，作者是 [[author:: George Orwell]]，评分是 [[rating:: 9]]。
```

适用场景：在正文流中自然嵌入结构化数据，无需跳转到文件顶部修改 YAML。

**建议**：优先使用 YAML Frontmatter 作为结构化元数据的主要载体；Inline Fields 适合在正文中灵活补充零散字段。

## 四、四种查询类型

| 查询类型 | 语法 | 用途 | 示例 |
|---------|------|------|------|
| **TABLE** | `TABLE field1, field2 FROM ...` | 以表格形式展示多字段数据 | 按类型列出所有笔记及其创建时间 |
| **LIST** | `LIST FROM ...` | 以列表形式展示文件名 | 快速列出某标签/某文件夹下的所有笔记 |
| **TASK** | `TASK FROM ...` | 查询所有待办任务 | 汇总所有 `- [ ]` 未完成任务 |
| **CALENDAR** | `CALENDAR date_field FROM ...` | 以日历视图展示带日期的条目 | 按创建日期展示日记分布 |

### 四种类型的完整示例

**TABLE**：
```dataview
TABLE type AS "类型", status AS "状态", file.ctime AS "创建时间"
FROM "MIT 18.06 线性代数"
WHERE type
SORT type ASC, file.name ASC
```

**LIST**：
```dataview
LIST FROM #MIT-18.06
```

**TASK**：
```dataview
TASK FROM "项目"
WHERE !completed
```

**CALENDAR**：
```dataview
CALENDAR file.ctime
FROM "日记"
```

## 五、内置字段速查表

每个笔记文件都有 Dataview 自动生成的隐式字段，可直接在查询中引用：

| 字段名 | 数据类型 | 说明 |
|--------|---------|------|
| `file.name` | Text | 文件名（不含扩展名） |
| `file.folder` | Text | 所在文件夹路径 |
| `file.path` | Text | 完整路径 + 文件名 |
| `file.ext` | Text | 文件扩展名（通常为 `md`） |
| `file.link` | Link | 指向该文件的 Markdown 链接 |
| `file.size` | Number | 文件大小（字节） |
| `file.ctime` | Date & Time | 文件创建时间 |
| `file.cday` | Date | 文件创建日期（仅日期） |
| `file.mtime` | Date & Time | 最后修改时间 |
| `file.mday` | Date | 最后修改日期（仅日期） |
| `file.tags` | List | 文中所有标签（含层级展开） |
| `file.etags` | List | 文中所有标签（不展开层级） |
| `file.inlinks` | List | 指向本文件的反向链接 |
| `file.outlinks` | List | 本文件指向的其他文件链接 |
| `file.aliases` | List | YAML 中定义的别名列表 |
| `file.tasks` | List | 文件中的任务列表 |
| `file.frontmatter` | List | YAML Frontmatter 的全部原始键值对 |
| `file.day` | Date | 仅当文件名含日期（yyyy-mm-dd 格式）时可用 |

## 六、常用查询示例

### 6.1 按标签过滤

```dataview
TABLE file.link AS "笔记", file.folder AS "位置"
FROM #MIT-18.06
SORT file.name ASC
```

### 6.2 按文件夹过滤

```dataview
TABLE type AS "类型", status AS "状态"
FROM "MIT 18.06 线性代数"
WHERE type
SORT file.name ASC
```

### 6.3 按自定义字段排序

```dataview
TABLE lecture AS "讲次", file.link AS "笔记"
FROM "MIT 18.06 线性代数/讲义"
WHERE type = "lecture"
SORT lecture ASC
```

### 6.4 GROUP BY 分组统计

```dataview
TABLE length(rows) AS "数量"
FROM "MIT 18.06 线性代数"
WHERE type
GROUP BY type
```

### 6.5 组合条件过滤

```dataview
TABLE file.link AS "笔记", status AS "状态"
FROM ""
WHERE contains(tags, "线性代数") AND status = "done"
SORT file.mtime DESC
```

### 6.6 查找近期未修改的笔记（间隔重复）

```dataview
TABLE file.link AS "笔记", file.mtime AS "最后修改"
FROM ""
WHERE status = "done"
  AND file.mtime < date(today) - dur(30 days)
SORT file.mtime ASC
LIMIT 20
```

### 6.7 内联表达式（行内动态值）

在段落中直接嵌入动态值，无需代码块：

```markdown
当前文件名：`= this.file.name`
笔记总数：`= length(dv.pages())`
今天日期：`= date(today)`
```

## 七、注意事项

### 7.1 不能搜索正文内容

Dataview **不能**搜索笔记正文中的自然语言文本。它只能查询：
- YAML Frontmatter 中的字段
- Inline Fields（`[key:: value]`）
- 标签（`#tag`）
- 文件内置属性（file.name / file.path 等）

如需搜索正文内容，请使用 Obsidian 自带的全局搜索（`Ctrl+Shift+F`）或 Omnisearch 插件。

### 7.2 性能考虑

- Dataview 查询在每次打开笔记时实时执行，大量数据或复杂查询可能导致加载延迟
- 建议在 FROM 子句中限定文件夹范围，避免全库扫描
- 避免在单个笔记中嵌入过多 Dataview 代码块（建议 ≤ 5 个）
- 查询结果较大的页面建议加上 `LIMIT` 限制

### 7.3 数据类型匹配

- Date 类型字段在比较时需使用 `date()` 函数：`date(today)`、`date(2026-06-25)`
- 时间间隔使用 `dur()` 函数：`dur(7 days)`、`dur(1 month)`
- Tags 数组匹配使用 `contains(tags, "标签名")`，而非 `tags = "标签名"`

### 7.4 DataviewJS（进阶）

如果 DQL 无法满足需求，可以使用 DataviewJS（JavaScript API）：

```dataviewjs
dv.table(["名称", "类型", "大小"],
  dv.pages('"MIT 18.06 线性代数"')
    .where(p => p.type)
    .sort(p => p.type)
    .map(p => [p.file.link, p.type, p.file.size])
);
```

需要先在插件设置中启用 JavaScript Queries。

---

*（内容由AI辅助生成，人工审核）*
