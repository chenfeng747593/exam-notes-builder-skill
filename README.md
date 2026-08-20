# Exam Notes Builder

Exam Notes Builder 是一个面向大学考试复习的 Agent Skill。它把教材、PPT、真题、作业和课堂笔记整理为结构化、可打印的《考点大全》，目前主要针对数学、计算机、物理和工程等 STEM 课程优化。

## 它解决什么问题

课程资料通常分散在多种文件中，知识点、公式、例题和真题证据也缺少统一结构。本项目提供一套五阶段规范与本地渲染工具，帮助学生、助教或使用 AI Agent 的学习者生成来源可辨、结构一致、适合复习与打印的讲义。

## 主要功能

- 按 `01-scan → 02-extract → 03-build → 04-review → 05-export` 处理课程资料。
- 统一知识点、公式、例题、来源标注和条件必需模块的数据语义。
- 将真题映射、题型证据与“高频”判断收敛到 Extract 阶段，避免无证据的频次断言。
- 使用唯一 Scorecard 完成考点级、章级和交付级质量检查。
- 默认交付 Markdown 与 PDF；DOCX 为可选输出。
- 使用 Pandoc、内置 KaTeX 与 Edge/Chrome 生成不依赖 CDN 的 PDF。
- 为图片型 PDF 提供可选的 Tesseract OCR 提取器。

项目不会替代原始课程资料，也不会把 AI 补充内容伪装成资料来源。

## 技术栈

- Markdown：Skill 入口、Schema、规则、模板、工作流与检查规范
- Python 3：PDF 渲染编排与图片型 PDF OCR
- Pandoc：Markdown 转 HTML5
- KaTeX 0.16.9：本地数学公式渲染，已随仓库提供
- Microsoft Edge 或 Google Chrome：无头打印 PDF
- 可选 OCR：PyMuPDF、Pillow、pytesseract 与 Tesseract OCR

本项目没有前端、后端、API、数据库或在线第三方服务，也不需要环境变量才能运行默认 PDF 渲染流程。

## 安装

将仓库克隆到 Agent 的 Skills 目录，并确保目录名为 `exam-notes-builder`。

Codex（PowerShell）：

```powershell
git clone <repository-url> "$env:USERPROFILE\.codex\skills\exam-notes-builder"
```

Claude Code（PowerShell）：

```powershell
git clone <repository-url> "$env:USERPROFILE\.claude\skills\exam-notes-builder"
```

macOS / Linux 可将目标目录替换为 `${CODEX_HOME:-$HOME/.codex}/skills/exam-notes-builder` 或 `$HOME/.claude/skills/exam-notes-builder`。安装后开启一个新任务，让 Agent 重新发现 Skill。

### PDF 渲染依赖

请安装并加入 `PATH`：

- Python 3
- Pandoc
- Microsoft Edge 或 Google Chrome

本地 KaTeX 已包含在 `renderer/vendor/katex/`，默认渲染不访问 CDN。

### 可选 OCR 依赖

仅处理图片型 PDF 时需要：

```bash
python -m pip install PyMuPDF Pillow pytesseract
```

还需单独安装 Tesseract OCR，并安装 `chi_sim` 与 `eng` 语言数据。可以用 `TESSDATA_PREFIX` 指向自定义语言数据目录；该变量不是 secret，不需要 `.env` 文件。

## 使用方法

在支持 Skills 的 Agent 中上传课程资料，并提出类似请求：

```text
请使用 exam-notes-builder，把这些数字逻辑 PPT、课堂笔记和两套真题整理成期末《考点大全》。
默认输出 Markdown 和 PDF，真题没有证据支持的内容不要标为“高频”。
```

Skill 会按五阶段流程执行。详细入口见 `SKILL.md`；具体职责分别由 `workflow/`、`schema/`、`rule/`、`template/`、`style/` 和 `check/` 中的唯一规则来源定义。

### 输入 / 输出示例

输入：

```text
数字逻辑课程 PPT（PDF）
课堂笔记（DOCX）
2024、2025 年期末真题（PDF）
```

输出：

```text
数字逻辑_考点大全.md
数字逻辑_考点大全.pdf
```

输出内容包括章节化考点、考试重点、条件适用的例题与公式、来源标注，以及有真实真题证据时的频次统计。DOCX 仅在用户明确需要时导出。

## 命令行工具

渲染仓库内的公式冒烟样例：

```bash
python renderer/build_pdf.py example/math-render-smoke-test.md .build/math-render-smoke-test.pdf
```

提取图片型 PDF 的前 5 页：

```bash
python extractor/extract_image_pdf.py input.pdf output.txt --max-pages=5
```

## 项目结构

```text
SKILL.md                  Skill 触发、能力、五阶段入口与加载路由
workflow/                 阶段顺序、输入输出、依赖与回退
schema/                   数据实体、字段与必填条件
rule/                     内容、来源、公式、例题、图片与输出规则
template/                 已确定数据到 Markdown 的渲染模板
style/                    视觉与语言风格
check/                    验证、评分与失败条件
layout/                   页面布局契约
renderer/                 Markdown → PDF 渲染器与本地 KaTeX
extractor/                图片型 PDF OCR 工具
example/                  风格依据与公式冒烟样例
VALIDATION_REPORT.md      最近一次规范收敛验证记录
```

## 验证

项目没有独立的 lint、typecheck 或单元测试框架。发布前使用以下真实检查：

```bash
python -m compileall -q renderer extractor
python renderer/build_pdf.py example/math-render-smoke-test.md .build/math-render-smoke-test.pdf
```

若本机安装了 Codex 的 `skill-creator`，还应使用其 `quick_validate.py` 验证 Skill frontmatter 与目录结构。

## 设计边界

- 当前版本以 STEM 大学课程为优化目标，不宣称覆盖所有学科。
- `check/scorecard.md` 是唯一正式评分来源。
- `schema/content-schema.md` 是模块必填性与条件必填性的唯一正式来源。
- `.build/` 与 `.cache/` 是本地生成目录，不属于发布内容。

## License

本项目采用 [MIT License](LICENSE)。仓库内 vendored KaTeX 保留其自己的 MIT 许可证，见 `renderer/vendor/katex/LICENSE`。
