#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
代码行数统计器
扫描指定目录，按编程语言统计文件数、代码行、空行、注释行与注释率。
纯 Python 标准库实现，无第三方依赖。
"""

import argparse
import json
import os
import sys

# 扩展名 -> 语言配置
# line: 行注释前缀列表（整行以该前缀开头才计为注释行）
# block: 块注释起止标记列表 (start, end)
LANG_CONFIG = {
    ".py":   {"lang": "Python",     "line": ["#"],
              "block": [('"""', '"""'), ("'''", "'''")]},
    ".js":   {"lang": "JavaScript",  "line": ["//"], "block": [("/*", "*/")]},
    ".jsx":  {"lang": "JavaScript",  "line": ["//"], "block": [("/*", "*/")]},
    ".ts":   {"lang": "TypeScript",  "line": ["//"], "block": [("/*", "*/")]},
    ".tsx":  {"lang": "TypeScript",  "line": ["//"], "block": [("/*", "*/")]},
    ".c":    {"lang": "C",           "line": ["//"], "block": [("/*", "*/")]},
    ".h":    {"lang": "C",           "line": ["//"], "block": [("/*", "*/")]},
    ".cpp":  {"lang": "C++",         "line": ["//"], "block": [("/*", "*/")]},
    ".hpp":  {"lang": "C++",         "line": ["//"], "block": [("/*", "*/")]},
    ".cc":   {"lang": "C++",         "line": ["//"], "block": [("/*", "*/")]},
    ".java": {"lang": "Java",        "line": ["//"], "block": [("/*", "*/")]},
    ".go":   {"lang": "Go",          "line": ["//"], "block": [("/*", "*/")]},
    ".rs":   {"lang": "Rust",        "line": ["//"], "block": [("/*", "*/")]},
    ".rb":   {"lang": "Ruby",        "line": ["#"],  "block": []},
    ".php":  {"lang": "PHP",         "line": ["//", "#"], "block": [("/*", "*/")]},
    ".sh":   {"lang": "Shell",       "line": ["#"],  "block": []},
    ".sql":  {"lang": "SQL",         "line": ["--"], "block": [("/*", "*/")]},
    ".html": {"lang": "HTML",        "line": [],     "block": [("<!--", "-->")]},
    ".htm":  {"lang": "HTML",        "line": [],     "block": [("<!--", "-->")]},
    ".css":  {"lang": "CSS",         "line": [],     "block": [("/*", "*/")]},
    ".scss": {"lang": "CSS",         "line": ["//"], "block": [("/*", "*/")]},
    ".less": {"lang": "CSS",         "line": ["//"], "block": [("/*", "*/")]},
    ".json": {"lang": "JSON",        "line": [],     "block": []},
    ".yaml": {"lang": "YAML",        "line": ["#"],  "block": []},
    ".yml":  {"lang": "YAML",        "line": ["#"],  "block": []},
    ".md":   {"lang": "Markdown",    "line": [],     "block": []},
    ".toml": {"lang": "TOML",        "line": ["#"],  "block": []},
    ".ini":  {"lang": "INI",         "line": ["#", ";"], "block": []},
    ".cfg":  {"lang": "INI",         "line": ["#", ";"], "block": []},
}

# 默认排除的目录名（依赖、构建产物、版本控制等）
DEFAULT_EXCLUDE_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", "env",
    "dist", "build", "target", ".idea", ".vscode", ".next", ".nuxt",
    ".mvn", ".gradle", "vendor", "bin", "obj", "out", "coverage",
}


def count_file(file_path, cfg):
    """统计单个文件，返回 (总行, 代码行, 空行, 注释行)"""
    total = blank = comment = 0
    in_block = False
    block_end = None

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except OSError:
        return 0, 0, 0, 0

    for raw in lines:
        line = raw.rstrip("\r\n")
        total += 1
        stripped = line.strip()

        if not stripped:
            blank += 1
            continue

        if in_block:
            # 仍处于块注释内
            comment += 1
            if block_end and block_end in stripped:
                in_block = False
                block_end = None
            continue

        # 检查块注释开始
        block_hit = None
        for start, end in cfg["block"]:
            if start in stripped:
                block_hit = (start, end)
                break
        if block_hit:
            start, end = block_hit
            comment += 1
            if end not in stripped:
                in_block = True
                block_end = end
            continue

        # 行注释（整行以注释前缀开头才计为注释行）
        if any(stripped.startswith(p) for p in cfg["line"]):
            comment += 1
            continue

        # 其余计为代码行
    code = total - blank - comment
    return total, code, blank, comment


def scan_directory(root, exclude_dirs, include_exts=None):
    """递归扫描目录，返回按语言聚合的统计结果"""
    stats = {}
    file_count = 0

    for dirpath, dirnames, filenames in os.walk(root):
        # 原地过滤排除目录
        dirnames[:] = [d for d in dirnames if d not in exclude_dirs]

        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in LANG_CONFIG:
                continue
            if include_exts and ext not in include_exts:
                continue

            cfg = LANG_CONFIG[ext]
            lang = cfg["lang"]
            fpath = os.path.join(dirpath, fn)
            total, code, blank, comment = count_file(fpath, cfg)
            if total == 0:
                continue

            file_count += 1
            if lang not in stats:
                stats[lang] = {"files": 0, "total": 0, "code": 0,
                               "blank": 0, "comment": 0}
            row = stats[lang]
            row["files"] += 1
            row["total"] += total
            row["code"] += code
            row["blank"] += blank
            row["comment"] += comment

    return stats, file_count


def build_summary(stats, file_count):
    """聚合总计行（全部从语言分组累加，避免重复计数）"""
    totals = {"files": 0, "total": 0, "code": 0,
              "blank": 0, "comment": 0}
    for row in stats.values():
        for k in ("files", "total", "code", "blank", "comment"):
            totals[k] += row[k]
    return totals


def comment_rate(row):
    if row["total"] == 0:
        return 0.0
    return row["comment"] / row["total"] * 100


def format_table(stats, totals):
    """输出对齐的纯文本表格"""
    header = ["语言", "文件数", "代码行", "注释行", "空行", "总行数", "注释率"]
    rows = []
    for lang, row in sorted(stats.items(), key=lambda kv: -kv[1]["code"]):
        rows.append([
            lang, str(row["files"]), str(row["code"]), str(row["comment"]),
            str(row["blank"]), str(row["total"]),
            f"{comment_rate(row):.1f}%",
        ])
    rows.append([
        "总计", str(totals["files"]), str(totals["code"]),
        str(totals["comment"]), str(totals["blank"]), str(totals["total"]),
        f"{comment_rate(totals):.1f}%",
    ])

    widths = [len(h) for h in header]
    for r in rows:
        for i, cell in enumerate(r):
            widths[i] = max(widths[i], len(cell))

    def pad(cell, w):
        # 中文按 2 个宽度粗略对齐
        cw = sum(2 if ord(c) > 127 else 1 for c in cell)
        return cell + " " * max(0, w - cw)

    lines = []
    lines.append("  ".join(pad(h, widths[i]) for i, h in enumerate(header)))
    lines.append("  ".join("-" * widths[i] for i in range(len(header))))
    for r in rows:
        lines.append("  ".join(pad(c, widths[i]) for i, c in enumerate(r)))
    return "\n".join(lines)


def format_markdown(stats, totals):
    lines = [
        "| 语言 | 文件数 | 代码行 | 注释行 | 空行 | 总行数 | 注释率 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for lang, row in sorted(stats.items(), key=lambda kv: -kv[1]["code"]):
        lines.append(
            f"| {lang} | {row['files']} | {row['code']} | {row['comment']} "
            f"| {row['blank']} | {row['total']} | {comment_rate(row):.1f}% |"
        )
    lines.append(
        f"| **总计** | {totals['files']} | {totals['code']} "
        f"| {totals['comment']} | {totals['blank']} | {totals['total']} "
        f"| {comment_rate(totals):.1f}% |"
    )
    return "\n".join(lines)


def format_json(stats, totals, root):
    return json.dumps(
        {"directory": root, "languages": stats, "totals": totals},
        ensure_ascii=False, indent=2,
    )


def main():
    parser = argparse.ArgumentParser(
        description="代码行数统计器：按语言统计代码行、注释行、空行")
    parser.add_argument("--dir", default=".", help="要扫描的目录（默认当前目录）")
    parser.add_argument("--format", choices=["table", "json", "markdown"],
                        default="table", help="输出格式，默认 table")
    parser.add_argument("--exclude", default="",
                        help="额外排除目录名，逗号分隔")
    parser.add_argument("--ext", default="",
                        help="仅统计指定扩展名，逗号分隔（如 .py,.js）")
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"错误：目录不存在 -> {args.dir}", file=sys.stderr)
        sys.exit(1)

    exclude = set(DEFAULT_EXCLUDE_DIRS)
    if args.exclude:
        exclude.update(d.strip() for d in args.exclude.split(",") if d.strip())

    include_exts = None
    if args.ext:
        include_exts = {e.strip().lower() for e in args.ext.split(",") if e.strip()}
        include_exts = {e if e.startswith(".") else "." + e for e in include_exts}

    stats, file_count = scan_directory(args.dir, exclude, include_exts)
    totals = build_summary(stats, file_count)

    if args.format == "json":
        print(format_json(stats, totals, os.path.abspath(args.dir)))
    elif args.format == "markdown":
        print(format_markdown(stats, totals))
    else:
        print(format_table(stats, totals))


if __name__ == "__main__":
    main()
