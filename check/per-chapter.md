# per-chapter.md — Chapter Validation

---

## Purpose

A chapter is the **organizational unit** between individual exam points and the complete book. Defects at this level—missing sections, incorrect numbering, AI-fabricated structural diagrams—degrade the reader's ability to navigate the material and trust its fidelity to the original course.

Per-point checks verify that each exam point is internally sound. Per-chapter checks verify that exam points are **correctly assembled into a chapter**: no sections omitted, no numbering gaps, no content invented by AI to pad the structure, and the chapter-level source annotation is accurate.

This is the **second quality gate** in the QA pipeline, executed inside `03-build` Phase 2 after all exam points in the chapter are assembled.

---

## Validation Items

### Structural Integrity

Verify that the chapter's organization matches the original course materials as defined by `template/chapter.md` and `rule/knowledge-rules.md` §4.

- [ ] **All sections present** — Every section listed in the chapter index (`chapter_index`) is rendered in the chapter. No section from the original materials is missing.
- [ ] **All exam points present** — Every exam point in the `ExamPoint` collection for this chapter is rendered under its parent section. The count matches `Section.point_count_min`.
- [ ] **Section numbering matches original** — Section numbers (e.g., `8.1`, `8.2`) are identical to the original textbook or PPT. No renumbering, no insertion of non-existent sections.
- [ ] **Chapter numbering is continuous** — The chapter number follows the previous chapter sequentially. No gaps or duplicates across the book.

### Content Fidelity

Verify that nothing has been invented or omitted during assembly.

- [ ] **No fabricated structural content** — No AI-generated Mermaid knowledge maps, no AI-written chapter introductions, no AI chapter summaries. Structural content exists only if present in the original materials (`template/chapter.md` §3).
- [ ] **All images from source materials are addressed** — Every image detected in `01-scan` for this chapter has been either: extracted as LaTeX/text, rebuilt as Mermaid, described in text, or explicitly marked as `[待人工补充]`. No image is silently dropped.
- [ ] **All tables from source materials are addressed** — Every table detected in `01-scan` has been converted to Markdown table format or explicitly marked as unextractable.
- [ ] **All formulas from source materials are addressed** — Every formula detected in `02-extract` for this chapter appears in the rendered output. No formula is silently omitted.

### Source Annotation

Verify chapter-level source integrity.

- [ ] **Chapter source annotation present** — The chapter opens with `> 🟢 **章节来源**：{source description}`. The description accurately identifies which PPT lectures or textbook sections were used.
- [ ] **No exam point has no source marker** — Every exam point in the chapter has at minimum a point-level source marker. This is a consistency check against `per-point.md` results.

### Style Compliance

Verify chapter-level style as defined by `style/STYLE_GUIDE.md`.

- [ ] **Chapter title format correct** — H1 (`#`) with chapter number and name matching the original materials. Chinese or Arabic numerals as per the original.
- [ ] **Section title format correct** — H2 (`##`) with `X.Y` format section numbers.
- [ ] **Exam point separation correct** — `---` horizontal rule between exam points. No rule before the first exam point in a section. No rule after the last.
- [ ] **No style violations that per-point missed** — Spot-check 2 random exam points in the chapter for style compliance. If either fails, trigger per-point re-check for all exam points in the chapter.

### Exam Readiness

Verify that the chapter functions as an effective exam review unit.

- [ ] **Chapter-level key topics are identifiable** — A student scanning the chapter can identify the most important sections and exam points within 30 seconds. Evidence-backed high-frequency exam points, when true-exam data exists, are visually prominent.
- [ ] **Chapter structure supports targeted review** — The section→exam point hierarchy allows a student to locate a specific topic without reading the entire chapter. The table of contents entry for this chapter is accurate.

---

## Failure Strategy

| Failure type | Action |
|-------------|--------|
| Missing section or exam point | Return to `02-extract` — the extraction phase missed content from the source materials |
| Fabricated structural content | Return to `03-build` Phase 2 — remove the AI-generated content and re-assemble |
| Missing image/table/formula | Return to `02-extract` if the data was never extracted. Return to `03-build` Phase 2 if the data exists but was not rendered |
| Section numbering incorrect | Return to `03-build` Phase 2 — correct the numbering |
| Chapter source annotation missing | Return to `03-build` Phase 2 — add the annotation |
| Style violation | Return to `03-build` Phase 2 — apply style correction |
| Exam readiness failure | Return to `03-build` Phase 2 — re-balance visual prominence |

Failures that indicate **extraction gaps** (missing sections, exam points, images, tables, formulas) are escalated to `02-extract`. Failures that are **assembly or formatting issues** are resolved within `03-build`.

---

## Pass Condition

All checkboxes in all five dimensions are checked. The chapter is then released to `03-build` Phase 4 for book-level assembly, or to the next chapter's Phase 1 if more chapters remain.
