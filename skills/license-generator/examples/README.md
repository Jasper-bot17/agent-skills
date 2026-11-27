# license-generator 示例

## 列出所有支持的许可证

```bash
python3 gen_license.py --list
```

## 生成 MIT LICENSE

```bash
python3 gen_license.py --type mit --author "Zhang San"
```

生成的 LICENSE 开头：

```
MIT License

Copyright (c) 2026 Zhang San
...
```

## 预览不写文件

```bash
python3 gen_license.py --type apache --author "MyOrg" --preview
```

## 覆盖已有 LICENSE（自动备份）

```bash
python3 gen_license.py --type bsd-3 --author "Zhang San"
# => 已备份原文件 -> LICENSE.bak
```
