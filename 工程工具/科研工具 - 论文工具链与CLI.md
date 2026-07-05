---
tags:
  - 科研工具
  - CLI
  - 论文管理
  - 工作流
created: 2026-06-04
---

# 科研论文工具链与 CLI 工具

> 从 GUI 到 CLI：用命令行管理研究，数据完全自主可控，不依赖任何商业软件。

## 一、核心理念

传统的论文管理依赖 EndNote、Mendeley 等图形界面软件。但图形界面意味着：
- 数据格式封闭，迁移成本高
- 无法脚本化批量操作
- 厂商可能停止服务或涨价

CLI 方案的核心优势：**纯文本存储 + Git 版本控制 + 脚本自动化**。你的文献库是一个文件夹，每个条目一个子文件夹，元数据用 YAML 文件保存——任何文本编辑器都能读取，任何脚本都能处理。

## 二、CLI 论文管理工具对比

| 工具 | 语言 | 特点 | 适用场景 |
|------|------|------|----------|
| [Papis](https://github.com/papis/papis) | Python | 纯文本 YAML + 文件夹存储，支持 DOI/arXiv 自动抓取元数据，Git 版本控制，BibTeX/JSON/CSL 导出，Vim/Emacs 插件，有 TUI + Web 界面 | 习惯命令行的科研人员，想要数据自主可控 |
| [zotero-cli](https://github.com/) | Python | Zotero 的命令行增强，支持检索/笔记/批量处理 | 已使用 Zotero 但需要 CLI 效率 |
| [gget](https://github.com/pachterlab/gget) | Python | 生物信息学专用，PubMed/Ensembl/UniProt 查询 | 生物信息学 |
| [arxiv-cli](https://github.com/) | 多种 | arXiv API 命令行客户端，搜索和下载论文 | arXiv 深度用户 |
| [pubs](https://github.com/pubs/pubs) | Python | 轻量参考文献管理，类似 Papis 但更极简 | 极简主义者 |

## 三、完整科研工具链（四阶段闭环）

```mermaid
graph LR
    A[阶段1: 发现<br>Discover] --> B[阶段2: 管理<br>Organize]
    B --> C[阶段3: 阅读与笔记<br>Read & Note]
    C --> D[阶段4: 写作与引用<br>Write & Cite]
    D -.->|新问题/新文献| A
```

### 阶段 1：发现——让论文主动找上门

| 工具 | 类型 | 说明 |
|------|------|------|
| Google Scholar Alerts | Web | 关键词订阅，邮件推送新论文 |
| [ResearchRabbit](https://researchrabbit.ai) | Web（免费） | 输入一篇种子论文，自动推荐相关文献网络，可视化引文图谱 |
| [Connected Papers](https://www.connectedpapers.com) | Web（免费） | 输入论文，生成引文关系图 |
| [Semantic Scholar API](https://api.semanticscholar.org) | API（免费） | 论文检索 API，可脚本调用 |
| arXiv API | API（免费） | 预印本检索，CLI 友好 |
| [Elicit](https://elicit.com) | Web（AI） | AI 辅助文献发现和筛选 |
| [Litmaps](https://www.litmaps.com) | Web | 文献地图可视化 |

### 阶段 2：管理——一劳永逸的文献库

| 工具 | 类型 | 说明 |
|------|------|------|
| [Zotero](https://zotero.org) | GUI（开源） | 文献管理王者，免费开源，Zotero Connector 浏览器插件一键抓取，Better BibTeX 插件 |
| [Papis](https://github.com/papis/papis) | CLI（开源） | 命令行文献管理，YAML 格式，Git 版本控制 |
| [JabRef](https://www.jabref.org) | GUI（开源） | BibTeX 文献管理，LaTeX 用户首选 |
| Zotero + Obsidian 整合 | Workflow | Zotero Integration 插件 + PDF++ 插件 → 双向链接知识库 |

### 阶段 3：阅读与笔记——深度理解

| 工具 | 类型 | 说明 |
|------|------|------|
| Obsidian + PDF++ 插件 | GUI | 在 Obsidian 内直接标注 PDF，笔记与文献双向链接 |
| Obsidian + Annotator 插件 | GUI | PDF 标注管理 |
| [Scholarcy](https://www.scholarcy.com) | AI | 一键生成论文摘要卡片，自动提取关键信息 |
| [SciSpace Copilot](https://typeset.io) | AI | AI 辅助阅读，解释公式和术语 |
| Zotero 内置 PDF 阅读器 | GUI | Zotero 7 原生支持 PDF 标注和 AI 标签 |

### 阶段 4：写作与引用

| 工具 | 类型 | 说明 |
|------|------|------|
| Word + Zotero 插件 | GUI | 自动插入引用和生成参考文献 |
| [Overleaf](https://overleaf.com) + Zotero/Better BibTeX | Web | LaTeX 在线协作写作 |
| [Paperpal](https://paperpal.com) | AI | AI 学术写作润色 |
| [Writefull](https://writefull.com) | AI | AI 写作辅助，支持 Word/Overleaf |
| Pandoc + Papis | CLI | 命令行生成格式化的引用和参考文献 |

## 四、推荐组合方案

| 流派 | 组合 | 适用人群 |
|------|------|----------|
| **主力流** | Zotero（文献管理）+ Obsidian（知识库）+ ResearchRabbit（发现） | 大多数科研人员 |
| **CLI 流** | Papis（命令行管理）+ Neovim/Emacs（写作）+ Pandoc（转换） | 习惯终端的高级用户 |
| **AI 增强流** | 主力流 + Scholarcy（提取）+ SciSpace（阅读）+ Paperpal（润色） | 需要效率最大化的研究者 |

## 五、开源方案 vs 商业方案

| 维度 | 开源方案 | 商业方案 |
|------|----------|----------|
| 数据控制 | 完全自主，纯文本存储 | 受限于厂商 API 和数据格式 |
| 成本 | 全免费 | 部分免费+付费高级功能 |
| 定制性 | 极高（可编程扩展） | 受限于厂商提供的功能 |
| 学习曲线 | 较高（需要一定技术能力） | 较低（图形界面友好） |
| 长期风险 | 数据不会丢失，工具可替换 | 厂商可能停止服务或涨价 |

## 六、可 CLI 控制的其他论文相关工具

| 工具            | 用途                     | 命令示例                                                   |
| ------------- | ---------------------- | ------------------------------------------------------ |
| `pdfgrep`     | 在 PDF 中搜索文本            | `pdfgrep "keyword" *.pdf`                              |
| `exiftool`    | 读取 PDF 元数据             | `exiftool paper.pdf`                                   |
| `pdftotext`   | PDF 转纯文本（poppler）      | `pdftotext paper.pdf output.txt`                       |
| `ocrmypdf`    | PDF OCR 识别             | `ocrmypdf scanned.pdf output.pdf`                      |
| `pandoc`      | 文档格式转换                 | `pandoc paper.md -o paper.pdf --bibliography=refs.bib` |
| `bibtex-tidy` | BibTeX 文件整理            | `bibtex-tidy refs.bib`                                 |
| `manubot`     | 基于 Git 的学术写作           | `manubot process`                                      |
| `sioyek`      | PDF 阅读器（键盘驱动，带 Vim 键绑） | —                                                      |
| `zathura`     | 极简 PDF 阅读器（CLI 友好）     | —                                                      |

## 相关笔记

- [[奠基论文 - MOC]]：返回奠基论文总索引
- [[学习方法 - 原始论文驱动]]：用这些工具实践原始论文学习法

---

## 七、Skills 能力对照（2026-06-20 审计更新）

> 以下为 Marvis Skills 体系与现有工具链的能力对照。Skills 可在四阶段闭环中直接替代或增强多个环节。

### 阶段 1：发现——Skills 替代矩阵

| 原工具 | 替代/增强 Skill | 替代度 | 说明 |
|--------|---------------|:---:|------|
| Google Scholar 基础搜索 | `web_search` + `web_fetch` | 🟡 部分 | 轻量检索可替代；但 Scholar 的引用计数/相关性排序仍不可替代 |
| Semantic Scholar API | `literature-review` | 🟢 高 | 系统文献综述能力远超单一 API 调用，可跨 PubMed/arXiv/bioRxiv/Semantic Scholar 多库检索 |
| arXiv API | `read-arxiv-paper` + `web_fetch` | 🟢 高 | 不仅检索，还能自动阅读和提取核心信息 |
| Elicit（AI发现） | `search-agent` + `deep-research` | 🟢 高 | search-agent 提供高质量 RAG 检索总结；deep-research 提供多角度系统研究 |
| Connected Papers | ❌ 无可替代 | 🔴 保留 | 引文关系图可视化目前唯一 |
| ResearchRabbit | ❌ 无可替代 | 🔴 保留 | 文献网络可视化 + 种子论文推荐引擎 |
| Google Scholar Alerts | ❌ 无可替代 | 🔴 保留 | 关键词订阅推送 |
| 多引擎并行搜索 | `multi-search-engine` | 🟢 完整替代 | 16个搜索引擎（7中+9全球）一次调用 |

### 阶段 2：管理——无变化

Skills 不涉及文献元数据持久化存储。Zotero/Papis/JabRef 体系保持不变。Obsidian 作为知识库核心地位强化——Skills 产出的笔记和报告直接写入 Obsidian 仓库。

### 阶段 3：阅读与笔记——Skills 增强矩阵

| 原工具 | 替代/增强 Skill | 替代度 | 说明 |
|--------|---------------|:---:|------|
| Scholarcy（自动摘要） | `file-agent`（read_file→总结） | 🟢 高 | file-agent 可读取 PDF/DOCX 并生成结构化摘要 |
| SciSpace Copilot（AI解释） | `deep-research` + `first-principles-decomposer` | 🟢 高 | 从第一性原理拆解概念，优于黑箱解释 |
| arXiv 论文阅读 | `read-arxiv-paper` | 🟢 完整替代 | 自动解析 arXiv 论文全文 |
| 手动标注 PDF | Obsidian + PDF++ 插件 | 🔴 保留 | 视觉标注无替代 |
| 公式/图表提取 | `analyze_image` | 🟢 增强 | 可从截图中 OCR 提取公式和表格数据 |

### 阶段 4：写作与引用——Skills 增强矩阵

| 原工具 | 替代/增强 Skill | 替代度 | 说明 |
|--------|---------------|:---:|------|
| Paperpal（润色） | ❌ 无可替代 | 🔴 保留 | 学术英语润色需要专用引擎 |
| Writefull（写作辅助） | `scientific-writing` | 🟡 部分 | 提供 IMRAD 结构、段落撰写、引用格式指导，但不做语言润色 |
| 文献引用生成 | `citation-verification` + `literature-review` | 🟢 高 | 自动验证引用真实性、生成 GB/T 7714 + APA 7th 双格式 |
| 审稿意见回复 | `review-response` | 🟢 完整替代 | 系统性分析评审意见→撰写 rebuttal 信 |
| Pandoc 格式转换 | `file-agent` | 🟡 部分 | 可调用 pandoc 完成转换 |
| Overleaf 协作 | ❌ 无可替代 | 🔴 保留 | 在线 LaTeX 协作编辑无替代 |

### 新增能力（工具链中原本缺失）

| 能力 | Skill | 说明 |
|------|-------|------|
| **内容审计/质量检查** | `brainstorming` + `citation-verification` | 笔记科学性、逻辑性、引用准确性全面审计（本次流体力学审计即为实例） |
| **第一性原理拆解** | `first-principles-decomposer` | 从物理定律逐层拆解问题，挑战默认假设 |
| **马斯克式成本分析** | `elon-musk-perspective` | 白痴指数、渐近极限、五步算法 |
| **学术图表生成** | `baoyu-diagram` | SVG 架构图、流程图、概念图 |
| **PPT/演示** | `guizang-ppt-skill` + `html-ppt` | 学术报告 PPT |
| **多格式引用生成** | `citation-verification` | GB/T 7714 + APA 7th 双格式自动生成 |
| **期刊趋势分析** | `market-analysis-cn` | 竞品/领域趋势分析 |

### 更新后的推荐组合方案

| 流派 | 组合 | 适用人群 |
|------|------|----------|
| **主力流** | Zotero + Obsidian + `search-agent`/`web_search`（发现）+ `file-agent`（阅读摘要）+ `scientific-writing`（写作） | 大多数科研人员 |
| **CLI 流** | Papis + Neovim + Pandoc + `literature-review`（系统综述） | 习惯终端用户 |
| **AI 增强流 v2** | 主力流 + `deep-research`（深度研究）+ `citation-verification`（引用验证）+ `review-response`（审稿回复）+ `first-principles-decomposer`（概念拆解） | 需要效率最大化的研究者 |
| **全流程 AI 流（新增）** | `literature-review`（发现+综述）+ Obsidian（知识库）+ `scientific-writing`（写作）+ `citation-verification`（引用）+ `review-response`（投稿） | 从零到投稿全流程 AI 辅助 |

---

## 八、第一性原理审计

### 底层需求分解

科研工具链的原子级需求只有四个：

| # | 原子需求 | 物理约束 | 当前方案 | 简化空间 |
|---|---------|---------|---------|:---:|
| 1 | **获取论文全文** | 网络可达性、付费墙 | 多工具组合 | 🟢 Skills 已覆盖：`web_fetch` + `literature-review` |
| 2 | **提取知识单元** | 人类认知能力 | 阅读→标注→卡片 | 🟢 `file-agent` 自动摘要 + Obsidian 原子笔记 |
| 3 | **验证引用真实性** | 原始出版物可查 | 手动查证 | 🟢 `citation-verification` 完全替代 |
| 4 | **生成格式化文本** | 思维→语言的翻译 | Word/LaTeX + 润色工具 | 🟡 结构可用 Skills，润色需专用引擎 |

### 消除的冗余环节

| 原步骤 | 问题 | 第一性原理简化 |
|--------|------|---------------|
| Google Scholar → 逐篇打开 → 逐篇阅读摘要 | 串行、重复 | `literature-review` 一次调用完成跨库检索+内容提取 |
| 手动验证每篇引用的作者/卷期/页码 | 极低效率 | `citation-verification` 自动交叉验证 |
| 审稿意见→逐条手写回复→反复修改措辞 | 高认知负荷 | `review-response` 系统性分析→生成 rebuttal |
| 多个搜索引擎分别检索相同关键词 | 重复劳动 | `multi-search-engine` 16引擎一次搜索 |

---

## 九、马斯克视角审计

### 白痴指数分析

| 环节 | 原材料/理论最低成本 | 当前实际成本 | 白痴指数 | 评价 |
|------|-------------------|-------------|:---:|------|
| 文献检索 | 1次API调用 ≈ 0.001秒 | 手动30分钟 | ~1,800,000x | 🔴 极高，但 `literature-review` Skill 已将其降到 1 次调用 |
| 引用验证 | 查1篇论文 ≈ 30秒数据库查询 | 手动10分钟 | ~20x | 🟡 中高，`citation-verification` 已解决 |
| 文献综述初稿 | 信息整合 ≈ 1天纯写 | 手动1-2周 | ~10x | 🟡 可接受，`literature-review` 降至小时级 |
| 审稿回复 | 逻辑分析 ≈ 2小时 | 手动1-2天 | ~10x | 🟡 可接受，`review-response` 已解决 |
| Obsidian 笔记整理 | 写入1篇 ≈ 5分钟 | AI辅助审计+修复 ≈ 30分钟/篇 | ~6x | 🟢 合理范围 |

### 五步算法应用于工具链

| 步骤 | 操作 | 工具链应用 |
|:---:|------|-----------|
| 1 | 质疑需求 | 工具链的每一个环节是否必须由人类执行？→ 检索/验证/综述均可委派 AI |
| 2 | 删除 | 哪些工具是冗余的？→ Elicit/Scholarcy/SciSpace 的功能大部分被 Skills 覆盖，可删除 |
| 3 | 简化优化 | 保留的环节如何最简？→ Zotero(存储) + Obsidian(知识) + Skills(处理) 三件套 |
| 4 | 加速 | 怎么更快？→ 一次 `dispatch_task` 替代多步串行操作 |
| 5 | 自动化 | 什么可以无人值守？→ 定时 `literature-review` 追踪领域进展 |

### 核心结论

> **白痴指数最高的环节（文献检索）已从 1,800,000x 降到了几次 Skills 调用。但物理极限仍未触达——当 Skills 能自动监控文献、写入 Obsidian、并定时审计引用质量时，人类只做判断和创造。**

---

*审计日期：2026-06-20*
*参照规范：[[Obsidian笔记整理规范-v3.0]]*
*审计方法：第一性原理分解 + 马斯克五步算法 + Skills 能力对照*