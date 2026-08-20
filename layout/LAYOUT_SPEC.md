# LAYOUT_SPEC.md — Style-Layout-Renderer Contract

> 本文件定义 `style/` `layout/` `renderer/` 三层之间的数据契约。
> 修改任一层时，必须同步验证本文件中定义的映射关系。

---

## Contract

```
STYLE_GUIDE → 定义视觉参数：颜色、字体、字号、强调语义
LAYOUT_SPEC → 定义页面结构：A4、边距、流式布局、模块间距、分页关系
reference-print.css → 将 Style + Layout 转换为可执行 CSS
KaTeX          → 只负责数学公式排版
build_pdf.py   → 负责 Pandoc 转换、HTTP 资源服务、浏览器打印、PDF 基础验证
```

Renderer 不得修改知识内容、改变公式含义、自行发明新视觉规则。

冲突优先级：内容正确性 > LAYOUT_SPEC > STYLE_GUIDE > Renderer 技术限制。

## Element Mapping

| Element | Style Authority | Layout Contract | Implementation |
|---------|-----------------|-----------------|----------------|
| H1-H4 标题 | `style/STYLE_GUIDE.md` §一、§三 | 层级间距、避免标题孤行 | `renderer/reference-print.css` |
| 正文 | `style/STYLE_GUIDE.md` §十一、§十三 | A4 页边距、段落间距、行距 | `renderer/reference-print.css` |
| 表格 | `style/STYLE_GUIDE.md` §八 | 页面宽度内排布、避免行内断页 | `renderer/reference-print.css` |
| 行内/独立公式 | `style/STYLE_GUIDE.md` §七 | 基线、居中与上下间距 | 本地 KaTeX + `renderer/reference-print.css` |
| 引用块 | `style/STYLE_GUIDE.md` §九 | 缩进与段落间距 | `renderer/reference-print.css` |
| 封面、目录、附录 | `style/STYLE_GUIDE.md` §二、§十二、§十三 | 分页、缩进与层级关系 | `renderer/reference-print.css` |
| 页眉页脚、分页 | `style/STYLE_GUIDE.md` §十三 | 固定位置、每章新页 | `renderer/reference-print.css` + `renderer/build_pdf.py` |
| 来源标记、星级 | `style/STYLE_GUIDE.md` §五、§六 | 随正文流式排布 | `renderer/reference-print.css` |

## Rule

1. Renderer 不得自行决定任何元素的视觉参数。所有参数必须从 style/ 或 layout/ 读取。
2. layout/ 不得定义颜色和字体。这些属于 style/。
3. style/ 不得定义边距、定位、分页。这些属于 layout/。
4. 本文件未单列的布局使用 `renderer/reference-print.css` 的现有默认值，不引用不存在的布局文件。
5. 修改本 Contract 后，必须同步检查 `style/STYLE_GUIDE.md`、`renderer/reference-print.css` 与 `renderer/build_pdf.py` 的一致性。
