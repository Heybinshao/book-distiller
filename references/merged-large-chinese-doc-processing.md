# large-chinese-doc-processing（全文，2026-10-23 并入 book-distiller）

> 原 skill：`large-chinese-doc-processing`（作者本地 skill 目录），原目录已归档停用。
> 触发场景与路由见 `book-distiller/SKILL.md`「并入：大中文文档分段读→分块写→结构校验」节。

---


# 大体积中文文档读写管线

> 本环境反复出现的一类任务：读 100KB+ 的中文书籍/长文原文，产出 15KB+ 的结构化 Markdown 交付物（书籍拆解、知识笔记）。read_file 对「中文为主、约 1KB+」的文件可能误判 binary（文件本身完全正常，`file` 显示 Unicode text、无 NUL 字节，是工具启发式对非 ASCII 占比高的采样判定过严）；整读大文件也会撑爆上下文。正确姿势：terminal + python 分段读 → 分块写 → 拼接 → 程序化校验。

## 1. 读取阶段（必须 terminal + python）

1. 探测：用 python 读文件打印行数与字符数，确认 UTF-8 可读。
2. 写一次性 helper（复制 `scripts/readseg.py`，路径作为第 3 参数传入）：参数 `start count`，输出 `行号|内容`。
3. 每段 300~500 行多次执行，直到覆盖 100%。**记录已读区间**（如「第一章 277-372」），只允许跳过纯空行，不允许跳过内容段。
4. 把大任务派给 subagent 时，prompt 里必须写明「用 terminal+python 分段读，不要用 read_file」——binary 误判对 subagent 的 read_file 同样生效。

## 2. 产出阶段（大文档 = 分块写入 + 拼接）

1. 内容拆成 3~5 个 part 文件写入 /tmp（write_file 单次容量有限，分块便于单独重写）。
2. `mkdir -p` 目标目录 → `cat part1 part2 part3 ... > 目标` 拼接。
3. 目标路径含全角字符（如 `｜`）、空格、emoji 时，整个路径用双引号包裹。
4. 完成后 `wc -c` 记录交付字节数并写入报告。

## 3. Obsidian 渲染规范（用户硬性要求，违反会渲染挤在一起）

- **引用块之间必须空行**：`> "..."` 与下一条 `> "..."` 之间留空行，否则 Obsidian 合并成一个引用块。
- 概念四段式（**定义** / **机制** / **案例** / **启示**）各自独立成段，之间空行。
- 标题（# / ## / ###）后空一行。
- 分组列表各自从 1 编号（如「员工视角 1-12」「老板视角 1-18」），不要跨组续号——粗体分组标题会割断列表，渲染易错乱。
- 金句保留原话并标注章节位置；反模式 / 批判性审视用表格；结尾一句话总结。

## 4. 校验阶段（拼接后必做，别假设 cat 成功）

运行 `scripts/verify_md_structure.py`（或内联 python 等价逻辑）：
- 标题数 / 概念数 / 金句数与预期一致
- 每条 `> "` 前一行是空行（引用块规则）
- 文件结尾完整（总结段在最后，无截断）
- `wc -c` 记录字节数

## Pitfalls

- 别跟 read_file 较劲：中文大文件报 Binary 是工具误判，直接改 python 分段读。
- 别一次 print 太多行：每段 300-500 行合适，超出会被截断、丢内容。
- 分段读取时记录已读区间防漏段；跳过空行可以，跳过内容不行。
- 拼接后必须校验，不要假设 cat 成功。
- 输出是「重构」不是「照搬」：四段式归纳重组，篇幅接近原文 >80% 说明在复制原文，应重写。

## 文件

- `scripts/readseg.py` — 按行号分段打印（参数：start count [path]）
- `scripts/verify_md_structure.py` — 结构校验（标题/概念/金句计数 + 引用块空行规则 + 结尾检查）
- `references/large-chinese-doc-processing/verified-recipe.md` — 2026-08《小岛经济学》实战的完整命令序列与产出统计（含章节行号图）
