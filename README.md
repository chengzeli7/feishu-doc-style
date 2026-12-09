# feishu-doc-style

让 AI 帮你写的飞书文档，真的像认真排过版一样好看。

平时让 AI 直接写飞书周报、复盘、方案或会议纪要，出来的东西十有八九一个味儿：顶上糊一张大封面图、正文里满屏灰色小方框、开头堆两三个重复提醒框，开口就是「综上所述，赋能业务闭环」——发到群里，同事扫一眼就不想往下划了。

这个仓库把一套打磨好的「飞书文档排版习惯」打包成了一个技能（Skill）。**你不需要懂代码，也不用看懂里面的规则文件——直接把链接丢给你的 AI，它自己就能学会。**

## 先看真实效果（可直接在飞书打开）

不用听我吹，直接点开这篇由本技能实际生成、所有人可读的公开样板飞书文档看一眼：

👉 **[点此在线预览真实飞书样板文档：《秋季新品上线复盘与 11 月行动计划》](https://fcnb2p55bbb1.feishu.cn/docx/XBgMdvXivokQmVxPs5ic3Q9LnNe)**

下面两张图是直接从这篇真实飞书文档导出的页面效果（非概念假图）：

![真实飞书样板第 1 页：无封面纯净首屏与 2x 信息图](assets/feishu-real-page-1.png)

![真实飞书样板第 2 页：原生可编辑飞书画板与瘦身对照表](assets/feishu-real-page-2.png)

## 一句话玩通（不会代码也能 30 秒上手）

只要你正在用支持飞书文档和技能（Skill）的 AI 助手（例如 Claude Code、Codex、Cursor、OpenClaw 等），直接复制下面这句话发给它就行：

> 帮我学习并安装这个飞书文档排版技能：https://github.com/chengzeli7/feishu-doc-style
> 以后我让你新建或整理飞书文档时，都按这里面的标准来排版和检查。

装好之后，平时直接像聊天一样使唤它：

- **写新文档**：「把下面这几段零散想法，按 feishu-doc-style 写成一篇给团队看的飞书复盘。」
- **旧文档一键翻新**：「这篇飞书文档太乱了（贴飞书链接），按 feishu-doc-style 帮我重新排一遍，别改掉原来的事实和数字。」
- **整理会议纪要**：「把这段会议记录整理成飞书纪要，结论放最前面，待办按人分清楚。」
- **把密密麻麻的数据变成高清图**：「把这组核心指标和排期，用 feishu-doc-style 做成高清信息图插进文档里。」

> 顺带一提：如果你只是让 AI 读文档、查资料或改一两个错别字，它不会多事把你整篇文档推倒重排。

## 装上以后，文档会变成什么样

- **顶部清爽，不塞丑封面**：去掉喧宾夺主的大横幅和刺眼蓝字编号，点开第一眼就是干干净净的标题和状态。
- **首屏 10 秒看懂重点**：只在开头放一个克制的结论框，不把同一句话拆成两三个框反复说，下面紧跟点了真能跳的页内目录。
- **说人话，去掉「AI 味」和满屏灰框**：自动统一中英文与数字空格、换成「」直角引号，把「值得注意的是 / 赋能抓手 / 希望有帮助」这类套话直接清掉。
- **电脑手机都好读**：表格自动控列宽，不会在手机上挤成竖排面条；重要指标和排期可以做成高清信息图，网页、手机、深色模式和导出 PDF 都一样清晰。
- **发出去前先自己验货**：AI 写完不会直接甩链接，而是会先导图检查一遍首屏、表格和分页，把丑的地方修完再交给你。

---

<details>
<summary>给开发者的命令行安装与仓库说明（普通用户可忽略）</summary>

### 命令行安装

```bash
# 方式一：一行安装
npx skills add chengzeli7/feishu-doc-style

# 方式二：直接 clone 到本地 skills 目录
git clone https://github.com/chengzeli7/feishu-doc-style.git ~/.agents/skills/feishu-doc-style
```

底层写入和导出依赖本机已配置的飞书命令行工具（`lark-cli` 及 `lark-doc` / `lark-drive` 权限）；本仓库专注编排规范与视觉质检层。

### 目录结构

```text
feishu-doc-style/
├── SKILL.md                         # 核心编排流程与红线规则（入口文件）
├── agents/openai.yaml               # Skill 元数据配置
├── references/
│   ├── archetypes.md                # 6 类高频文档骨架（方案/PRD/改动/复盘/手册/周报）
│   ├── feishu-blocks-craft.md       # 飞书 820px 画布、表格列宽、高亮块与画板避坑
│   ├── micro-typography-cjk.md      # 中文盘古之白、标点引号与去 AI 味黑名单
│   ├── audit-checklist.md           # 交付前 12 项自检清单
│   └── approved-examples.md         # 排版密度偏好与常见翻车反例
├── scripts/
│   ├── render_html_png.swift        # macOS 原生 WebKit 2x 信息图渲染（零外部依赖）
│   ├── render_pdf.swift             # macOS 原生 PDFKit 单页视觉复查渲染
│   └── render_review.py             # 跨平台 Python PDF 拼图渲染（依赖 pypdfium2 + Pillow）
└── assets/
    ├── feishu-real-page-1.png       # 公开样板第 1 页真实飞书导出图
    └── feishu-real-page-2.png       # 公开样板第 2 页真实飞书导出图
```

</details>

## 开源协议

MIT License，随便拿去用，也欢迎按自己的习惯随便改。
