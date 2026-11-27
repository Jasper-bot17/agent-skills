---
name: license-generator
description: "开源许可证生成器。新建项目时按许可证类型（MIT/BSD-2/BSD-3/ISC/Apache-2.0/GPL-3.0）自动生成 LICENSE 文件，自动填入版权年份与作者名，支持预览、已存在文件自动备份和选择速查。配合 cpp-project-init、dockerfile-generator、gitignore-generator 完成项目初始化。"
---

# 开源许可证生成器

新建项目时一键生成规范的 `LICENSE` 文件，自动替换版权年份与版权人。纯 Python 标准库实现。

## 触发场景

- 新建开源项目，需要在根目录放一份规范的 LICENSE
- 想在 MIT / BSD / ISC / Apache 之间快速比较并选定
- 项目作者名或年份更新，需要重新生成版权声明
- 已有 LICENSE 文件需要安全地覆盖（自动备份为 .bak）

## 支持的许可证

| 类型 | 说明 |
|---|---|
| `mit` | 最简宽松许可，可闭源商用，仅需保留版权声明 |
| `bsd-2` | 两条款 BSD，近似 MIT |
| `bsd-3` | 三条款 BSD，额外禁止用作者名义背书 |
| `isc` | 近似 MIT，表达更简洁 |
| `apache` | Apache-2.0，含专利授权条款，适合企业/较大项目 |
| `gpl` | GPL-3.0 强 Copyleft，生成软件头部声明（需自行粘贴官方全文） |

## 使用方法

```bash
# 查看所有支持类型与选择速查
python3 gen_license.py --list

# 生成 MIT 许可证（填入作者名）
python3 gen_license.py --type mit --author "Zhang San"

# 指定年份与输出路径
python3 gen_license.py --type apache --author "MyOrg" --year 2026 --output LICENSE

# 先预览不写文件
python3 gen_license.py --type bsd-3 --author "Zhang San" --preview
```

## 命令参数

| 参数 | 说明 | 默认值 |
|---|---|---|
| `--type` | 许可证类型：mit / bsd-2 / bsd-3 / isc / apache / gpl | 必填 |
| `--author` | 版权人姓名或组织名 | `Your Name` |
| `--year` | 版权年份 | 当前年 |
| `--output` | 输出文件路径 | `./LICENSE` |
| `--preview` | 仅打印到终端，不写文件 | 否 |
| `--list` | 列出全部类型与速查表 | 否 |

## 操作步骤

1. 用 `--list` 了解各许可证差异，选定 `--type`
2. 运行 `gen_license.py --type <类型> --author "<你的名字>"`
3. 检查生成的 `LICENSE` 中版权行是否正确
4. 将 LICENSE 提交到仓库根目录

## 注意事项

- 已存在同名文件时自动备份为 `LICENSE.bak`，不会静默覆盖
- `gpl` 类型仅生成软件头部声明，完整 GPL-3.0 法律文本需从 <https://www.gnu.org/licenses/gpl-3.0.txt> 粘贴补充
- 这是许可证文本生成工具，不构成法律建议；选择开源协议建议结合具体使用场景咨询专业意见
