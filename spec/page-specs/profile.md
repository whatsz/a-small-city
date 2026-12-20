# PROFILE 页面施工规范（LEVEL 3）

> **层级**：LEVEL 3 · 页面专有布局与交互
> **上级**：`../exhibition-experience-v1.1.html`（体验与信息架构）＋ `../global-design-system-v1.0.md`（全局视觉）
> **建筑 data-id**：`writing`（DOM 里仍是旧名，标签为 PROFILE）
> **状态**：**完整版式规范**（2026-12-20 补齐）。与 `../SPEC-six-rooms.md` §3「06 PROFILE」的关系：那份文件定「取消文学化宣言、直接进入两层分档」的方向，本文件定当前实现的版式、交互与验收。`profile-maintenance.md` 管字段怎么改、`../archive/profile-copy-draft.md` 是历史文案草稿，两者都不替代本规范。

## 定位与归属

PROFILE 是**编辑出版物式的人物档案**。访客的主观感受必须是「我正在认识这个人」，不是「我在读一篇自媒体文章」（SPEC §2 遮名测试）。

- **内容主题**：姓名/定位、两三句话简介、个人照片、职业经历、工作方式、开放的合作方向、可操作的联系方式。
- **版心**：`--measure-profile: 1120px`；桌面左右留白 `--gutter-editorial`（C3 裁决，实测 160px）。
- **色温**：`--rbg:#f5f1e8` / `--rink:#1e1b14` / `--rbody:rgba(30,27,20,.76)` / `--rmute:rgba(30,27,20,.48)` / `--rline:rgba(30,27,20,.16)` / `--accent-room:#a67c3d`（静态装饰）。
- **字体分工**：PROFILE 是全站「标题 Cormorant / 正文 Noto Serif SC」分工的验证页，落地规则见 GDS §2.3「分工纪律」。

## 首屏构成（1440×900）

1. **顶栏** `.pf-topbar`：左 `A SMALL CITY ——— PROFILE`，右 `TANG MING ☰`（汉堡菜单）。
2. **01 引言双栏** `.pf-intro`：左栏眉标 `01 / INTRODUCTION` + 大标题 + 短横线 + 中文引言；右栏人物肖像 `.pf-portrait`。
3. 肖像与文字**顶底锁死**，主要视觉（肖像）在首屏上方，无宣言式开场、无占位媒体框。

顶栏与双栏之间是唯一可展开的导航层；默认收起，不占首屏。

## 版式序列

| 顺序 | 区块 | 结构 |
|---|---|---|
| 0 | `.pf-topbar` / `.pf-nav` | 顶栏 + 从顶栏下拉的馆导航（列出其余五馆，按编号排序） |
| 1 | `.pf-intro` | 左文右像双栏，`grid-template-columns:minmax(0,.52fr) minmax(0,.48fr)`，`align-items:stretch` |
| 2 | `.pf-approach` | 章节头 + 动态 N 栏工作方式，栏间竖线分隔、不画栏顶横线 |
| 3 | `.pf-background` | 章节头 + 横向贝塞尔曲线时间轴；窄屏切纵向 |
| 4 | `.pf-cta` | 左 `Currently open to` 标题，右三个链接（竖线分隔） |
| 5 | `.foot` | 返回城市 |

三个主区块之间是通栏细线 `.pf-rule`；区块内留白按参考图逐段对应，不靠卡片或色块切分。

## 媒介与节奏

- **肖像**：`media/profile-portrait.webp`，`object-fit:cover` + `object-position`（CMS 可调，默认 `center top`），`aspect-ratio` 由 JSON 的 `portrait.aspect_ratio` 给（当前 `944/1226`）。图片 `height:100%` 填满右栏高度：文字列变长时不会在照片下方留缝。
- **工作方式**：`approach.items` 数组驱动，`repeat(auto-fit,minmax(240px,1fr))` 自动分列；3 条=三栏，4 条=四栏，5 条=3+2 居中，2 条=两栏。最后一行不满时 `justify-content:center` 兜底。
- **时间轴**：`background.milestones` 按 `order` 排序；SVG viewBox `0 0 1080 440`，节点横坐标均匀分布（`padX=150`），纵向在 `midY=222` 上下交替 `amp=34`，卡片高 150，文字卡交替上下、起点贴节点；曲线为三次贝塞尔，两端水平延伸到画面外（参考图：曲线穿出画面、端部平缓）。`special:true` 的节点填实。
- **窄屏时间轴**：`<860px` 隐藏 SVG，改用同一数据源的 `.pf-tl-vertical`（菱形节点 + 竖线）。
- **节奏**：先认识人（肖像/简介）→ 再看怎么做事（工作方式）→ 再看走过哪里（时间轴）→ 最后给合作入口。不得在工作方式之前插入长篇自述。

## 字段映射（`content/rooms/writing.json`）

| 区块 | 字段 | 渲染位置 / 注意 |
|---|---|---|
| 顶栏 | `site_name` / `label` / `owner_name` | `.pf-topbar-site` / `.pf-topbar-page` / `.pf-topbar-name` |
| 01 | `title_pre` / `title_em` / `title_post` / `title_cn` | `.pf-title`；`em` 为斜体强调 |
| 01 | `portrait.src` / `alt` / `object_position` / `aspect_ratio` | `.pf-portrait img`；`credit` **仅当 `show_credit:true` 才显示图注**（当前未开） |
| 01 | `introduction.paragraphs_cn` / `eyebrow` | 引言段落与眉标；`pager` 字段已停用（页面曾显示 `01 / 03` 与 `← →` 装饰箭头，2026-12-20 删除，无 JS 绑定） |
| 02 | `approach.items[]` 的 `num` / `title` / `title_cn` / `desc` / `link` | `title_cn` 与 `desc` 合并为 `.pf-ap-desc`（`white-space:pre-line`） |
| 03 | `background.milestones[]` 的 `time` / `title` / `desc` / `special` / `order` | 时间轴卡片与节点；`category` 字段当前不渲染 |
| 04 | `footer_cta.title` / `title_cn` / `links[]` | 合作入口三链接 |

链接类型：`type:"room"` 渲染为 `data-goto-room` 按钮走馆内跳转；`type:"mail"` 为 `mailto:` 链接；`type:"file"` 有 `href` 时为下载链接，`href` 为空时渲染为禁用占位（`.is-pending`）以保证三链接版式完整。

## 交互

- **汉堡菜单**：`.pf-topbar-menu` 切换 `aria-expanded`，同时切换 `.pf-nav` 的 `hidden`；三条横线变 ×（上/下旋转 45°、中间透明）。`focus-visible` 用 `--accent-action` 轮廓，不用馆色。
- **馆导航**：`.pf-nav-item` 点击走 `data-goto-room` 跳馆；展开面板不改变页面滚动位置。
- **工作方式链接**：`room` 跳馆；`mail` 发邮件；`file` 下载。hover / focus 用 `--accent-action` 下划线，不用 `--accent-room`。
- **合作链接**：同上；邮箱必须是可操作的 `mailto:`，不留占位文字。
- **时间轴**：桌面静态图，无 hover 交互；窄屏纵向列表随页面滚动。
- **进场**：`.rv` 元素按 `--d` 递增延迟（85ms 步进 + 140ms）淡入上移；返回条 `.foot` 单独用 300ms 短过渡、零延迟，不受进场编排影响。

## 响应式（≤860px）

- `.pf-intro` 降为单列，`.pf-portrait` 通过 `order:-1` 移到文字之前，图片 `max-width:420px;height:auto;aspect-ratio:1.03`——首屏先见人像。
- `.pf-ap-grid` 降为单列。
- `.pf-tl-svg` 隐藏，`.pf-tl-vertical` 显示；标题与描述换 `--fs-pftltitle-v` / `--fs-pftldesc-v`。
- 纵向时间轴 `.pf-tl-vertical{margin-left:10px}`、`.pf-tl-vnode{left:-5px}`：菱形旋转后外接框比 9px 盒子每侧多伸约 1.9px，若不预留左边距会被 `.inner{overflow-x:hidden}` 裁掉约 1.4px；`left:-5px` 让菱形中心落在竖线上。
- `.pf-cta-row` 改纵向，链接区换行、首链接去掉左边框。

## 字体与排版纪律

- **标题类**用 `var(--font-serif)`（Cormorant Garamond 在前），字重 400；**正文类**用 `var(--font-serif-cn)`（Noto Serif SC 在前）。每条正文规则必须显式声明字体，否则继承 body 的等宽体——`.pf-ap-desc` 曾因此漏声明，2026-12-16 已补修。
- 已显式声明 `--font-serif-cn` 的正文规则：`.pf-intro-para` / `.pf-ap-desc` / `.pf-tl-card` / `.pf-tl-desc` / `.pf-cta-cn`；标题类 `.pf-title` / `.pf-sec-title` / `.pf-sec-sub` / `.pf-ap-num` / `.pf-ap-title` / `.pf-tl-title` / `.pf-cta-title` 保持 `--font-serif` 不动。
- 等宽只用于标注系统（`.pf-sec-eyebrow` / `.pf-nav-item` / `.pf-ap-link` / `.pf-tl-time` / `.pf-cta-link`）。存量选择器里有等宽字面值，新增标注统一用 `var(--font-mono)`。
- **主标题中文副标题（`.pf-title .cn`）**：桌面 `font-size:.3em` 相对主标题；≤900px 主标题被 `.room h1` 压到 `10.5vw`，若仍用 `.3em` 会掉到正文以下（实测 390px 时 12.3px < 正文 14.3px）。移动端改为 `max(var(--fs-body-serif),.3em)`，保证不低于正文，实测 390/768/900px 副标题/正文比 1.19–1.22，与桌面 1.18 一致。
- **跨浏览器字号差异（已验证，网页侧无解）**：微信内置浏览器字号正常，Android Chrome/vivo 自带浏览器整体偏大一号。已验证 `text-size-adjust` 从 `100%` 改为 `none`（含 `-webkit-/-moz-/-ms-` 前缀）在 Chrome/vivo **无效**，已撤销回 `100%`（`none` 还会剥夺用户主动放大文字的无障碍能力，无收益）。根因是浏览器/系统层的字体缩放，CSS 无法覆盖。真机改善只能靠浏览器「设置→字体大小」或系统字体大小调回标准。注意 Chromium 会把 `none` 的 computed style 序列化显示为 `100%`，不能据此判断改动是否生效。

## 继承检查（PROFILE 用的 token）

| 类别 | 变量 | PROFILE 取值 / 用途 |
|---|---|---|
| 版心 | `--measure-profile` / `--gutter-editorial` | `1120px` / 编辑排版留白（实测 160px） |
| 馆色 | `--rbg` / `--rink` / `--rbody` / `--rmute` / `--rline` | 象牙底四档，见「定位与归属」 |
| 强调·静态 | `--accent-room`（`--raccent`） | `#a67c3d`：编号、时间轴路径与节点、链接箭头等静态装饰 |
| 强调·交互 | `--accent-action` | `#B1502F`：hover / focus / 选中态；馆色不得用于交互反馈（C2） |
| 字号 | `--fs-title-profile` / `--fs-title-pfsec` / `--fs-title-pfapnum` / `--fs-title-pfaptitle` / `--fs-title-pfcta` / `--fs-sub-pf` / `--fs-eyebrow-pf` / `--fs-body-profile` / `--fs-small` / `--fs-eyebrow` / `--fs-caption` / `--fs-micro` / `--fs-pftltitle` / `--fs-pftldesc` / `--fs-pftltitle-v` / `--fs-pftldesc-v` / `--fs-link-pf` | 主标题 / 章节 / 编号 / 条目 / CTA / 副题 / 眉标 / 引言 / 描述 / 标注 / 时间轴 / 链接 |
| 字体 | `--font-serif` / `--font-serif-cn` / `--font-mono` | 标题 / 正文 / 标注 |
| 动效 | `--dur-200` / `--dur-250` / `--dur-850`＋`--ease` | 汉堡图标、进场编排；返回条 300ms 单独覆盖 |

**纪律**：新增元素只引用上述 token，不新造色值/字号/间距/时长。衬线字号已含 ×1.10 补偿，不得再手动放大。

## 验收

1. **截图对照**：桌面 1440×900 + 移动 375×812，对照 07A PROFILE 参考图；照 `../assets/validation/profile-body-final.jpg` 核对标题/正文字体。
2. **遮名测试**：遮住「PROFILE」名称，访客应判断为「一份关于某个人的编辑式档案」，而不是「文章列表/项目案例页」。
3. **首屏**：顶栏、大标题、肖像、中文引言可见；无占位媒体框、无文学化宣言。
4. **分栏顶底**：1440px 下 `.pf-sec-eyebrow` 顶端与 `.pf-portrait img` 顶端实测同为 115.59px（顶底锁死）；375px 下肖像在文字之前、无横向溢出。
5. **字体实测**：`.pf-title` = Cormorant Garamond 77.6px/400；`.pf-intro-para` = Noto Serif SC 19.8px/400；`.pf-ap-desc` = Noto Serif SC 15.4px/400；`.pf-tl-desc` = Noto Serif SC 12px/400。
6. **交互**：汉堡展开/收起五馆导航；room/mail/file 链接均可用；`href` 为空的 CV 显示为禁用占位而非死链。
7. **e2e**：按本页真实结构断言（`.pf-topbar` / `.pf-title` / `.pf-intro-para` / `.pf-portrait img` / `.pf-ap-item` / `.pf-tl-card` / `.pf-cta` / `.pf-cta-link`），**禁止**写跨馆联合选择器。运行前先起 `python3 -m http.server 8901`，再 `node .checks/e2e-fullsite.js`。

## 已确认决策与修复记录（保留历史依据）

- **2026-12-16 分栏顶错位修复（方案 A：顶底锁死）**：原 `.pf-intro-text{padding-top:clamp(30px,4.6vw,66px)}` 导致 1440px 下眉标顶端比照片低 66px。修复为 `.pf-intro{align-items:stretch}`、`.pf-intro-text{padding-top:0;display:flex;flex-direction:column}`、首段 `.pf-intro-para:first-of-type{margin-top:auto}`。实测两端完全对齐，末行底端不变；e2e 110/110 通过。空隙规则：板块内多余空间随首段长短自动伸缩，集中分布于板块内部，不手动调值（已同步 GDS §5.5）。
- **2026-12-16 正文字体落地**：补修 `.pf-ap-desc` 漏声明字体（继承 body 等宽）的问题；5 条正文规则统一显式声明 `--font-serif-cn`，标题类保持 `--font-serif`。e2e 110/110 通过，截图存 `spec/assets/validation/profile-body-final.jpg`。
- **V4 编辑式档案页**：取消旧 WRITING 文案「Notes that don't know yet / 尚未想清楚的笔记。」，改为「The person behind the city. / 这座小城背后的人。」；不再使用宣言式开场。
- **照片字段说明**：`credit` 需配 `show_credit:true` 才渲染图注；当前 JSON 未开启，属有意留白，不是漏渲染。
