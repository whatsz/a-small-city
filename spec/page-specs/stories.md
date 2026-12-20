# STORIES 页面施工规范（LEVEL 3）

> **层级**：LEVEL 3 · 页面专有布局与交互
> **上级**：`../exhibition-experience-v1.1.html`（体验与信息架构）＋ `../global-design-system-v1.0.md`（全局视觉）
> **建筑 data-id**：`film`（DOM 里仍是旧名，标签为 STORIES）
> **状态**：**完整版式规范**（2026-12-20 补齐）。与 `docs/SPEC-six-rooms.md` §3「02 STORIES」的关系：那份文件定方向，本文件定当前实现的版式、交互与验收；其中「bvid 为空、展示后台提示」的描述已过时，现行规则见下文「视频接入」。

## 定位与归属

STORIES 是**放映厅**，不是一篇介绍电影的文章。访客 entering 后的主观感受必须是「我正在观看一部电影」，不是「我正在阅读一篇有视频的文章」（SPEC §2 遮名测试）。

- **内容主题**：个人影像《在这里生活》——接地气的城市生活记录，非精致编辑出版物。
- **版心**：无版心宽度限制。`.room[data-id="film"]` 清零 `padding`，`.inner` 为 `width:100%;margin:0;padding:0`； cinema 区占满视口，说明区才收到 `max-width:780px`。
- **色温**：`--rbg:#161613` / `--rink:#efe9da` / `--rbody:rgba(239,233,218,.68)` / `--rmute:rgba(239,233,218,.40)` / `--rline:rgba(239,233,218,.15)` / `--raccent:#d5a35e`（深底馆交互反馈用 `--accent-action-dark`）。
- **独立视觉主题**：全站唯一深色馆，GDS §0 优先级 5 明确保留，不强行统一为暖米白。

## 已确认的设计（不得动）

- **三步观展**：① 进馆即 2.5D 展厅（左墙导演黑白个人照、右墙剧照展品）→ ② 点击右墙剧照，约 600ms 推近为博物馆作品标签视图 → ③ 点击奶油色小按钮才创建静音 iframe，离馆即清除。
- **先展品后说明**：首屏是真实展厅场景，不是宣言式介绍；创作手记与背景在放映区之后。
- **底图原样使用**：`media/room.jpg`（桌面 16:9）与 `media/room-mobile.jpg`（移动 9:16）是用户实拍展厅底图，所有光影质感都在图里——不重绘、不调色、不加滤镜。
- **默认静音**：iframe 带 `muted=1`，不自动出声。
- **后台状态不外泄**：未填 BV 号时不渲染播放按钮、不展示「BV 号待填入」一类后台提示。

## 首屏构成（1440×900）

1. **展厅底图**：`.stage` 固定 16:9、`width:max(100vw,177.78vh)`，双向覆盖视口，`object-fit:cover`；主视觉距顶 0px。
2. **右墙剧照槽位** `.slot--video`：相对 16:9 底图 `left:71.0%;top:34.13%;width:17.33%;height:18.99%`，是首屏焦点（SPEC §3 实测首屏视觉 49px，方向正确）。
3. **左墙导演照片槽位** `.slot--photo`：`left:16.27%;top:36.37%;width:6.74%;height:14.32%`，为次视觉；两槽竖向中心同在约 43.6%，同一水平线。
4. **角标** `.cinema-stub`（左上馆号/馆名）与**底部提示** `.cinema-meta`（片名 + TAP THE EXHIBIT）；返回条沿用六馆共用 `.foot`，颜色提亮保证暗场可读。

槽位坐标用 PIL 对底图 2047×1152 逐行/列扫描量出画布内缘与描边暗线后确定；取「整块画布 + 内缩 1~2px 进描边」以盖住奶白画布边。**改底图必须重新量测，不得凭目测改百分比。**

## 版式序列

| 顺序 | 区块 | 作用 |
|---|---|---|
| ① | `.cinema-screen > .stage` | 全视口 2.5D 展厅，两个可点击展品槽位 |
| ② | `.cinema-zoom` | 走近态：`.zoom-art` 画面 + `.zoom-label` 作品标签（片名/信息/播放按钮/返回提示） |
| ③ | `.cinema-player` | 放映态：占满观看区的静音 iframe + CLOSE |
| ④ | `.cinema-credits` | 创作手记：标题 `.cine-lede` 导语 + `.credits-roll` 正文 + `.cine-crew` 名单 |
| ⑤ | `.cinema-wall > .cine-frame` | 创作说明墙：剧照 + 标题 + 正文，按 `blocks` 中非 video 项逐块生成 |
| ⑥ | `.foot` | 返回城市 |

说明区与走近态之间用 `.cinema-credits::before` 的 16vh 向下收光过渡带衔接（黑 → 背景色），避免黑幕到文字区的生硬空白。

## 媒介与节奏

- **底图**：桌面 `room.jpg` / 移动 `room-mobile.jpg`；`.stage .bg-desktop` 与 `.stage .bg-mobile` 同级，用 `display` 切换，保证覆盖 `.stage .bg` 的 `display:block`。
- **展品**：左墙 `media/living-here-portrait-photo.webp`（黑白导演照）；右墙 `media/living-here-still-01.webp`（深夜远眺麦当劳剧照）。走近态复用同一张剧照，不换图、不裁切。
- **铭牌**：`.gallery-plaque` 置于槽位下方 8px，无框无阴影；右槽 hover 显示 `.gallery-play`，左槽 hover 显示 `.gallery-cam`。
- **视频接入**：`content/rooms/film.json` 的 `video.platform=bilibili` 且 `video.bvid` 匹配 `/^BV[0-9A-Za-z]{10}$/` 时才渲染播放按钮；当前值 `BV1mSC2zqELn`。`video.poster` 非空才渲染右墙视频槽位（该字段已不挂墙，仅作开关保留读取）。
- **节奏**：先场景（满屏），再单件作品（走近），再影像（放映），最后才是文字（手记/说明/名单）。不得把说明文字提到放映区之前。

## 交互

- **滚动穿透**：`.stage` 是 `fixed` 且覆盖视口，必须 `pointer-events:none`，否则滚轮/触摸落在它上面时滚动链走「视口→文档」而不走 `.inner`，进馆后怎么滑都不动；只有 `.slot` 单独恢复 `pointer-events:auto`。
- **槽位 hover / focus**：`.slot` 整体 `scale(1.05)`（画框描边、内容、投影一起前突），`box-shadow` 加深；`focus-visible` 另给 1px 白色轮廓。槽位与内容不得用 `opacity` 弱化外缘（用户规则）。
- **左槽点击**：`data-goto-room="writing"` 跳 PROFILE 馆。
- **右槽点击**：`data-film-focus` → `zoomFilm()`，加 `.is-zoomed`，用 FLIP 把墙上剧照推到屏幕中央；`.cinema-meta` 在走近态隐藏。
- **走近态返回**：点 `.cinema-zoom` 空白区移除 `.is-zoomed`；键盘 ESC 先退放映、再退走近，最后才退馆。
- **播放**：`data-film-play` 才创建 iframe（播放器初始为 `hidden`），加 `.is-playing` 隐藏展厅/走近/角标/提示；移动端额外建 `.player-veil` 纯黑遮罩，盖住 iframe 初始化时约 0.9s 的封面闪现，iframe load 后 1.05s 开始淡出、1.5s 移除。
- **关闭放映**：`data-film-close` 走 `stopFilm(room, true)`——移除 iframe 与黑幕、清定时器、回到走近态（`keepZoom=true`），不是直接退馆。
- **离馆**：`stopFilm(room, false)` 彻底复位，`.cinema-player iframe` 必须归零。
- **移动端（≤700px）**：`.stage` 改竖版 9:16（`width:max(100vw,100svh×1532/2704)`），左照片槽隐藏，视频槽移到 `left:26.0%;top:43.6%;width:51.3%;height:15.7%`；触屏无 hover，`.gallery-play` 常显 `opacity:.8`；底部重复提示 `.cine-hint` 隐藏；走近态改上下排（作品在上、题签在下），`.zoom-hint .hint-kb` 隐藏。

## 字体与排版纪律

- **等宽正文是全站唯一有意例外**：`.cine-lede`、`.cine-paras p`、`.credits-roll p` 显式声明 `var(--font-mono)`。理由：暗场可读性 + 胶片说明/字幕语感；不得在「统一正文字体」时被改成衬线。
- **导语斜体、正文正常，字号相等**：`.cine-lede` 为 `italic`，正文为正常体，两者同为 `--fs-body-stories`；层级靠斜体/正常区分，不靠字号（暗场中字号差异不够明显）。
- **等宽成段文字必须显式给行高** 1.65 / 1.85（GDS §4 规则），不能依赖 `normal`。
- 标题类 `.zoom-label h1` / `.cinema-credits h2` / `.cine-frame-note h2` 用 `var(--font-serif)`，字重 400；中文与说明文字显式声明 `var(--font-serif-cn)`。

## 继承检查（STORIES 用的 token）

| 类别 | 变量 | STORIES 取值 / 用途 |
|---|---|---|
| 版心 | 无 `--measure-*` | cinema 区 100% 宽，说明区 `max-width:780px` |
| 馆色 | `--rbg` / `--rink` / `--rbody` / `--rmute` / `--rline` | 深底四档，见「定位与归属」 |
| 强调·静态 | `--accent-room`（`--raccent`） | `#d5a35e`，标题 `em` 等静态装饰 |
| 强调·交互 | `--accent-action-dark` | 深底馆交互反馈；不得用浅底馆的 `--accent-action` |
| 字号 | `--fs-title-zoom` / `--fs-title-stories` / `--fs-title-framenote` / `--fs-body-stories` / `--fs-eyebrow` / `--fs-micro` / `--fs-plaque` | 走近 H1 / 手记标题 / 帧说明 / 导语与正文 / 标注 / 细注 / 铭牌 |
| 字体 | `--font-serif` / `--font-serif-cn` / `--font-mono` | 标题 / 中文说明 / 等宽正文与标注 |
| 动效 | `--dur-250` / `--dur-350` / `--dur-450` / `--dur-550` / `--dur-600` / `--dur-850`＋`--ease` | 按钮、播放键、黑幕、槽位、走近、进场；进度类才用 `linear` |

**纪律**：新增元素只引用上述 token，不新造色值/字号/时长。存量规则里仍有少量字面值（如 `.zoom-play` 的奶油色），属未迁移历史代码，不作为新增依据。

## 验收

1. **截图对照**：桌面 1440×900 + 移动 375×812，对照 07A STORIES 参考图；首屏看到的是展厅场景与墙上展品，不是大段文字。
2. **遮名测试**：遮住「STORIES」名称，访客应判断为「一间正在放映个人影像的展厅」，而非「带视频的文章页」。
3. **三步流程**：进馆无 iframe → 点右槽进走近态且不裁切 → 点播放创建 `bvid` + `muted=1` 的 iframe → CLOSE 回走近态 → 离馆 iframe 归零。
4. **首屏与横向**：`.stage` 16:9 双向覆盖、真实底图加载、剧照在首屏内、无横向溢出；移动端切换竖版底图且播放键可见。
5. **字体**：`.cine-lede` / `.cine-paras p` / `.credits-roll p` 实测为 `var(--font-mono)`，导语斜体、正文正常、字号相等。
6. **e2e**：按本页真实结构断言（`.cinema-stub` / 双底图 / 两槽位 / 三步切换 / `.cine-frame` / `.cine-crew` / 离馆清理），**禁止**写跨馆联合选择器。运行前先起 `python3 -m http.server 8901`，再 `node .checks/e2e-fullsite.js`。

## 已确认决策与修复记录（保留历史依据）

- **2026-12-16 正文等宽钉死**：`.cine-lede` / `.cine-paras p` / `.credits-roll p` 显式声明 `var(--font-mono)`，防止后续统一字体时误改。
- **2026-12-16 导语层级**：导语斜体、正文正常、字号相等，见上。
- **滚动穿透修复**：`.stage{pointer-events:none}`、`.stage .slot{pointer-events:auto}`；原因与后果见「交互」第一条，不得回退。
- **双底图切换**：桌面 `room.jpg` / 移动 `room-mobile.jpg`，槽位百分比相对各自底图，坐标不漂移。
- **槽位盖白边**：右槽左/上各延 2px 进描边，消除渲染后 1~2px 奶白画布边；`::after` 渐隐已关闭，避免压暗内容外缘。
- **幕布式衔接**：`.cinema-credits::before` 向下收光过渡带，标题从渐变里浮现。
- **移动端黑幕**：`.player-veil` 只在移动端播放路径创建，桌面端不建、行为不变。
- **BV 号现状**：SPEC §3 中「bvid 为空」是旧记录；当前 `film.json` 已填 `BV1mSC2zqELn`，播放按钮正常显示。空 BV 号时只隐藏按钮，不向访客显示后台提示。
