---
name: code-line-counter
description: "代码行数统计器。递归扫描项目目录，按编程语言统计文件数、代码行、注释行、空行和注释率，自动排除 node_modules、__pycache__、dist、target 等依赖与构建目录；支持纯文本表格、JSON、Markdown 三种输出格式，可用于项目规模评估、提交前盘点和代码质量参考。"
---

# 代码行数统计器

扫描指定目录，按编程语言汇总代码规模与注释覆盖情况，纯 Python 标准库实现，无第三方依赖。

## 触发场景

- 想了解项目各语言的代码规模和文件分布
- 提交前盘点代码量（新增/修改了多少行）
- 评估项目注释覆盖比例（注释率）
- 需要把统计结果导出为 JSON 或 Markdown 报告
- 多语言混合项目（前后端、脚本、配置文件）需要分语言统计

## 统计口径

- **代码行**：非空、非整行注释的行（行内尾随注释不计入注释行，归入代码行）
- **注释行**：整行以注释标记开头（`#`、`//`、`--` 等），或处于块注释/文档字符串内部的行
- **空行**：去除首尾空白后为空的行
- **总行数**：代码行 + 注释行 + 空行
- 注释率 = 注释行 / 总行数 × 100%

## 使用方法

```bash
# 统计当前目录（默认表格输出）
python3 count_lines.py

# 指定项目目录
python3 count_lines.py --dir /path/to/project

# 输出 JSON（便于脚本二次处理）
python3 count_lines.py --dir ./src --format json

# 输出 Markdown 表格（可直接写入 README）
python3 count_lines.py --dir ./src --format markdown

# 只统计 Python 和 JavaScript
python3 count_lines.py --ext .py,.js

# 额外排除目录（如 docs、tests）
python3 count_lines.py --exclude docs,tests
```

## 命令参数

| 参数 | 说明 | 默认值 |
|---|---|---|
| `--dir` | 要扫描的目录 | 当前目录 `.` |
| `--format` | 输出格式：`table` / `json` / `markdown` | `table` |
| `--exclude` | 额外排除的目录名，逗号分隔 | 仅默认排除集 |
| `--ext` | 限定统计的扩展名，逗号分隔 | 全部已识别扩展名 |

## 已识别的语言/格式

Python、JavaScript/JSX、TypeScript/TSX、C、C++、Java、Go、Rust、Ruby、PHP、Shell、SQL、HTML、CSS/SCSS/Less、JSON、YAML、Markdown、TOML、INI/CFG。

## 操作步骤

1. 确定要统计的项目根目录
2. 运行 `count_lines.py --dir <目录>`，必要时加 `--ext` 或 `--exclude` 收窄范围
3. 查看表格结果：按代码行降序排列，末行为总计
4. 需要存档或集成到报告时，改用 `--format json` 或 `--format markdown`

## 注意事项

- 默认排除：`.git`、`node_modules`、`__pycache__`、`.venv`、`venv`、`dist`、`build`、`target`、`.idea`、`.vscode`、`.next`、`vendor` 等
- 二进制文件、无法按 UTF-8 解码的文件会被跳过，不影响统计
- 注释统计为简化口径：行内尾随注释不计入注释行，注释率可能偏低，仅作相对参考
- 未在语言映射中的扩展名（如 `.swift`、`.kt`）不会被统计，可在脚本 `LANG_CONFIG` 中补充
