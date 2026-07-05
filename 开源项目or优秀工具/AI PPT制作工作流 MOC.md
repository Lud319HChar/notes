---
title: AI PPT制作工作�?MOC
tags: [开源项�? MOC, AI工具, PPT]
category: 开源项目or优秀工具
status: mature
created: 2026-06-15
aliases: [AI PPT Workflow, AI幻灯片制�? Agent Skills PPT]
---

# AI PPT 制作工作�?MOC

> 整合 AI 辅助 PPT 制作的完整工作流（五阶段）�? 个开�?Agent Skills 对比、涉及的文件类型全景。核心理念：「不是一个工具包打天下，而是各管一段」�?
---

## 一、Agent Skills 对比矩阵（核心）

| 维度               | [guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | beautiful-html-templates |  huashu-design  |      ppt-master       | html-ppt-skill |
| ---------------- | :--------------------------------------------------------------: | :----------------------: | :-------------: | :-------------------: | :------------: |
| **作�?*           |                           归藏 (op7418)                            |   张zara (zarazhangrui)   | 花叔 (alchaincyf) |        hugohe3        |   lewislulu    |
| **GitHub Stars** |                               ~15K                               |          ~1.5K           |        �?       |           �?          |     ~5.3K      |
| **定位**           |                             演讲PPT专精                              |        模板库（先选后做）         |    全能设计Agent    |       原生可编辑PPTX       |  HTML PPT技能包   |
| **输出格式**         |                             单文件HTML                              |          静态HTML          | PPTX/原型/动画/信息�? |        原生.pptx        |     静态HTML     |
| **视觉系统**         |                           电子杂志+瑞士国际主义                            |       34套按tone分风�?       |     20种设计哲�?    |         模板+主题         | 36主题+31布局+47动效 |
| **特色能力**         |                          WebGL动效+双视觉系�?                          |     Agent�?候选→预览→用户定     |     5维评审体�?     |   DrawingML真形状（非贴图）   | 演讲者模�?提词�?计时�? |
| **可编辑�?*         |                            不可编辑（HTML�?                           |        不可编辑（HTML�?       |     可编辑PPTX     |      完全可编�?pptx       |   不可编辑（HTML�?  |
| **安装方式**         |                          npx skills add                          |        git clone         |      需阅读文档      | git clone+pip install | npx skills add |
| **适用场景**         |                          线下分享/个人演讲/观点表达                          |       路演/品牌提案/学术报告       |   原型设计/动画/信息�?  |     需要交.pptx的正式场�?    | 技术分�?投资人pitch  |
| **核心取舍**         |                             做深（杂志风�?                             |        做美（审美不漂移�?        |    做广（四大品类）     |       做真（真PPTX�?      | 做全�?6主题演讲者模式）  |

## 二、五阶段 AI 辅助工作�?
### 阶段一：需求分析与大纲构�?
- **人工**：确定主�?受众/目的，审核逻辑�?- **AI 辅助**：ChatGPT/Claude 辅助发散与聚焦，AI 搜索竞品材料�?*AI 生成**多级大纲
- **关键文件**：`.md`（大纲）、`.json`（结构化大纲）、`.xmind`（思维导图�?
### 阶段二：内容撰写与素材准�?
- **人工**：审�?改写文案，决策图表类�?- **AI 辅助**�?*AI 生成**逐页文案�?*Midjourney/DALL·E** 生成配图，AI 从数据生成表�?- **关键文件**：`.md`（文案）、`.png` / `.jpg` / `.svg`（素材）、`.csv` / `.xlsx`（数据源�?
### 阶段三：PPT 制作与排�?
- **人工**：微调排版、审核视觉一致�?- **AI 辅助**�?*Gamma / Beautiful.ai / iSlide AI** 自动排版，AI 自动匹配动画节奏、统一色彩/字体
- **关键文件**：`.pptx`（成品）、`.potx`（模板）、`.thmx`（主题）

### 阶段四：AI 原生 PPT 工具（一键生成路线）

| 工具 | 输入 | 产出 | 特色 |
|------|------|------|------|
| **Gamma** | 一句话/文档/Markdown | `.pptx` / 网页 | 一键生�?AI配图+多模�?|
| **Beautiful.ai** | 逐页输入/大纲 | `.pptx` / `.pdf` | 智能布局引擎，约束式设计 |
| **iSlide AI** | 主题/大纲/文档 | `.pptx` | 国内生态，海量模板+AI排版 |
| **WPS AI** | 主题/文档 | `.pptx` | 深度集成WPS，中文最�?|
| **讯飞智文** | 文档/主题 | `.pptx` | 长文档一键转PPT |
| **ChatPPT** | 自然语言指令 | `.pptx` | 国内工具，中文支持好 |

### 阶段五：润色、演讲辅助与交付

- **人工**：逐页口语化润色，排练计时
- **AI 辅助**：AI 改写演讲风格文案，AI 生成演讲备注/提词器，AI 分析语速节�?- **关键文件**：`.pdf`（分发版）、`.mp4`（录屏演讲）、`.srt`（字幕）

## 三、全流程 AI 工具映射

```
输入�?                   生成�?                    输出�?┌──────────�?   ┌──────────────────────�?   ┌──────────�?�?主题/文档 �?�?�?Gamma / iSlide / WPS �?�?�? .pptx   �?�?Markdown �?   �?Beautiful.ai / Tome  �?   �? .pdf    �?�?语音转写 �?   �?讯飞智文 / ChatPPT   �?   �? 网页�?  �?└──────────�?   └──────────────────────�?   └──────────�?      �?                   �?                     �?   大纲生成              AI配图                 演讲备注
   (LLM)          (Midjourney/DALL·E)         (AI改写)
```

### Agent Skills 路线（开�?本地化）

```
输入�?                   生成�?                    输出�?┌──────────�?   ┌──────────────────────�?   ┌──────────�?�?主题/文档 �?�?�?guizang-ppt-skill     �?�?�? HTML    �?�?杂志风演�?�?Markdown �?   �?html-ppt-skill        �?   �? HTML    �?�?36主题+演讲者模�?�?自然语言 �?   �?beautiful-html-templates�?  �? HTML    �?�?34模板先选后�?�?         �?   �?huashu-design         �?   │PPTX/原型  �?�?全能设计Agent
�?         �?   �?ppt-master            �?   �? .pptx   �?�?真DrawingML可编�?└──────────�?   └──────────────────────�?   └──────────�?```

## 四、完整文件类型总结

| 类别 | 格式 | 用�?| 阶段 |
|------|------|------|:---:|
| 大纲/文案 | `.md` `.txt` `.json` | 结构化内容载�?| 一 |
| 思维导图 | `.xmind` `.mm` | 逻辑框架梳理 | 一 |
| 数据�?| `.csv` `.xlsx` `.json` | 图表原始数据 | �?|
| 图片素材 | `.png` `.jpg` `.svg` `.webp` | AI生成/素材库配�?| �?|
| PPT 模板 | `.potx` `.thmx` | 样式基准 | �?|
| HTML 演示 | `.html` | Agent Skills 输出 | �?�?|
| **最终成�?* | **`.pptx` `.ppt`** | 可编辑演示文�?| �?�?|
| 分发�?| `.pdf` | 只读分发 | �?|
| 演讲视频 | `.mp4` `.mov` | 录屏演讲 | �?|
| 字幕 | `.srt` `.vtt` | 演讲字幕 | �?|

## 五、选型决策指南

> 选择哪个工具取决于你�?*最终交付物要求**�?
| 场景 | 推荐工具 | 理由 |
|------|---------|------|
| 个人演讲/分享，追求设计感 | [[guizang-ppt-skill]] | 杂志�?电子墨水�?5K Stars验证 |
| 需要交正式 .pptx 文件 | [[ppt-master]] | 唯一输出原生可编�?PPTX 的开源方�?|
| 技术分�?需要提词器 | [[html-ppt-skill]] | 演讲者模式（提词�?计时�?预览�?|
| 要多种风格可选，给人预览 | [[beautiful-html-templates]] | 34套按tone分，Agent�?候选→人定 |
| 需要App原型/动画/信息�?| [[huashu-design]] | 唯一覆盖四大品类的全能型 |
| 中文内容，一键给WPS用户 | WPS AI / 讯飞智文 | 生态集成度最�?|
| 追求速度，不挑格�?| Gamma | 一句话出PPT，最�?|

## 六、链接网�?
深入：[[awesome MOC]]
同类：[[网页设计AI工作�?MOC]]
工具：[[html-ppt-skill]]、[[guizang-ppt-skill]]、[[beautiful-html-templates]]、[[ppt-master]]、[[huashu-design]]

## 来源标注

- 图片来源：小红书「打工人必装 | 5个PPT skills」（用户提供截图�?026-06-15�?- 工具信息：GitHub 各项�?README + 知拆/掘金/CSDN 等社区深度分析文�?- 工作流框架：综合 Gamma、Beautiful.ai、iSlide AI 等工具官方文�?+ 实际使用经验 [AI推断]

---

*内容由AI辅助生成，人工审�?
*（内容由AI生成，仅供参考）*
