# PROFILE 馆维护说明（V4）

PROFILE 页所有内容集中在一个文件：**`content/rooms/writing.json`**。
所有文字、图片、条目、时间轴节点都在这个 JSON 里，改它等于改页面，不需要碰代码。

> 两种方式编辑：
> 1. **直接改文件**：用文本编辑器（或让 AI 帮你改）编辑 `content/rooms/writing.json`，保存后刷新页面即生效。
> 2. **Decap CMS 后台**：如果项目已部署 CMS，直接在后台编辑，效果等同。

---

## 1. 改文字（标题、介绍、章节标题）

### 主标题
字段：`title_pre` / `title_em` / `title_post` / `title_cn`

```json
"title_pre": "The person ",
"title_em": "behind",        ← 斜体强调词，样式自动应用
"title_post": " the city.",
"title_cn": "这座小城背后的人。"
```

### 顶栏
字段：`site_name`（左上角站点名）/ `owner_name`（右上角姓名）。

### 01 INTRODUCTION 介绍段落
字段：`introduction.paragraphs_cn`（字符串数组，一段一个元素）

```json
"introduction": {
  "eyebrow": "01 / INTRODUCTION",
  "paragraphs_cn": [
    "第一段。",
    "第二段。"
  ]
}
```

### 02 APPROACH 章节标题
字段：`approach.title_pre` / `title_em` / `title_post` / `title_cn` / `subtitle`

### 03 BACKGROUND 章节标题
字段：`background.title_pre` / `title_em` / `title_post` / `title_cn` / `subtitle`

### 底部合作区
字段：`footer_cta.title` / `footer_cta.title_cn` / `footer_cta.links`

---

## 2. 换肖像（照片）

字段：`portrait`

```json
"portrait": {
  "src": "./media/profile-portrait.webp",   ← 换成你的图片文件
  "alt": "汤鸣的暖光侧颜肖像",
  "credit": "SHENZHEN · 2026",              ← 图注，需 "show_credit": true 才显示
  "object_position": "center top",           ← 裁切位置：cover 裁切时的取景基准（默认取上边，保证头不被切）
  "aspect_ratio": "944/1226"                 ← 照片原始宽高比；照片会拉伸填满右栏高度，这个值主要给手机端单列用
}
```

**换照片步骤：**
1. 把你的新照片放进 `media/` 目录（建议先转成 webp 压缩，或用 PNG/JPG 亦可）；
2. 把 `portrait.src` 改成新文件名，如 `"./media/profile-new.webp"`；
3. 保存、刷新。布局和裁切自动适应，不用改别的。

**想调整人物在画面中的显示位置**：改 `object_position`（例：想让人物靠上 → `"center top"`，居中 → `"center center"`）。照片会**自动拉伸填满右侧一整栏**（与左侧文字列等高），所以不管文字写多长，照片下方都不会再留空白；代价是照片比例会被轻微裁切，裁切以 `object_position` 为基准。

---

## 3. 增删 Approach 栏目（02 部分）

字段：`approach.items`（数组）

每个条目结构：

```json
{
  "num": "01",            ← 大号编号
  "title": "Make sense",   ← 英文标题
  "title_cn": "整理复杂的信息，",   ← 中文第一行（参考图样式：两行中文说明）
  "desc": "让复杂的事情变得清晰。",  ← 中文第二行；两段会上下排在一起
  "link": {                ← 可选：栏目标题下方的「VIEW … →」文字链接
    "label": "VIEW WORK",
    "href": "#work",       ← type=room 时填房间 id（work / film / life / coffee / people / writing）
    "type": "room"         ← room（站内进馆）/ mail（发邮件）/ file（下载）
  }
}
```

不写 `link` 字段或去掉 `href`，该栏就不显示链接。

**增加一栏**：复制一个条目对象，放进数组，编号顺延：

```json
"items": [
  { "num": "01", ... },
  { "num": "02", ... },
  { "num": "03", ... },
  { "num": "04", ... }    ← 新增，页面自动多出一栏并自动重排
]
```

**删除一栏**：删掉对应对象即可，其余自动重排。
**调整顺序**：按想要的顺序重排数组，页面顺序同步变化。

列数自适应：3 条 = 三栏；4 条 = 四栏；5 条 = 3+2 居中；手机端自动单列。**不需要改任何 CSS。**

---

## 4. 增删时间轴节点（03 部分）

字段：`background.milestones`（数组）

每个节点结构：

```json
{
  "id": "m1",                  ← 唯一标识，别重复
  "order": 1,                  ← 顺序，越小越靠左
  "time": "EARLIER",           ← 时间/阶段标签
  "category": "跨行业经历",     ← 分类（与 title 不同时会小字展示）
  "title": "跨行业经历",
  "desc": "旅游、教育、消费电子、外贸等领域的业务与沟通经验。",
  "special": false             ← 可选：true = 节点实心，用于强调特别事件（如 2017 双年展）
}
```

**增加一个节点**：复制一份，改 `id` 唯一、`order` 顺延：

```json
"milestones": [
  { "id": "m1", "order": 1, ... },
  { "id": "m2", "order": 2, ... },
  { "id": "m3", "order": 3, ... },
  { "id": "m4", "order": 4, ... },
  { "id": "m5", "order": 5, ... }   ← 新增
]
```

**行为说明：**
- 新增后曲线自动重算、节点自动均匀分布、文字自动交替上下；
- **删除节点**后剩余节点自动重新分布；
- **改 `order`**（哪怕乱序）页面按 order 排序展示——建议直接重排数组，order 保持递增最直观；
- 桌面端是横向弯曲路径；**手机端自动切成纵向时间轴**，同样数据不用两套配置。

**注意**：不要为了塞更多节点把描述写得过长——描述会撑高卡片，尽量一句话一段。

---

## 5. 修改底部合作链接

字段：`footer_cta.links`

```json
"links": [
  { "label": "VIEW SELECTED WORK", "href": "#work", "type": "room" },   ← 站内跳转，href 填房间 id
  { "label": "DOWNLOAD CV", "href": "", "type": "file" },               ← 外链下载：href 填文件 URL
  { "label": "GET IN TOUCH", "href": "mailto:you@example.com", "type": "mail" }
]
```

`type` 三种：`room`（站内进馆）/ `file`（下载文件）/ `mail`（发邮件）。文字和地址都能改。

> `file` 型的 `href` 留空时，链接仍会显示，但呈灰色不可点击（占位）；填上文件路径后自动变为可下载。

---

## 字段速查表

| 想改什么 | 改哪里 |
|---|---|
| 顶栏站点名 / 姓名 | `site_name` / `owner_name` |
| 汉堡导航名单 | 写在 `index.html` 的 `renderWritingRoom` 里（`navItems` 数组），六馆固定，一般不用改 |
| 主标题 | `title_pre/em/post/cn` |
| 介绍文字 | `introduction.paragraphs_cn` |
| 章节 02/03 标题 | `approach.*` / `background.*` |
| 肖像照片 | `portrait.src` / `object_position` |
| 加 Approach 栏目 | `approach.items` 加对象 |
| 栏目下方链接 | `approach.items[].link` |
| 加时间轴节点 | `background.milestones` 加对象 |
| 强调特别节点 | 该节点加 `"special": true` |
| 底部链接 | `footer_cta.links` |

## 修改后的验证

改完 JSON 后，起本地服务 `python3 -m http.server 8901`，再跑全站回归：
`node .checks/e2e-fullsite.js` —— 含 PROFILE 结构与技术回归（当前 137 项断言）。

> 注：早期文档提到的 `.checks/verify-profile-v4.js`（V4 Brief 8 项验收）已不存在，验收统一并入全站回归脚本。`.checks/` 在 `.gitignore` 内，本地验证工具，不入库。
