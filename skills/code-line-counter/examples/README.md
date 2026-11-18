# code-line-counter 示例

## 示例 1：表格统计当前项目

```bash
python3 count_lines.py --dir .
```

样例输出：

```
语言       文件数  代码行  注释行  空行  总行数  注释率
---------  -----  -----  -----  ---  -----  -----
Python       12   1856    210  180   2246   9.3%
JavaScript    5    642     58   72    772   7.5%
TypeScript    3    310     24   35    369   6.5%
Markdown     14    980      0  120   1100   0.0%
总计         34   3788    292  407   4487   6.5%
```

## 示例 2：导出 JSON 报告

```bash
python3 count_lines.py --dir ./src --format json > report.json
```

## 示例 3：只统计源码，排除文档和测试

```bash
python3 count_lines.py --dir ./src --exclude docs,tests --ext .py,.js,.ts
```

## 示例 4：生成 Markdown 表格贴到 README

```bash
python3 count_lines.py --dir . --format markdown
```
