# Workflow Overview

Exam Notes Builder 采用 **5 阶段流水线** 架构。
每个阶段独立维护、独立调试、失败可回退。

---

## Pipeline

```
User Files (PDF/PPT/DOCX/图片/真题/笔记)
      │
      ▼
01-scan          资料扫描 · 章节索引 · 缓存
      │
      ▼
02-extract       知识抽取 ★ 核心阶段
      │
      ▼
03-build         讲义生成（调用 template/ + style/）
      │
      ▼
04-review        质量闸门（评分制，不通过回退）
      │
      ▼
05-export        格式导出（MD · PDF；DOCX 可选）
      │
      ▼
   {课程名}_考点大全.md / .pdf（可选 .docx）
```

---

## Stage Reference

### 01-scan — 资料扫描

| 属性 | 值 |
|------|-----|
| **Purpose** | 统一接收所有用户上传资料，建立结构化资料清单和章节索引，写入缓存 |
| **Input** | 原始文件：PDF、PPT、DOCX、图片、真题、课堂笔记 |
| **Output** | 结构化资料清单 + 章节索引 + 缓存文件 |
| **Dependencies** | `rule/source-priority.md` `rule/image-rules.md` `schema/content-schema.md` |
| **Failure** | 文件无法读取、图片 OCR 失败、章节边界无法识别 |
| **Retry** | 切换 OCR 工具后重新扫描该文件 |
| **Next** | `02-extract` |

---

### 02-extract — 知识抽取

| 属性 | 值 |
|------|-----|
| **Purpose** | 逐章扫描资料，识别知识点、公式、例题、图表，完成真题映射、重点与题型证据整理，建立 ExamPoint 集合 |
| **Input** | 章节索引 + 结构化资料 |
| **Output** | ExamPoint 集合（每考点完整的 Schema 数据） |
| **Dependencies** | `rule/knowledge-rules.md` `rule/formula-rules.md` `rule/example-rules.md` `schema/content-schema.md` |
| **Failure** | 知识点遗漏、公式识别错误、例题来源无法确定 |
| **Retry** | 回退到本阶段开始，调整识别参数后重新抽取该章 |
| **Next** | `03-build` |

---

### 03-build — 讲义生成

| 属性 | 值 |
|------|-----|
| **Purpose** | 根据 ExamPoint 集合，按模板组织为完整 Markdown 讲义 |
| **Input** | ExamPoint 集合 |
| **Output** | 完整 Markdown 讲义（含封面、目录、正文、附录） |
| **Dependencies** | `template/exam-point.md` `template/chapter.md` `template/appendix.md` `template/document.md` `rule/citation-rules.md` `style/STYLE_GUIDE.md` |
| **Failure** | 模块缺失、格式不一致、来源标注遗漏 |
| **Retry** | 回退到 `02-extract`（数据缺失）或本阶段（格式问题） |
| **Next** | `04-review` |

---

### 04-review — 质量闸门

| 属性 | 值 |
|------|-----|
| **Purpose** | 量化评分。不通过则自动回退到对应阶段修复 |
| **Input** | 完整 Markdown 讲义 |
| **Output** | Review Report（含分项评分 + 总评） |
| **Dependencies** | `check/per-point.md` `check/per-chapter.md` `check/final-output.md` `check/scorecard.md` |
| **Failure** | 按 `check/scorecard.md` 的正式门槛和 CRITICAL 条件判定 |
| **Retry** | 按失败项回退：知识点问题→`02-extract`，格式/风格问题→`03-build` |
| **Next** | `05-export`（通过时） |

---

### 05-export — 格式导出

| 属性 | 值 |
|------|-----|
| **Purpose** | 将审查通过的 Markdown 导出为 PDF，并在用户需要时导出 DOCX |
| **Input** | 审查通过的 Markdown 讲义 |
| **Output** | `{课程名}_考点大全.md` + `.pdf`；`.docx` 可选 |
| **Dependencies** | `rule/output-rules.md` `renderer/RENDER_PIPELINE.md` `style/STYLE_GUIDE.md` §13 |
| **Failure** | 固定 Renderer 执行失败、PDF 验证失败、公式渲染错误 |
| **Retry** | 按 `workflow/05-export.md` 在固定 Renderer 内修复后重试 |
| **Next** | 交付用户 |

---

## Module Dependencies

```
Workflow 阶段          调用的模块
──────────────────────────────────────────
01-scan               rule/source-priority
                       rule/image-rules
                       schema/content-schema

02-extract            rule/knowledge-rules
                       rule/formula-rules
                       rule/example-rules
                       schema/content-schema

03-build              template/exam-point
                       template/chapter
                       template/appendix
                       template/document
                       rule/citation-rules
                       style/STYLE_GUIDE

04-review             check/per-point
                       check/per-chapter
                       check/final-output
                       check/scorecard

05-export             rule/output-rules
                       renderer/RENDER_PIPELINE
                       style/STYLE_GUIDE §13
```

---

## Design Principles

**流水线而非单文件。** 每阶段独立输入/输出/退出条件，正式顶层顺序固定为 01-scan → 02-extract → 03-build → 04-review → 05-export。

**失败可回退。** 每个阶段定义了 Failure 和 Retry 策略。04-review 自动判定回退到 02 还是 03。不通过质量闸门的输出不会进入导出阶段。

**模块引用清晰。** 每个阶段声明依赖的 rule/ template/ schema/ style/ check 文件。新增模块时只需在对应阶段声明依赖。

**缓存友好。** 01-scan 的结果可缓存。同一课程多次构建时跳过扫描阶段。缓存文件在 `.cache/` 目录下，人类可读的 Markdown 格式。

**评分可量化。** 04-review 输出 0-100 分，分项评分。GitHub Actions 或 CI 可基于评分自动阻断合并。
