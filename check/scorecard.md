# scorecard.md — Canonical Scoring Rules

> **Single Source of Truth** for document quality scoring.
> Referenced by `check/final-output.md` and `workflow/04-review.md`.
> Modify here; all consumers update automatically.

---

## Dimensions & Weights

| Dimension | Weight | Description |
|-----------|:------:|-------------|
| Completeness | 30 | All chapters, sections, exam points, appendix modules present |
| Structure | 15 | Assembly order, TOC, heading hierarchy, numbering |
| Source Integrity | 20 | 🟢🟡⚠ markers, AI content not disguised, ratios in range |
| Formula | 10 | LaTeX syntax, symbol definitions, no plain-text pseudo-formulas |
| Style | 10 | No banned phrases, table format, blockquote usage |
| Exam Readiness | 15 | Priority content scannable; high-frequency claims used only with exam evidence; appendix sprint-ready; one-liners useful |

---

## Scoring Rules

### Completeness (30)

Start at 30. Deduct:
- −5 per missing chapter
- −3 per missing section
- −2 per missing exam point
- −5 if any Schema-required appendix module is missing
- −5 if cover information incomplete
- Floor: 0

### Structure (15)

Start at 15. Deduct:
- −3 per structural violation (wrong assembly order, broken TOC link, heading skip, numbering error)
- Floor: 0

### Source Integrity (20)

Start at 20. Deduct:
- −5 per chapter missing source annotation
- −5 if 🟡 marker ratio exceeds 30%
- −5 if ⚠ marker ratio exceeds 20%
- **Immediate 0** if any AI content is mislabeled as 🟢 (critical violation)
- Floor: 0

### Formula (10)

Start at 10. Deduct:
- −2 per plain-text pseudo-formula found
- −1 per LaTeX error in random audit (10% sample)
- Floor: 0

### Style (10)

Start at 10. Deduct:
- −2 per banned phrase found
- −1 per table format violation
- −1 per AI-flavored transition found
- Floor: 0

### Exam Readiness (15)

Start at 15. Deduct:
- −3 if priority content is not visually scannable, or evidence-backed high-frequency content is not visually distinguished
- −3 if appendix violates `rule/output-rules.md` §2.5
- −3 if one-liner summaries are generic (sample 10)
- −3 if comparison modules are missing where needed
- Floor: 0

---

## Pass Threshold

| Score | Verdict | Action |
|:-----:|---------|--------|
| ≥ 95 | **PASS** | Release to `05-export` |
| 90–94 | **PASS WITH WARNINGS** | Release to `05-export`. Annotate Review Report with warnings. |
| < 90 | **FAIL** | Rollback. Do not export. Maximum 3 retry cycles. |

**Additional rule**: If any single dimension scores below 50% of its weight, the document fails regardless of total score.

## Critical Failures

The following conditions override the numeric total and block export:

- Any AI-generated or AI-supplemented content is mislabeled as 🟢 source material.
- Any critical formula or critical answer remains unconfirmed, unresolved, or represented by a pending placeholder.
- Any CRITICAL PDF render validation item in `check/final-output.md` fails.

---

## Total Formula

```
Total = Completeness + Structure + SourceIntegrity + Formula + Style + ExamReadiness
```

Each dimension is already scored in weighted points shown above; weights must not be applied a second time.
