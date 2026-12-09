# AI MODEL RADAR / GitHub Pages

静态响应式网站。直接打开 `index.html` 可预览，请保留 `data` 文件夹。线上站点由 GitHub Pages 从 `main` 分支根目录部署。

## 数据快照

- `data/snapshots.json` 保存快照，`data/snapshots.js` 将同一份数据赋给 `window.RADAR_SNAPSHOTS`，用于页面和离线预览。更新时同步两份文件。
- 每期使用 ISO 日期 `date`，真实记录使用 `mode: "live"`。每条赛道的 `domains` 记录榜源、口径和原榜日期。原榜未显示日期时，页面显示查阅日期。
- `models[].ranks` 保留原榜名次，`scores` 只记录已核实分数。模型 ID 对应评测版本。不同推理配置可对应同一官方 API；价格页按 API 型号合并。旧的仅含 `scores` 的历史记录仍可显示。
- `models[].prices` 分开记录每百万 Token 的 `input` / `output` 和媒体 `unit`；媒体 `basis` 标注规格和计费单位。价格来源独立于评测和发布来源。订阅方案放在 `subscriptions`。
- `releases` 为厂商公告节选，时间取自对应公告。首期真实快照为 2026-12-09。达到两期同口径评分才显示曲线。
- 10 个赛道均为公开榜单节选，范围包括 Web 开发、单图编辑和含人声音乐。部分榜单只收录原始名次。API 报价仅覆盖部分文本、图像、视频模型，语音合成与音乐生成 API 报价暂缺，转写报价随发布动态单独列出。

## 自动采集（当前未启用）

仓库中的 `github/workflows/site.yml` 是工作流草稿。现有部署使用分支模式。另有 `scripts/update.py` 用于获取获准公开使用的 Artificial Analysis 数据，覆盖部分文本评测和 API 价格。它与人工核验的多赛道快照口径不同。使用前须确认数据使用授权，在 GitHub Actions Secrets 中设置 `AA_API_KEY`，通过变量 `ALLOW_PUBLIC_DATA` 显式启用。公开网站和仓库不得存放密钥。
