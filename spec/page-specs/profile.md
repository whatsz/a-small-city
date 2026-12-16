# PROFILE 页面施工规范（LEVEL 3）

> **层级**：LEVEL 3 · 页面专有布局与交互
> **上级**：`../exhibition-experience-v1.1.html`（体验与信息架构）＋ `../global-design-system-v1.0.md`（全局视觉）
> **建筑 data-id**：`writing`（DOM 里仍是旧名，标签为 PROFILE）
> **状态**：骨架 + 已知问题登记。**完整版式规范待写**（结构可对照 `docs/SPEC-six-rooms.md` §3 与 `docs/PROFILE-维护说明.md`；后两者管结构与字段，不替代本页版式规范）。

## 已确认的设计（不得动）

- 编辑出版物式布局：人物肖像、三栏工作方式、Behance 曲线时间轴、合作入口（GDS 第五章「特别保护」清单）。
- 纸底 `#F5F1E8`、版心 1120px、桌面左右留白 160px（归 `--gutter-editorial`，C3 裁决）。

## 已修复问题（2026-12-16，方案 A：顶底锁死）

### 分栏块顶错位（违反 GDS §5.5）——已修复 ✅

- **原问题**：`index.html` 第 620 行 `.pf-intro-text{padding-top:clamp(30px,4.6vw,66px)}`，`.pf-intro` 引言分栏（左：01 INTRODUCTION 眉标+正文，右：人像照片）。1440px 实测顶错位 66px（照片顶端 115.59px，眉标顶端 181.59px），底边碰巧对上。
- **修复方式**（已写入 `index.html`）：`.pf-intro` 改 `align-items:stretch`（两栏同高拉伸）；`.pf-intro-text` 去掉顶部内边距、改 flex 纵向布局；首段 `.pf-intro-para:first-of-type` 加 `margin-top:auto`，正文整体推底。
- **验证结果**：e2e 全站回归 **110/110 通过、0 失败**；1440px 实测眉标顶端与照片顶端**完全对齐**（均 115.59px），末行底端位置与修复前一致；375px 下分栏自动降为单列，布局正常。（修复时的截图 `align-fix-1440.png` / `align-fix-375.png` 已在 2026-12-16 清理未引用截图时删除，未入库；如需复核，按上面的实测数据重新截图即可。）
- **空隙规则**：顶底锁死后，板块内部多余空隙随第一段内容长短**自动伸缩**（内容多则收窄、少则增大），集中分布于板块内部，无需手动调值。已同步写入 GDS §5.5。

## 正文字体（2026-12-16 用户确认后落地）

PROFILE 是全站"标题 Cormorant / 正文 Noto Serif SC"分工的验证页，落地规则见 GDS §2.3「分工纪律」。

- **原问题**：`.pf-ap-desc`（APPROACH 工作方式描述）从未声明 `font-family`，继承了 body 的等宽体，是页面上唯一一处正文与标题字体割裂的地方。
- **修复方式**（已写入 `index.html`）：正文类规则统一显式声明 `font-family:var(--font-serif-cn)`，共 5 条——`.pf-intro-para`、`.pf-ap-desc`、`.pf-tl-card`（时间轴卡片，`.pf-tl-desc` 另有显式声明）、`.pf-tl-desc`、`.pf-cta-cn`；标题类（`.pf-title`、`.pf-sec-title`、`.pf-sec-sub`、`.pf-ap-num`、`.pf-ap-title`、`.pf-tl-title`、`.pf-cta-title`）保持 `var(--font-serif)` 不动。
- **验证结果**：e2e 全站回归 **110/110 通过、0 失败**；1440px 实测 `.pf-title` = Cormorant Garamond 77.6px / 400，`.pf-intro-para` = Noto Serif SC 19.8px / 400，`.pf-ap-desc` = Noto Serif SC 15.4px / 400，`.pf-tl-desc` = Noto Serif SC 12px / 400。截图：`../assets/validation/profile-body-final.jpg`。
- **保护**：新增正文类元素必须显式声明 `font-family:var(--font-serif-cn)`，不得依赖继承。
