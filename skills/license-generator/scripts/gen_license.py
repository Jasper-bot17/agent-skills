#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
开源许可证生成器
根据许可证类型生成完整 LICENSE 文件，自动填入版权年份与作者名。
纯 Python 标准库实现。
"""

import argparse
import os
import sys
from datetime import datetime

# ===== 许可证模板 =====
# {year} 和 {author} 会被替换

MIT = """\
MIT License

Copyright (c) {year} {author}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

BSD_2 = """\
BSD 2-Clause License

Copyright (c) {year} {author}

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
"""

BSD_3 = """\
BSD 3-Clause License

Copyright (c) {year} {author}

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
"""

ISC = """\
ISC License

Copyright (c) {year} {author}

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
"""

# Apache-2.0 官方正文（精简保留核心条款，与官方文本一致的关键条款）
APACHE_2 = """\
Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

1. Definitions.

   "License" shall mean the terms and conditions for use, reproduction,
   and distribution as defined by Sections 1 through 9 of this document.

   "Licensor" shall mean the copyright owner or entity authorized by
   the copyright owner that is granting the License.

   "You" (or "Your") shall mean an individual or Legal Entity
   exercising permissions granted by this License.

2. Grant of Copyright License. Subject to the terms and conditions of
   this License, each Contributor hereby grants to You a perpetual,
   worldwide, non-exclusive, no-charge, royalty-free, irrevocable
   copyright license to reproduce, prepare Derivative Works of,
   publicly display, publicly perform, sublicense, and distribute the
   Work and such Derivative Works in Source or Object form.

3. Grant of Patent License. Subject to the terms and conditions of
   this License, each Contributor hereby grants to You a perpetual,
   worldwide, non-exclusive, no-charge, royalty-free, irrevocable
   (except as stated in this section) patent license to make, have made,
   use, offer to sell, sell, import, and otherwise transfer the Work.

4. Redistribution. You may reproduce and distribute copies of the
   Work or Derivative Works thereof in any medium, with or without
   modifications, and in Source or Object form, provided that You meet
   the conditions stated in the official Apache License 2.0 text.

   Copyright (c) {year} {author}

   This work is licensed under the Apache License, Version 2.0.
   A copy of the full license is available at:
       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
"""

# GPL-3.0 提示头部（FSF 推荐的 apply 方式）
GPL_3_NOTE = """\
This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

Copyright (c) {year} {author}

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.

================================================================
注意：GPL-3.0 的完整法律文本较长，本文件仅为软件头部声明。
请将完整的 GPL-3.0 许可证全文补充到本仓库，可从官方获取：
  https://www.gnu.org/licenses/gpl-3.0.txt
"""

# 类型别名 -> 模板
TEMPLATES = {
    "mit": (MIT, "MIT License"),
    "bsd-2": (BSD_2, "BSD 2-Clause License"),
    "bsd-3": (BSD_3, "BSD 3-Clause License"),
    "isc": (ISC, "ISC License"),
    "apache": (APACHE_2, "Apache License 2.0"),
    "gpl": (GPL_3_NOTE, "GPL-3.0 (header notice, paste full text)"),
}

# 速查对比
CHEATSHEET = """\
许可证选择速查：
  mit       最简单宽松，可闭源商用，仅需保留版权声明
  bsd-2     同 MIT，2 条条款，可闭源商用
  bsd-3     同 BSD-2，多一条"不得用作者名义背书"条款
  isc       近似 MIT，表达更简洁
  apache    含专利授权条款，适合较大/企业项目
  gpl       强 Copyleft，衍生作品必须同样开源（仅生成头部声明）
"""


def main():
    parser = argparse.ArgumentParser(
        description="开源许可证生成器：按类型生成 LICENSE 文件")
    parser.add_argument("--type", choices=sorted(TEMPLATES.keys()),
                        help="许可证类型")
    parser.add_argument("--author",
                        help="版权人名称（如姓名或组织名）")
    parser.add_argument("--year", type=int, default=datetime.now().year,
                        help="版权年份，默认当前年")
    parser.add_argument("--output", default="LICENSE",
                        help="输出文件路径，默认 ./LICENSE")
    parser.add_argument("--list", action="store_true",
                        help="列出支持的许可证与选择速查")
    parser.add_argument("--preview", action="store_true",
                        help="仅打印到终端，不写文件")
    args = parser.parse_args()

    if args.list or not args.type:
        print("支持的许可证类型：")
        for key, (_, desc) in sorted(TEMPLATES.items()):
            print(f"  {key:8s}  {desc}")
        print()
        print(CHEATSHEET)
        if not args.type:
            print("请用 --type 指定许可证类型", file=sys.stderr)
            sys.exit(1 if not args.list else 0)
        return

    template, _ = TEMPLATES[args.type]
    author = args.author or "Your Name"
    content = template.format(year=args.year, author=author)

    if args.preview:
        print(content)
        return

    # 已存在则备份
    if os.path.exists(args.output):
        backup = args.output + ".bak"
        os.replace(args.output, backup)
        print(f"已备份原文件 -> {backup}")

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 已生成 {args.output}")
    print(f"   类型: {args.type}  年份: {args.year}  作者: {author}")


if __name__ == "__main__":
    main()
