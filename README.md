# YouTube API without a daily quota: search, video details, transcripts, comments and channel uploads

English | [简体中文](README.zh-CN.md)

The YouTube API from DataXAPI searches YouTube videos, Shorts and channels and reads video details, comments, transcripts and a channel's uploads as JSON. There are 13 endpoints from $0.001 a call, with no Google Cloud project and no daily quota. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-youtube-api) ($0.10 of free trial credit, up to 100 calls here, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-youtube-api) · [Prices](https://dataxapi.com/pricing/?ref=gh-youtube-api) · [Connect your AI in one command](#let-your-ai-use-it-one-command)

## What you can do

| Task | Endpoint | Price | Guide |
|---|---|---|---|
| Get a video's transcript | [`youtube.videos.transcript.get`](https://dataxapi.com/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | $0.002 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/bulk-youtube-tiktok-transcripts.md) |
| Search videos by keyword | [`youtube.videos.search`](https://dataxapi.com/apis/youtube/videos/search/?ref=gh-youtube-api) | $0.001 a call |  |
| Every video of a channel | [`youtube.channels.videos.list`](https://dataxapi.com/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | $0.002 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/bulk-youtube-tiktok-transcripts.md) |
| Export the comments under a video | [`youtube.videos.comments.list`](https://dataxapi.com/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | $0.002 a call |  |
| Search Shorts | [`youtube.shorts.search`](https://dataxapi.com/apis/youtube/shorts/search/?ref=gh-youtube-api) | $0.002 a call |  |
| Subscribers and details of a channel | [`youtube.channels.get`](https://dataxapi.com/apis/youtube/channels/get/?ref=gh-youtube-api) | $0.001 a call |  |

## Let your AI use it: one command

Works for Claude Code, Codex, Cursor and WorkBuddy. [Sign up](https://dataxapi.com/signin/?button=gh-youtube-api) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; add `--undo` to remove it. Open the client again and ask:

> Get the transcript of this YouTube video, sum it up, and list what the top comments disagree with.

Looking up endpoints and prices is free, so you can have it quote first. For other clients, see [manual setup](#use-it-in-claude-cursor-or-chatgpt-mcp).

## No code: export free on the site

Open the page, paste a link and save the CSV. **No sign-up**, free, with a daily limit:

- [YouTube comment export](https://dataxapi.com/tools/youtube-comment-export/?ref=gh-youtube-api): the first 100

To export while you browse, use the [browser extension](https://dataxapi.com/tools/browser-extension/?ref=gh-youtube-api): one click saves comments, posts and search results to Excel, pay per use past the free part.

## Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-youtube-api), put it in `DATAXAPI_API_KEY`, then:

```bash
# YouTube video search: $0.001 a call
curl -G "https://api.dataxapi.com/v1/youtube/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=meteor shower'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.youtube.videos.search(query="meteor shower")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

Or run the script in `examples/`: Python 3.9 or later and nothing else. It tells you the cost first and makes the calls only when you add `--yes`.

| Script | What it does | Command |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | Takes a few pages and saves them as CSV | `cd examples && python3 quickstart.py 'meteor shower' --english` |

To watch channels and videos on YouTube every day without code, use [social-media-monitor](https://github.com/data-x-api/social-media-monitor): it reports what is new and what is growing fast, and posts it to Slack or Discord.

## What you get

A real call of 2026-12-25, `youtube.videos.search` with `query=espresso machine review`: 20 items for $0.001. Some of them:

| Content | Views |
|---|---:|
| The Best Espresso Machines 2026 Review: Results After Months of Testing | 49,940 |
| Best Espresso Machines (Beginner to Advanced) ｜ Gear Heads | 328,709 |
| Espresso kicked my ASS! My Honest Breville Barista Espress Machine Revie… | 32,094 |
| Too Good to Be True? Ninja Luxe Café Review | 320,695 |
| The Fellow ES1 Espresso Machine Review | 970,777 |

Fields of each item: `id`, `url`, `type`, `title`, `author.id`, `author.name`, `author.avatar_url`, `metrics.views`, `images`.

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

## All 13 endpoints

| Group | Endpoint | What you get | Price | ID |
|---|---|---|---|---|
| Videos | [YouTube video transcript](https://dataxapi.com/apis/youtube/videos/transcript/get/?ref=gh-youtube-api) | Get the transcript of a YouTube video by ID or link: the whole text and timed segments. lang chooses the language of the captions. | $0.002 a call | `youtube.videos.transcript.get` |
| Videos | [YouTube video search](https://dataxapi.com/apis/youtube/videos/search/?ref=gh-youtube-api) | Find YouTube videos by search terms, by relevance or by views, within a time window: title, channel, views, length. | $0.001 a call | `youtube.videos.search` |
| Videos | [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list/?ref=gh-youtube-api) | Get a page of comments on a YouTube video by ID or link, top or newest first: text, commenter, likes, reply count, and the token that gets a comment's replies. | $0.002 a call | `youtube.videos.comments.list` |
| Videos | [YouTube video detail](https://dataxapi.com/apis/youtube/videos/get/?ref=gh-youtube-api) | Get one YouTube video by ID or link: title, description, channel, time published, view, like and comment counts, length, and the tags its author set and its category. | $0.001 a call | `youtube.videos.get` |
| Videos | [YouTube video and audio files](https://dataxapi.com/apis/youtube/videos/media/get/?ref=gh-youtube-api) | Get the file of every video and audio quality of a YouTube video by ID: address, resolution, bitrate, size and expiry. | $0.0015 a call | `youtube.videos.media.get` |
| Videos | [YouTube most replayed segments](https://dataxapi.com/apis/youtube/videos/replays/list/?ref=gh-youtube-api) | Get about 100 replay intervals with relative intensity, start and duration in milliseconds. | $0.003 a call | `youtube.videos.replays.list` |
| Posts | [YouTube post detail](https://dataxapi.com/apis/youtube/posts/get/?ref=gh-youtube-api) | Get one YouTube channel post (once a Community post) by ID or link: text, channel, pictures, likes, the video it carries. | $0.002 a call | `youtube.posts.get` |
| Channels | [YouTube channel videos](https://dataxapi.com/apis/youtube/channels/videos/list/?ref=gh-youtube-api) | Get a page of a YouTube channel's videos or Shorts by channel ID or handle, newest or most viewed first: title, description, time published, views, likes, length. | $0.002 a call | `youtube.channels.videos.list` |
| Channels | [YouTube channel profile](https://dataxapi.com/apis/youtube/channels/get/?ref=gh-youtube-api) | Get a YouTube channel by ID or handle: name, description, subscriber count, video count, total views, and the links its About section lists (its website, its other social accounts). | $0.001 a call | `youtube.channels.get` |
| Channels | [YouTube channel search](https://dataxapi.com/apis/youtube/channels/search/?ref=gh-youtube-api) | Find YouTube channels by search terms: name, handle, description, subscriber count, verification. | $0.002 a call | `youtube.channels.search` |
| Channels | [YouTube channel posts](https://dataxapi.com/apis/youtube/channels/posts/list/?ref=gh-youtube-api) | Get a page of the posts on a YouTube channel's Posts tab (once Community) by channel ID or handle, newest first: text, pictures, likes, the video a post carries. | $0.002 a call | `youtube.channels.posts.list` |
| Comments | [YouTube comment replies](https://dataxapi.com/apis/youtube/comments/replies/list/?ref=gh-youtube-api) | Get a page of the replies to a YouTube comment, by the replies token the comment list gives: text, replier, likes. | $0.002 a call | `youtube.comments.replies.list` |
| Shorts | [YouTube Shorts search](https://dataxapi.com/apis/youtube/shorts/search/?ref=gh-youtube-api) | Search only YouTube Shorts by keyword: title, views and link, up to 50 a call. | $0.002 a call | `youtube.shorts.search` |

## Use it in Claude, Cursor or ChatGPT (MCP)

The one-command way is [above](#let-your-ai-use-it-one-command). To set it up by hand, get a key first. Claude Code:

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

## Questions

### Do I need a Google account or a Google Cloud project?

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

### How is this different from the YouTube Data API?

The [YouTube Data API](https://developers.google.com/youtube/v3/determine_quota_cost) costs nothing to call but spends a daily quota: by default 100 searches, and 10,000 units for everything else. DataXAPI has no daily quota, at $0.001 for a search, and returns the transcript of any public video that has captions.

### How do I get YouTube transcripts in bulk?

Paste a list of links, or a channel's page, into [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): one command writes a Markdown file per video and a table, and shows the price first.

### Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services

1,000 posts or videos from each of the five platforms come to $0.05 (a YouTube search) up to $0.168 (an Instagram account's posts) with DataXAPI, on one key, paid by the call with no subscription. Four examples on Apify’s free plan cost $1.15 to $4.00 per 1,000, Bright Data $1.5. The platforms' own APIs: X charges $5 per 1,000; YouTube is free within a daily quota; TikTok's, Instagram's and Reddit's take a review or are closed to commercial use (each read on its own pages on 2026-12-27). The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/social-media-data-api-price-per-1000-posts/?ref=gh-youtube-api

### How to monitor competitors on TikTok, Instagram, YouTube and X every day

About $1.8 a month for five accounts on each of the four: put their handles in a text file and run the open-source tool social-media-monitor once a day. It tells you who posted something new and which post is growing fast, from what to what, and sends the report to Slack or Discord. The data is read through DataXAPI, so you need no account or developer app on any of the platforms. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/monitor-competitors-tiktok-instagram-youtube-x/?ref=gh-youtube-api

### Am I charged when a call fails?

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

### How do I get the next page?

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

## Related repositories

- [social-media-export](https://github.com/data-x-api/social-media-export): export posts and comments from 15 platforms by keyword to CSV and JSON
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): transcripts of YouTube, TikTok and Chinese videos in bulk
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor): watch accounts and keywords every day, reports to Slack or Discord
- [youtube-transcript-fallback](https://github.com/data-x-api/youtube-transcript-fallback): keeps youtube-transcript-api code working when YouTube blocks the server
- [viral-video-finder](https://github.com/data-x-api/viral-video-finder): viral videos in any niche from creators with few followers, ranked by outlier score
- Other platforms: [Douyin](https://github.com/data-x-api/douyin-api), [Xiaohongshu (RedNote)](https://github.com/data-x-api/xiaohongshu-api), [WeChat](https://github.com/data-x-api/wechat-api), [WeChat Channels](https://github.com/data-x-api/wechat-channels-api), [Weibo](https://github.com/data-x-api/weibo-api), [Bilibili](https://github.com/data-x-api/bilibili-api), [Zhihu](https://github.com/data-x-api/zhihu-api), [Kuaishou](https://github.com/data-x-api/kuaishou-api), [AI answers](https://github.com/data-x-api/ai-answers-api), [E-commerce](https://github.com/data-x-api/ecommerce-data-api), [TikTok](https://github.com/data-x-api/tiktok-api), [X (Twitter)](https://github.com/data-x-api/x-twitter-api), [Reddit](https://github.com/data-x-api/reddit-api), [Instagram](https://github.com/data-x-api/instagram-api), [Ad libraries](https://github.com/data-x-api/ad-library-api)
- [Guides and every endpoint's page](https://github.com/data-x-api/dataxapi)

## License

MIT

<sub>Endpoints and prices from the DataXAPI catalog d47997e3f68b38b0, price book 197; [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-youtube-api) has the current ones.</sub>
