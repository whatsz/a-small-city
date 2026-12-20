# page-specs · LEVEL 3 页面施工规范

本目录放**页面专有**的布局、内容结构、特殊交互、素材与局部设计（Brief 所称 Page-specific Design Briefs）。

字体、字号、色彩、间距、组件形态**不在本目录定义**，一律继承 `../global-design-system-v1.0.md`。
体验逻辑与信息架构**不在本目录定义**，一律继承 `../exhibition-experience-v1.1.html`。

## 现状与归属

| 页面 | 建筑 data-id | LEVEL 3 文件 | 状态 |
|---|---|---|---|
| HOME | —（城市首页） | `home.md` | **已完成**（2026-12-17）。定位为入口场景而非六馆之一，完整版式规范已写：首屏构成、版式序列、双轨交互（自由探索/策展路线）、继承检查、验收。城市模型/小女孩/进退馆机制属 SPEC §6 保留清单，不得动 |
| WORK | `work` | `work.md` | **已完成**（2026-12-17）。项目展览式：取消宣言式开场，首屏即项目案例，五阶段叙事（背景→挑战→过程→贡献→成果），媒体错落非等分网格。版心 `--measure-work: 1120px` |
| STORIES | `film` | `stories.md` | **已完成**（2026-12-20 补齐完整规范）。三步观展：2.5D 展厅 → 走近作品 → 静音放映；正文等宽是全站唯一有意例外，导语斜体/正文正常、字号相等 |
| CITY | `life` | `city.md` | **已完成**（2026-12-17）。空间探索式：左图右文双栏对照，左侧地图 sticky 降饱和、右侧地点条目列表。版心 `--measure-city: 1160px`。标记联动（SPEC §3·03 重做目标）**待实现** |
| PLACES | `coffee` | `places.md` | **已完成**（2026-12-17）。地点杂志跨页式：每个地点一组跨页，左文字右近满屏大图。版心 `--measure-places: 1240px`。SPEC §3·04 列出的 4 项待修复（左右不重复用图、右侧照片高度、移动端首图位置、单图不重复）已登记为待办 |
| ARCHIVE | `people` | `archive.md` | **已完成**（2026-12-20 更新）。牛皮纸底板上的个人收藏画布：照片/文章/手工/便签可拖动重排、点击查看、跨访客留言。版心 `--measure-archive: 1120px` |
| PROFILE | `writing` | `profile.md` | **已完成**（2026-12-20 补齐完整规范）。编辑出版物式：引言双栏顶底锁死 → 工作方式动态分栏 → 贝塞尔时间轴 → 合作入口；标题 Cormorant / 正文 Noto Serif SC |

## 写每一份时的固定骨架

1. **首屏构成**：第一眼看到什么、主要视觉距顶多少 px（验收线 ≤200px）。
2. **版式序列**：从上到下的区块顺序与各区块的宽高关系。
3. **媒介与节奏**：该馆靠什么承载内容（大图 / 全屏影像 / 地图 / 跨页 / 图墙 / 分栏）。
4. **交互**：hover / 点击 / 滚动分别做什么；移动端如何替代 hover。
5. **继承检查**：本页用了哪些 `styles/tokens.css` 变量；有没有引入未登记的字号或色值。
6. **验收**：遮名测试（遮住馆名还能认出是哪个馆）+ 1440/375 截图对照 07A 参考图。

## 施工入口与文件归属（2026-12-20 合并后）

**本文件是 LEVEL 3 的唯一入口**。施工模型读规范的顺序：`AGENTS.md` → LEVEL 1 `../exhibition-experience-v1.1.html` → LEVEL 2 `../global-design-system-v1.0.md` → **本文件** → 对应馆的 page-spec。不要再去找 `docs/`（已并入本目录树，`docs/` 已空）。

- 下文各页规范中的 **`SPEC §N`** 一律指 `../SPEC-six-rooms.md`（六馆总纲：§0 遮名测试、§5 验收流程、§6 保留清单、§7 施工顺序）。该文件 §3 的逐馆规格**已过时**，以本目录各馆 page-spec 为准，详见该文件头部状态说明。
- `profile-maintenance.md` 是 PROFILE 的内容操作手册（怎么改 `writing.json` 字段），不是版式规范。
- `../archive/` 存历史留档：`../archive/profile-copy-draft.md`（文案草稿，已被 `content/rooms/writing.json` 取代）、`../archive/TASK-mobile-polish.md`（阶段 02 已完成任务清单）。**仅供追溯，不得当施工依据。**
- 一致性验证见 `../validation/home-profile-consistency.md`；参考图索引见 `../assets/references/reference-index.md`。

**施工顺序**（SPEC §7）：01 媒体路径 → 02 STORIES → 03 WORK → 04 CITY → 05 PLACES → 06 ARCHIVE → 07 PROFILE。素材不足时可用明确标注的结构测试素材验证版式，但不得当正式上线内容。
