"""
批量导入论文：通过 Semantic Scholar API 检索论文并导出为 BibTeX 文件。

用法：
    python semantic_scholar_batch.py --query "large language model alignment" --limit 20
    python semantic_scholar_batch.py --ids "10.48550/arxiv.1706.03762,10.48550/arxiv.2005.14165"
    python semantic_scholar_batch.py --query "graph neural network" --year 2023-2025 --limit 30

依赖：
    pip install requests

输出：
    在脚本同目录下生成 semantic_scholar_export.bib 文件，可直接导入 Zotero。

Semantic Scholar API 文档：https://api.semanticscholar.org/api-docs/
"""

import argparse
import json
import sys
import time
import urllib.parse
from pathlib import Path

import requests

# ============================================================================
# 配置
# ============================================================================

BASE_URL = "https://api.semanticscholar.org/graph/v1"
USER_AGENT = "ObsidianPaperImporter/1.0 (mailto:your@email.com)"
REQUEST_TIMEOUT = 30  # 秒
RATE_LIMIT_DELAY = 1.0  # 免费 API 限速：每秒不超过 1 次请求（无 API key 时）


def sanitize_bibtex_field(text: str | None) -> str:
    """转义 BibTeX 特殊字符，防止 .bib 文件格式错误。"""
    if text is None:
        return ""
    # 替换 LaTeX/BibTeX 特殊字符
    text = text.replace("\\", "\\\\")
    text = text.replace("{", "\\{")
    text = text.replace("}", "\\}")
    text = text.replace("&", "\\&")
    text = text.replace("%", "\\%")
    text = text.replace("$", "\\$")
    text = text.replace("#", "\\#")
    text = text.replace("_", "\\_")
    text = text.replace("~", "\\textasciitilde{}")
    text = text.replace("^", "\\textasciicircum{}")
    return text


def paper_to_bibtex(paper: dict) -> str:
    """将单篇论文的 API 返回数据转换为 BibTeX 条目。"""
    # 生成 Citation Key：第一作者姓氏 + 年份
    authors = paper.get("authors", [])
    first_author = authors[0]["name"] if authors else "Unknown"
    last_name = first_author.split()[-1].lower()
    year = paper.get("year") or "0000"
    cite_key = f"{last_name}{year}"

    # 处理标题中的特殊字符 —— 在 BibTeX 中用 {} 包裹保护
    title = paper.get("title", "Untitled")

    # 生成 BibTeX 条目
    entry_type = "article"
    bibtex = f"@{entry_type}{{{cite_key},\n"
    bibtex += f"  title = {{{title}}},\n"
    bibtex += f"  author = {{{' and '.join(a['name'] for a in authors)}}},\n"
    bibtex += f"  year = {{{year}}},\n"

    journal = paper.get("journal")
    if journal and journal.get("name"):
        bibtex += f"  journal = {{{journal['name']}}},\n"

    venue = paper.get("venue")
    if venue:
        bibtex += f"  booktitle = {{{venue}}},\n"

    bibtex += f"  doi = {{{paper.get('externalIds', {}).get('DOI', '')}}},\n"
    bibtex += f"  url = {{{paper.get('url', '')}}},\n"

    abstract = paper.get("abstract", "")
    if abstract:
        # 摘要可能很长，截断到合理长度并转义
        abstract = abstract[:500]
        bibtex += f"  abstract = {{{sanitize_bibtex_field(abstract)}}},\n"

    citation_count = paper.get("citationCount", 0)
    bibtex += f"  note = {{Citations: {citation_count}}},\n"
    bibtex += "}\n"

    return bibtex


def search_by_query(query: str, limit: int = 20, year_range: str | None = None) -> list[dict]:
    """通过关键词搜索 Semantic Scholar API 并返回论文列表。

    Args:
        query: 搜索关键词。
        limit: 返回论文数量上限（每页最多 100，将自动处理分页）。
        year_range: 年份范围过滤，格式如 "2023-2025"。

    Returns:
        论文数据字典列表。
    """
    papers: list[dict] = []
    offset = 0
    batch_size = min(limit, 100)

    # 搜索端点需要特定字段
    # 参考：https://api.semanticscholar.org/api-docs/graph#tag/Paper-Data/operation/get_graph_get_paper_search
    search_url = f"{BASE_URL}/paper/search"
    fields = "title,authors,year,journal,venue,externalIds,url,abstract,citationCount,publicationTypes"

    # 构造搜索条件：标题关键词 + 可选的年份过滤
    query_parts = [query]
    if year_range:
        query_parts.append(f"year:{year_range}")
    full_query = " ".join(query_parts)

    while len(papers) < limit:
        params = {
            "query": full_query,
            "limit": batch_size,
            "offset": offset,
            "fields": fields,
        }

        try:
            resp = requests.get(
                search_url,
                params=params,
                headers={"User-Agent": USER_AGENT},
                timeout=REQUEST_TIMEOUT,
            )
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"[ERROR] 搜索请求失败: {e}", file=sys.stderr)
            break

        data = resp.json()
        batch = data.get("data", [])
        if not batch:
            break

        papers.extend(batch)

        next_offset = data.get("next")
        if next_offset is None:
            break
        offset = next_offset

        # 尊重 API 限速
        time.sleep(RATE_LIMIT_DELAY)

    return papers[:limit]


def search_by_ids(paper_ids: list[str]) -> list[dict]:
    """通过论文 ID（DOI 或 Semantic Scholar Corpus ID）批量获取论文信息。

    Args:
        paper_ids: DOI 或 Corpus ID 列表。DOI 需以 "DOI:" 前缀标识，
                   例如 "DOI:10.48550/arxiv.1706.03762"。

    Returns:
        论文数据字典列表。
    """
    fields = "title,authors,year,journal,venue,externalIds,url,abstract,citationCount,publicationTypes"

    # 批量获取接口（最多 500 篇）
    batch_url = f"{BASE_URL}/paper/batch"
    params = {"fields": fields}

    papers: list[dict] = []

    # 每批最多 100 篇（建议值）
    for i in range(0, len(paper_ids), 100):
        batch_ids = paper_ids[i : i + 100]

        try:
            resp = requests.post(
                batch_url,
                params=params,
                json={"ids": batch_ids},
                headers={"User-Agent": USER_AGENT},
                timeout=REQUEST_TIMEOUT,
            )
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"[ERROR] 批量获取请求失败: {e}", file=sys.stderr)
            continue

        results = resp.json()
        for paper in results:
            if paper is not None:
                papers.append(paper)

        if i + 100 < len(paper_ids):
            time.sleep(RATE_LIMIT_DELAY)

    return papers


def export_bibtex(papers: list[dict], output_path: Path) -> None:
    """将论文列表导出为 BibTeX 文件。"""
    if not papers:
        print("[WARNING] 没有论文数据可导出。", file=sys.stderr)
        return

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("% Generated by semantic_scholar_batch.py\n")
        f.write(f"% Date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"% Total papers: {len(papers)}\n\n")

        for paper in papers:
            bibtex = paper_to_bibtex(paper)
            f.write(bibtex)
            f.write("\n")

    print(f"\n[OK] 已导出 {len(papers)} 篇论文 → {output_path}")
    print(f"[TIP] 在 Zotero 中：文件 → 导入 → 选择 {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="通过 Semantic Scholar API 批量检索论文并导出为 BibTeX。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  python semantic_scholar_batch.py --query "transformer attention" --limit 15
  python semantic_scholar_batch.py --query "graph neural network" --year 2023-2025 --limit 30
  python semantic_scholar_batch.py --ids "DOI:10.48550/arxiv.1706.03762,DOI:10.48550/arxiv.2005.14165"
  python semantic_scholar_batch.py --ids "CorpusId:12345,CorpusId:67890"
        """,
    )

    parser.add_argument(
        "--query",
        type=str,
        help="搜索关键词（与 --ids 二选一）",
    )
    parser.add_argument(
        "--ids",
        type=str,
        help="论文 ID 列表，逗号分隔。支持 DOI（带 DOI: 前缀）或 Corpus ID（带 CorpusId: 前缀）",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="最大返回论文数量（默认 20，最大 100）",
    )
    parser.add_argument(
        "--year",
        type=str,
        help="年份范围过滤，格式如 2023-2025（仅 --query 模式）",
    )
    parser.add_argument(
        "--output",
        type=str,
        help="输出文件路径（默认：当前目录下的 semantic_scholar_export.bib）",
    )

    args = parser.parse_args()

    if not args.query and not args.ids:
        parser.error("必须指定 --query 或 --ids 之一。")

    # 确定输出路径
    if args.output:
        output_path = Path(args.output)
    else:
        script_dir = Path(__file__).resolve().parent
        output_path = script_dir / "semantic_scholar_export.bib"

    # 执行检索
    if args.ids:
        paper_ids = [s.strip() for s in args.ids.split(",") if s.strip()]
        print(f"[INFO] 正在通过 ID 获取 {len(paper_ids)} 篇论文...")
        papers = search_by_ids(paper_ids)
    else:
        query = args.query or ""
        limit = min(args.limit, 100) if args.limit else 20
        print(f"[INFO] 搜索关键词: \"{query}\"，上限 {limit} 篇...")
        papers = search_by_query(query, limit=limit, year_range=args.year)

    if not papers:
        print("[WARNING] 未找到任何论文。", file=sys.stderr)
        sys.exit(1)

    # 导出
    export_bibtex(papers, output_path)


if __name__ == "__main__":
    main()