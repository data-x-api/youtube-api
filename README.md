# YouTube 数据接口（YouTube API）：视频搜索、详情、评论、字幕、频道

**YouTube API · YouTube transcripts · YouTube comments · YouTube channel videos**

这个仓库是 [DataXAPI](https://dataxapi.com/zh/?ref=gh-youtube-api) 的YouTube接口说明和能直接跑的脚本：12 个接口，一把 Key，按次付费，$0.001 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：试用最多 333 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-youtube-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-youtube-api) · [接进 AI（MCP）](#接进-aimcp) · [English](#english)

最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 全部 12 个接口

### 频道

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [YouTube 频道资料](https://dataxapi.com/zh/apis/youtube/channels/get/?ref=gh-youtube-api) | 按频道编号或账号名取 YouTube 频道资料：名称、简介、订阅数、视频数、总播放数，以及“关于”里列的链接（官网、其他社交账号）。 | $0.001 一次 | `youtube.channels.get` |
| [YouTube 频道搜索](https://dataxapi.com/zh/apis/youtube/channels/search/?ref=gh-youtube-api) | 按搜索词找 YouTube 频道：名称、账号名、简介、订阅数、是否认证。 | $0.002 一次 | `youtube.channels.search` |
| [YouTube 频道视频](https://dataxapi.com/zh/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | 按频道编号或账号名取一页该 YouTube 频道的视频或 Shorts，可按最新或最热排：标题、简介、发布时间、播放数、点赞数、时长。 | $0.002 一次 | `youtube.channels.videos.list` |
| [YouTube 频道帖子](https://dataxapi.com/zh/apis/youtube/channels/posts/list/?ref=gh-youtube-api) | 按频道编号或账号名取一页该 YouTube 频道“帖子”栏（原“社区”）里的帖子，从最新的开始：正文、图片、点赞数、附带的视频。 | $0.002 一次 | `youtube.channels.posts.list` |

### 评论

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [YouTube 评论回复](https://dataxapi.com/zh/apis/youtube/comments/replies/list/?ref=gh-youtube-api) | 用评论列表给的回复标识，取一页这条 YouTube 评论下的回复：正文、回复者、点赞数。 | $0.002 一次 | `youtube.comments.replies.list` |

### 视频

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [YouTube 视频评论](https://dataxapi.com/zh/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | 按视频编号或链接取一页 YouTube 评论，可按热门或最新排：正文、评论者、点赞数、回复数，以及取回复用的标识。 | $0.002 一次 | `youtube.videos.comments.list` |
| [YouTube 视频详情](https://dataxapi.com/zh/apis/youtube/videos/get/?ref=gh-youtube-api) | 按视频编号或链接取一个 YouTube 视频：标题、简介、频道、发布时间、播放数、点赞数、评论数、时长，作者设的标签和分类。 | $0.001 一次 | `youtube.videos.get` |
| [YouTube 视频搜索](https://dataxapi.com/zh/apis/youtube/videos/search/?ref=gh-youtube-api) | 按搜索词找 YouTube 视频，可按相关或播放数排、按发布时间筛：标题、频道、播放数、时长。 | $0.001 一次 | `youtube.videos.search` |
| [YouTube 视频字幕](https://dataxapi.com/zh/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | 按视频编号或链接取 YouTube 视频的字幕全文和带时间的分段，可用 lang 指定字幕语言。 | $0.002 一次 | `youtube.videos.transcript.get` |
| [YouTube 视频音频文件地址](https://dataxapi.com/zh/apis/youtube/videos/media/get/?ref=gh-youtube-api) | 用视频编号取 YouTube 视频每一档画质和音频的文件地址、分辨率、码率、大小和过期时间。 | $0.0015 一次 | `youtube.videos.media.get` |

### 内容

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [YouTube 帖子详情](https://dataxapi.com/zh/apis/youtube/posts/get/?ref=gh-youtube-api) | 按帖子编号或链接取一条 YouTube 频道帖子（原“社区”帖）：正文、频道、图片、点赞数、附带的视频。 | $0.002 一次 | `youtube.posts.get` |

### shorts

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [YouTube Shorts 搜索](https://dataxapi.com/zh/apis/youtube/shorts/search/?ref=gh-youtube-api) | 按关键词只搜 YouTube Shorts 短视频：标题、播放量和链接，一次最多 50 条，可翻页。 | $0.002 一次 | `youtube.shorts.search` |

## 真实返回长什么样

**YouTube 视频搜索**（`youtube.videos.search`，参数 `{"query":"meteor shower"}`），录下的真实返回，个人信息换成了 …：

```json
{
  "data": {
    "items": [
      {
        "id": "…",
        "url": "https://example.com/…",
        "type": "video",
        "title": "…",
        "author": {
          "id": "…",
          "username": "…",
          "name": "…",
          "avatar_url": "https://example.com/…"
        },
        "metrics": {
          "views": 1840
        },
        "images": [
          "https://example.com/…"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "example-cursor-1",
    "cursor_expires_at": "2026-10-12T19:50:45.000Z",
    "has_more": true,
    "returned": 20
  }
}
```

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 快速开始

1. [拿一把 Key](https://dataxapi.com/zh/signin/?button=gh-youtube-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
curl -G "https://api.dataxapi.com/v1/youtube/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=meteor shower'
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | 取几页结果，存成 CSV | `cd examples && python3 quickstart.py 'meteor shower'` |

更完整的小工具：

- [data-x-api/social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天自动盯 YouTube 频道和视频，有新的、涨得快的推到飞书、企业微信、钉钉、Slack、Discord
- [data-x-api/bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：批量把 YouTube 视频转成文字：贴一批链接或给一个博主，每条一份逐字稿，另有总表

## 接进 AI（MCP）

Claude Code：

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

接上以后直接用中文问，比如“帮我看看这个关键词最近一个月在抖音上的热度”。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

**要不要平台账号、Cookie 或扫码？**

不要。只要一把 DataXAPI Key，不碰你的账号，也就不存在账号被风控的问题。

**调用出错扣钱吗？**

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

**数据有多新？**

默认在你调用时从平台实时读取，返回里的 `meta.fetched_at` 写明读取时间。

**怎么翻页？**

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## English

The YouTube API from DataXAPI searches YouTube videos, Shorts and channels and reads video details, comments, transcripts and a channel's uploads as JSON. There are 12 endpoints from $0.001 a call, with no Google Cloud project and no daily quota. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-youtube-api) (free trial of up to 333 calls, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-youtube-api) · [Prices](https://dataxapi.com/prices.json?ref=gh-youtube-api)

### All 12 endpoints

#### Videos

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | Get a page of comments on a YouTube video by ID or link, top or newest first: text, commenter, likes, reply count, and the token that gets a comment's replies. | $0.002 a call | `youtube.videos.comments.list` |
| [YouTube video detail](https://dataxapi.com/apis/youtube/videos/get/?ref=gh-youtube-api) | Get one YouTube video by ID or link: title, description, channel, time published, view, like and comment counts, length, and the tags its author set and its category. | $0.001 a call | `youtube.videos.get` |
| [YouTube video search](https://dataxapi.com/apis/youtube/videos/search/?ref=gh-youtube-api) | Find YouTube videos by search terms, by relevance or by views, within a time window: title, channel, views, length. | $0.001 a call | `youtube.videos.search` |
| [YouTube video transcript](https://dataxapi.com/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | Get the transcript of a YouTube video by ID or link: the whole text and timed segments. lang chooses the language of the captions. | $0.002 a call | `youtube.videos.transcript.get` |
| [YouTube video and audio files](https://dataxapi.com/apis/youtube/videos/media/get/?ref=gh-youtube-api) | Get the file of every video and audio quality of a YouTube video by ID: address, resolution, bitrate, size and expiry. | $0.0015 a call | `youtube.videos.media.get` |

#### Posts

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [YouTube post detail](https://dataxapi.com/apis/youtube/posts/get/?ref=gh-youtube-api) | Get one YouTube channel post (once a Community post) by ID or link: text, channel, pictures, likes, the video it carries. | $0.002 a call | `youtube.posts.get` |

#### Channels

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [YouTube channel profile](https://dataxapi.com/apis/youtube/channels/get/?ref=gh-youtube-api) | Get a YouTube channel by ID or handle: name, description, subscriber count, video count, total views, and the links its About section lists (its website, its other social accounts). | $0.001 a call | `youtube.channels.get` |
| [YouTube channel search](https://dataxapi.com/apis/youtube/channels/search/?ref=gh-youtube-api) | Find YouTube channels by search terms: name, handle, description, subscriber count, verification. | $0.002 a call | `youtube.channels.search` |
| [YouTube channel videos](https://dataxapi.com/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | Get a page of a YouTube channel's videos or Shorts by channel ID or handle, newest or most viewed first: title, description, time published, views, likes, length. | $0.002 a call | `youtube.channels.videos.list` |
| [YouTube channel posts](https://dataxapi.com/apis/youtube/channels/posts/list/?ref=gh-youtube-api) | Get a page of the posts on a YouTube channel's Posts tab (once Community) by channel ID or handle, newest first: text, pictures, likes, the video a post carries. | $0.002 a call | `youtube.channels.posts.list` |

#### Comments

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [YouTube comment replies](https://dataxapi.com/apis/youtube/comments/replies/list/?ref=gh-youtube-api) | Get a page of the replies to a YouTube comment, by the replies token the comment list gives: text, replier, likes. | $0.002 a call | `youtube.comments.replies.list` |

#### Shorts

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [YouTube Shorts search](https://dataxapi.com/apis/youtube/shorts/search/?ref=gh-youtube-api) | Search only YouTube Shorts by keyword: title, views and link, up to 50 a call. | $0.002 a call | `youtube.shorts.search` |

### Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-youtube-api), then:

```bash
export DATAXAPI_API_KEY=dx_...
curl -G "https://api.dataxapi.com/v1/youtube/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=meteor shower'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.youtube.videos.search(query="meteor shower")
print(result["data"])
```

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

To watch channels and videos on YouTube every day without code, use [social-media-monitor](https://github.com/data-x-api/social-media-monitor): it reports what is new and what is growing fast, and posts it to Slack or Discord.

### Use it in Claude, Cursor or ChatGPT (MCP)

Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor, in `~/.cursor/mcp.json`:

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

ChatGPT and Claude on the web or desktop: add a custom connector with the address `https://api.dataxapi.com/mcp` and sign in to DataXAPI when asked. No key to paste.

Then ask in plain words, for example: "Get the transcript of this YouTube video, sum it up, and list what the top comments disagree with." Your AI can look up endpoints and prices free before it spends anything.

### Questions

**Do I need a Google account or a Google Cloud project?**

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

**Am I charged when a call fails?**

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

**How do I get the next page?**

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

**How is this different from the YouTube Data API?**

The [YouTube Data API](https://developers.google.com/youtube/v3/determine_quota_cost) costs nothing to call but spends a daily quota: by default 100 searches, and 10,000 units for everything else. DataXAPI has no daily quota, at $0.001 for a search, and returns the transcript of any public video that has captions.

**How do I get YouTube transcripts in bulk?**

Paste a list of links, or a channel's page, into [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): one command writes a Markdown file per video and a table, and shows the price first.

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 30b184ddb847bd12、价格版本 150；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-youtube-api) 为准。</sub>
