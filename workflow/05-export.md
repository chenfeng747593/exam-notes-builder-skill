# 05-export — 格式导出

---

## Purpose

将 04-review 审查通过的 Markdown 讲义导出为 PDF 和可选的 DOCX。
PDF 必须通过固定渲染器生成。此阶段**不修改 Markdown 内容**。

---

## Input

| 输入 | 来源 | 说明 |
|------|------|------|
| 审查通过的 Markdown 讲义 | `04-review` Output | Preflight 通过、无重复内容 |
| Review Report | `04-review` Output | 确认结果满足 `check/scorecard.md` 的放行条件 |

---

## Output

| 产物 | 格式 | 必须 |
|------|------|:--:|
| `{课程名}_考点大全.md` | Markdown | ✅ 主格式 |
| `{课程名}_考点大全.pdf` | PDF | ✅ 必须（由 build_pdf.py 生成） |
| `{课程名}_考点大全.docx` | DOCX | 可选 |

---

## Dependencies

| 模块 | 用途 |
|------|------|
| `rule/output-rules.md` | 文件命名规范、格式选择、分卷策略 |
| `renderer/RENDER_PIPELINE.md` | 固定 PDF 渲染链与实现归属 |
| `style/STYLE_GUIDE.md` §13 | PDF 视觉参数（页边距、字体、色彩、页眉页脚） |
| `check/scorecard.md` | 确认 Review Report 可放行 |

---

## Procedure

### Step 1: Markdown 定稿

Markdown 是主格式，直接保存为最终文件。

| 属性 | 值 |
|------|-----|
| 文件名 | `{课程名}_考点大全.md` |
| 编码 | UTF-8 |
| 换行符 | LF（`\n`） |

如果是多文件（分章输出），此步骤产出一个总索引文件 + N 个章文件。总索引文件包含封面和目录，通过 Markdown 链接引用各章文件。

---

### Step 2: PDF 生成

唯一默认命令（从项目根目录执行，支持从外部目录调用）：

```powershell
python renderer/build_pdf.py "路径/{课程名}_考点大全.md" "路径/{课程名}_考点大全.pdf"
```

渲染链（由 build_pdf.py 自动执行）：

```
Markdown → Preflight → Pandoc HTML5 → 本地 KaTeX → reference-print.css → HTTP 服务 → Edge Headless → Chrome 回退 → PDF 验证
```

强制规则：

1. PDF 必须通过 `renderer/build_pdf.py` 生成
2. DOCX 不得作为 PDF 的中间格式
3. CDN 不得作为正式渲染依赖
4. 已有手写目录时不添加自动 TOC
5. build_pdf.py 非零退出 → Export 失败
6. 公式冒烟测试未通过 → 不得正式交付
7. 不得调用未知 Markdown 转 PDF 插件
8. HTML 为构建中间产物（`--keep-html` 保留，默认清理）

#### PDF 质量检查

- [ ] build_pdf.py 退出码为 0
- [ ] PDF 页数 > 0
- [ ] 公式冒烟测试通过
- [ ] DOM 中无 `katex-error`，无残留 `$$`
- [ ] 中文正常、表格正常、单套目录
- [ ] PDF 目标 ≤5MB；特殊情况下允许 ≤10MB，超过 10MB 不得交付

---

### Step 3: DOCX 生成（可选）

使用 Pandoc 将 Markdown 转为 DOCX：

```bash
pandoc "{课程名}_考点大全.md" \
  -o "{课程名}_考点大全.docx" \
  --from=markdown \
  --to=docx
```

| 属性 | 值 |
|------|-----|
| 文件名 | `{课程名}_考点大全.docx` |
| 公式处理 | 转为 DOCX 内嵌公式（OMML 格式） |
| 表格 | 保留 Markdown 表格结构 |
| 字体 | 宋体（正文）/ 黑体（标题） |

**限制**：DOCX 中 LaTeX 公式渲染取决于 pandoc 版本和 Word 的 OMML 支持。部分复杂公式（行列式、cases 环境）可能显示异常。建议以 PDF 为主要交付格式。

---

### Step 4: 产物汇总

生成完成后，汇总所有产物及元信息：

```markdown
## Export Summary

| 格式 | 文件名 | 大小 | 状态 |
|------|--------|:--:|:--:|
| Markdown | {课程名}_考点大全.md | {N}KB | ✅ |
| PDF | {课程名}_考点大全.pdf | {N}KB | ✅ |
| DOCX | {课程名}_考点大全.docx | {N}KB | ✅ / ⚠ [跳过的原因] |
```

---

## File Naming

| 规则 | 说明 |
|------|------|
| 课程名 | 中文全称，不含缩写、日期、版本号 |
| 格式 | `{课程名}_考点大全.{ext}` |
| 多文件 | `{课程名}_第{N}章_{章节名称}.md` |
| 总索引 | `{课程名}_考点大全.md`（含目录和链接） |

详见 `rule/output-rules.md` §1.2。

---

## Exit Criteria

- [ ] MD 文件已保存（UTF-8, LF）
- [ ] PDF 已生成且通过质量检查
- [ ] 用户要求 DOCX 时已生成；未要求时明确记为可选项跳过
- [ ] 产物汇总已输出
- [ ] 文件命名符合规范
- [ ] 所有产物位于同一目录

---

## Failure

| 失败场景 | 处理 |
|----------|------|
| PDF 编译超时（>5min） | 检查固定 Renderer 的 Pandoc、本地 KaTeX、HTTP 服务与 Edge/Chrome 回退日志后重试 |
| DOCX 公式全部丢失 | 标注警告，以 PDF 为主要交付格式 |
| PDF 文件 >5MB 且 ≤10MB | 优化图片和内嵌资源；必要时作为特殊上限交付并在汇总中说明 |
| PDF 文件 >10MB | 优化后重新生成，未降至上限内不得交付 |
| Edge 与 Chrome 均不可用 | 导出失败，报告浏览器依赖缺失；不切换到未定义的渲染管线 |

---

## Retry

- 修复固定 Renderer 报告的失败项后重新导出
- 用户手动安装缺失字体后重试
- 不修改 Markdown 内容——导出阶段不回溯上游

---

## Deliver

产物交付用户。流水线结束。
