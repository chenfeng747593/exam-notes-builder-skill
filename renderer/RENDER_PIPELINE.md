# RENDER_PIPELINE.md — Render Pipeline Definition

> 本文件定义 Markdown → PDF 的完整渲染链。
> 这是 Renderer 模块的 Single Source of Truth。
> 当前实现由 `build_pdf.py`、`reference-print.css` 与 `vendor/katex/` 组成。

---

## Current Pipeline（已实现 + 已验证）

```
输入 Markdown
  │
  ▼
[1] 5 项 Preflight（$对/花括号/begin-end/硬换行/空公式）
  │  严格模式：错误 → 终止
  │
  ▼
[2] 检测手写目录 → 有则跳过，无则 Pandoc --toc
  │
  ▼
[3] Pandoc standalone HTML5（--katex=<本地URL> --css=<本地CSS>）
  │
  ▼
[4] 本地 KaTeX 渲染（renderer/vendor/katex/，禁止 CDN）
  │
  ▼
[5] reference-print.css 应用（固定源文件，不临时生成）
  │
  ▼
[6] 临时 HTTP 服务（127.0.0.1，从 PROJECT_ROOT 提供）
  │
  ▼
[7] Edge Headless 打印 → Chrome 回退
  │
  ▼
[8] PDF 基础验证（存在/文件头/大小）
  │
  ▼
输出 PDF
```

## Implemented Ownership

| Step | Owner | Input | Output | Failure Mode |
|------|-------|-------|--------|-------------|
| Preflight / Pandoc / local HTTP / browser invocation / PDF basic validation | `renderer/build_pdf.py` | Markdown | HTML / PDF | Non-zero exit; export fails |
| Math assets | `renderer/vendor/katex/` | `$...$` / `$$...$$` | KaTeX-rendered HTML | `katex-error`; CRITICAL fail |
| Print styling | `renderer/reference-print.css` | HTML DOM | Print layout | Visual validation fails |
| Content and render validation | `check/final-output.md` | HTML / PDF | Validation result | CRITICAL item blocks export |

## Design Rule

1. No step modifies the Markdown content. Content is frozen after 04-review.
2. Any step failure → retry that step only, not the entire pipeline.
3. Export orchestration is defined in `workflow/05-export.md`; no undocumented alternate pipeline is used.
4. Visual requirements come from `style/STYLE_GUIDE.md` and `layout/LAYOUT_SPEC.md`, and are implemented by `renderer/reference-print.css`.
