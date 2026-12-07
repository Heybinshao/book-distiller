# 实战记录：2026-08《小岛经济学》完整拆解（已验证配方）

一次完整跑通的命令序列，可直接复制修改后复用。输入：`/tmp/bookdistill/小岛经济学.md`（pandoc 转换后的中文书籍原文，1963 行 / 76612 字符 ≈ 219KB UTF-8）。输出：Obsidian 知识库 `02｜蒸馏拆解/小岛经济学-完整拆解.md`（71,933 字节 / 433 行：28 概念、44 金句、14 反模式、10 批判、分组行动清单）。

## 步骤

```bash
# 1. 探测
python3 -c "
with open('/tmp/bookdistill/小岛经济学.md', encoding='utf-8') as f:
    content = f.read()
lines = content.split('\n')
print('total lines:', len(lines))
print('total chars:', len(content))
"

# 2. 写 readseg.py helper（见 scripts/readseg.py），路径作第 3 参数
# 3. 分段读：每段 300-500 行，直到覆盖 100%（跳过纯空行没问题，跳过内容不行）
python3 /tmp/bookdistill/readseg.py 1 120
python3 /tmp/bookdistill/readseg.py 122 240
python3 /tmp/bookdistill/readseg.py 363 500
python3 /tmp/bookdistill/readseg.py 864 1000
python3 /tmp/bookdistill/readseg.py 1865 1963
# 记录已读区间，确认无漏段（本案例只跳过 121/362/863/1864 四个纯空行）

# 4. 产出拆成 4 个 part 写入 /tmp（write_file），再拼接
TARGET="<你的知识库输出目录>/02｜蒸馏拆解/小岛经济学-完整拆解.md"
mkdir -p "$(dirname "$TARGET")"
cat /tmp/bookdistill/part1.md /tmp/bookdistill/part2.md /tmp/bookdistill/part3.md /tmp/bookdistill/part4.md > "$TARGET"
wc -c "$TARGET"

# 5. 结构校验（scripts/verify_md_structure.py）
python3 verify_md_structure.py "$TARGET"
# 期望：headers=43 concepts=28 quotes=44 quote_without_blank_before=0
```

## 要点

- 目标路径含全角竖线 `｜`，整个路径用双引号包裹；`mkdir -p` 自动建目录。
- 分 4 块写的原因：单次 write_file 内容过长会撑爆上下文；分块便于单独重写某段。
- 金句 44 条全部原话 + 章节标注；每条之间空行（校验脚本确认 0 违规）。
- 正文是四段式重构（定义/机制/案例/启示），不是照搬原文——篇幅 ~72KB vs 原文 ~219KB（约 33%，在 30-60% 健康区间）。

## 《小岛经济学》章节行号图（如需重跑）

推荐序 110-145 · 珍藏版序言 146-178 · 序言 179-268 · 写在前面 269-276 · 第一章 277-372 · 第二章 373-499 · 第三章 500-578 · 第四章 579-642 · 第五章 643-778 · 第六章 779-880 · 第七章 881-970 · 第八章 971-1028 · 第九章 1029-1134 · 第十章 1135-1196 · 第十一章 1197-1278 · 第十二章 1279-1352 · 第十三章 1353-1392 · 第十四章 1393-1476 · 第十五章 1477-1586 · 第十六章 1587-1660 · 第十七章 1661-1714 · 第十八章 1715-1784 · 第十九章 1785-1878 · 后记 1879-1922 · 致谢 1923-1963
