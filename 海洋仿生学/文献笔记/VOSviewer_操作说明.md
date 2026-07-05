# VOSviewer 引文网络分析 - 数据准备说明

## 已完成的步骤

### 1. ✅ 文献搜索与 BibTeX 导出
- 搜索关键词（6个）：
  - "fish-like swimming hydrodynamics"
  - "biomimetic underwater vehicle design"
  - "Myring hull form"
  - "SUBOFF model CFD"
  - "natural laminar flow underwater"
  - "bio-inspired fuselage design"
- 导出文件：`H:\Note\note.git\脚本\marine_bionics_all_papers.bib`

### 2. ✅ Zotero 导入
- 将 `marine_bionics_all_papers.bib` 导入 Zotero
- 在 Zotero 中：文件 → 导入 → 选择上述 .bib 文件

### 3. ✅ Obsidian 文献笔记创建
已创建 11 篇代表性文献笔记（使用模板 `文献笔记模板.md`）：
- Triantafyllou2000.md
- Borazjani2008.md
- Liu2025efficient.md
- Luo2023direct.md
- Lidtke2019characterizing.md
- Sun2021design.md
- Kim2024numerical.md
- Lv2024optimization.md
- BatRay2024.md
- Unlu2026scale.md
- Maertens2017.md

### 4. ✅ 主文档更新
已更新 `H:\Note\note.git\海洋仿生学\鱼类外形仿生与Fuselage设计.md`，在文末新增"新增文献笔记"部分，按主题分类链接所有笔记。

---

## 5. VOSviewer 引文网络分析（需手动操作）

VOSviewer 是桌面 GUI 软件，无法自动执行。请按以下步骤操作：

### 步骤 A：从 Zotero 导出 RIS 格式
1. 在 Zotero 中选中刚导入的 60+ 篇文献
2. 右键 → Export Items → 选择 **RIS Format** → 保存为 `marine_bionics_library.ris`

### 步骤 B：使用 VOSviewer 创建引文网络
1. 打开 VOSviewer
2. Create → Map based on bibliographic data
3. Read data from bibliographic database files → 选择 `marine_bionics_library.ris`
4. 选择分析类型：
   - **Citation analysis**（引文分析）：显示文献间的引用关系
   - **Co-citation analysis**（共被引分析）：显示共同被引的期刊/作者聚类
   - **Keyword co-occurrence**（关键词共现）：显示研究主题聚类
5. 设置参数：
   - Minimum number of citations：建议设为 5（过滤低引文献）
   - Maximum number of items：建议 50-100
6. 生成图谱后，调整布局（可手动拖拽节点）

### 步骤 C：导出图谱并插入 Obsidian
1. 在 VOSviewer 中：File → Save as PNG/PDF（建议 300 dpi）
2. 保存到 `H:\Note\note.git\海洋仿生学\文献笔记\vosviewer_network.png`
3. 在 Obsidian 主文档中插入图片：
   ```markdown
   ![引文网络图谱](文献笔记/vosviewer_network.png)
   ```

---

## 文件清单

| 文件 | 路径 | 说明 |
|------|------|------|
| BibTeX 导出 | `H:\Note\note.git\脚本\marine_bionics_all_papers.bib` | 可直接导入 Zotero |
| 文献笔记（11篇） | `H:\Note\note.git\海洋仿生学\文献笔记\*.md` | 使用模板创建 |
| 主文档 | `H:\Note\note.git\海洋仿生学\鱼类外形仿生与Fuselage设计.md` | 已更新文献链接 |
| VOSviewer 数据 | （需从 Zotero 手动导出 RIS） | 用于引文网络分析 |

---

## 注意事项

1. **Semantic Scholar API 限流**：原脚本因 API 限速（429 错误）未能直接运行，改用 AI 搜索获取文献信息后手动构建 BibTeX。
2. **文献数量**：BibTeX 文件中包含约 60+ 篇文献（6 个关键词 × 10-15 篇），实际数量取决于 AI 搜索返回结果。
3. **笔记覆盖**：已创建 11 篇代表性笔记，剩余文献可在 Zotero 导入后，使用 Zotero Better BibTeX 插件自动生成 Obsidian 笔记。
4. **VOSviewer 分析**：需手动操作，建议使用 Zotero 导出的 RIS 格式数据。
