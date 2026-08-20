# reference-excerpts.md — Style Benchmark

> **Reference document**: a local, unpublished `高等数学下册_考点大全.md` source
> and its `高等数学下册_考点大全.pdf` rendered output (56 pages, Chromium/Skia).
> The source files are not distributed with this repository; only the style analysis below is included.
>
> This file analyzes **why the reference document is effective**, not what it says.
> Every observation maps to a section in `style/STYLE_GUIDE.md`.

---

## 1. Heading Hierarchy

**Observation**: The reference document uses exactly 4 heading levels with clear visual differentiation.

```
# 高等数学（下册）考点大全          H1 — Document title (centered, largest)
# 第八章 向量代数与空间解析几何      H1 — Chapter title (new page in PDF)

## 8.1 向量及其线性运算              H2 — Section (numbered X.Y)

### 考点1：空间直角坐标系            H3 — Exam point (numbered per section)

#### 一、概念 🟢                      H4 — Module label (Chinese ordinal)
#### 二、两点间距离公式 🟢             H4 — Module label (content-named)
```

**Why it works**:
- H1 chapter titles are visually dominant — the reader always knows which chapter they're in.
- H2 section numbers (`8.1`) match the textbook, making cross-reference trivial.
- H3 exam points are independently numbered within each section — no global numbering to maintain.
- H4 module labels use Chinese ordinals (一、二、三…) with content-specific names, not generic labels.
- **H5 is never used** — 4 levels is the sweet spot. Fewer would lose structure; more would create visual noise.

**Maps to**: `STYLE_GUIDE.md` §一 (Heading Hierarchy), §三 (Module Label Naming)

---

## 2. Document Assembly Order

**Observation**: The document follows a fixed, predictable assembly sequence:

```
Cover (title + course info + usage notes + source legend)
  → Table of Contents (chapter → section → exam point, with anchor links)
    → Chapters (sequential, each: H1 title → source annotation → H2 sections → H3 exam points)
      → Appendix (high-frequency stats → formula index → error collection → document info)
```

**Why it works**:
- The TOC has anchor links to every exam point — the document is navigable even as plain Markdown.
- Each chapter opens with `> 🟢 **章节来源**：...` — the reader immediately knows where this chapter's content came from.
- Chapters have no inter-chapter transitions — no "In the previous chapter we learned…" filler.
- The appendix is a sprint tool: formulas, errors, quick-review. No new content, only aggregation.

**Maps to**: `STYLE_GUIDE.md` §二 (Document Structure), `template/document.md`

---

## 3. Exam Point Internal Organization

**Observation**: Exam points follow a flexible module structure, not a rigid 8-module template.

A **full** exam point (考点2: 向量及其线性运算) has 7 modules:
```
一、概念 🟢
二、向量的线性运算 🟢        ← named after content, not "核心原理"
三、核心定理 🟢               ← named after content
四、向量的坐标 🟢             ← named after content
五、考试重点 ⭐
六、典型例题 🟢
七、本考点一句话总结
```

A **compact** exam point (考点7: 方向导数与梯度) has 6 modules with different names:
```
一、概念 🟢
二、方向导数与梯度的关系 🟢
三、三元函数 🟢
四、考试重点 ⭐
五、典型例题 🟢
六、本考点一句话总结
```

**Why it works**:
- Module names describe **what this exam point actually contains**, not generic placeholders.
- The number of modules adapts to the content — simple concepts get 4 modules, complex ones get 7-8.
- The last three modules are always: exam focus → examples → one-liner summary. The reader learns to expect this.
- The first module is always "概念". The reader knows where to start.

**Maps to**: `STYLE_GUIDE.md` §三 (Module System), `template/exam-point.md` §1.2 (Required vs. Optional)

---

## 4. Key-Point Emphasis

**Observation**: Three complementary systems work together to make important content scannable.

**Star ratings** (in exam focus modules):
```markdown
- ⭐⭐⭐⭐⭐ 求幂级数的收敛半径和收敛域（计算大题，高频考点）
- ⭐⭐⭐ 利用向量积判断两向量平行（选择/填空）
- ⭐ 向量平行条件的应用（选择）
```
Stars are at the **beginning** of each line, sorted descending. The reader's eye sweeps down the left edge and immediately sees what matters most.

**Inline stars** (in concept/property text):
```markdown
⭐ **梯度方向是方向导数取得最大值的方向**，最大值为 |∇f|。
```
A single ⭐ in running text flags a sentence as exam-critical, without breaking the reading flow.

**Appendix star aggregation**:
```
⭐⭐⭐⭐⭐ 最高频考点（计算大题）
  | 章节 | 考点 | 考试形式 |
⭐⭐⭐⭐ 高频考点
  | 章节 | 考点 | 考试形式 |
```
Only the top two star tiers appear in the appendix. Lower tiers would dilute the "quick reference" purpose.

**Why it works**: Three granularities — inline (sentence-level), module (per-item), appendix (cross-chapter). Each serves a different reading mode: deep study, focused review, and pre-exam sprint.

**Maps to**: `STYLE_GUIDE.md` §五 (Key-Point Emphasis), `template/appendix.md` §2.1

---

## 5. Source Markers

**Observation**: 🟢 markers appear pervasively — 148 times across 31 exam points. They are not decorative; they are structural.

```markdown
#### 一、概念 🟢           ← Module-level: entire module from source
🟢 特殊点的表示：          ← Paragraph-level: this paragraph from source
#### 五、公式对比 🟡        ← Module-level: AI-organized comparison table
```

Markers appear at three granularities:
- **Module title** (most common): the entire module's content comes from one source.
- **Paragraph start**: a block of content from one source within a mixed-source module.
- **Sentence end** (rare): fine-grained marking when sources are interleaved.

**Why it works**: The reader never wonders "did the teacher say this, or did AI make it up?" The default assumption (🟢) is that content came from materials; deviations (🟡, ⚠) are explicitly flagged.

**Maps to**: `STYLE_GUIDE.md` §六 (Source Annotation), `rule/citation-rules.md` §1-2

---

## 6. Formula Presentation

**Observation**: The reference document uses 144 display formula pairs (`$$...$$`) across 31 exam points. Formulas are never orphaned.

**Pattern**: Every formula follows this sequence:
```
引导文字定义符号 → $$公式$$ → 使用条件/注意事项
```

Example from the markdown source:
```markdown
设 $\vec{a} = \{a_x, a_y, a_z\}$，$\vec{b} = \{b_x, b_y, b_z\}$，则：

$$\vec{a} \cdot \vec{b} = a_x b_x + a_y b_y + a_z b_z$$

**夹角公式**：
$$\cos\theta = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|} = \frac{a_x b_x + a_y b_y + a_z b_z}{\sqrt{a_x^2 + a_y^2 + a_z^2} \cdot \sqrt{b_x^2 + b_y^2 + b_z^2}}$$
```

**Why it works**:
- Symbols are defined **before** the formula, not after. The reader knows what each variable means before seeing the equation.
- Core definition formulas use `$$...$$` (centered, prominent). Intermediate steps use `$...$` (inline, subordinate).
- The "夹角公式" label before the second formula tells the reader what this formula is **for**, not just what it is.

**Maps to**: `STYLE_GUIDE.md` §七 (LaTeX Formula Standards), `rule/formula-rules.md` §1-2

---

## 7. Comparison Tables

**Observation**: When two concepts are easily confused, a comparison table appears — but only when genuinely needed (once in 31 exam points: dot product vs. cross product).

```markdown
|  | 数量积 | 向量积 |
|--|--------|--------|
| **结果** | 数量（标量） | 向量 |
| **定义** | |a||b|cosθ | |a||b|sinθ |
| **为零条件** | a⊥b | a∥b |
| **交换律** | 成立 | **不**成立（反交换） |
| **几何意义** | 投影 | 平行四边形面积 |
| **坐标计算** | 对应分量乘积之和 | 三阶行列式 |
```

**Why it works**:
- 6 rows, each comparing exactly one dimension. Not bloated.
- The **bold** "不" in the commutative law row draws immediate attention to the key difference.
- The table is placed in the exam point that covers **both** concepts (考点4: 叉积), after both have been individually explained.

**Maps to**: `STYLE_GUIDE.md` §八 (Table Standards), `template/exam-point.md` §2.8

---

## 8. One-Liner Summaries

**Observation**: Every exam point ends with a one-liner in blockquote format. 31 summaries across 31 exam points.

```markdown
> "数量积判垂直：点乘为零 ⟺ 两向量垂直。"
> "向量的坐标化是沟通几何与代数的桥梁：向量 → 坐标，运算 → 代数。"
> "间接展开 = 记住六个基本展开式 + 熟练运用换元、求导、积分三种操作。"
```

**Why it works**:
- Every summary is ≤30 characters in the source — genuinely scannable in 30 minutes for the entire book.
- Each uses `⟺` or `=` or `→` to create a mental hook: "X means Y", "X equals Y", "X leads to Y".
- They are concrete ("点乘为零") not abstract ("掌握数量积的概念").
- The blockquote `>` visually separates them from the body text — when flipping pages, the eye catches them first.

**Maps to**: `STYLE_GUIDE.md` §三 (Module System — summary module), `template/exam-point.md` §2.10

---

## 9. Language Discipline

**Observation**: 1,905 lines of markdown. Zero instances of:
- `下面我们来介绍` 或 `接下来`
- `好的` 或 `当然`
- `值得注意的是` 或 `我们可以看出`
- `综上所述` 或 `在这一章中我们学习了`

Every sentence is a direct statement of fact. No conversational filler. No AI-flavored transitions.

**Why it works**: The document reads like a reference book, not a chatbot. The reader's trust comes from the density of useful information, not from friendly tone.

**Maps to**: `STYLE_GUIDE.md` §十一 (Language Style), `rule/output-rules.md` §5.1

---

## 10. Appendix as Sprint Tool

**Observation**: The appendix does not introduce new content. It aggregates and compresses.

```
⭐⭐⭐⭐⭐ 最高频考点（计算大题）    ← 10 items, only top tier
  | 章节 | 考点 | 考试形式 |       ← 3 columns, scannable

⭐⭐⭐⭐ 高频考点                     ← 10 items, second tier
  | 章节 | 考点 | 考试形式 |

📌 使用建议                          ← Actionable, not generic
📝 文档信息                          ← Traceable: materials, textbook, date
```

**Why it works**:
- The appendix is designed for the 30 minutes before the exam. Nothing requires deep reading.
- Each row is a self-contained unit: "which chapter → which topic → how it's tested".
- The "使用建议" at the end gives the student a concrete action plan, not abstract advice.

**Maps to**: `STYLE_GUIDE.md` §十二 (Appendix Standards), `template/appendix.md`

---

## Mapping Table

| Reference Observation | STYLE_GUIDE.md Section | Template(s) Affected |
|------------------------|------------------------|---------------------|
| Heading hierarchy (4 levels, no H5) | §一 | `document.md` `chapter.md` `exam-point.md` |
| Document assembly order | §二 | `document.md` |
| Flexible module naming | §三 | `exam-point.md` |
| Knowledge flow (define → explain → apply) | §四 | `exam-point.md` |
| Three-tier star emphasis | §五 | `exam-point.md` `appendix.md` |
| 🟢🟡⚠ at 3 granularities | §六 | `exam-point.md` `chapter.md` |
| Formula: define symbols → display → condition | §七 | `exam-point.md` |
| Comparison tables: sparse, bold key diff | §八 | `exam-point.md` |
| Blockquote for one-liners | §三 (summary) | `exam-point.md` |
| Zero conversational filler | §十一 | All templates |
| Appendix: aggregate, don't introduce | §十二 | `appendix.md` |
| PDF: SimSun body, Type3 math, A4, 1.6cm margin | §十三 | `document.md` (export phase) |

---

## Notes

- This file analyzes **presentation patterns**, not course content. All mathematical expressions shown above are style examples, not knowledge to be learned.
- The reference PDF was generated via **Chromium headless + Skia/PDF** from a Markdown source. The Type3 embedded math fonts are the browser engine's rendering of LaTeX formulas, not hand-drawn glyphs.
- No PDF files are stored in this repository. The reference document location is noted at the top of this file for local development access.
