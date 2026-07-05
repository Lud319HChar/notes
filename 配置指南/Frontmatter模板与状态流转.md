---
title: "Frontmatter模板与状态流�?
tags: [笔记规范, frontmatter, 模板, 状态管理]
category: "配置指南"
status: mature
created: 2026-06-15
updated: 2026-06-15
aliases: [YAML frontmatter, 笔记状态流�? seed-growing-finished]
---

# Frontmatter 模板与状态流�?
> 每篇笔记必须包含完整�?YAML frontmatter，使用统一的状态流转体系�?>
> 完整规范�?[[Obsidian笔记整理规范-v3]]�?
## 标准模板

```yaml
---
title: ""
tags: [一级标�? 二级标签, 功能标签]  # �?3 个，YAML 数组格式
category: ""                            # 所属文件夹路径
status: seed                            # seed �?growing �?finished �?archived
created: YYYY-MM-DD
updated: YYYY-MM-DD
aliases: [缩写, 英文, 同义词]            # 核心概念必填
---
```

## 状态流转（有机生长隐喻�?
```
seed（种子）�?growing（生长中）→ finished（已结果）→ archived（落叶归根）
    �?             �?                  �?                 �?  元数据完�?   原子笔记质量达标      13项自检全部通过    6个月未修�?无活跃引�?```

## 标签格式

全部使用 YAML 数组格式 `tags: [标签1, 标签2]`。历史遗留的 `#前缀` �?`空格分隔` 格式已废弃�?
前置：[[Obsidian笔记整理规范-v3]]
深入：[[标准笔记模板]]
同类：[[原子笔记�?条硬标准]]、[[Zettelkasten链接语义规范]]
