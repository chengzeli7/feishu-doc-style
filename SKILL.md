---
name: feishu-doc-style
description: "创建、重写或整体优化飞书在线文档的内容结构、视觉层次、信息图表与中文微排版，达到 Apple / Stripe / Linear 出版级水准。新建飞书技术方案、PRD、开发计划、改动说明、故障复盘、操作手册、周报或评审材料，或用户要求整理、美化、重排飞书文档时使用；作为 lark-doc 的主编排与视觉质检层。纯读取、检索、权限、评论、多维表格数据操作，以及明确要求逐字转存或仅修改个别字句时不触发整篇重排。"
metadata:
  version: 2.1.0
---

# 飞书文档出版级编排（Feishu Doc Style）

把每一篇飞书文档做成**打开 3 秒清晰、10 秒拍板、连读不累、细节一查即得**的在线出版物——不是把文字塞进 Word 表格，而是像 Apple Keynote × Stripe Press × Linear 设计系统那样，用**零多余装饰的干净顶栏 + 首屏单卡聚焦 + 真实页内跳转 + 2x 信息图/可编辑架构图 + 呼吸感正文**编排信息。

融合七大经典标准与飞书实测工程法则：金字塔原则与 SCQA、Amazon 6-Pager、NN/g 夹心蛋糕扫读模型、Edward Tufte 数据墨水比与分层隔离、Matthew Butterick 微排版、W3C CLREQ 与《中文文案排版指北》、Stripe / Google / Diátaxis 文档分型。

## 一、核心约束栈（冲突时严格按序服从）

> **事实准确 > 用户硬约束与指定模板 > 读者任务 > 信息关系 > 视觉与组件样式**

- 绝不篡改事实、数字、时间口径、风险状态或验证边界；不得把「待评审 / 本地通过」润色成「已完成 / 已上线」。
- 风格试验或用户要求保留原稿时新建副本，不在未确认前覆写原稿；选定副本后原地迭代。
- 底层读写严格走 `lark-doc` / `lark-drive` 与 `lark-cli --as user`（新建先跑 `docs +script --command parse` 预检再 `+create`；编辑走最新 revision 局部 `+update`，完整保留原生资源）。

## 二、1000 分六步出版闭环

### 1. 定读者任务与视觉情绪
用一句话锁死「谁打开、带着什么问题来、看完做什么决定」。按原型选骨架（见 [archetypes.md](references/archetypes.md)），短文档（< 600 字）直接精简章节，绝不凑八股。

### 2. 打造「黄金 10 秒」首屏（严禁加封面图、严禁多框叠罗汉）
- **严禁默认加封面图**：所有飞书文档一律保持顶部留白清爽，**严禁主动添加文档封面图**（除非用户当次明确要求配封面）。
- **首屏四件套（克制且完整）**：
  1. 唯一 `<title>`（纯黑干净，不套冗长括号标签）
  2. 1 行灰色元信息（日期 · 范围 · 基线 · 状态）
  3. **仅 1 个极简结论/决策 `<callout>`**（2–4 行直给结论；**严禁首屏堆 2–3 个大框重复说同一件事**）
  4. **真实可点击的「快速跳转」导航行**（建稿后拉取本篇真实 `<h1>` 的 `block_id`，回填为 `https://.../docx/<doc_id>#<block_id>` 锚点链接）

### 3. 视听交替律（打破「表格 + 列表」催眠流水账）
默认画布宽 **820px**，绝不连续堆两张大表或 5 屏纯文字。每 1–2 屏做一次自然视觉切换（详见 [feishu-blocks-craft.md](references/feishu-blocks-craft.md)）：

| 信息形态 | 1000 分最佳表达 | 禁止降级为 60 分的做法 |
| --- | --- | --- |
| 核心指标总览 / 参数红线 / 排期甘特 / 门禁矩阵 | **2x Retina 信息图 `<img>`**（Bento Grid / 水平甘特 / 流水线门禁，兼容网页、移动端、深浅模式与 PDF 导出） | 禁止把 6 组关键数字藏在 300 字散文或 8 行大表格里；禁止用 `<html5-block>` 承载核心内容（飞书 PDF 导出不支持渲染 HTML 块） |
| 系统架构 / 因果链路 / 双轨隔离 / 组织拓扑 | **原生可编辑 `<whiteboard type="svg">`**（或时序/思维导图用 `mermaid`） | 禁止单调白底黑框矩形网格；禁止使用画板不支持的 `clipPath`/`mask`/`pattern` |
| 同组对象横向对照（2–4 列） | **瘦身 `<table>`**（显式 820px `<colgroup>` + `light-gray` 表头 + 每格 ≤ 3 行） | 禁止不写列宽、禁止 5 列以上窄表、禁止往单元格里塞 6 行大段落 |
| 关键不变量 / 验收门槛 / 核心原则 | **极简 `<blockquote>`**（1–2 句，像实体书拉引） | 禁止每个章节都放彩色 `<callout>` 变成调色盘 |
| 真正的高危红线 / 阻塞 / 待拍板 | **语义 `<callout>`**（全文 ≤ 2–3 处，必显式写 `emoji` 防飞书默认黄灯泡 `💡`） | 禁止省略 `emoji`、禁止在 callout 内嵌表格/图片/代码块/分栏 |
| 章节之间呼吸分隔 | **`<hr/>` + 纯黑无蓝号标题**（**默认不写 `seq="auto"`**，避免飞书渲染出廉价亮蓝色大编号 `1.` `2.1`） | 仅正式公文/用户明确要求编号时才用统一编号体系 |

### 4. 中文微排版与「去 AI 味」硬红线
详规见 [micro-typography-cjk.md](references/micro-typography-cjk.md)，6 条不可突破：
1. **正文与表格零行内代码灰框（`<code>` / 反引号）**：飞书行内 `<code>` 在深色模式下满屏胶囊补丁极刺眼。普通字段、PR 号、状态词、按钮、口令一律用普通文本、直角引号「」或克制加粗；只有成段命令/代码/配置放独立 `<pre><code>`。
2. **人读正文去源码化**：主线说清晰业务语义，内部函数名、文件路径与运维命令统一收口到文末「附录：工程定位与运维」。
3. **盘古之白 + 直角引号「」**：中英之间、中文与数字、数字与单位留 1 个半角空格（`%`、`°` 紧跟数字不加空格）；全角中文标点不加前后空格；引语统一直角引号「」（嵌套用『』），绝不混用直引号。
4. **标题过「只看大纲测试」**：纯黑、短小、关键词前置或结论化，层级连续（优先 H1–H2，复杂到 H3），禁用「概述 / 详情 / 其他」空壳标题。
5. **强调稀疏律**：加粗占比 ≤ 15%，不整句加粗、不用下划线（链接外）、不粗斜叠加、不全篇标题刷满 Emoji。
6. **零 AI 腔**：删除「综上所述 / 值得注意的是 / 显著提升 / 赋能抓手 / 希望有帮助」等一切空洞套话。

### 5. 写入、回填真实页内锚点与视觉终审
1. 本地 `lark-cli docs +script --command parse` 通过后 `+create`（不加封面图）；按需配置文档访问权限并回读确认。
2. `docs +fetch --detail with-ids --scope outline` 拿本篇真实 H1 `block_id`，单次 `+update` 回填首屏 `快速跳转` 真实锚点。
3. **强制真实视觉复查**：
   - 上传前目视检查所有生成的 2x 信息图 PNG（查溢出、截断、基线对齐）；
   - 创建后导出所有画板预览图（`whiteboard +export --output-type preview`）并导出整篇 PDF（`drive +export --file-extension pdf`），用 [render_pdf.swift](scripts/render_pdf.swift) 或 [render_review.py](scripts/render_review.py) 渲染单页图，按 [audit-checklist.md](references/audit-checklist.md) 逐项抽检首屏、最宽表、画板与分页，修完所有看见的问题再交付。

## 三、按需参考手册与内置脚本

- 选骨架与原型 → [references/archetypes.md](references/archetypes.md)
- 820px 原生块、信息图设计与防坑 → [references/feishu-blocks-craft.md](references/feishu-blocks-craft.md)
- 中文微排版与去 AI 味黑名单 → [references/micro-typography-cjk.md](references/micro-typography-cjk.md)
- 交付前 12 项终审清单 → [references/audit-checklist.md](references/audit-checklist.md)
- 排版密度偏好与视觉正反例 → [references/approved-examples.md](references/approved-examples.md)
- 内置工具：`scripts/render_html_png.swift`（macOS 原生 WebKit 2x 信息图渲染）、`scripts/render_pdf.swift`（macOS 原生 PDFKit 视觉复查渲染）、`scripts/render_review.py`（跨平台 Python PDF 拼图渲染）
