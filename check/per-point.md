# per-point.md — Exam Point Validation

---

## Purpose

Each exam point is the **atomic unit** of the lecture notes. A defect at this level—a missing formula, an unmarked AI supplement, a vague one-liner—propagates to the chapter and ultimately to the entire book.

Validating each exam point immediately after it is rendered in `03-build` Phase 1 catches defects at the earliest possible moment, when the generating context is still fresh and the cost of repair is lowest.

This is the **first quality gate** in the QA pipeline.

---

## Validation Items

### Completeness

Verify that the exam point contains all permanent and conditionally required modules defined by `schema/content-schema.md` §6.2. The template is checked only for correct rendering.

- [ ] **Concept module present** — `type: "concept"` rendered as `一、概念`. Contains definition, background, and purpose. Uses teacher's original wording where available.
- [ ] **Principle condition satisfied** — When Schema requires `principle`, it is present and rendered; otherwise omission is valid.
- [ ] **Exam focus module present** — `type: "exam_focus"` rendered with star ratings (⭐–⭐⭐⭐⭐⭐) and exam form annotations (选择/填空/计算/简答/证明). Items sorted by importance descending.
- [ ] **Formula condition satisfied** — When Schema requires `formula`, it is present and rendered with symbol definitions, usage conditions, and caveats.
- [ ] **Derivation condition satisfied** — When Schema requires `derivation`, it is present and rendered with ≤5 key steps. AI-supplemented derivation marked 🟡.
- [ ] **Comparison condition satisfied** — When Schema requires `comparison`, it is present and rendered as a table with ≥3 comparison dimensions.
- [ ] **Example condition satisfied** — When Schema requires `example`, it is rendered and meets `rule/example-rules.md` §1.3. Pure definition/memory exam points may omit it.
- [ ] **Summary module present** — `type: "summary"` rendered as a blockquote. One sentence. ≤50 characters. Either the teacher's own words (🟢) or AI-extracted (🟡).

### Source Integrity

Verify that every piece of content can be traced to its origin as defined by `rule/citation-rules.md`.

- [ ] **Module-level source markers present** — Every H4 module heading has a source marker (🟢 / 🟡 / ⚠) or the module's mixed-source sections are individually marked at sentence level.
- [ ] **AI-supplemented content explicitly marked** — Any explanation, derivation, or background not found in the source materials is marked 🟡. Not hidden inside a 🟢-labeled module.
- [ ] **AI-generated examples explicitly marked** — Any example not from PPT, past exams, or textbooks opens with ⚠. Not disguised as a real exam question.
- [ ] **No AI content disguised as teacher material** — 🟢 is never applied to AI-generated or AI-supplemented content. This is a **critical violation** under `check/scorecard.md`.
- [ ] **Example sources are precise when examples exist** — P1 examples cite PPT page number. P2 examples cite exam year. P3 examples cite textbook section. P4 examples are marked ⚠.

### Formula

Verify formula correctness as defined by `rule/formula-rules.md`.

- [ ] **LaTeX syntax valid** — No unclosed braces. No undefined commands. No missing `\` before LaTeX keywords. All `{` `}` `\` properly escaped.
- [ ] **Display mode correct** — Core definition formulas and key calculation formulas use `$$...$$`. Intermediate derivation steps use `$...$`. No formula is visually unreadable because it should have been `$$` but was rendered as `$`.
- [ ] **Symbols defined before use** — Every non-standard symbol in a formula has been defined in the preceding text. Standard operators ($\int$, $\sum$, $\partial$) excluded.
- [ ] **Usage conditions stated** — Formulas with limited applicability have conditions annotated (e.g., "only when the curve is closed").
- [ ] **No plain-text pseudo-formulas** — Absolutely no `sqrt(x^2+y^2)`-style text pretending to be a formula. All math in `$...$` or `$$...$$`.

### Exam Readiness

Verify that the exam point is genuinely useful for exam preparation—not just formally correct.

- [ ] **Key exam points are visually prominent** — Star ratings (⭐) are present and visible. Higher-importance items are listed first. “High-frequency” wording appears only when backed by true-exam evidence.
- [ ] **Teacher-emphasized content is marked** — Any content the teacher explicitly called out ("this will be on the exam") is flagged with appropriate star rating and annotation.
- [ ] **Priority content is distinguishable** — Items with ≥⭐⭐⭐⭐ are not buried among ⭐ items. When true-exam frequency evidence exists, evidence-backed high-frequency content is immediately scannable.
- [ ] **Teacher's original wording is preserved** — Definitions and explanations from the teacher's PPT/slides are used verbatim where possible. Teacher's terminology is not replaced with textbook equivalents.
- [ ] **Suitable for last-minute review** — The one-liner summary at the end of the exam point is genuinely useful for pre-exam skimming. It captures the essence, not a generic description.

### Style

Verify style compliance as defined by `style/STYLE_GUIDE.md`.

- [ ] **Heading hierarchy correct** — H3 (`###`) for exam point title, H4 (`####`) for module labels. No skipped levels. No H5.
- [ ] **Module numbering adaptive** — When optional modules are omitted, subsequent module numbers shift correctly. No gaps, no duplicates.
- [ ] **No banned phrases** — None of `下面我们来介绍`, `接下来`, `好的`, `当然`, `值得注意的是`, `我们可以看出` appear. No AI-flavored transitions.
- [ ] **Direct, technical Chinese** — Every sentence conveys information. Active voice. Short sentences. No conversational filler.
- [ ] **Separator between exam points** — A `---` horizontal rule separates this exam point from the next (unless it is the last in the chapter).

---

## Failure Strategy

| Failure type | Action |
|-------------|--------|
| Missing required module | Return to `03-build` Phase 1, re-render this exam point with the missing module |
| Source marker missing or AI content unmarked | Return to `03-build` Phase 1, re-apply `rule/citation-rules.md` marking rules |
| LaTeX syntax error | Return to `03-build` Phase 1, fix the formula and re-render. If the formula data is corrupted (wrong LaTeX), escalate to `02-extract` |
| Exam readiness failure (e.g., one-liner too vague) | Return to `03-build` Phase 1, regenerate the failing module |
| Style violation | Return to `03-build` Phase 1, apply `style/STYLE_GUIDE.md` correction |

All failures are resolved within `03-build`. No per-point failure escalates to `04-review` — the exam point is re-rendered immediately and re-validated until it passes.

---

## Pass Condition

All checkboxes in all five dimensions are checked. The exam point is then released to `03-build` Phase 2 for chapter assembly.
