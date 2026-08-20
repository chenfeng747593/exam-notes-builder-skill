---
name: exam-notes-builder
description: >
  考试资料整理专家。将教材、PPT、题库、笔记等课程资料，
  整理为可直接打印的《考点大全》。默认输出 Markdown / PDF，可选输出 DOCX。
  触发场景：期末复习、考点总结、真题分析、课程知识体系构建。
---

# Exam Notes Builder

## 概述

将零散课程资料（PPT、教材 PDF、真题、笔记）转化为结构化的期末考试复习讲义。

输入原始资料 → 输出可直接打印的《考点大全》。

目前主要针对数学、计算机、物理、工程等 STEM 大学课程优化。

## 触发条件

用户请求以下任一场景时调用：

- 整理考试资料、生成考点大全
- 期末复习讲义制作
- 按章节整理知识点
- 真题归类与高频考点统计
- 课程知识体系构建

调用方式：`/exam-notes-builder` 或直接描述任务。

## 输入类型

支持：PPT（PDF/图片）、教材 PDF、Word 文档、图片、真题、作业、实验指导书、课堂笔记。

多文件混合输入时，按 `rule/source-priority.md` 裁决来源冲突。

## 核心工作流

```
输入资料
  │
  ▼
01-scan      资料扫描、章节索引、缓存
  │
  ▼
02-extract   知识抽取、真题映射、重要性与题型证据整理、术语统一
  │
  ▼
03-build     按 Schema 与模板生成 Markdown 讲义
  │
  ▼
04-review    考点级、章级、交付级验证与评分
  │
  ▼
05-export    导出 Markdown、PDF，以及用户需要时的 DOCX
```

详细步骤定义在 `workflow/README.md`（流水线总览）和各阶段文件（`01-scan` ~ `05-export`）。多章并行策略在 `workflow/02-extract.md` Step 1。

## 模块导航

本 Skill 由以下模块组成，SKILL.md 按需加载：

| 目录 | 职责 | 何时加载 |
|------|------|----------|
| `schema/` | 数据模型。`content-schema.md` 定义 Document/Chapter/Section/ExamPoint/Module/Appendix 的统一数据结构 | 生成/导出阶段加载 |
| `style/STYLE_GUIDE.md` | 风格宪法。标题层级、模块体系、标注规范、公式规范、语言禁则、PDF 视觉参数 | 风格偏离参考 PDF 时重新锚定 |
| `template/` | 输出骨架。`exam-point.md`（考点组装）、`chapter.md`（章级组织）、`appendix.md`（考前冲刺）、`document.md`（整书装配） | 逐章生成时加载 exam-point + chapter；组装时加载 document + appendix |
| `rule/` | 内容规则。来源优先级、知识点判定、例题格式、LaTeX 约定、图片 OCR、来源标注、输出规范 | 逐章生成时按需加载对应 rule 文件 |
| `workflow/` | 流水线。5 阶段（01-scan → 02-extract → 03-build → 04-review → 05-export）+ README 总览 | Phase 1 启动时加载对应阶段文件 |
| `layout/` | 页面结构规则。`LAYOUT_SPEC.md` 定义 Style-Layout-CSS-Renderer 四层数据契约 | 渲染阶段加载 |
| `renderer/` | 渲染引擎。`build_pdf.py`（可执行渲染器）+ `reference-print.css`（固定排版）+ `vendor/katex/`（本地数学引擎）+ `RENDER_PIPELINE.md`（渲染链定义） | PDF 导出时加载 |
| `example/` | 风格基准 + 冒烟测试。`reference-excerpts.md`（参考 PDF→STYLE_GUIDE 映射）+ `math-render-smoke-test.md`（公式回归测试） | 质量偏离或公式回归验证时加载 |
| `check/` | 质量保证。`per-point.md`（考点级）、`per-chapter.md`（章级）、`final-output.md`（交付级）+ Scorecard | 每个阶段输出前逐级检查 |

## Phase-aware Loading

> 本表定义每个阶段的文件加载路由。它不是第二套规则——各阶段的规范内容仍以对应正式文件为准。
> **禁止跨阶段预读。** 除非当前阶段真实需要某规则，否则不要为了保险提前加载其他阶段文件。
> 进入下一阶段时，优先加载下一阶段对应文件，不要求继续持有前一阶段全部规范细节。

| Phase | 必读 | 条件加载 | 禁止提前加载 |
|-------|------|---------|------------|
| **01-scan** | `SKILL.md`<br>`workflow/01-scan.md`<br>`rule/source-priority.md` | `rule/image-rules.md`（含图片型 PDF 时） | `template/*`<br>`check/*`<br>`renderer/*`<br>`layout/*`<br>`style/*` |
| **02-extract** | `workflow/02-extract.md`<br>`rule/knowledge-rules.md`<br>`rule/source-priority.md`<br>`rule/citation-rules.md` | `rule/formula-rules.md`（含公式时）<br>`rule/example-rules.md`（含例题时）<br>`rule/image-rules.md`（图片型资料时） | `renderer/*`<br>`check/final-output.md`<br>`style/*`（仅在风格严重偏离时加载） |
| **03-build** | `workflow/03-build.md`<br>`template/document.md`<br>`template/chapter.md`<br>`template/exam-point.md`<br>`rule/formula-rules.md`<br>`rule/output-rules.md` | `rule/example-rules.md`<br>`template/appendix.md`（组装阶段）<br>`style/STYLE_GUIDE.md`（按需锚定，不全量加载） | `renderer/*`<br>`workflow/01-scan.md`<br>`workflow/02-extract.md` |
| **04-review** | `workflow/04-review.md`<br>`check/README.md`<br>`check/per-point.md`<br>`check/per-chapter.md`<br>`check/scorecard.md` | `style/STYLE_GUIDE.md`（风格检查时按需加载对应章节）<br>`check/style-coverage-matrix.md` | `renderer/*`（导出前检查除外）<br>`workflow/01-scan.md` |
| **05-export** | `workflow/05-export.md`<br>`renderer/RENDER_PIPELINE.md`<br>`layout/LAYOUT_SPEC.md`<br>`check/final-output.md` | `rule/formula-rules.md`<br>`style/STYLE_GUIDE.md`（视觉验证时按需加载 §十三） | `workflow/01-scan.md`<br>`workflow/02-extract.md`<br>`rule/knowledge-rules.md` |

### 加载规则

1. **必读** = 进入该阶段时必须加载，无论上下文缓存中是否已有。
2. **条件加载** = 满足触发条件时才加载，不满足则跳过。
3. **禁止提前加载** = 即使上下文空闲，也不得预读。这些文件在进入对应阶段后再加载。
4. **跨阶段不持有** = 进入下一阶段时，优先加载新阶段文件。前一阶段的规范细节不再要求驻留，除非当前阶段「条件加载」列明确引用。
5. **模块导航表 ≠ 预读清单** = 上方的「模块导航」表仅用于理解 Skill 整体结构，不是启动时的加载清单。不得因为某文件出现在模块导航表中就将其全部读取——加载决策以本 Phase-aware Loading 表为准。

## Startup Preflight

在进入任何 Phase 之前，执行一次性环境检查。一次汇总所有阻塞项，不逐条发现逐条修复。

**所有任务必检项**：

1. Python 可执行
2. `fitz`（PyMuPDF）可 import
3. `pandoc` 在 PATH 中
4. Edge 或 Chrome 至少一个可用
5. `.build/` 目录可创建、写入、删除

**条件检查**（仅当输入含 image_heavy PDF 时触发）：

6. Tesseract 可执行
7. `chi_sim` 语言包可用
8. `eng` 语言包可用

若本次全部资料为 text_rich，不得因缺少 Tesseract / chi_sim 阻止工作流。

**规则**：

- 同一个完整运行中，Startup Preflight 原则上只执行一次。
- 后续 Phase 不得重复检查已确认过的 Python / Pandoc / 浏览器 / 写入权限 / OCR 环境。
- 仅当后续首次遇到「此前未检查的条件依赖」时才补充单点检查（例如：运行时才发现某 PDF 实为 image_heavy → 补充检查 Tesseract）。
- Preflight 通过后，自动进入 Phase 01，不询问「是否继续」。

## Autonomous Execution

1. 当环境和权限满足时，Skill 应自动连续执行 Scan → Extract → Build → Review → Export，不在正常 Phase 之间暂停等待用户确认。
2. 不因进入下一阶段而要求用户输入「继续」。
3. 仅在以下条件之一出现时中断：
   - 必要依赖缺失且无法自动恢复；
   - 工具调用被 Claude Code 权限系统拒绝；
   - 输入文件不可访问；
   - 关键提取失败且无安全降级路径；
   - Renderer 无法生成有效 PDF。
4. 若工具调用因权限被拒：不重复尝试同一调用；不让用户逐条手动输入命令；立即说明这是 Claude Code 权限问题，给出最短解决方法。
5. 本 Skill 不尝试绕过 Claude Code 的权限控制。

## Claude Code Permission Recommendation

**推荐**：使用 Claude Code `auto` 权限模式。该模式在后台安全检查后自动批准与任务相关的工具调用，适合本 Skill 的正常工作流。

CLI 启动：

```bash
claude --permission-mode auto
```

settings.json：

```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

**如果使用 `dontAsk`**：该模式不等于「全部自动允许」。未被 `permissions.allow` 预授权的工具可能被直接拒绝。用户需自行配置所需的 allow 规则。以下仅为示例，用户应根据自身安全需求决定权限范围：

```json
{
  "permissions": {
    "defaultMode": "dontAsk",
    "allow": ["Bash", "PowerShell"]
  }
}
```

> 该示例权限范围较宽，仅适合明确理解 Claude Code 权限模型的用户。普通用户优先使用 `auto`。

**不推荐**：`bypassPermissions`——仅适用于隔离环境（容器 / VM / 沙箱）。

**Skill 职责边界**：本 Skill 可提前检测环境、减少不必要确认、自动执行正常工作流、在权限不足时一次性说明问题。本 Skill 不能修改 Claude Code 权限模型、绕过权限系统、或在未授权工具环境下保证继续执行。

## 输出入口

- 默认交付 Markdown 与 PDF；DOCX 为可选输出。
- 输出内容约束见 `rule/output-rules.md`。
- Markdown 组装见 `template/`；视觉与语言见 `style/STYLE_GUIDE.md`。
- PDF 导出与验证见 `workflow/05-export.md`、`renderer/RENDER_PIPELINE.md` 和 `check/final-output.md`。

## 设计原则

- **模块化**：规则、模板、流程、检查各自独立
- **文件规模**：rule/ 和 template/ 单文件推荐 ≤200 行，警戒 ≤300 行；style/ 和 schema/ 为参考文档，不在此限
- **按需加载**：SKILL.md 仅固化核心原则，具体规则按触发条件加载，减少 context 消耗
- **风格分离**：STYLE_GUIDE.md 是唯一风格锚点；逻辑代码不包含排版决策
- **来源可追溯**：每项内容必须标注出处，AI 生成内容显式区分
- **渐进输出**：资料 >3 章时逐章输出，每章独立检查，支持断点续传
