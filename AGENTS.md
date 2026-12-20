# AGENTS.md — A Small City 施工须知

本网站是「A Small City」微型数字城市个人展览。所有开发工作开始前：

## 必读文件（三层规范，每次动工前按顺序读）

1. **LEVEL 1 · 体验与信息架构** — `spec/exhibition-experience-v1.1.html`
   简报原文，含 8 张参考图（已本地化，离线可读）。决定网站是什么、有哪些展馆、访客怎么参观。
   ⚠️ 旧路径 `~/Downloads/...Brief_v1.1.html` 已失效，一律读这个。
2. **LEVEL 2 · 全局视觉** — `spec/global-design-system-v1.0.md`
   字体、字号、色彩、间距、组件、动效。附录 B · 冲突清单：**C1–C8 全部已裁决**（§2.3/§3.4/§4.3/§5.3/§7）。
   视觉层有疑问先查这里；标 `[待定]` 的条目**不得自行选边**。
3. **LEVEL 3 · 页面施工** — `spec/page-specs/README.md`（**唯一入口**，列出七馆规范与文件归属）→ 再读对应馆的 `spec/page-specs/*.md`。
   六馆总纲（遮名测试/保留清单/施工顺序/验收流程）见 `spec/SPEC-six-rooms.md`；其 §3 逐馆规格已过时，以 page-specs 为准（见该文件头部状态说明）。

参考图索引：`spec/assets/references/reference-index.md`（哪张图对应哪个馆、借鉴什么、不要照搬什么）。一致性验证：`spec/validation/home-profile-consistency.md`。历史留档：`spec/archive/`（仅供追溯，不得当施工依据）。

## 硬性规则
- 六个展馆是六种不同的展览体验，**不是**同一套编辑式网页的六种排版变体。禁止给五馆套用同一种开场配方（编号→大标题→副标题→导语→标签→内容）。
- 先展品后说明：进馆首屏应立即出现主要视觉（≤200px 距顶），不放宣言式介绍。
- 施工顺序见 `spec/SPEC-six-rooms.md` §7（01 媒体路径 → 02 STORIES → 03 WORK → 04 CITY → 05 PLACES → 06 ARCHIVE → 07 PROFILE），逐馆验收标准见 §5；每馆完成截图对照后才进下一馆。
- 媒体路径用相对入口的写法（`./media/...`），保证 file:// 双击打开也能加载。
- 不许动：城市首页、建筑模型、小女孩行走逻辑、进退馆机制、原生技术架构。
- 视觉层不许各自发明：新页面/改版只能引用 `styles/tokens.css` 的变量；不得在页面里新造色值、字号、间距。
  （`styles/*.css` 已于 2026-12-16 接入 `index.html`，以 `<link>` 置于内联 `<style>` 之前；它们只提供变量和 `.t-*` / `.gds-*` / `.stack*` / `.layout-*` 规范类名，**不得写全局元素规则，也不得重定义页面内联 `:root` 已有的变量**，否则会改变现有外观。页面内联规则里的手写字面值尚未迁移到这些变量，迁移按 GDS §9.2 分步进行。）
- **强调色双层纪律（C2 已裁决，强制）**：交互反馈（hover / focus / 选中态）只准用 `--accent-action`（深底馆用 `--accent-action-dark`），**禁止**用馆色；`--accent-room` 只用于纯静态装饰（斜体、编号、时间轴、pin）。不得随手 `var(--raccent)`，新代码必须按 GDS §4.3 的表取色。
- **衬线字号补偿（C1 已裁决，强制）**：衬线元素使用 Cormorant Garamond / Noto Serif SC 时，字号统一 **×1.10** 补偿其较小的 x-height；**字重一律 400**（标题 300 实测过细，已弃用），禁止大面积粗体。等宽字族是"图纸注记"识别系统，**任何情况下不得取消**。
- **字号引用（强制）**：页面 `font-size` 只准引用 `styles/tokens.css` 的 `--fs-*` 变量，不得裸写 px/clamp 字面值（em 相对父级的比例缩放除外，如 `.86em`）。`--fs-*` 分两类：`--fs-display/h1/h2/…/micro` 是**规范档**，供新页面使用；`--fs-title-work`、`--fs-body-city` 等**存量档**（值 = 各馆原字面值）供现有规则使用。新增文字元素时，先判断它属于哪一级，引用对应档位的变量，不得新造字号。
- **动效时长（C7 已裁决，强制）**：交互动效时长只准引用 `styles/tokens.css` 的 `--dur-*` 变量，不得裸写毫秒或秒。两套变量用途不同，**不得混用**：`--dur-200` … `--dur-1500` 是**存量组**，值等于 `index.html` 原有字面值，供现有规则使用；`--dur-fast/base/slow`（220/420/760ms）是**目标三档**，仅供新页面使用，套到现有规则上会改变动画快慢。首页环境动画（`#stage` / `#walk .track` / `#grain`）不在迁移范围，保持字面值。缓动一律用 `var(--ease)`（现状已全部符合）；仅 `linear` 用于进度类动画。
- **标题 / 正文字体分工（强制）**：标题类规则用 `var(--font-serif)`（Cormorant Garamond 在前）；正文类规则（段落、导语、描述、说明）用 `var(--font-serif-cn)`（Noto Serif SC 在前）。**每条正文规则必须显式声明字体**，否则会继承 body 的等宽体（曾出现在 `.pf-ap-desc`）。唯一例外：STORIES 正文有意用等宽，见 `spec/page-specs/stories.md`。
- 建筑 `data-id` 仍是旧名（`work/film/life/coffee/people/writing`），标签已是新名（WORK/STORIES/CITY/PLACES/ARCHIVE/PROFILE）。改名前不要按新名找 DOM。

## 验证
`.checks/e2e-fullsite.js` 已于 2026-12-17 按各馆真实结构重写完成（v3），共 119 项断言，全部通过。旧版用联合选择器一把抓、固化同质化结构的断言已全部移除。

新版结构：HOME 独立断言（城市舞台/小女孩/六建筑/导航/路线）→ 六馆各自独立断言块（按 `spec/page-specs/*.md` 描述的真实 DOM 结构）→ 跨馆技术回归（返回条滚动行为、file:// 兜底、移动端无溢出、无页面报错）。

维护约定：新增或调整某馆结构时，同步更新该馆对应的断言块；**禁止**再写跨馆联合选择器（如 `.a, .b, .c` 一把抓），它会把"六馆长得一样"固化进测试。断言内容须与 LEVEL 3 页面规范一致，不以"当前实现"为唯一依据。

运行：先起本地服务 `python3 -m http.server 8901`，再 `node .checks/e2e-fullsite.js`。`.checks/` 在 `.gitignore` 内，属本地验证工具，不入库。
