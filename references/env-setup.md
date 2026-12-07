# 环境检测（首次使用自动执行）
> 2026-09-20 瘦身外迁自 SKILL.md v2.1.1（原文未改写，仅按主题归档）。

### 🔴 环境检测（首次使用自动执行）

在开始拆书之前，先检查当前环境是否具备所有工具：

```bash
# 检查 pandoc（epub/md 转换核心工具）
if ! command -v pandoc &>/dev/null; then
    echo "⚠️ 缺少 pandoc — 用于 epub→md 转换"
    echo "   macOS: brew install pandoc"
    echo "   Windows: winget install pandoc 或官网下载"
    echo "   安装后重新启动即可"
    exit 1
fi

# 检查 python3（用于格式清理和批量处理）
if ! command -v python3 &>/dev/null; then
    echo "⚠️ 缺少 python3 — 用于格式清理和批量处理"
    echo "   请安装 Python 3.x (python.org)"
    exit 1
fi

# 检查 opencc（可选，繁体→简体转换）
if command -v opencc &>/dev/null; then
    echo "✅ opencc 已安装 → 支持繁体→简体自动转换"
else
    echo "ℹ️  opencc 未安装 — 处理繁体书籍时需手动安装"
    echo "   macOS: brew install opencc"
fi

# 检查 pdftotext（可选，pdf→md 转换备选工具）
if command -v pdftotext &>/dev/null; then
    echo "✅ pdftotext 已安装 → 支持 pdf→md 转换"
else
    echo "ℹ️  pdftotext 未安装 — pdf 转换将依赖 pandoc（方法1），失败时用 pip install pymupdf（方法3）"
fi

echo "✅ 环境就绪"
```

> **说明**：pandoc 是核心依赖（epub→md 全靠它），python3 用来清理格式垃圾，opencc 只有拆繁体书时才需要，pdftotext/pymupdf 是 pdf 转换的备选工具。如果检测到缺失，安装后重新运行即可。
