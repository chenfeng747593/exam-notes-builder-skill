# final-output.md — Document-Level Quality Gate

> This is the **final quality gate** before export.
> Validation is executed by `workflow/04-review.md`.
> Numeric release decisions follow `check/scorecard.md`; all CRITICAL checks must pass.

---

## Purpose

The assembled document is the sum of every design decision made in the pipeline: which exam points were extracted, how they were organized, whether sources were marked, whether formulas rendered correctly, whether the style guide was followed. No single earlier check can verify cross-chapter consistency or the document's overall fitness as an exam review resource.

This gate validates the **complete assembled book** against all quality dimensions. Only a passing score releases the document to `05-export`.

---

## Validation Checklist

The sections below define checks, not a second scoring model. Score mapping is owned by `check/scorecard.md`.

### 1. Completeness

Verify that the complete document contains everything the source materials cover.

- [ ] **All chapters present** — Every chapter from the chapter index is in the document. Chapter count matches `Document.chapter_count`.
- [ ] **All sections present** — Within each chapter, every section from the chapter index is present. No section from the original materials is missing.
- [ ] **All exam points present** — Total exam point count across all chapters matches the `02-extract` ExamPoint collection. No exam point silently dropped.
- [ ] **Appendix present** — The appendix exists and renders every Schema-required appendix module; evidence and quantity limits follow `rule/output-rules.md` §2.5.
- [ ] **Cover information complete** — Course name, source description, usage notes, and source legend (🟢🟡⚠) are present on the cover; the date appears in the single document-info block at the end.
- [ ] **Document info block present** — The final document contains a document info block with: materials used, textbook reference, and generation date.
- [ ] **No unresolved critical placeholders remain** — Critical formulas and answers are confirmed. No `[公式待人工补充]`, unresolved critical answer, or equivalent placeholder ships in the final document.

### 2. Structure

Verify document-level structural integrity as defined by `template/document.md`.

- [ ] **Assembly order correct** — Cover → TOC → Chapters (sequential) → Appendix → Document Info. No component out of order.
- [ ] **Table of contents complete** — TOC lists every chapter, every section, and every exam point. Anchor links are valid (no broken `#` references).
- [ ] **Heading hierarchy consistent** — H1 for document title and chapter titles. H2 for sections. H3 for exam points. H4 for modules. No skipped levels anywhere. No H5.
- [ ] **Chapter numbering matches original materials** — Chapter numbers and titles match the source textbook or PPT. No reordering, no insertion of non-existent chapters.
- [ ] **Appendix is positioned correctly** — After the last chapter, before the document info block.
- [ ] **No cross-chapter structural anomalies** — No chapter is missing its opening source annotation. No orphaned exam points exist outside a chapter.
- [ ] **Internal QA is absent from student output** — No “📋 本章检查”, QA checkbox list, Review Report, or internal issue list appears in the final lecture notes.

### 3. Source Integrity

Verify document-level source traceability as defined by `rule/citation-rules.md` and `rule/source-priority.md`.

- [ ] **Every chapter has a source annotation** — `> 🟢 **章节来源**：...` present at the top of every chapter.
- [ ] **🟡 marker ratio ≤ 30%** — The proportion of AI-supplemented modules across the entire document does not exceed 30%. If it does, the document relies too heavily on AI-generated content and should be re-extracted with more source data.
- [ ] **⚠ marker ratio ≤ 20%** — The proportion of AI-generated examples does not exceed 20% of all examples. If it does, more P1–P3 examples should be sourced before proceeding.
- [ ] **No unmarked content** — Spot-check 5 random paragraphs across 3 random chapters. Every factual claim traces to either a 🟢 source or a 🟡 AI supplement marker. Zero instances of untraceable claims.
- [ ] **No AI content mislabeled as source material** — Spot-check 3 random 🟢-marked modules. Their content is verifiable in the source materials. Any instance of AI content under a 🟢 marker is a **critical violation** — sets Source Integrity score to 0 and blocks export unconditionally.
- [ ] **Source legend present on cover** — The cover includes the legend: `🟢 = 来自上传资料  🟡 = AI补充  ⚠ = AI生成例题`.

### 4. Formula

Verify document-level formula correctness as defined by `rule/formula-rules.md`.

- [ ] **Random formula audit (10%)** — Randomly sample 10% of all `$$...$$` formulas in the document. Verify: LaTeX syntax, symbol definitions present in preceding text, usage conditions annotated where applicable. Sample must be 100% correct.
- [ ] **No plain-text pseudo-formulas anywhere** — Full-document scan for patterns like `sqrt(...)`, `integral of...`, plain-text fractions. Zero tolerance.
- [ ] **Display mode is consistent** — All core definition formulas and calculation formulas use `$$...$$`. No core formula is downgraded to inline `$...$` making it difficult to read.
- [ ] **Formula count is reasonable** — The total number of formulas is proportional to the source materials. If the source contains core formulas, zero rendered formulas is invalid; formula-free material is not forced to invent formulas.

### 5. Style

Verify document-level style compliance as defined by `style/STYLE_GUIDE.md`.

- [ ] **Full-document banned phrase scan** — Scan the entire document for banned phrases (`下面我们来介绍`, `接下来`, `好的`, `当然`, `值得注意的是`, `我们可以看出`). Zero tolerance.
- [ ] **Table format consistent** — All tables have headers, alignment separators, and no `$$...$$` formulas inside cells. Table count matches expectations from the source materials.
- [ ] **Blockquote usage correct** — Blockquotes (`>`) are used for: source annotations, one-liner summaries, and document info. Not used as decorative callout boxes.
- [ ] **Separator usage correct** — `---` is used between exam points and after the cover. Not used elsewhere.
- [ ] **No AI-flavored transitions anywhere** — No "在这一章中我们学习了...", no "综上所述", no transitional paragraphs between chapters. Content flows directly from one chapter's last exam point to the next chapter's H1 title.

### 6. Exam Readiness

Verify that the complete document is genuinely useful as a final exam review resource.

- [ ] **Priority content is scannable** — A student flipping through the document can identify the most important chapters, sections, and exam points within 2 minutes. Evidence-backed high-frequency labels appear only when true-exam records support them.
- [ ] **Appendix is a functional sprint tool** — The appendix is concise enough to read in 30 minutes and satisfies `rule/output-rules.md` §2.5.
- [ ] **易混知识 (comparison) modules are present where needed** — For parallel concepts that are commonly confused in exams (e.g., dot product vs. cross product, Green's theorem vs. Stokes' theorem), comparison tables exist and are clearly formatted.
- [ ] **One-liner summaries are genuinely useful** — Randomly sample 10 one-liner summaries. Each captures the essence of its exam point in ≤50 characters. None are generic filler like "掌握本章内容很重要".
- [ ] **Document can serve as a standalone review resource** — A student with only this document (no textbook, no PPT) can understand what each concept is, why it matters, how it is tested, and what the key formulas are. Gaps in explanation are filled by 🟡 AI supplements, not left empty.

### 7. Consistency Cross-check

Consistency has no separate weight; related failures are scored under Structure or Style according to `check/scorecard.md`.

Verify cross-document consistency.

- [ ] **Heading style is uniform** — All chapter H1 headings follow the same format. All section H2 headings follow the same format. No mixing of "第八章" and "第8章" unless the original materials mix them.
- [ ] **Numbering is continuous** — Chapter numbers are sequential (no gaps). Section numbers within each chapter are sequential. Exam point numbers within each section are sequential.
- [ ] **Terminology is consistent** — The same concept uses the same term throughout the document. Teacher-preferred terms are used consistently after their first occurrence. No back-and-forth between teacher terminology and textbook terminology.
- [ ] **Format conventions are uniform** — Example format (题→解→答案→方法) is identical across all chapters. Formula annotation format (symbol definition → LaTeX → condition → warning) is identical. One-liner format (blockquote) is identical.

---

## PDF Render Validation

### 自动基础检查

- [ ] `build_pdf.py` 退出码为 0
- [ ] PDF 存在、文件头为 `%PDF-`、大小 ≥ 2KB、页数 > 0
- [ ] 正式 HTML 不引用 CDN（cdn.jsdelivr.net / cdnjs.cloudflare.com / unpkg.com）
- [ ] PDF 文本中无 `<!DOCTYPE` 或 KaTeX 目录索引残留
- [ ] 单套目录（无 Pandoc `--toc` 与手写目录重复）

### 公式检查

- [ ] `example/math-render-smoke-test.md` 冒烟测试通过
- [ ] DOM 中存在 `class="katex"`
- [ ] DOM 中无 `katex-error`
- [ ] PDF 文本中无残留 `$$`
- [ ] PDF 文本中无残留 `\frac`、`\sqrt`、`\sum`
- [ ] 公式无乱码、无黑方块、无裁切

### 视觉抽检（页面截图）

- [ ] 行内公式页、分数/根式/求和页、积分页、矩阵/行列式页、cases/aligned 页
- [ ] 表格内公式、中文正文、表格、页面密度

### CRITICAL 项（任一存在 → 最终 FAIL）

- 数学定界符错误 / Preflight 错误
- KaTeX 加载失败 / `katex-error`
- 公式源码残留 / 公式乱码 / 公式裁切 / 黑方块
- PDF 无法打开 / 页数为 0
- 重复目录 / 正式输出依赖 CDN

---

## Scorecard

Scoring dimensions, weights, total formula, PASS / FAIL thresholds, retry limit and CRITICAL conditions are defined only in `check/scorecard.md`（Single Source of Truth）.

---

## Failure Routing

Failure rollback targets are defined in `workflow/04-review.md`. This check reports failed items and CRITICAL conditions but does not maintain a second rollback matrix.

---

## Pass Condition

The document is released to `05-export` only when `check/scorecard.md` returns a release verdict and all PDF CRITICAL checks applicable at export time pass.
