# feishu-doc-style

让 AI 帮你写的飞书文档，真的像人认真排过版一样好看。

平时让 AI 直接往飞书里写方案、复盘或者改动说明，出来的东西十有八九都是一个味儿：顶上糊一张大封面图、标题挂着刺眼的亮蓝编号、正文里满屏灰色代码框像狗皮膏药、首屏叠两三个重复提醒框，开口就是「综上所述，显著提升了业务赋能闭环」——发到群里，同事扫一眼就不想往下划了。

这个 Skill 就是我在日常写飞书文档的过程中，一点点踩坑、打磨出来的编排和质检规范。装上之后，AI 写完飞书文档不再是糊弄人的流水账，而是**打开 3 秒看清重点、10 秒能拍板、深色模式也舒服**的阅读体验。

![前后对比示例](assets/before-after-demo.png)

## 它到底帮你改了啥

- **把首屏理清爽**：默认不加丑封面图，也不在开头堆两三个大框车轱辘复读。只留「干净标题 + 一行状态元信息 + 1 个核心结论卡 + 点了真能跳的页内目录」，谁打开都能在 10 秒内抓到重点。
- **干掉满屏行内灰框和「AI 腔」**：正文和表格里禁止乱打反引号灰框（深色模式下真太刺眼了），状态词、UI 文案和概念统一用「」直角引号或克制加粗；同时自动收口源码细节到文末附录，人读主线顺滑很多，也把「值得注意的是 / 赋能抓手 / 希望有帮助」这些套话直接禁掉。
- **按飞书 820px 默认宽度卡死列宽**：自带表格列宽配比，不再把 5 列宽表挤成竖排面条；多条文件名逐行拆开，表头统一浅灰，不整表铺彩虹。
- **关键数字和排期换成 2x 高清信息图**：实测飞书的 HTML 块在导出 PDF 时会变成「不支持导出」的占位符，所以内置了原生渲染脚本，直接把指标看板、甘特排期、门禁检查点渲染成 820px 2x 高清图插进去，网页、手机、深浅模式和 PDF 导出全端一致。复杂架构图则走飞书原生可编辑 SVG 画板。
- **发之前自己先「肉眼验货」**：自带 macOS 原生和跨平台 Python 两套 PDF 渲染脚本，写完不是交差了事，而是先导出预览图自己检查首屏、宽表和分页，把丑的地方修完再交给你。

下面这张指标看板和排期图，就是直接用仓库自带的 `scripts/render_html_png.swift` 渲染出来的效果：

![2x Retina 信息图示例](assets/bento-dashboard-demo.png)

## 怎么安装

这是一个标准的 Agent Skill，主流支持 Skill 规范的工具（Claude Code、Codex、Cursor、OpenClaw 等）都能直接装。

### 方式一：一行命令装（推荐）

```bash
npx skills add chengzeli7/feishu-doc-style
```

### 方式二：直接 clone 到本地 skills 目录

```bash
git clone https://github.com/chengzeli7/feishu-doc-style.git ~/.agents/skills/feishu-doc-style
```

如果你的客户端用的是独立目录（比如 `~/.claude/skills/` 或 `~/.codex/skills/`），直接 clone 或软链过去就行。

> 说明：这个 Skill 负责**内容结构、排版审美和视觉质检**，底层往飞书写入和导出需要你本地已经配好飞书命令行工具（`lark-cli` 及 `lark-doc` / `lark-drive` 权限）。

## 平时怎么用

装好之后不用背什么命令，平时让 AI 写或改飞书文档时，直接像聊天一样说就行：

- 「帮我把这份技术方案按 `feishu-doc-style` 写一篇飞书文档，发到我目录里。」
- 「这篇飞书改动说明太乱了，用 `feishu-doc-style` 帮我整篇重排一下，别漏事实。」
- 「照着这套排期数据，用自带脚本出张 2x 信息图插到飞书方案里。」

顺带一提：如果你只是想读文档、查权限、改一两个错别字，它不会闲着没事把整篇文档推倒重排。

## 仓库里都有啥

```text
feishu-doc-style/
├── SKILL.md                         # 核心编排流程与红线规则（入口文件）
├── agents/
│   └── openai.yaml                  # 供支持 OpenAI Skill 元数据的客户端识别
├── references/
│   ├── archetypes.md                # 6 类常见文档骨架（方案/PRD/改动/复盘/手册/周报）
│   ├── feishu-blocks-craft.md       # 飞书 820px 画布、表格列宽、高亮块与画板防坑
│   ├── micro-typography-cjk.md      # 中文盘古之白、标点引号与去 AI 味黑名单
│   ├── audit-checklist.md           # 交付前 12 项自检清单
│   └── approved-examples.md         # 排版密度偏好与常见翻车反例
├── scripts/
│   ├── render_html_png.swift        # macOS 原生 WebKit 2x 信息图渲染（零外部依赖）
│   ├── render_pdf.swift             # macOS 原生 PDFKit 转单页图，方便视觉复查
│   └── render_review.py             # 跨平台 Python PDF 拼图与单页渲染脚本
└── assets/
    ├── before-after-demo.png        # 排版前后效果对照图
    └── bento-dashboard-demo.png     # 2x 信息图渲染效果示例
```

### 渲染脚本依赖说明

- **macOS 用户**：`render_html_png.swift` 和 `render_pdf.swift` 直接调用系统自带的 WebKit 和 PDFKit，装了 Xcode Command Line Tools 就能直接 `swift scripts/render_html_png.swift input.html out.png 820` 跑，不用装 Playwright 或 Chrome。
- **跨平台用户**：`scripts/render_review.py` 依赖 Python 的 `pypdfium2` 和 `Pillow`，可以把导出的飞书 PDF 切成单页图和 6 合 1 缩略拼图。

## 开源协议

MIT License，随便拿去用，也欢迎按你们团队的习惯自己改。
