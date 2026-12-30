# YouTube 数据 API · 没有每日配额：搜视频、下载字幕、评论、频道全部视频

简体中文 | [English](README.md)

不用建 Google Cloud 项目，也没有每日配额。用代码或 AI 搜 YouTube 视频和频道，下载字幕，导出评论，列出一个频道的全部视频。13 个接口，一把 [DataXAPI](https://dataxapi.com/zh/?ref=gh-youtube-api) Key 都能调，按次付费，$0.001 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：注册送 $0.10 试用，在这里最多 100 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-youtube-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-youtube-api) · [一条命令接进 AI](#让-ai-直接用一条命令接好)。最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 能用来做什么

| 想做的事 | 用哪个接口 | 价格 | 教程 |
|---|---|---|---|
| 下载一个视频的字幕 | [`youtube.videos.transcript.get`](https://dataxapi.com/zh/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/youtube-transcripts-bulk.md) |
| 按关键词搜视频 | [`youtube.videos.search`](https://dataxapi.com/zh/apis/youtube/videos/search/?ref=gh-youtube-api) | $0.001 一次 |  |
| 列出一个频道的全部视频 | [`youtube.channels.videos.list`](https://dataxapi.com/zh/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/youtube-transcripts-bulk.md) |
| 导出视频评论 | [`youtube.videos.comments.list`](https://dataxapi.com/zh/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | $0.002 一次 |  |
| 搜 Shorts | [`youtube.shorts.search`](https://dataxapi.com/zh/apis/youtube/shorts/search/?ref=gh-youtube-api) | $0.002 一次 |  |
| 看频道的订阅数和简介 | [`youtube.channels.get`](https://dataxapi.com/zh/apis/youtube/channels/get/?ref=gh-youtube-api) | $0.001 一次 |  |

## 让 AI 直接用：一条命令接好

WorkBuddy、Claude Code、Codex、Cursor 都能这样接。[先注册](https://dataxapi.com/zh/signin/?button=gh-youtube-api)（免费试用，不用绑卡），电脑装好 Node.js 20 以上，把要接的客户端打开过一次再退出，然后在终端运行：

```bash
npx -y dataxapi@latest connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key。它先备份原来的配置，只加 DataXAPI 这一项；想撤销，末尾加 `--undo`。重开客户端，直接说：

> 把这个 YouTube 视频的字幕取出来，总结要点，再看看评论里反对的人在说什么

查接口和价格免费，可以让它先报价再取。别的客户端看[手动配置](#接进-aimcp)。

## 不写代码：网页上先免费导出

打开网页，贴一条链接就能导出，存成 CSV。**不用注册**，免费，每天次数有限：

- [YouTube 评论导出](https://dataxapi.com/zh/tools/youtube-comment-export/?ref=gh-youtube-api)：前 100 条

边看边导，装[浏览器插件](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-youtube-api)：在网页上点一下，评论、作品和搜索结果存成 Excel，超出免费的部分按次付费。

## 快速开始

1. [注册拿 Key](https://dataxapi.com/zh/signin/?button=gh-youtube-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
# YouTube 视频搜索：$0.001 一次
curl -G "https://api.dataxapi.com/v1/youtube/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=meteor shower'
```

用 Python 是这样：

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.youtube.videos.search(query="meteor shower")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | 取几页结果，存成 CSV | `cd examples && python3 quickstart.py 'meteor shower'` |

## 真实返回长什么样

2026-12-25 真跑的一次 YouTube 视频搜索（`youtube.videos.search`，`query=espresso machine review`），返回 20 条，花了 $0.001。其中几条：

| 内容 | 播放 |
|---|---:|
| The Best Espresso Machines 2026 Review: Results After Months of Testing | 49,940 |
| Best Espresso Machines (Beginner to Advanced) ｜ Gear Heads | 328,709 |
| Espresso kicked my ASS! My Honest Breville Barista Espress Machine Revie… | 32,094 |
| Too Good to Be True? Ninja Luxe Café Review | 320,695 |
| The Fellow ES1 Espresso Machine Review | 970,777 |

每条带的字段：`id`、`url`、`type`、`title`、`author.id`、`author.name`、`author.avatar_url`、`metrics.views`、`images`。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 全部 13 个接口

| 类别 | 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|---|
| 视频 | [YouTube 视频字幕](https://dataxapi.com/zh/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | 按视频编号或链接取 YouTube 视频的字幕全文和带时间的分段，可用 lang 指定字幕语言。 | $0.002 一次 | `youtube.videos.transcript.get` |
| 视频 | [YouTube 视频搜索](https://dataxapi.com/zh/apis/youtube/videos/search/?ref=gh-youtube-api) | 按搜索词找 YouTube 视频，可按相关或播放数排、按发布时间筛：标题、频道、播放数、时长。 | $0.001 一次 | `youtube.videos.search` |
| 视频 | [YouTube 视频评论](https://dataxapi.com/zh/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | 按视频编号或链接取一页 YouTube 评论，可按热门或最新排：正文、评论者、点赞数、回复数，以及取回复用的标识。 | $0.002 一次 | `youtube.videos.comments.list` |
| 视频 | [YouTube 视频详情](https://dataxapi.com/zh/apis/youtube/videos/get/?ref=gh-youtube-api) | 按视频编号或链接取一个 YouTube 视频：标题、简介、频道、发布时间、播放数、点赞数、评论数、时长，作者设的标签和分类。 | $0.001 一次 | `youtube.videos.get` |
| 视频 | [YouTube 视频音频文件地址](https://dataxapi.com/zh/apis/youtube/videos/media/get/?ref=gh-youtube-api) | 用视频编号取 YouTube 视频每一档画质和音频的文件地址、分辨率、码率、大小和过期时间。 | $0.0015 一次 | `youtube.videos.media.get` |
| 视频 | [YouTube 视频回看热度曲线](https://dataxapi.com/zh/apis/youtube/videos/replays/list/?ref=gh-youtube-api) | 按视频编号取约 100 段回看曲线，给每段起点、时长（毫秒）与相对强度，可对齐字幕定位高能片段，强度不代表人数。 | $0.003 一次 | `youtube.videos.replays.list` |
| 频道 | [YouTube 频道视频](https://dataxapi.com/zh/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | 按频道编号或账号名取一页该 YouTube 频道的视频或 Shorts，可按最新或最热排：标题、简介、发布时间、播放数、点赞数、时长。 | $0.002 一次 | `youtube.channels.videos.list` |
| 频道 | [YouTube 频道资料](https://dataxapi.com/zh/apis/youtube/channels/get/?ref=gh-youtube-api) | 按频道编号或账号名取 YouTube 频道资料：名称、简介、订阅数、视频数、总播放数，以及“关于”里列的链接（官网、其他社交账号）。 | $0.001 一次 | `youtube.channels.get` |
| 频道 | [YouTube 频道搜索](https://dataxapi.com/zh/apis/youtube/channels/search/?ref=gh-youtube-api) | 按搜索词找 YouTube 频道：名称、账号名、简介、订阅数、是否认证。 | $0.002 一次 | `youtube.channels.search` |
| 频道 | [YouTube 频道帖子](https://dataxapi.com/zh/apis/youtube/channels/posts/list/?ref=gh-youtube-api) | 按频道编号或账号名取一页该 YouTube 频道“帖子”栏（原“社区”）里的帖子，从最新的开始：正文、图片、点赞数、附带的视频。 | $0.002 一次 | `youtube.channels.posts.list` |
| Shorts | [YouTube Shorts 搜索](https://dataxapi.com/zh/apis/youtube/shorts/search/?ref=gh-youtube-api) | 按关键词只搜 YouTube Shorts 短视频：标题、播放量和链接，一次最多 50 条，可翻页。 | $0.002 一次 | `youtube.shorts.search` |
| 评论 | [YouTube 评论回复](https://dataxapi.com/zh/apis/youtube/comments/replies/list/?ref=gh-youtube-api) | 用评论列表给的回复标识，取一页这条 YouTube 评论下的回复：正文、回复者、点赞数。 | $0.002 一次 | `youtube.comments.replies.list` |
| 内容 | [YouTube 帖子详情](https://dataxapi.com/zh/apis/youtube/posts/get/?ref=gh-youtube-api) | 按帖子编号或链接取一条 YouTube 频道帖子（原“社区”帖）：正文、频道、图片、点赞数、附带的视频。 | $0.002 一次 | `youtube.posts.get` |

## 接进 AI（MCP）

一条命令接好的办法在[上面](#让-ai-直接用一条命令接好)。要自己配，先拿 Key。Claude Code：

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor、Cherry Studio、WorkBuddy 等支持远程 MCP 的客户端：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer dx_..."
      }
    }
  }
}
```

接上以后直接用中文问，比如：把这个 YouTube 视频的字幕取出来，总结要点，再看看评论里反对的人在说什么。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

### 做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比

五个平台各取 1,000 条帖子或视频，用 DataXAPI 从 $0.05（YouTube 搜索）到 $0.168（Instagram 账号帖子），一把 Key 全部覆盖，按次付费、不用订阅。Apify 的四个示例程序，免费套餐每千条 $1.15 到 $4.00；Bright Data 每千条 $1.5。官方接口：X 每千条 $5；YouTube 免费但按每天配额；TikTok、Instagram、Reddit 的官方接口要审核，或不对商业用途开放（2026-12-27 读取各家页面）。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/social-media-data-api-price-per-1000-posts/?ref=gh-youtube-api

### 海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清

先看你要的是自己账号的后台数据，还是别人公开的内容。后一种，DataXAPI 同一把 Key 能查这八个平台的公开内容，搜一次 TikTok 视频 $0.002，1,000 条 X 帖子约 $0.1，1,000 条 TikTok 视频约 $0.068，不用各平台的开发者账号。要分析评论原文，按下面的表选入口。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/overseas-social-media-data-api-how-to-choose/?ref=gh-youtube-api

### 要不要平台账号、Cookie 或扫码？

不要。只要一把 DataXAPI Key，不碰你的账号，也就不存在账号被风控的问题。

### 调用出错扣钱吗？

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

### 数据有多新？

默认在你调用时从平台实时读取，返回里的 `meta.fetched_at` 写明读取时间。

### 怎么翻页？

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## 相关仓库

- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天自动盯 YouTube 频道和视频，有新的、涨得快的推到飞书、企业微信、钉钉、Slack、Discord
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：批量把 YouTube 视频转成文字：贴一批链接或给一个博主，每条一份逐字稿，另有总表
- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词批量导出 15 个平台的帖子和评论，存成 CSV、JSON，断了接着取
- [youtube-transcript-fallback](https://github.com/data-x-api/youtube-transcript-fallback)：youtube-transcript-api 在服务器上被拦时自动换一条路取字幕
- [viral-video-finder](https://github.com/data-x-api/viral-video-finder)：给一个关键词找低粉爆款：粉丝不多却火了的内容，按赞是粉丝的几倍排
- 其他平台的接口：[抖音](https://github.com/data-x-api/douyin-api)、[小红书](https://github.com/data-x-api/xiaohongshu-api)、[公众号和微信](https://github.com/data-x-api/wechat-api)、[视频号](https://github.com/data-x-api/wechat-channels-api)、[微博](https://github.com/data-x-api/weibo-api)、[B站](https://github.com/data-x-api/bilibili-api)、[知乎](https://github.com/data-x-api/zhihu-api)、[快手](https://github.com/data-x-api/kuaishou-api)、[AI 回答](https://github.com/data-x-api/ai-answers-api)、[电商](https://github.com/data-x-api/ecommerce-data-api)、[TikTok](https://github.com/data-x-api/tiktok-api)、[X（推特）](https://github.com/data-x-api/x-twitter-api)、[Reddit](https://github.com/data-x-api/reddit-api)、[Instagram](https://github.com/data-x-api/instagram-api)、[广告库](https://github.com/data-x-api/ad-library-api)
- [全部教程和问答](https://github.com/data-x-api/dataxapi/tree/main/docs/zh)

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 25282316053e765a、价格版本 196；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-youtube-api) 为准。</sub>
