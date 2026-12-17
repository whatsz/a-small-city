# page-specs · LEVEL 3 页面施工规范

本目录放**页面专有**的布局、内容结构、特殊交互、素材与局部设计（Brief 所称 Page-specific Design Briefs）。

字体、字号、色彩、间距、组件形态**不在本目录定义**，一律继承 `../global-design-system-v1.0.md`。
体验逻辑与信息架构**不在本目录定义**，一律继承 `../exhibition-experience-v1.1.html`。

## 现状与归属

| 页面 | 建筑 data-id | LEVEL 3 文件 | 状态 |
|---|---|---|---|
| HOME | —（城市首页） | `home.md` | **已完成**（2026-12-17）。定位为入口场景而非六馆之一，完整版式规范已写：首屏构成、版式序列、双轨交互（自由探索/策展路线）、继承检查、验收。城市模型/小女孩/进退馆机制属 SPEC §6 保留清单，不得动 |
| WORK | `work` | `work.md` | 待写（结构暂见 `docs/SPEC-six-rooms.md` §3 · 01） |
| STORIES | `film` | `stories.md` | 骨架已建。**正文用等宽（全站唯一有意例外）**已登记并显式钉死；导语斜体/正文正常、字号相等（见 `stories.md`） |
| CITY | `life` | `city.md` | 待写（同上 §3 · 03） |
| PLACES | `coffee` | `places.md` | 待写（同上 §3 · 04） |
| ARCHIVE | `people` | `archive.md` | 待写（同上 §3 · 05） |
| PROFILE | `writing` | `profile.md` | 骨架已建。引言分栏顶错位问题**已修复**（方案 A，e2e 110/110）；**正文字体已落地**（标题 Cormorant / 正文 Noto Serif SC，补修 `.pf-ap-desc` 漏写字体的 bug，见 `profile.md`）。完整版式规范待写（已有 `docs/PROFILE-维护说明.md` 讲字段怎么改、`docs/profile-copy-draft.md` 是文案草稿，**都不是版式规范**） |

## 写每一份时的固定骨架

1. **首屏构成**：第一眼看到什么、主要视觉距顶多少 px（验收线 ≤200px）。
2. **版式序列**：从上到下的区块顺序与各区块的宽高关系。
3. **媒介与节奏**：该馆靠什么承载内容（大图 / 全屏影像 / 地图 / 跨页 / 图墙 / 分栏）。
4. **交互**：hover / 点击 / 滚动分别做什么；移动端如何替代 hover。
5. **继承检查**：本页用了哪些 `styles/tokens.css` 变量；有没有引入未登记的字号或色值。
6. **验收**：遮名测试（遮住馆名还能认出是哪个馆）+ 1440/375 截图对照 07A 参考图。

## 提醒

`docs/SPEC-six-rooms.md` 与 `docs/` 下其它文件目前与 `spec/` 并存，存在内容重叠。**在用户明确下令合并前，两边都不得删除或改写**；新写的页面规范放本目录，并注明与 `docs/SPEC-six-rooms.md` 对应小节的关系。
