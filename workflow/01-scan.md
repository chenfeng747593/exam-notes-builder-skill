# 01-scan — 资料扫描

---

## Purpose

统一接收用户上传的所有课程资料，建立结构化资料清单和章节索引。
此阶段**只读**——不提取知识、不生成内容。

---

## Input

| 输入类型 | 格式 | 说明 |
|----------|------|------|
| 老师课件 | PDF（文本/图片型） | 课堂教学幻灯片 |
| 教材 | PDF | 课程指定教材 |
| 真题 | PDF / 图片 | 历年期末考试试卷 |
| 作业 | PDF / 图片 / 文字 | 课堂布置的作业 |
| 实验指导书 | PDF | 实验课配套材料 |
| 课堂笔记 | 文字 / 图片 | 学生笔记 |
| 老师划重点 | 文字 / 图片 | 复习课标注或口述记录 |

---

## Output

| 产物 | 格式 | 说明 |
|------|------|------|
| 资料清单 | `source_inventory` | 每个文件的类型、页数、可提取性评估 |
| 章节索引 | `chapter_index` | 章号、节号、页码范围、来源文件 |
| 缓存文件 | `.cache/{课程名}/scan-index.md` | 人类可读的扫描结果摘要 |

### 章节索引结构

```
chapter_index:
  - number: 8
    title: "向量代数与空间解析几何"
    source: "第8章PPT (8-1 至 8-6)"
    page_range: [1, 82]
    sections:
      - number: "8.1"
        title: "向量及其线性运算"
        page_range: [1, 15]
        estimated_points: 2
      - number: "8.2"
        title: "数量积与向量积"
        page_range: [16, 30]
        estimated_points: 2
```

### 资料清单结构

```
source_inventory:
  - file: "第8章 PPT.pdf"
    type: "ppt"
    pages: 82
    extractable_text: false        # 图片型PPT → 需OCR
    contains_images: true
    contains_formulas: true
    contains_tables: true
    priority: "P1"                  # 来自 source-priority.md
  - file: "2023期末真题.pdf"
    type: "exam"
    pages: 8
    extractable_text: true
    priority: "P4"
```

---

## Dependencies

| 模块 | 用途 |
|------|------|
| `rule/source-priority.md` | 判定每份资料的优先级（P0-P7） |
| `rule/image-rules.md` | 判定图片类型、触发 OCR 条件 |
| `schema/content-schema.md` | 初始化 Document 对象、填充 Meta 字段 |

---

## Procedure

### Step 1: 文件收集

遍历用户提供的所有文件。对每个文件：

1. 识别格式（PDF / DOCX / 图片 / 纯文本）
2. 判定资料类型（PPT / 教材 / 真题 / 作业 / 笔记 / 其他）
3. 尝试用 PyMuPDF 提取文本

### Step 2: 可提取性评估

对每个文件输出评估结果：

| 评估结果 | 含义 | 后续处理 |
|----------|------|----------|
| `text_rich` | 文本可直接提取 | 直接进入 02-extract |
| `image_heavy` | 主要为图片，文本不可提取 | 触发 OCR 流程（rule/image-rules.md） |
| `mixed` | 部分文本 + 部分图片 | 文本直接提取 + 图片 OCR |

### Step 3: 来源优先级标注

按 `rule/source-priority.md` 给每份资料标注优先级。多份资料涉及同一章节时，记录优先级顺序供后续冲突裁决使用。

### Step 4: 章节边界识别

扫描所有资料，识别章节边界：

1. 从 PDF 书签/目录提取（如有）
2. 从文本中的章标题模式匹配（如"第八章""第8章""Chapter 8"）
3. 从 PPT 文件名推断（如"第8章.pptx"）
4. 无法自动识别时，标注 `[章节边界需人工确认]`

### Step 5: 节边界识别

在每章范围内，识别节边界：

1. 从 PDF 书签提取子节点
2. 从文本中匹配节号模式（如 `8.1` `8.2`）
3. 估计每节的知识点密度（页数 / 平均密度）

### Step 6: 建立章节索引

汇总 Step 4-5 的结果，建立 `chapter_index`。对边界不清晰的章节，标注不确定性供 `02-extract` 阶段注意。

### Step 7: 写入缓存

将扫描结果写入 `.cache/{课程名}/scan-index.md`。后续同一课程再次构建时，检查缓存是否有效（文件未修改、页数未变），有效则跳过扫描。

### Step 8: Fast Outline Scan（PPT 型 PDF 专用）

**触发条件**：资料同时满足 `image_heavy` + `slide_like`（PPT 型）时执行。非 PPT 型或 text_rich 资料跳过本步骤。

**目的**：在完整 OCR 之前，利用 PPT 前几页通常包含目录/提纲的结构特征，提前获得本章知识块清单，帮助 `02-extract` 规划考点边界。

**步骤**：

1. 对每个 image_heavy PPT PDF，使用 `extractor/extract_image_pdf.py` 的能力（或等效 OCR 逻辑）快速提取**前 3 页**文本。
2. 将前 3 页 OCR 文本交给模型判断是否存在以下结构：
   - 目录（Table of Contents）
   - 本章内容 / 学习目标列表
   - 知识点列表 / 章节提纲（section index）
   - 明显的列表型结构（如 "一 > XXX\n二 > XXX"）
3. 模型只做「是否存在明显目录结构」的二元判断，不做知识抽取。

**输出**：

若存在明显结构 → 生成临时提纲：

```markdown
## Provisional Chapter Outline（第{N}章）

> ⚠ 该提纲仅用于后续提取规划，不是最终知识结构。完整资料提取后允许修正。

- 知识点1
- 知识点2
- ...
```

若未发现 → 输出：

```markdown
> 未发现可用的前置章节提纲。第{N}章将按完整 OCR 提取后确定考点结构。
```

**约束**：

- 不要假定第 1 页一定是封面、第 2 页一定是目录。前 3 页中任意页都可能包含目录。
- 不要强制推断考点——如果没有明显列表结构，坦然标注「未发现」。
- Provisional Chapter Outline 是 **workflow 中间信息**，不写入 `schema/content-schema.md`。
- 如果 3 页内未发现提纲，不继续扩大扫描范围。

---

## Exit Criteria

- [ ] 所有文件均已识别类型并标注优先级
- [ ] 所有资料的可提取性已评估
- [ ] 章节索引覆盖所有章和节
- [ ] 边界不清晰的章节已标注不确定性
- [ ] 缓存文件已写入
- [ ] image_heavy + slide_like 资料已执行 Fast Outline Scan（适用时）
- [ ] Document 对象的 Meta 字段已初始化（title / course_name / date / source_description）

---

## Failure

| 失败场景 | 处理 |
|----------|------|
| 文件格式不支持（如加密 PDF） | 标注 `[无法读取]`，请求用户提供其他格式 |
| 所有资料均为图片且 OCR 不可用 | 标注 `[需OCR工具]`，降级为人工辅助模式 |
| 章节边界完全无法识别 | 标注 `[需人工提供章节目录]`，暂停扫描 |
| 资料数量为 0 | 终止流水线，提示用户上传资料 |

---

## Retry

- 切换 OCR 工具后重新扫描图片型文件
- 用户补充缺失资料后重新运行本阶段
- 缓存有效则跳过，直接使用缓存结果

---

## Cache Strategy

### 缓存位置

```
.cache/{课程名}/
├── scan-index.md          # 章节索引（Markdown）
├── source-inventory.md    # 资料清单
└── .hash                  # 文件哈希（用于检测变更）
```

### 缓存有效性判定

当用户再次构建同一课程时：

1. 检查 `.cache/{课程名}/` 是否存在
2. 对比各源文件的哈希值（`.hash` 中记录）
3. 全部匹配 → 缓存有效，跳过 01-scan，直接进入 02-extract
4. 部分变更 → 仅重新扫描变更的文件，更新章节索引中受影响的部分
5. 缓存不存在或全部过期 → 完整运行 01-scan

### 缓存文件格式

`scan-index.md` 为人类可读的 Markdown，方便调试：

```markdown
# Scan Index: {课程名}
- Scanned: 2026-07-10
- Source files: 5
- Chapters: 5
- Sections: 24
- Estimated exam points: 31

## Chapter 8: 向量代数与空间解析几何
- Source: 第8章PPT (82 pages, image_heavy)
- Sections: 8.1 ~ 8.6 (6 sections, est. 8 points)
```

---

## Next Stage

`02-extract` — 基于章节索引和结构化资料，逐章抽取知识点。
