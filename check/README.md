# Quality Assurance Overview

The `check` module defines the **Quality Assurance (QA) pipeline** of Exam Notes Builder.

It performs incremental validation at three levels:

```
Exam Point  →  Chapter  →  Document  →  Export
```

Unlike a flat checklist, QA validation at each level ensures that defects are caught as early as possible—before they propagate downstream. An exam point with a missing formula is fixed before it becomes part of a chapter; a chapter with a structural error is fixed before the entire book is assembled.

The QA system validates not only **format correctness** (Markdown, LaTeX, table structure), but more critically, **exam readiness**: whether the output can serve as an effective, trustworthy final exam review resource.

---

## QA Pipeline

```
03-build                   04-review
   │                           │
   │  per-point.md             │  final-output.md
   │  (each exam point)        │  (complete document)
   │       │                   │       │
   │       ▼                   │       ▼
   │  ┌─────────┐              │  ┌──────────┐
   │  │  PASS?  │── No ──►     │  │  PASS?   │── No ──►
   │  └─────────┘   retry      │  └──────────┘   retry
   │       │     03-build      │       │     02-extract
   │       ▼                   │       │     or 03-build
   │  per-chapter.md           │       ▼
   │  (each chapter)           │  05-export
   │       │                   │
   │       ▼                   │
   │  ┌─────────┐              │
   │  │  PASS?  │── No ──►     │
   │  └─────────┘   retry      │
   │       │     03-build      │
   │       ▼                   │
   │   next chapter            │
   │                           │
```

Each gate is a **quality gate**: if validation fails, the pipeline rolls back to the responsible workflow stage rather than proceeding with defective output.

---

## Three-Level Validation

### per-point.md — Exam Point Level

Executed inside `03-build` Phase 1, after each individual exam point is rendered.

Validates that a single exam point is **complete** (all required modules present), **sourced** (🟢🟡⚠ markers in place), **formula-correct** (LaTeX syntax, symbol definitions), **style-compliant** (STYLE_GUIDE), and **exam-ready** (key points highlighted, teacher language preserved).

Failure → retry current exam point in `03-build`.

### per-chapter.md — Chapter Level

Executed inside `03-build` Phase 2, after all exam points in a chapter are assembled.

Validates that the chapter is **structurally intact** (no missing sections or exam points), **source-complete** (chapter-level source annotation present), **sequence-correct** (section numbering follows original material), and **no AI-generated fluff** (no fabricated Mermaid diagrams or knowledge maps).

Failure → retry current chapter in `03-build`.

### final-output.md — Document Level

Executed by `04-review` before the quality gate decision.

Validates the complete assembled document and produces a quantitative Scorecard. Dimensions, weights, thresholds and CRITICAL conditions are defined only in `check/scorecard.md`; this overview does not maintain a second copy.

---

## Relationship with Other Modules

| QA Level | Validates Against | Reports To |
|----------|-------------------|------------|
| `per-point.md` | `template/exam-point.md` `rule/citation-rules.md` `rule/formula-rules.md` `style/STYLE_GUIDE.md` | `03-build` Phase 1 |
| `per-chapter.md` | `template/chapter.md` `rule/knowledge-rules.md` `style/STYLE_GUIDE.md` | `03-build` Phase 2 |
| `final-output.md` | All rules, all templates, `style/STYLE_GUIDE.md`, `schema/content-schema.md` | `04-review` |
| `scorecard.md` | Canonical dimensions, weights, thresholds and CRITICAL conditions | `04-review` |

The QA system is the **enforcement layer** for rules and templates. Rules define what is correct; the QA system verifies it. Templates define how content is structured; the QA system confirms the structure is applied.

---

## Design Principles

**Incremental validation.** Each exam point is checked immediately after generation. Errors are caught when context is fresh and the responsible workflow stage is still active.

**Layered gates.** Three levels of increasing scope. Point-level checks are narrow and fast; document-level checks are broad and include cross-chapter consistency.

**Quality gate, not open door.** Release, release-with-warnings, and rollback decisions follow `check/scorecard.md`; CRITICAL failures never proceed.

**Exam readiness as a first-class concern.** Format correctness alone is insufficient. Every level validates whether the output is genuinely useful for exam preparation—are key points prominent? Are common mistakes flagged? Can the student skim it before the exam?

**Quantitative over binary.** The final scorecard produces a number, not just pass/fail. This enables cross-course quality comparison, CI integration, and tracking improvement over time.
