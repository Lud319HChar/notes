---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_4ea4b7ca6a2e11f1aa625254006c9bbf
    ReservedCode1: wTkCwS07l91n3SY4my4mVgYmYTy7DPJ+4NhjitBiL7fd7hB339EYHW5jgd9FmXVQMNckNUYNt4m+cLCMSTwMpkxar/yNmLnRquaTmiws5xTPf7k2JFAAM8pry8wCvued62GqSnIeMrafhLVY36OVxu2ph0QocQ+uCX554QrbnsjJSzObgxB7CliOlxk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_4ea4b7ca6a2e11f1aa625254006c9bbf
    ReservedCode2: wTkCwS07l91n3SY4my4mVgYmYTy7DPJ+4NhjitBiL7fd7hB339EYHW5jgd9FmXVQMNckNUYNt4m+cLCMSTwMpkxar/yNmLnRquaTmiws5xTPf7k2JFAAM8pry8wCvued62GqSnIeMrafhLVY36OVxu2ph0QocQ+uCX554QrbnsjJSzObgxB7CliOlxk=
---



# PDF文档解析评测指标

> 汇集 PDF 文档解析领域的两大核心评测体系：**OmniDocBench**（端到端文档解析基准）和 **BLEU**（文本匹配度指标）。两者在 PDF 解析场景中协同使用——OmniDocBench 负责全局评分，BLEU 在公式识别子任务中衡量符号级匹配精度。

---

## 一、OmniDocBench：端到端文档解析评测基准

**全称**：OmniDocBench: Benchmarking Diverse PDF Document Parsing

### 1.1 数据集构建

| 阶段 | 描述 |
|------|------|
| 来源 | 从 **20 万** PDF 中提取视觉特征并聚类 |
| 初筛 | 获得 **6000 个** 高差异化页面 |
| 最终标注 | **981 个** PDF 页面，标注 19 种布局区域类型 |

**标注维度**：
- **布局边界框**：标题、文本段落、表格、图像等 19 种区域
- **布局属性**：3 个文本框属性、6 个表格属性、2 个公式属性
- **阅读顺序**：每个块之间的关联关系
- **层级关系**：图片/表格/公式所属标题，支持跨页场景

### 1.2 四个评测维度

| 维度 | 指标 | 说明 |
|------|------|------|
| **纯文本** | Normalized Edit Distance（归一化编辑距离） | 衡量文本识别准确性 |
| **表格** | TEDS（Tree-Edit-Distance-based Similarity） | 表格结构识别评估 |
| **公式** | CDM（Character Detection Matching）+ BLEU + 编辑距离 | 公式的三维评估 |
| **阅读顺序** | Normalized Edit Distance | 段落间关联顺序准确性 |

### 1.3 综合评分公式

$$Overall = \frac{(1 - \text{文本编辑距离}) \times 100 + \text{表格TEDS} + \text{公式CDM}}{3}$$

评分采用加权平均，平衡文本、表格、公式三大模块的权重。

### 1.4 MinerU 在 OmniDocBench 上的演进

| 版本/后端 | OmniDocBench 得分 | 备注 |
|-----------|:---:|------|
| Pipeline 老版 | ~82 | CPU 友好，纯 ONNX 模型 |
| Pipeline 3.0 升级 | **86.2** | v1.5 数据集，超越上代 VLM MinerU2.0-2505-0.9B |
| Hybrid / VLM | **90+** | MinerU2.5（1.2B 参数），超越 GPT-4o、Qwen2.5-VL-72B |

**关键**：MinerU 的 pipeline 后端在 OmniDocBench v1.5 上从 82 提升至 86.2（v3.0.0），VLM 后端（MinerU2.5）可达 90+。3.1.0 新增原生 DOCX 解析，端到端速度提升数十倍。

### 1.5 混合匹配算法（v1.5）

OmniDocBench v1.5 引入混合匹配算法，允许公式和文本之间进行匹配，解决了标准答案和推理答案不完全一致的问题（段落拆分、页眉页脚等格式差异）。

**预处理策略**：
- 邻接搜索匹配处理
- 忽略部分页面元素（页眉/页脚）

---

## 二、BLEU：双语评估替补指标

**全称**：Bilingual Evaluation Understudy（双语评估替补）

### 2.1 基本信息

| 属性 | 内容 |
|------|------|
| 提出者 | IBM 研究员（Papineni et al.） |
| 年份 | 2002 |
| 原始场景 | 机器翻译质量自动评估 |
| 核心思想 | n-gram 匹配率 + 简短惩罚（Brevity Penalty） |

### 2.2 计算原理

**核心公式**：

$$BLEU = BP \cdot \exp\left(\sum_{n=1}^{N} w_n \log p_n\right)$$

其中：
- $p_n$：n-gram 修正精度（Modified Precision），截断计数防止重复词抬高得分
- $w_n = 1/N$：n-gram 各级均匀权重
- $BP$：简短惩罚（Brevity Penalty），$BP = \min(1, e^{1 - r/c})$，$r$ 为参考长度，$c$ 为候选长度

**BLEU-4** 最常用，采用 1~4 元语法加权平均。

### 2.3 分数区间含义

| 分数 | 含义 |
|:---:|------|
| 0–10 | 无意义输出 |
| 10–20 | 碎片化，仅少量词匹配 |
| 20–30 | 可理解但质量差 |
| 30–40 | 可用级别 |
| 40–50 | 高质量翻译 |
| 50–60 | 极优，接近专业人工翻译 |
| 60+ | 几乎无区别（达到人工翻译水平上限） |

### 2.4 局限性

| 局限 | 说明 |
|------|------|
| **不识别同义词** | 将同义词视为不匹配 |
| **不看语法流畅度** | 高 BLEU 不保证译文通顺 |
| **不看语义** | 不评估译文是否传达了正确含义 |
| **语料级指标** | 设计用于评估句子集合，单句得分不可靠 |
| **表面匹配** | 不能区分关键术语误译和冠词错误 |

### 2.5 在 OmniDocBench 中的角色

BLEU 在 OmniDocBench 中**仅用于公式识别子任务**，与 CDM 和编辑距离共同构成公式的三维评估——而非用于传统翻译场景。这体现了 BLEU 作为 **符号级匹配精度指标** 的通用性。

---

## 三、相关笔记导航

- **工具：** [[MinerU]] — 本指标最核心的应用对象，OmniDocBench 得分从 82→86.2→90+
- **工具：** [[PDFMathTranslate (pdf2zh)]] — PDF 公式翻译工具，公式识别场景中与 BLEU 直接相关
- 📂 **开源项目or优秀工具/** — 相关开源工具的上级目录

---

*内容由AI辅助生成，人工审核*
*（内容由AI生成，仅供参考）*
