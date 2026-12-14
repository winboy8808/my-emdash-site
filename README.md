# CROWN 皇冠官网（EmDash 版）

基于 [EmDash](https://github.com/emdash-cms/emdash) 的中 / 英 / 柬三语企业官网，运行在 Cloudflare Workers + D1 + R2 上。

- 测试地址：https://crown.winboy.us.ci
- 后台：https://crown.winboy.us.ci/_emdash/admin
- 语言：英文 `/`，中文 `/zh/`，高棉语 `/km/`

## 内容在后台管理

| 集合 | 网址 | 说明 |
|---|---|---|
| Pages | `/`、`/contact` | 首页和联系页，用区块拼装（横幅、数据、产品网格、行业、关于、优势、案例、新闻、询盘表单） |
| Products | `/products/{slug}` | 产品：标签、简介、主图、概述、参数表、特点、应用场景、排序 |
| Projects | `/projects/{slug}` | 工程案例：客户、地点、行业、年份、封面、工程内容、正文。有案例后首页自动显示 |
| News | `/news/{slug}` | 新闻：日期、摘要、封面、正文 |

每条内容都可以在后台切换语言，分别编辑英文、中文、高棉语版本。

## 询盘

表单提交到现有的 `smartdoor` Worker（`/api/quote`），询盘仍然进入原来的 `/leads` 后台，并推送到 Telegram。`page` 字段会带上来源域名，方便区分新旧网站。

## 部署

推送到 `main` 分支后，GitHub Actions 会自动构建并执行 `wrangler deploy`（需要仓库密钥 `CLOUDFLARE_API_TOKEN`）。

正式上线时，把 `wrangler.jsonc` 里的 `routes` 改成 `cacrown.com` / `khcrown.com`，并从旧的 Pages 项目上解绑这两个域名。

## 修改初始内容

初始内容由 `tools/build_seed.py` 和 `tools/content_products.py` 生成 `seed/seed.json`，只在后台第一次初始化时导入。上线后请直接在后台修改。

```bash
python3 tools/build_seed.py   # 重新生成 seed/seed.json
pnpm dev                      # 本地开发 http://localhost:4321
```
