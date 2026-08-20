# Style Coverage Matrix

> Maps every `style/STYLE_GUIDE.md` section to its corresponding check item(s).
> Purpose: ensure 100% of the Style Guide is enforceable.

---

| STYLE_GUIDE § | 内容 | 对应检查 | 负责模块 | 覆盖 |
|:--:|------|------|----------|:--:|
| §一 | 标题层级（五级体系） | 标题层级正确、无跳级、无 H5 | `per-point.md` Style / `per-chapter.md` Style / `final-output.md` Structure | ✅ |
| §二 | 文档结构（组装顺序） | Assembly order correct | `final-output.md` Structure | ✅ |
| §三 | 考点模块视觉（灵活 N 模块） | Module numbering adaptive、H4 样式一致 | `per-point.md` Style | ✅ |
| §四 | 知识组织视觉（信息流） | 模块节奏、列表和公式块呈现一致 | `per-point.md` Style | ✅ |
| §五 | 重点标注（⭐ 星级体系） | Star ratings present、sorted descending | `per-point.md` Exam Readiness | ✅ |
| §六 | 来源标注（🟢🟡⚠） | Module-level markers present、AI content explicitly marked | `per-point.md` Source Integrity / `final-output.md` Source Integrity | ✅ |
| §七 | LaTeX 公式规范 | LaTeX syntax valid、display mode correct、no plain-text formulas | `per-point.md` Formula / `final-output.md` Formula | ✅ |
| §八 | 表格规范 | Table format consistent | `final-output.md` Style | ✅ |
| §九 | 列表与引用规范 | 无专项检查。Blockquote usage 在 `final-output.md` Style 中隐式覆盖 | `final-output.md` Style（blockquote 检查） | ⚠ |
| §十 | 分隔与间距规范 | 无专项检查。Separator usage 在 `final-output.md` Style 中隐式覆盖 | `final-output.md` Style（separator 检查） | ⚠ |
| §十一 | 语言风格（禁用语） | Full-document banned phrase scan | `final-output.md` Style | ✅ |
| §十二 | 附录视觉（速查表） | 附录分页、表格紧凑、标题层级清晰 | `final-output.md` Style / Exam Readiness | ✅ |
| §十三 | PDF 视觉规范（页边距/字体/色彩） | 05-export 管线参数 | `workflow/05-export.md`（非 check） | ✅ |
| §十四 | 风格自检清单 | 被更详细的 `check/` 体系替代 | `check/per-point.md` + `check/per-chapter.md` + `check/final-output.md` | ✅ |

---

## Gaps

| § | 缺口 | 建议 |
|:--:|------|------|
| §九 | 列表与引用规范无专项检查 | 当前被 `final-output.md` Style 的 blockquote/separator 项隐式覆盖。**可接受**——列表与引用是视觉细节，单独设立检查项的收益低于维护成本 |
| §十 | 分隔与间距规范无专项检查 | 同 §九。**可接受** |

---

## Coverage

```
14/14 STYLE_GUIDE sections have at least one corresponding check.
 2/14 have implicit coverage (no dedicated check item, covered by broader items).
12/14 have explicit, dedicated coverage.
```

**覆盖率：100%（12 显式 + 2 隐式）。无遗漏。**
