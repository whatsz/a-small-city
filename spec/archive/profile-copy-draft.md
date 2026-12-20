# PROFILE 文案草稿（2026-12-15）

> **历史留档（2026-12-20 归档）**：这是 PROFILE 文案的早期草稿，内容已被 `content/rooms/writing.json` 的实际文案取代。**仅供追溯，不得当施工依据**。现行文案见 `writing.json`，版式规范见 `../page-specs/profile.md`。

来源：旧站「关于我」三段 + 「我的优势」清单。改写原则（Brief §06）：简短、准确、易于查找；不做冗长自传；不堆砌形容词。

## 首屏宣言标题（title_pre / title_em / title_post）

- 英：`The person ` + `behind` + ` the city.`（展厅标题体系延续：介词强调）
- 中：`城市背后的人。`

## 首屏引言（intro）

- 英：The curator's file: who I am, how I got here, and how to reach me.
- 中：策展人档案：我是谁、如何走到这里、如何找到我。

## 照片

- `media/profile-portrait.webp`（1024×1536，暖光侧颜，雕塑耳饰）
- credit：留空或「深圳 · 2026」

## 条目一 · Introduction 简介

块内两段，从旧站「心是座小小的城」压缩：

- 英：
  1. "My heart is a small city. I spent years working across cultures and industries — cross-border business, tendering, HR, studio operations — before city-making claimed me at twenty-nine, through a Shenzhen urban design event I missed but could not forget."
  2. "Since 2017 I have worked inside architecture studios and city-focused institutions, from intern to first employee of a young team. This exhibition is the small city I keep for myself."
- 中：
  1. 我的心是座小小的城。在跨文化、跨行业的多年工作之后——跨国企业商务、招投标与合同、人事与事务所运营——二十九岁那年，城市设计与城市人的关系进入了我的视野，从此再没有离开。
  2. 2017 年深港城市\建筑双城双年展之后，我正式进入这个行业，从大龄实习生到创业团队的头号员工。这场展览，就是我为这座城市保留的小小收藏。

## 条目二 · Experience 经历（用户已确认：去掉 Education）

条目内不再写散文，改成清晰的年表式事实清单（Brief：准确、易于查找）。年份细节由用户补，先用占位符，CMS 可替换：

- 英（每行一条）：
  - "20XX–20XX · Architecture studio — operations, full-cycle HR, project records, client communication"
  - "20XX · Studio 10 / Atelier Alternative Architecture — portfolio design & coordination"
  - "20XX–20XX · Cross-border enterprise — business development, tendering, contract management"
  - "2017 · Shenzhen–Hong Kong Bi-City Biennale — entered the field of city-making"
  - "2016 and before · Shenzhen, 15 years — the city that raised me"
- 中：
  - 20XX–20XX · 建筑事务所：运营、全周期人事、项目档案、客户沟通
  - 20XX · Studio 10 / Atelier Alternative Architecture：作品集设计与协调
  - 20XX–20XX · 跨国企业：商务拓展、招投标、合同管理
  - 2017 · 深港城市\建筑双城双年展：正式进入城市领域
  - 2016 及以前 · 深圳，十五年——养大我的城市
- 用户需要补：真实年份、事务所名称、职位名称

## 条目三 · Collaboration & contact 合作与联系

- 英：
  1. "Open to collaboration in city-focused content, curation, project coordination and business development — and to employers who care about how things are made, not just what is delivered."
  2. "The fastest way to reach me is by email. I also keep a small city on the internet — you have already found it."
- 中：
  1. 欢迎城市内容、策展、项目协调与商务方向的合作——也欢迎在乎「事情如何做成」而不只是「交付了什么」的雇主。
  2. 最快的联系渠道是邮件。我还在互联网上留了一座小城——你已经找到它了。
- 联系方式：邮件地址待用户提供（CMS 可替换）

## 能力清单（list，首屏 tagrow）

沿用现有 profile 馆的 list 结构，改为：
- 01 introduction（简介）
- 02 experience（经历）
- 03 collaboration（合作方向）
- 04 contact（联系方式）

（与 Brief 必备项一一对应，简历 PDF 等用户准备后再加第五项 resume。）

## 设计决定（已与用户确认）

1. 保留暖米白底，不做黑场（黑场是 STORIES 的语言）
2. 经历只写 EXPERIENCE，不放 Education
3. 用暖光侧颜照片，左栏竖幅留白式排布（Satz 分栏档案式）
4. 照片仅首屏出现一次，不做头像小圆图
5. Brief 要求「联系方式不能被沉浸式效果隐藏」→ 合作与联系条目放馆内最后一屏，返回条之上
