# content-schema.md — 统一数据结构规范

> 本文件定义 Exam Notes Builder 的**数据模型**。
> 所有模板（template/）基于此 Schema 消费数据。
> 所有规则（rule/）基于此 Schema 验证数据。
>
> 不涉及排版样式（见 style/STYLE_GUIDE.md）。
> 不涉及输出格式（见 rule/output-rules.md）。
> 本文件是模块必填性、条件必填性和字段语义的唯一正式来源。

---

## 一、数据层级

```
Document（课程讲义）
  ├── Meta（元信息）
  ├── Chapter[]（章节列表）
  │     ├── Section[]（小节列表）
  │     │     └── ExamPoint[]（考点列表）
  │     │           └── Module[]（模块列表）
  │     └── ChapterCheck（章检查）
  └── Appendix（附录）
        ├── HighFreqStats（高频统计）
        ├── FormulaIndex（公式索引）
        ├── ErrorCollection（易错集合）
        ├── ExamStats（真题统计）
        └── QuickReview（考前速记）
```

---

## 二、Document（课程讲义）

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `title` | string | ✅ | 资料（课程名） | 格式：`{课程名}考点大全` |
| `course_name` | string | ✅ | 资料 | 课程全称 |
| `subtitle` | string | 否 | 资料 | 副标题，如"期末复习讲义" |
| `author` | string | 否 | AI | 整理者信息 |
| `date` | string (YYYY-MM-DD) | ✅ | AI | 整理日期 |
| `source_description` | string | ✅ | 资料 | 如"第8-12章课堂PPT" |
| `chapter_count` | int | ✅ | 资料 | 章数 |
| `chapters` | Chapter[] | ✅ | 资料+AI | 章节列表 |
| `appendix` | Appendix | ✅ | AI（数据来自真题统计） | 附录 |

---

## 三、Chapter（章节）

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `number` | int | ✅ | 资料 | 章编号，与教材一致 |
| `title` | string | ✅ | 资料 | 章名称，与教材一致 |
| `source_label` | string | ✅ | 资料 | 如"第1-3讲PPT" 或"教材第8章" |
| `source_type` | enum | ✅ | 资料 | `PPT` / `textbook` / `mixed` |
| `sections` | Section[] | ✅ | 资料 | 节列表 |
| `check` | ChapterCheck | ✅ | AI | 章完整性检查 |

---

## 四、Section（小节）

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `number` | string | ✅ | 资料 | 如 `8.1`，与教材一致 |
| `title` | string | ✅ | 资料 | 如"向量及其线性运算" |
| `exam_points` | ExamPoint[] | ✅ | 资料+AI | 考点列表，≥1 个 |
| `point_count_min` | int | 否 | AI | 预期最少考点数，用于完整性检查 |

---

## 五、ExamPoint（考点）

### 5.1 考点元信息

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `id` | string | ✅ | AI | 唯一标识，如 `ch08-s1-p1` |
| `name` | string | ✅ | 资料+AI | 考点名称，如"数量积（点积）" |
| `source` | enum | ✅ | 资料+AI | `from_material` / `ai_supplement` / `mixed` |
| `importance` | int (1-5) | ✅ | 资料+真题 | ⭐ 重点程度，1=了解，5=最高重点；“高频”措辞仅在有真题频次证据时使用 |
| `exam_forms` | string[] | 否 | 资料+真题 | 考试形式：`["选择","填空","计算","证明","应用","辨析","设计","编程"]` |
| `modules` | Module[] | ✅ | 资料+AI | 模块列表，3-8 个 |

### 5.2 模块列表（Module[]）

每个考点至少包含 3 个永久必需模块；条件满足时加入相应条件必需模块，最多 8 个。模块按 `order` 排序。

---

## 六、Module（模块）

### 6.1 通用字段（所有模块共有）

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `type` | enum | ✅ | AI | 模块类型（见下表） |
| `order` | int | ✅ | AI | 排序序号：1,2,3,... |
| `required` | bool | ✅ | 规范 | 对当前考点是否为永久必需或已触发的条件必需；未触发的条件模块通常不进入 `modules` |
| `source` | enum | ✅ | 资料+AI | `from_material` / `ai_supplement` / `mixed` / `ai_generated`（仅例题） |
| `title` | string | ✅ | AI | 如"一、概念""二、核心性质" |
| `content` | string | ✅ | 资料+AI | 模块正文（Markdown） |

### 6.2 模块类型

| type | 对应模块 | 必填性 | 条件与说明 |
|------|----------|:--:|------|
| `concept` | 一、概念 | 永久必需 | 定义、背景、作用 |
| `principle` | 核心原理/性质/定理 | 条件必需 | 仅给定义不足以理解该考点时加入；简单概念可并入 `concept` |
| `exam_focus` | 考试重点 ⭐ | 永久必需 | 重点程度 + 考试形式 |
| `formula` | 公式 | 条件必需 | 资料存在核心公式，或考试需要使用公式时加入 |
| `derivation` | 公式推导 | 条件必需 | 资料明确要求推导，或考试要求推导时加入 |
| `comparison` | 易混淆知识对比 | 条件必需 | 存在明确易混概念时加入 |
| `example` | 典型例题 | 条件必需 | 计算、证明、应用、辨析、设计、编程或其他需要实际题型训练的考点必须加入；纯定义/纯记忆型考点可省略。来源分级见 `rule/example-rules.md` |
| `summary` | 本考点一句话总结 | 永久必需 | 一句话冲刺记忆 |

模块顺序固定为：`concept` → `principle` → `exam_focus` → `formula` → `derivation` → `comparison` → `example` → `summary`。未触发的条件必需模块不进入 `modules`，后续模块的 `order` 连续前移。

### 6.3 模块特有字段

`type = "exam_focus"` 额外字段：

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `items` | FocusItem[] | ✅ | 重点条目列表 |

FocusItem：

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `stars` | int (1-5) | ✅ | ⭐ 数量 |
| `description` | string | ✅ | 考查内容描述 |
| `exam_form` | string | ✅ | 考试形式：选择/填空/计算/简答/证明 |
| `is_error_prone` | bool | 否 | 是否为易错点 |

`type = "formula"` 额外字段：

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `latex` | string | ✅ | LaTeX 表达式 |
| `display_mode` | bool | ✅ | true=`$$`独立公式，false=`$`行内 |
| `symbols` | SymbolDef[] | 否 | 符号定义列表 |
| `condition` | string | 否 | 使用条件 |
| `warning` | string | 否 | 注意事项 |

SymbolDef：

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `symbol` | string | ✅ | 符号，如 `\vec{a}` |
| `meaning` | string | ✅ | 含义，如"向量 a" |

`type = "example"` 额外字段：

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `source_type` | enum | ✅ | `from_ppt` / `from_exam` / `from_textbook` / `ai_generated` |
| `source_detail` | string | 否 | 如"PPT P25" / "2023年期末真题" |
| `question` | string | ✅ | 题目 |
| `solution` | string | ✅ | 解题过程 |
| `answer` | string | ✅ | 最终答案 |
| `method_note` | string | 否 | 方法说明 |

---

## 七、ChapterCheck（章检查）

| 字段 | 类型 | 必填 | 说明 |
|------|------|:--:|------|
| `knowledge_complete` | bool | ✅ | 知识点无遗漏 |
| `formula_complete` | bool | ✅ | 公式无遗漏 |
| `example_complete` | bool | ✅ | 需要例题的考点数量达标；不需要例题的考点视为通过 |
| `source_marked` | bool | ✅ | 🟢🟡⚠ 标注完整 |
| `issues` | string[] | 否 | 发现的问题列表 |

---

## 八、Appendix（附录）

### 8.1 总览

| 字段 | 类型 | 必填 | 来源 | 说明 |
|------|------|:--:|------|------|
| `high_freq_stats` | HighFreqStats | 否* | 真题 | _*无真题则省略_ |
| `formula_index` | FormulaIndex | ✅ | AI（从各考点汇总） | 公式速查表 |
| `error_collection` | ErrorCollection | ✅ | AI（从各考点汇总） | 易错集合 |
| `exam_stats` | ExamStats | 否* | 真题 | _*无真题则省略_ |
| `quick_review` | QuickReview | ✅ | AI | 考前30分钟速记 |

### 8.2 HighFreqStats

| 字段 | 类型 | 说明 |
|------|------|------|
| `items` | FreqItem[] | 有真题频次证据的高频考点列表（仅⭐⭐⭐⭐⭐和⭐⭐⭐⭐） |

FreqItem：

| 字段 | 类型 | 说明 |
|------|------|------|
| `chapter_section` | string | 如 `8.3` |
| `point_name` | string | 考点名称 |
| `stars` | int | ⭐ 数量 |
| `exam_form` | string | 考试形式 |

### 8.3 FormulaIndex

| 字段 | 类型 | 说明 |
|------|------|------|
| `items` | FormulaItem[] | 公式列表 |

FormulaItem：

| 字段 | 类型 | 说明 |
|------|------|------|
| `latex` | string | LaTeX 表达式 |
| `name` | string | 公式名称 |
| `usage` | string | 用途（一句话） |
| `chapter_section` | string | 所属节号 |

### 8.4 ErrorCollection

| 字段 | 类型 | 说明 |
|------|------|------|
| `items` | ErrorItem[] | 易错点列表 |

ErrorItem：

| 字段 | 类型 | 说明 |
|------|------|------|
| `description` | string | 错误描述 |
| `correction` | string | 正确做法 |
| `chapter_section` | string | 所属节号 |

### 8.5 ExamStats

| 字段 | 类型 | 说明 |
|------|------|------|
| `years` | string[] | 真题年份列表 |
| `items` | ExamStatItem[] | 逐题统计 |

ExamStatItem：

| 字段 | 类型 | 说明 |
|------|------|------|
| `year` | string | 年份 |
| `question_number` | string | 题号 |
| `type` | string | 题型 |
| `chapter_section` | string | 对应节号 |
| `point_name` | string | 对应考点 |

### 8.6 QuickReview

| 字段 | 类型 | 说明 |
|------|------|------|
| `top_formulas` | FormulaItem[] | 最核心公式（≤10 个） |
| `top_methods` | string[] | 必会方法（≤10 个） |
| `common_traps` | string[] | 常见陷阱（≤10 个） |
| `mnemonic` | string | 一句话速记口诀 |

---

## 九、来源标注规则

Schema 中每个字段的 `source` 属性遵守：

| source 值 | 含义 | 输出标注 |
|-----------|------|----------|
| `from_material` | 完全来自上传资料 | 🟢 |
| `ai_supplement` | AI 补充 | 🟡 |
| `mixed` | 混合来源 | 逐句标注 🟢🟡 |
| `ai_generated` | AI 生成（仅例题） | ⚠ |

详细标注规则见 `rule/citation-rules.md`。

---

## 十、Schema 使用说明

### 10.1 与模板的关系

- 模板（`template/`）是此 Schema 的**消费者**
- 模板定义"如何将 Schema 数据渲染为 Markdown"
- 生成流程：`资料 → 提取为 Schema 结构 → 填充到模板 → 输出 Markdown`

### 10.2 与导出格式的关系

此 Schema 作为中间数据层：

```
Schema（本文件）
  ├── → Markdown（template/document.md）
  ├── → Word（可选；pandoc 转换 MD → DOCX）
  ├── → PDF（Chromium/LaTeX 渲染 MD → PDF）
  ├── → HTML（未来）
  ├── → Notion（未来）
  └── → Anki/错题本（未来）
```

### 10.3 扩展性

新增导出格式时：
1. 不修改此 Schema
2. 不修改 template/
3. 在导出层新增对应的渲染器
