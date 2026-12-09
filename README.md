# AI MODEL RADAR / GitHub Pages

无框架、无 npm 依赖的静态响应式网站。首版内置 4 期 **模拟数据**，不是实时排行。直接双击 index.html 可浏览（请保留 data 文件夹）。

## 部署
1. 在 https://github.com/new 创建公开仓库 `ai-model-radar`，默认分支 `main`。公开仓库内容和网站均可被他人访问；不要上传任何个人数据或密钥。
2. 将本包解压后的项目内容（包含隐藏 `.github` 文件夹）提交到仓库根目录。Mac 终端在项目目录执行：
   ```sh
   git init -b main
   git add .
   git commit -m 'Initial Radar site'
   git remote add origin https://github.com/你的用户名/ai-model-radar.git
   git push -u origin main
   ```
   需要已配置 GitHub 登录与推送权限。若远端非空，先克隆仓库再复制文件，勿强推覆盖。
3. 仓库 Settings → Pages → Build and deployment → Source 选 GitHub Actions。Actions → AI Model Radar Pages → Run workflow。等待成功后，从 Pages 设置查看真实站点地址。
4. GitHub Pages 免费公开仓库可用。GitHub Actions 资源、外部数据授权和 API 可能产生额外限制或费用。

## 每周数据采集（可选，初始关闭）
- https://artificialanalysis.ai/data-api/docs 获取 API key，并确认许可允许将数据公开、保存历史及再分发；不符合许可时保持关闭。
- Settings → Secrets and variables → Actions → Secrets，新增 `AA_API_KEY`，切勿写进网页或仓库。
- Variables 中设置 `ALLOW_PUBLIC_DATA` = `yes`；确认 workflow 有仓库内容写权限（Settings → Actions → General）。手动运行一次验证。每周一 10:00 北京时间（UTC 02:00）计划刷新；GitHub 调度可能延迟。
- `scripts/update.py` 调用官方 v2 `/language/models/free`，处理分页、评分、价格、基准版本及历史快照；失败则退出并保留上一期。首次成功后移除所有模拟快照。该脚本尚未使用真实 API key 联调。
- **现阶段自动采集只覆盖文本综合/编程/Agent 指标及输入输出价格**。图像、视频、写作、语音、音乐、会员价及新模型公告需核验官方来源后补充；真实快照不会混入演示值。公开 API 免费层的媒体数据不一定包含价格。榜单和官方报价不可混为一谈。
- `data/snapshots.json` 是历史存储，每期保留独立日期及评测口径；同步更新 `data/snapshots.js`（JS 赋值包装）后页面即可读取。切换基准版本时历史图不跨口径连线。已收录的模型版本不应随意更换 ID。
- 现有 ChatGPT 定时周报与此 GitHub Actions 是不同任务，尚未接通自动写入。

## 官方参考
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://artificialanalysis.ai/data-api/docs/reference
