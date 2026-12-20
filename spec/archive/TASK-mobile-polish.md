# 阶段 02 收尾任务：手机端两处体验修复（STORIES 相关）

> **历史留档（2026-12-20 归档）**：本任务的两项修复**均已完成并验证**（见下方各项的完成标记），回归基线已更新为 137/137。**仅供追溯，不得当施工依据。**

## 背景
手机端（width≤760px）两处用户实测反馈的问题。全部改动仅限 `index.html`（CSS+JS），不改其它馆、不改媒体文件。

## 任务 A：手机拉到页面最底部时，BACK TO THE CITY 要能立即看见 ✅ 已完成（2026-12-16）
现状：`.foot` 是 sticky 底部条，配了「滚动中隐藏、停顿后淡入」智能显示。手机惯性滚动松手后，`.scrolling` 类移除后 foot 淡入要 **~990ms**（继承进场 reveal 的 `transition-delay`），在手机上体感就是"到底了但返回条迟迟不出现"。

要求：
1. 手机端（`@media(max-width:760px)`）对 `.room .foot` 的过渡做快速恢复：滚动停止后 **≤300ms** 内完全可见。做法建议：在该媒体查询里给 `.room.active .foot`（或等效选择器）覆盖 `transition-delay:0s; transition-duration:.28s`，隐藏仍走 `.room.active.scrolling .foot` 已有的 0 延迟隐藏。注意该规则必须放在文件中基础 `.room .foot` / `.room .back` 规则**之后**（同特异性后者生效，此前踩过坑）。
2. 顺带修一个真实 bug：`.foot` 里的 `.walk-nav`（城市步行导航）在 `.room.active.scrolling .foot .walk-nav` 隐藏时 `pointer-events:none` 但恢复时没有显式恢复 `pointer-events`，确认手机端到底部后 walk-nav（若存在）可点击。
3. 验收断言（写进 `.checks/` 新脚本或扩展现有脚本）：手机视口 393×852 进入任一馆 → `inner.scrollTop = inner.scrollHeight` 滚到最底 → 等待 700ms → `.foot` 的 `computed opacity ≥ 0.95` 且 `getBoundingClientRect().bottom` 在视口内。work 与 film 两馆都要测。

## 任务 B：手机点 VIEW VIDEO 后不要闪现电影海报 ✅ 已完成（2026-12-19）
现状：点播放后创建 B 站 H5 播放器 iframe（移动端用 `blackboard/html5player.html?...&autoplay=true&muted=1`）。播放器初始化约 0.9s 内会先亮出视频封面缩略图，再切入播放——用户看到"电影海报不完全显示、一闪而过"。

要求：
1. iframe 创建后、真正开始播放前，**用一个纯黑遮罩盖住播放区**（`.cinema-player` 内，绝对定位、纯黑 `#000`、z-index 在 iframe 之上），让封面闪现被黑幕遮住，观感是"点播放 → 黑幕 → 直接播放"。
2. 移除遮罩时机：**保守做法**——iframe `load` 事件后再额外延迟 **1500ms** 移除（播放器 load 后 ~0.9s 内开播，1500ms 留裕量）。不要尝试跨 iframe 侦听播放器内部 video 元素（跨域拿不到，白费劲）。
3. 遮罩淡出（`opacity` 过渡 ~450ms）后 `display:none`，必须保证不再拦截点击。
4. 桌面端（width>760）**不引入**此遮罩逻辑或将其影响降到零（桌面 player.html 实测也有一瞬封面，但用户没抱怨桌面，行为保持不变；如实现按 UA/宽度分支，确保桌面路径不新建遮罩）。
5. 关闭播放（`stopFilm`）时若遮罩还在，一并清理。
6. 现有事件绑定方式是 `#rooms` 上捕获阶段委托（`data-film-play`/`data-film-close`），新逻辑放进同一处或紧邻，风格保持一致；不新增全局变量污染。
7. 验收断言：手机视口点 VIEW VIDEO 后立刻断言存在遮罩元素且遮挡 iframe（z-index/位置）；1800ms 后遮罩 `display:none`；关闭再重开仍正常；全程无 JS 报错。

## 回归
- `.checks/e2e-fullsite.js`：任务当时基线 109/109 → **现行基线 137/137**（2026-12-20，含后续六馆与跨浏览器修复）。
- `.checks/shot-stories.js`：任务当时 24/24（脚本为阶段产物，现已不在 `.checks/`）。
- 两个手机端验收脚本当时全绿。

## 硬性规则（不可违反）
- 不提交 git、不推送、不切模型、不改 `media/` 文件、不动其它五馆与城市首页/小女孩/进退馆逻辑。
- 不用 CSS 给展厅加任何射灯/墙面/滤镜效果（底图自带光影）。
- 改动范围：`index.html`、`.checks/`（可新增验收脚本）。
