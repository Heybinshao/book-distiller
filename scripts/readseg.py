"""分段读取大文件：python3 readseg.py <start> <count> [path]
输出 '行号|内容'，便于记录已读区间、回查章节。
每段 300-500 行；多次执行直到覆盖 100%（最后一段用大 count 兜底，只跳过纯空行）。"""
import sys

start = int(sys.argv[1])
count = int(sys.argv[2])
path = sys.argv[3] if len(sys.argv) > 3 else 'input.md'

with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

for i in range(start, min(start + count, len(lines))):
    print(f"{i + 1}|{lines[i]}")
