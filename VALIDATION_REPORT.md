# Exam Notes Builder — Validation Report

**原始验证日期**：2026-07-10
**规范收敛同步日期**：2026-08-20
**本轮范围**：32 个项目 Markdown 文件（不含 `.build/` 产物与 vendored KaTeX 文档）
**本轮方法**：静态审计、引用存在性检查、规则唯一来源检查、Skill frontmatter 校验

> 本轮没有重新生成历史质量分数。原报告中的旧分数不再作为当前发布判定依据。

---

## 1. 已知坏引用状态

2026-07-10 报告记录的 4 处旧工作流引用已全部修复：

| 原问题 | 当前状态 |
|--------|:--------:|
| SKILL 入口引用已删除的聚合式工作流文件 | ✅ 已改为 `workflow/README.md` 与 `01-scan`～`05-export` |
| SKILL 入口引用已删除的多章工作流文件 | ✅ 已改为 `workflow/02-extract.md` 内部并行策略 |
| Output Rule 引用旧导出阶段 | ✅ 已改为 `workflow/05-export.md` |
| Appendix Template 引用旧真题分析阶段 | ✅ 已改为 `workflow/02-extract.md` |

Renderer 文档中引用的旧第六导出阶段及未实现 Renderer 组件文档也已移除；当前只描述真实存在的 `build_pdf.py`、`reference-print.css` 与本地 KaTeX 管线。

**当前项目文档未发现指向不存在 workflow 文件的有效引用。**

---

## 2. 规范收敛结果

| 项目 | 状态 | 当前唯一来源 |
|------|:----:|--------------|
| 五阶段顶层流程 | ✅ | `workflow/README.md` + `workflow/01-scan.md`～`05-export.md` |
| 模块必填性与条件必填性 | ✅ | `schema/content-schema.md` §6.2 |
| 内容判断与高频证据语义 | ✅ | `rule/knowledge-rules.md` |
| 附录证据与数量约束 | ✅ | `rule/output-rules.md` §2.5 |
| Markdown 渲染结构 | ✅ | `template/` |
| 视觉与语言 | ✅ | `style/STYLE_GUIDE.md` |
| 评分权重、公式、门槛与 CRITICAL 条件 | ✅ | `check/scorecard.md` |
| 阶段失败回退 | ✅ | `workflow/04-review.md` |
| PDF 渲染链 | ✅ | `renderer/RENDER_PIPELINE.md` |

`04-review.md`、`final-output.md` 与 `check/README.md` 已停止维护独立评分门槛，只引用 `check/scorecard.md`。

`SKILL.md` 中不受当前 Skill 规范支持的旧 `model` frontmatter 字段已删除；`skill-creator/scripts/quick_validate.py` 校验通过。

---

## 3. 已统一的发布规则

- 默认交付 Markdown 与 PDF；DOCX 可选。
- PDF 目标不超过 5MB，特殊情况下允许到 10MB；超过 10MB 不得正式交付。
- Markdown 表格单元格只使用 `$...$`；复杂 `$$...$$` 移出表格。
- 完整文档信息只在文档末尾展示一次。
- 内部 ChapterCheck、QA checklist 与 Review Report 不进入学生讲义。
- “高频”“历年常考”“多年反复出现”必须有可核对真题频次证据；无证据时只表达“重点”或“重点程度待确认”。
- 当前项目定位为针对数学、计算机、物理、工程等 STEM 大学课程优化。

---

## 4. 规范收敛轮未执行事项

规范收敛轮没有新增顶层架构、学科 profile、结构化 provenance、delivery status、JSON Schema、自动化脚本、OCR 引擎或 Renderer；该轮没有修改 Renderer / Extractor 运行逻辑。

---

## 5. 当前结论

2026-07-10 报告中的坏引用与 Scorecard 双维护问题已关闭。当前发布判定以本轮全仓库一致性检查和 `check/scorecard.md` 为准，不沿用或伪造新的历史评分。

---

## 6. GitHub 发布准备补充验证（2026-08-20）

本节晚于上述规范收敛记录，只同步发布准备中实际发生的变化，不改写历史评分：

- 新增根目录 `README.md`、MIT `LICENSE` 与 `.gitignore`。
- 移除 `example/reference-excerpts.md` 中的本地绝对路径。
- 补充 vendored KaTeX 0.16.9 的原始 MIT 许可证正文。
- 修复 OCR 语言包缺失分支引用未定义目录变量的问题，并将用户目录探测改为当前用户主目录。
- 修复 Windows 上 Chromium 进程先返回、PDF 文件稍后写入时产生的误判；Renderer 架构与渲染链不变。
- 修正公式冒烟样例中的矩阵与多行环境换行符。
- `quick_validate.py`、Python 语法检查与 Markdown → PDF 实际构建通过；生成的三页 A4 PDF 已逐页渲染检查，未发现公式、表格、裁切或重叠缺陷。
