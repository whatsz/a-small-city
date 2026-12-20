# ARCHIVE 页面施工规范（LEVEL 3）

> **层级**：LEVEL 3 · 页面专有布局与交互
> **上级**：`../exhibition-experience-v1.1.html`（体验与信息架构）＋ `../global-design-system-v1.0.md`（全局视觉）
> **建筑 data-id**：`people`（DOM 里仍是旧名，标签为 ARCHIVE）
> **状态**：完整版式规范。**2026-12-20 更新**：整馆底板改牛皮纸纹理（600px 平铺）；文字配色加深（正文 0.82 / 次要实色暖墨）；标题 keeping 单独用深陶 `--arch-terra`；文章列表卡标题字号 12px（`--fs-arch-article`）。此前 2026-12-19 更新：删除 INDEX；文章改为一张可拖动列表卡；手工改为与摄影相同的相纸照片卡；跟随光点改为 Estro 式 SVG 变色球。

## 定位与归属

ARCHIVE 是**个人收藏画布**展馆：不以某个城市或地点为主题的精选摄影、文章、手工与个人记录（LEVEL 1 §04A、§05）。不同类型的收藏品以纸本形态混合呈现，访客可自由拖动、重新整理、点击查看。

- **内容主题**：不以地点为主题的个人照片、文章、手工与个人记录。精选且值得长期保存（LEVEL 1 §04A）。
- **边距档位**：归 `--gutter-editorial`（C3 裁决）。版心 `--measure-archive: 1120px`。
- **色温**：`--rbg:#E0BA8A`（牛皮纸兜底色）/ `--rink:#1d1b16` / `--rbody:rgba(29,27,22,.82)`（正文，牛皮纸底上约 6.4:1）/ `--rmute:rgb(88,70,46)`（次要实色暖墨，约 5.0:1，不随纸纹发飘）/ `--accent-room:#7a7468`（静态装饰）/ `--arch-terra:#7A3B2A`（标题 keeping 专用深陶）。
- **整馆底板材质**：真实牛皮纸纹理 `media/arch-kraft-paper.webp`（源自 Wikimedia Commons 无缝贴图 1024×1024，CC BY 2.0），`background-repeat:repeat` + `background-size:600px 600px` 等比平铺，铺满标题区与收藏画布（`.arch-canvas` 透明，纹理自然透出）。`#E0BA8A` 与纹理平均色 (224,186,138) 一致，供加载前/`.foot` 渐变兜底。旧 `--arch-bg:#E9E4D9` 浅沙底与 SVG 颗粒纹理已停用。

## 已确认的设计（不得动）

- **标题与说明**（沿用定稿）：标题 `Things worth keeping.` / `值得留下的。`；说明 `Selected photography, handmade objects and writings — kept here, not in a feed.` / `精选的个人摄影、手工作品与写的文章——存在这里，而非信息流里。`
- **顶部信息区**（`.arch-head`）：标题占满版心（**无 INDEX**）；下方 `.arch-rule` 极细分隔线。
- **工具栏**（`.arch-toolbar`）：画布上方一行，左 `DRAG TO EXPLORE，欢迎拖动，点击看看`、右 `RESET ARRANGEMENT`，两者同色 `--rbody`、字号 `--fs-small`。
- **便签**：文案 `不必按我放的顺序看，随你摆。— T.M.`（`desk_note`/`desk_note_by`，CMS 可编辑），是画布内"可拖动"的唯一文字提示，可拖动但无详情。
- **收藏画布**（`.arch-canvas`）：摄影/文章卡/手工/便签自由错落混排，无网格、无分区、允许少量重叠、有视觉主次。
- **收藏品整体移动**：每件藏品的图片、纸张、文字、图注作为完整单元，一并拖动，不分离。
- **点击行为**：摄影/手工相纸卡 → 详情查看器；文章列表卡 → 查看器内展示选篇列表，点具体某篇才跳公众号全文。

## 首屏构成

1. **顶部信息区**（`.arch-head`）：眉标 → 标题 → 导语。
2. **细分隔线**（`hr.arch-rule`）。
3. **工具栏**（`.arch-toolbar`）：DRAG TO EXPLORE 提示 + RESET ARRANGEMENT。
4. **收藏画布**（`.arch-canvas`）：紧随工具栏，首屏即可见散落藏品。

## 版式序列（`.arch-canvas`）

- **容器**：`position:relative; width:100%; height:clamp(900px,135vh,1220px)`，**透明**（`background:transparent`）——底板牛皮纸纹理从馆级背景透出，画布自身无底色。
- **藏品项**（`.arch-item`）：`position:absolute`，用 `left/top/width/transform:rotate` 散落。坐标写在 `people.json` 每件的 `pos`（`l/t/w/r`），CMS 可编辑。
- **摄影**（`.arch-ph`）：哑光相纸 `var(--arch-paper)` + 纸面微颗粒，三种色差 `.c2/.3`；底部 `.arch-cap` 等宽短图注。**`.arch-ph` 必须 `position:relative`**——`.arch-cap` 是 `position:absolute`，桌面端靠 `.arch-item` 作定位祖先，但手机端 `.arch-item` 改为 `static` 后，若不在此声明 relative，全部 16 个图注会失去参照堆到同一坐标，压在便签输入框下方形成一串 tofu 方块。
- **手工**（`.arch-ph`）：与摄影**相同相纸形式**，复用 `.arch-ph`，6 张真实作品照片（`media/handmade-01.webp` … `06.webp`，来自旧站"手工作品及小画儿"），文字描述后补。
- **文章列表卡**（`.arch-sheet`）：一张打字纸列出全部文章标题（`.arch-sheet-list`，字号 `--fs-arch-article`=12px，牛皮纸上阅读清楚且不抢摄影），点击卡片在查看器里选篇；不逐篇铺在画布上。卡片标题 `h3` 用衬线 1.05em。
- **便签留言板**（`.arch-note`）：`var(--arch-note-bg)`，斜体，顶部标注「留言板 · guestbook」+计数，留言区限高滚动，下方输入框可投稿。**留言跨访客共享**：接 Supabase 外部后端（PostgREST，表 `public.guestbook`，RLS 公开读+匿名插入、无删改防篡改），30s 轮询自动刷新，新留言自动滚入；读取失败显示「留言板暂时连不上」、提交失败显示「留言没有发出去」并恢复输入框。素材来源：底板牛皮纸为 Wikimedia Commons 素材（CC BY 2.0），署名置于馆内合适处。
- **初始版式编辑**：每件藏品 `pos`（l/t/w/r）即初始版式（也是 RESET 目标），CMS 可改；页面加 `?arrange=1` 进入排版模式，RESET 变「COPY LAYOUT · 复制版式」导出当前布局 JSON 回填。
- **材质/专用 token**：`--arch-paper` / `--arch-paper-2/3` / `--arch-sheet` / `--arch-sheet-2` / `--arch-record` / `--arch-note-bg` / `--arch-ink` / `--arch-ink-soft` / `--arch-line` / `--arch-shadow` / `--arch-terra`（标题深陶）/ `--fs-arch-article`（文章标题 12px）/ `--arch-bg`（旧浅沙，已停用保留供回退）定义在 `styles/tokens.css`（唯一允许字面色值处）。

## 交互

- **统一拖动**：所有藏品（照片/文章卡/手工/便签）桌面端 `.arch-item` 可 pointer 拖动。`offsetLeft/Top` 记录原位，位移 >3px 才算拖动，拖动后吞掉紧随的 click；抬起阴影 + 置顶，松手停留新位置、不吸附、不交换。
- **RESET ARRANGEMENT**：工具栏按钮，恢复全部藏品初始位置、大小、角度、层级（用 `base*` data 记录）。
- **Estro 式变色光点**（`.arch-cursor`）：`position:fixed`，SVG `<circle r=6>` + `archBallColor` 8s 循环变色（blue→…→lime），`requestAnimationFrame` 缓动跟随鼠标；悬停藏品 `.hover`、拖动 `.drag` 时放大；仅画布内可拖藏品上显示、桌面端（≥861px）才显示，移动端隐藏。尊重 `prefers-reduced-motion`（停止变色，取 `--accent-action` 静态）。**这是全页唯一更亮的视觉元素**。
- **DRAG TO EXPLORE 提示**：工具栏左侧，文字清晰可见；首次成功拖动后 `.faded` 适度淡出（仍保留）。
- **点击详情**：单击（非拖动）或键盘 Enter/Space → `.arch-viewer`。照片/手工显示大图 + 信息；文章列表卡显示选篇列表 `.arch-pick`，点某篇 `window.open` 跳公众号全文。
- **查看器**（`.arch-viewer`）：顶栏计数器 + CLOSE；舞台大图 `object-fit:contain` + ‹/›；底部标题 / meta / note（文章为选篇列表）/ 跳转链接。`←` `→` 循环切换，`ESC` 或点 `CLOSE` 或点空白关闭；打开时 `body{overflow:hidden}`。
- **键盘接管**：`el._archKey` 只在查看器打开时接管 `←/→/ESC`。
- **返回城市**：底部 `.foot` 的 `back to the city` 按钮。

## 素材现状

- **17 件藏品**（`people.json` 的 `items`）：10 摄影（`media/archive-01.webp` … `archive-10.webp`）+ 1 文章列表卡（含 3 篇真实公众号标题与链接）+ 6 手工照片（`media/handmade-01.webp` … `06.webp`，用户从旧站 12 张中选定 2/3/4/5/6/7）+ 1 便签。
- 年份、标签暂无真实数据，留空（INDEX 已删除，不再显示占位）。
- 手工照片的文字描述由用户后补（当前仅有短图注）。

## 响应式

- **窄屏（≤860px）**：`.arch-canvas` 退为纵向 flex 流，`height:auto`，无颗粒底；藏品 `position:static`、宽度 `min(420px,100%)`、禁用拖动以免干扰滚动；**藏品必须 `touch-action:pan-y`**——基础 `.arch-item` 的 `touch-action:none` 若未重置，手指落在照片卡上会被判定为拖动而吞掉滚动，表现为「滑到第二张就卡住」；**工具栏 `.arch-toolbar` 整条隐藏**（`DRAG TO EXPLORE` 提示与 `RESET ARRANGEMENT` 在移动端无作用，2026-12-20 定）；藏品顺序即 JSON `items` 数组顺序，手机端按此纵向排列；光点隐藏。查看器保持全屏。

## 继承检查（ARCHIVE 用的 token）

| 类别 | 变量 | ARCHIVE 取值 |
|---|---|---|
| 版心 | `--measure-archive` | `1120px` |
| 纸底/墨色 | `--rbg` / `--rink` / `--rbody` / `--rmute` / `--rline` | `#E0BA8A` / `#1d1b16` / `rgba(29,27,22,.82)` / `rgb(88,70,46)` / `rgba(29,27,22,.14)` |
| 强调·装饰 | `--accent-room`（`--raccent`） | `#7a7468`（文章序号、留言板标题等静态装饰） |
| 强调·标题专用 | `--arch-terra` | `#7A3B2A`（仅标题 keeping，不与装饰共用） |
| 强调·交互 | `--accent-action` / `--accent-action-dark` | focus 轮廓、跳转链接、查看器选篇 hover |
| 字号 | `--fs-title-stage` / `--fs-lead-stage` / `--fs-small` / `--fs-micro` / `--fs-arch-article` / `--fs-eyebrow` | 标题 / 导语 / 提示与按钮 / 图注与眉标 / **文章列表卡标题 12px** / 眉标 |
| 材质 | `--arch-*`（见上） | tokens.css |

**纪律**：新增元素只引用上述 token，不新造色值/字号/间距/时长。变色球颜色是用户明确要求的唯一亮点（8s 循环，与 Estro 一致），不视为"新造强调色"。

## 验收

1. **截图对照**：桌面 1440 + 移动 375，核对标题占满、工具栏分行、收藏画布错落、便签位置、变色球。
2. **遮名测试**：遮住"ARCHIVE"名称，访客能否判断这是"一组可自由整理的个人收藏"。
3. **首屏**：标题导语、细线、工具栏、下方即见多件散落藏品。
4. **画布整体**：藏品共同构成一张自由收藏画布，不是等宽网格或分区。
5. **技术回归**：图片 file:// 与 HTTP 均加载；拖动不误弹查看器；文章卡点击显示选篇列表并跳公众号、照片/手工点击开详情、←/→、ESC 关闭且不退馆；RESET 恢复布局（桌面）；移动端工具栏隐藏、藏品按 JSON 数组顺序纵向排列、无横向溢出、可正常滚动；**移动端 16 个 `.arch-cap` 图注须各有独立坐标（不堆叠）、便签输入框下方无 tofu 方块**；无页面报错。
6. **e2e**：按本页真实结构写断言（`.arch-head` / `.arch-toolbar` / `.arch-canvas` / `.arch-item` 三形态 / 文章列表卡 / 手工照片 / 变色球 / 拖动 / 查看器 / 重置），不写跨馆联合选择器。
