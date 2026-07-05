---
title: MinerU
tags: [开源工�? 文档解析, PDF解析, RAG, 结构化提取]
category: 开源项目or优秀工具
status: mature
created: 2026-06-15
aliases: [mineru, magic-pdf, 文档解析引擎]
---

# MinerU

> 高精度文档解析引擎，�?PDF / DOCX / PPTX / XLSX / 图片转为结构�?Markdown / JSON，为 LLM · RAG · Agent 工作流提供高质量数据输入�?
- **仓库**�?https://github.com/opendatalab/MinerU>
- **版本**：v3.3.1
- **CLI 命令**：`mineru`（新版），旧�?`magic-pdf` 1.3.12（pipeline 后端�?- **许可�?*：MinerU Open Source License（基�?Apache 2.0�?
---

## 一、核心能�?
| 能力 | 说明 |
|------|------|
| **多格式原生解�?* | PDF / DOCX / PPTX / XLSX / 图片 / 网页 |
| **公式 �?LaTeX** | 数学公式自动转为 LaTeX |
| **表格 �?HTML** | 表格精准还原�?HTML 结构 |
| **109 种语言 OCR** | 覆盖中英日韩及小众语�?|
| **阅读顺序输出** | 按人类阅读顺序排列，自动去除页眉页脚 |
| **跨页表格合并** | 自动识别并合并跨页表�?|

### 推理后端对比

| 后端 | 特点 | 适用场景 |
|------|------|----------|
| **pipeline** | 快速稳定，无幻觉，CPU/GPU 均可 | 日常文档处理 |
| **vlm-engine** | 精度最高，支持 vLLM / LMDeploy / mlx | 复杂版面、高精度场景 |
| **hybrid-engine** | 精度高，原生文本提取，低幻觉 | 综合场景 |

---

## 二、安�?
### 环境要求

- Python 3.10+

### pip 安装

```powershell
pip install mineru
```

### 网络问题

HuggingFace 模型下载失败时设置镜像：

```powershell
$env:HF_ENDPOINT = "https://hf-mirror.com"
```

---

## 三、使用示�?
### 单文件解�?
```powershell
mineru -p input.pdf -o output/
```

输出：`output/` 目录下生�?Markdown / JSON 结果�?
### 批量解析

```powershell
mineru -p D:/papers/ -o output/
```

自动遍历目录下所有支持的文档格式�?
### 多格式支�?
```powershell
mineru -p report.docx -o output/
mineru -p slides.pptx -o output/
mineru -p data.xlsx -o output/
```

---

## 四、集成生�?
| 场景 | 方案 |
|------|------|
| **AI 编程工具** | MCP Server �?Cursor / Claude Desktop / Windsurf |
| **RAG 框架** | LangChain / LlamaIndex / Dify / FastGPT / RAGFlow |
| **开发集�?* | Python / Go / TypeScript SDK · REST API · Docker |
| **零代�?* | mineru.net 在线�?· Gradio WebUI · 桌面客户�?|
| **国产 AI 芯片** | 昇腾 / 寒武�?/ 燧原 / 摩尔线程 / 昆仑�?�?10+ 平台 |

---

## 五、版本演�?
| 版本 | 日期 | 主要更新 |
|------|------|----------|
| **v3.3** | 2026-06-11 | Hybrid 解析性能优化、VLM 模型能力升级 |
| **v3.1** | 2026-04-18 | 许可证改�?Apache 2.0 基础、VLM 主模型升级至 MinerU2.5-Pro、原生支�?PPTX / XLSX |
| **v3.0** | 2026-03-29 | 原生 DOCX 解析、pipeline 后端 OmniDocBench v1.5 得分 86.2、API/CLI 编排升级 |

---

## 六、相关笔�?
- [[PDFMathTranslate (pdf2zh)]] �?PDF 科学论文翻译工具，互补工�?- [[awesome MOC]] �?awesome 清单索引

---

## 七、标�?
#开源工�?#文档解析 #MinerU #RAG #PDF解析 #结构化提�?