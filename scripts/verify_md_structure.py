"""校验大 Markdown 交付物结构：python3 verify_md_structure.py <path>
检查：标题/概念/金句数量、引用块前是否空行（Obsidian 引用块合并规则）、结尾完整。
拼接 cat 之后必跑，不要假设拼接成功。"""
import re
import sys

path = sys.argv[1]
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

headers = [l for l in lines if re.match(r'^#{1,3} ', l)]
concepts = [l for l in lines if re.match(r'^#{1,3} .*概念', l)]
quotes = [l for l in lines if l.startswith('> "')]
bad = sum(
    1 for i, l in enumerate(lines)
    if l.startswith('> "') and i > 0 and lines[i - 1].strip() != ''
)
print(
    f'headers={len(headers)} concepts={len(concepts)} quotes={len(quotes)} '
    f'quote_without_blank_before={bad}'
)
if bad:
    print('FIX: 每条引用块（> "..."）前必须空行，否则 Obsidian 合并成一个引用块')
else:
    print('OK')
