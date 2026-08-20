# 04-review — 质量闸门

---

## Purpose

对 03-build 产出的 Markdown 讲义进行**量化评分**。
不通过则自动回退到对应阶段修复，通过后放行至 05-export。

---

## Input

| 输入 | 来源 | 说明 |
|------|------|------|
| 完整 Markdown 讲义 | `03-build` Output | 单文件或多文件 |
| ExamPoint 集合 | `02-extract` Output | 用于对照检查知识点覆盖率 |
| 抽取报告 | `02-extract` Output | 用于对照检查是否有遗漏项 |

---

## Output

| 产物 | 格式 | 说明 |
|------|------|------|
| Review Report | Markdown | 按 `check/scorecard.md` 生成的分项评分、总评、判定与失败项列表 |

### Review Report 结构

```markdown
# Review Report: {课程名}

**总评**: {score}/100  [{pass / fail}]
**判定规则**: 见 `check/scorecard.md`

## 分项评分

| 维度 | 得分 | 结果 |
|------|:--:|:--:|
| {scorecard dimension} | {n} | {pass/fail} |

## 失败项

{如有，逐条列出失败维度、具体问题、建议回退阶段}
```

---

## Dependencies

| 模块 | 用途 |
|------|------|
| `check/per-point.md` | 考点级检查项 |
| `check/per-chapter.md` | 章级检查项 |
| `check/scorecard.md` | 规范评分规则（Single Source of Truth） |
| `check/final-output.md` | 交付级检查项 |
| `rule/knowledge-rules.md` | 知识点完整性标准 |
| `rule/citation-rules.md` | 来源标注正确性标准 |
| `rule/formula-rules.md` | LaTeX 语法正确性标准 |
| `style/STYLE_GUIDE.md` | 风格一致性标准 |

---

## Scoring

评分维度、权重、总分算法、PASS / FAIL 门槛、重试上限和 CRITICAL 条件均以 `check/scorecard.md` 为唯一正式来源。本文件不重复维护数值规则。

### Rollback Matrix

| Failing Dimension | Rollback Target |
|-------------------|-----------------|
| Completeness | `02-extract`（missing content）or `03-build`（assembly omission） |
| Structure | `03-build` Phase 4 |
| Source Integrity | `03-build`（citation markers）or `02-extract`（missing source data） |
| Formula | `02-extract`（extraction errors）or `03-build`（rendering errors） |
| Style | `03-build` Phase 5 |
| Exam Readiness | `03-build`（adjust hierarchy, trim appendix, sharpen one-liners） |

**Critical violation**: Source Integrity = 0（AI mislabeled as 🟢）→ full re-run of `03-build` with `rule/citation-rules.md` reloaded.

---

## Failure & Retry

按上方 Rollback Matrix 修复后重新运行 04-review。是否继续重试及最大循环次数按 `check/scorecard.md` 判定。

---

## Next Stage

`05-export` — 将审查通过的 Markdown 导出为 PDF，并在用户需要时导出 DOCX。
