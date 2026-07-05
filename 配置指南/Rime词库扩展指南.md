---
title: Rime词库扩展指南
tags: [配置指南, Rime, 词库]
category: 配置指南
status: seed
standard: v3.1
created: 2026-06-24
aliases: [Rime词库, 词库扩展, dict.yaml]
---

# Rime 词库扩展指南

## 概念关联

| 概念 | 关系 | 笔记 |
|------|------|------|
| Rime输入法配置 | 父级/操作入口 | [[Rime输入法配置]] |
| Rime与oh-my-rime | 原理/选型背景 | [[Rime与oh-my-rime]] |
| 深蓝词库转换 | 工具/外部依赖 | [[awesome MOC]] |
| Rime Lua开发 | 同类/进阶自定义 | [[Rime Lua自定义开发]] |

---

## 1. 词库体系架构

Rime 的词库体系由两层构成：

```
输入方案 (schema)              ← 用户选中的输入法
  └── translator.dictionary    ← 指向主词库名
        └── *.dict.yaml        ← 主词库文件（含 import_tables 聚合子库）
              ├── 内置基础词库  （oh-my-rime 自带）
              ├── 扩展词库      （用户自建或导入）
              └── 用户词库      （自动生成，如 *.userdb/）
```

**关键文件**（以薄荷拼音为例）：
- `luna_pinyin.dict.yaml` — 主词库，`import_tables` 聚合所有子词库
- `cn_dicts/` — oh-my-rime 内置分类词库目录（成语、诗词、网络用语等）
- `*.userdb/` — 用户自造词数据库（Rime 自动维护，无需手动编辑）

## 2. dict.yaml 词库文件格式

### 2.1 文件头

```yaml
---
name: luna_pinyin.extended
version: "2026.06.24"
sort: by_weight          # by_weight=按词频排序, original=保持原序
use_preset_vocabulary: true
import_tables:
  - luna_pinyin           # 引用其他词库（去掉 .dict.yaml 后缀）
  - luna_pinyin.sogou
```

### 2.2 词条正文

每行一个词条，格式：`词条\t编码\t词频`（Tab 分隔）

```
中国	zhong guo	99999
人工智能	ren gong zhi neng	85000
```

- **编码**：对于拼音方案，编码为拼音（空格分隔音节）；对于五笔方案，编码为五笔码
- **词频**：正整数，越大越靠前；深蓝词库转换后的词频信息可能丢失，需手动调整

### 2.3 import_tables 聚合机制

Rime 允许多层词库聚合。在 `luna_pinyin.extended.dict.yaml` 中：

```yaml
import_tables:
  - luna_pinyin           # 基础词库
  - cn_dicts/成语俗语     # oh-my-rime 成语
  - cn_dicts/网络流行语   # oh-my-rime 网络用语
  - luna_pinyin.sogou     # 用户导入的搜狗词库
```

`import_tables` 按顺序加载，后面的词库会覆盖前面的同词条（利用词频覆盖实现优先级）。

## 3. 外部词库导入流程

### 3.1 搜狗词库转换（scel → dict.yaml）

**工具**：深蓝词库转换 (imewlconverter)，GitHub 开源（MIT 协议） [^1]

**操作步骤**：

1. 从 [搜狗词库](https://pinyin.sogou.com/dict/) 下载 `.scel` 文件
2. 打开 imewlconverter，选择「搜狗细胞词库 scel」→ 「Rime 中州韵」
3. 编码类型选「拼音」，平台选「Windows」
4. 点击转换，保存为 `.txt`
5. 在 txt 文件头部添加 YAML 文件头（参考 §2.1），保存为 `.dict.yaml`
6. 放置到 Rime 用户目录（`C:\Users\admin\AppData\Roaming\Rime\`）

### 3.2 注册到输入方案

1. 在用户目录创建 `luna_pinyin.extended.dict.yaml`（如果已存在则编辑）
2. 在 `import_tables` 中添加子词库引用名
3. 编辑 `luna_pinyin.schema.yaml`，将 `translator.dictionary` 改为 `luna_pinyin.extended`
4. 右键小狼毫托盘图标 → 「重新部署」

### 3.3 注意事项

- 深蓝转换后词频信息不完整，导入后候选词排序可能不如搜狗原生 [待核实]
- 建议分批次导入：先导常用词库 → 部署 → 测试 → 再导专业词库
- 导入前备份 `%APPDATA%\Rime\` 目录
- 用户自造词存储在 `*.userdb/` 目录，不受重新部署影响

## 4. oh-my-rime 内置词库结构

oh-my-rime 的内置词库位于配置目录的 `cn_dicts/` 子目录，按类别拆分 [^2]：

| 文件 | 内容 |
|------|------|
| `8105.dict.yaml` | 通用规范汉字表 8105 字 |
| `base.dict.yaml` | 基础词库 |
| `ext.dict.yaml` | 扩展词库 |
| `tencent.dict.yaml` | 腾讯词库 |
| `成语俗语.dict.yaml` | 成语和俗语 |
| `网络流行新词.dict.yaml` | 网络流行语 |
| `城市百科.dict.yaml` | 城市地名词库 |

如需替换或禁用某个内置词库，在 `luna_pinyin.dict.yaml` 的 `import_tables` 中增删对应条目即可。

## 5. 任务优先级

| 优先级 | 步骤 | 最小可行操作 |
|--------|------|-------------|
| P0（已完成） | oh-my-rime 内置词库可用 | 无需额外操作 |
| P1（推荐） | 导入搜狗标准词库 | imewlconverter 转换 → 2 步注册 → 部署 |
| P2（可选） | 导入专业领域词库 | 逐领域下载 scel → 转换 → 追加 import_tables |
| P3（高级） | 自建领域词库 | 手写 dict.yaml → 注册 → 迭代词频 |

---

## AI 自查 6 问

1. **这篇文章的核心概念是什么？** — Rime 词库的格式规范、聚合机制和外部词库导入方法
2. **它与父级笔记的关系是否声明？** — 是，文首文末均标注父级 MOC 回链
3. **≥5 条双向链接？** — 是（Rime输入法配置、配置指南_MOC、Rime与oh-my-rime、awesome MOC、Rime Lua自定义开发）
4. **所有引用是否标注来源？** — 是，深蓝词库转换和 oh-my-rime 均已标注
5. **是否有三级不确定性标注？** — 词频丢失问题标记为 [待核实]
6. **内容是否原子化？** — 是，仅覆盖词库扩展一个主题，Lua 开发另开笔记

## 参考文献

[^1]: 深蓝词库转换. GitHub. https://github.com/studyzy/imewlconverter
    - GB/T 7714: studyzy. 深蓝词库转换[CP/OL]. GitHub, (2026)[2026-06-24]. https://github.com/studyzy/imewlconverter.
    - APA 7th: studyzy. (2026). *深蓝词库转换* [Computer software]. GitHub. https://github.com/studyzy/imewlconverter

[^2]: Mintimate. oh-my-rime 薄荷输入法[CP/OL]. GitHub, (2025)[2026-06-24]. https://github.com/Mintimate/oh-my-rime
    - GB/T 7714: Mintimate. oh-my-rime: 薄荷输入法[CP/OL]. GitHub, (2025)[2026-06-24]. https://github.com/Mintimate/oh-my-rime.
    - APA 7th: Mintimate. (2025). *oh-my-rime* [Computer software]. GitHub. https://github.com/Mintimate/oh-my-rime

> **父级笔记**: [[配置指南_MOC]] · [[Rime输入法配置]]
> **跨领域入口**: [[Rime与oh-my-rime]]

*（内容由AI辅助生成，人工审核）*
