# ARCHIVE 馆旧方案备份（冷灰底板 + 旧文字配色）

> 2026-12-20 存档。当前线上为牛皮纸底板，此文件与同目录图片供日后换回旧方案时使用。
> 本方案即 **2026-12-18 前后实际上线过的版本**（提交 aedc637 时代），不是臆测。

## 配图

| 文件 | 内容 |
|---|---|
| `archive-old-coldgray-texture.png` | **纯净底图**：冷灰底板 + 冻结颗粒层，无任何页面内容 |
| `archive-old-coldgray-full-top.png` | **完整参考图（首屏）**：冷灰底 + 全部藏品 + 旧文字配色 |
| `archive-old-coldgray-full-mid.png` | **完整参考图（中段）**：文章卡、留言板区域效果 |

## 换回时需要改的值

### 1. 底板（`index.html` · `.room[data-id="people"]`）

```css
/* 旧：冷灰纯底 */
.room[data-id="people"]{
  background-color:#D4D2CE;
}
/* 馆内冻结颗粒层（原为全站 #grain 层在馆内的静止态） */
```

- **底色**：`#D4D2CE`（冷灰，当时页面实际用值 `--rbg:#d4d2ce`）
- **纹理**：**不是** 140px 那条（那条是后来暖浅沙时期加的，用错了！）。
  冷灰时期搭配的颗粒 = 全站 `#grain` 层的馆内冻结态：
  - SVG 尺寸 **160×160**，`feTurbulence baseFrequency='.9' numOctaves='3' stitchTiles='stitch'`，`saturate 0` 去色，rect `opacity='.30'`
  - 馆内静态：**opacity .06**、`mix-blend-mode: normal`（非 multiply，非动画）
  - 完整 SVG：`<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='160' height='160' filter='url(%23n)' opacity='.30'/></svg>`
- 画布 `.arch-canvas` 透明，纹理自然透出（与现在结构一致）。

### 2. 文字配色（`index.html` · `.room[data-id="people"]` 变量行）

```css
.room[data-id="people"]{
  --rbg:#D4D2CE;
  --rink:#1d1b16;
  --rbody:rgba(29,27,22,.72);
  --rmute:rgba(29,27,22,.44);
  --rline:rgba(29,27,22,.14);
  --raccent:#7a7468;
  --accent-room:var(--raccent);
}
```

### 3. 两处单独规则（与现状的差异，别漏）

- **标题 keeping**：旧版为馆灰，`color:var(--accent-room)`（现状已改 `--arch-terra` 深陶，换回时改回）。
- **文章标题** `.arch-sheet-list li`：旧版 `font-size:var(--fs-micro)`（9px；现状已改 `--fs-arch-article` 12px，换回时改回）。

### 4. 相关 token（`styles/tokens.css`）

- `--room-archive-bg: #D4D2CE`（规范 §4.4 六馆色温表 ARCHIVE 原定登记值，与页面一致）

## 验证

渲染时实测：底板 `rgb(212,210,206)` = #D4D2CE；正文 .72 / 次要 .44 / 馆灰 #7A7468 / keeping 灰，全部与历史一致。
