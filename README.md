# Web monitors on Apify: get only what is new

Twelve ready-to-run scrapers and monitors by [EladlyDev](https://apify.com/eladlydev). Each one reads public pages without a login, returns clean JSON, and can run on a schedule so that every run returns **only what changed since the last run**: new listings, new ads, new jobs, new posts, new articles, new events.

Pay per result, no subscription. Works from the Apify Console, the API, n8n, Make, Zapier, and as a tool for AI agents through the [Apify MCP server](https://docs.apify.com/platform/integrations/mcp).

| Monitor | What you get |
|---|---|
| [Facebook Marketplace Scraper & Price Drop Monitor](https://apify.com/eladlydev/facebook-marketplace-monitor) | New listings and price drops in any city, no login. Price, location, photos, link. |
| [Threads Scraper & Keyword Monitor](https://apify.com/eladlydev/threads-keyword-monitor) | Only new Threads posts for your keywords, hashtags or profiles, no login. |
| [Google Ads Transparency Scraper & New Ads Monitor](https://apify.com/eladlydev/google-ads-transparency-monitor) | Every ad a competitor runs on Google Search, YouTube and Shopping, by domain or advertiser. |
| [Facebook Ad Library Scraper & New Ads Monitor](https://apify.com/eladlydev/meta-ad-library-monitor) | Facebook and Instagram ads by keyword or page: text, media, links, dates. Only new ads on schedule. |
| [LinkedIn Ad Library Scraper & New Ads Monitor](https://apify.com/eladlydev/linkedin-ad-library-monitor) | LinkedIn ads by keyword or advertiser: text, media, landing page, dates, EU impressions and targeting. |
| [Career Site Jobs Scraper](https://apify.com/eladlydev/career-site-jobs-monitor) | Open jobs from Greenhouse, Lever, Ashby, Workday, Workable, SmartRecruiters, Recruitee, Teamtailor and Breezy in one format. Only new jobs on schedule. |
| [Google News Scraper & New Articles Monitor](https://apify.com/eladlydev/google-news-monitor) | Google News by keyword, topic or publisher with the real publisher link and optional full article text. |
| [Shopify App Store Reviews Scraper & New Reviews Monitor](https://apify.com/eladlydev/shopify-app-reviews-monitor) | Reviews of any Shopify app with rating, text, store, country and developer replies; alerts on new or low-star reviews. |
| [Luma Events Scraper & New Events Monitor](https://apify.com/eladlydev/luma-events-monitor) | Luma (lu.ma) events by city, topic or organizer calendar with dates, venues, prices, sold-out status and hosts; alerts on newly listed events. |
| [Telegram Channel Scraper & New Post Monitor](https://apify.com/eladlydev/telegram-channel-monitor) | Posts from public Telegram channels without an account or API key: text, views, reactions, media, links. |
| [Pinterest Search Scraper & New Pins Monitor](https://apify.com/eladlydev/pinterest-search-monitor) | Pins by keyword with full-size image, video links, creator and board. Only new pins on schedule. |
| [YouTube Transcript Scraper](https://apify.com/eladlydev/youtube-transcript-scraper) | Transcripts in bulk with timestamps, plain text and SRT, any language, optional translation. |

## Run one from the API

One call starts a run and returns the results. Get a token at [console.apify.com](https://console.apify.com/settings/integrations).

```bash
curl -X POST "https://api.apify.com/v2/acts/eladlydev~facebook-marketplace-monitor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"searchQueries":["iphone 15 pro"],"locations":["Los Angeles"],"maxResults":50,"monitorMode":"newOrPriceChanged"}'
```

```python
from apify_client import ApifyClient

client = ApifyClient('YOUR_APIFY_TOKEN')
run = client.actor('eladlydev/pinterest-search-monitor').call(run_input={'searches':['living room decor ideas'],'maxResultsPerSearch':50})
for item in client.dataset(run['defaultDatasetId']).iterate_items():
    print(item['title'], item['url'])
```

## Ready-made recipes

**Live demos** (free sites rebuilt daily from these Actors): [AI Jobs Radar](https://eladlydev.github.io/ai-jobs-radar/) (Career Site Jobs Monitor, [source](https://github.com/EladlyDev/ai-jobs-radar)), [AI & Tech Events Radar](https://eladlydev.github.io/events-radar/) (Luma Events Monitor, [source](https://github.com/EladlyDev/events-radar)), [B2B Ads Radar](https://eladlydev.github.io/b2b-ads-radar/) (LinkedIn Ad Library Monitor, [source](https://github.com/EladlyDev/b2b-ads-radar)), [Shopify App Radar](https://eladlydev.github.io/shopify-app-radar/) (Shopify App Store Reviews Scraper, [source](https://github.com/EladlyDev/shopify-app-radar)).

Small Python scripts in [`examples/`](examples) (standard library only, set `APIFY_TOKEN` and run):

| Script | What it does |
|---|---|
| [`marketplace_to_telegram.py`](examples/marketplace_to_telegram.py) | Sends new Facebook Marketplace listings and price drops to a Telegram chat. |
| [`competitor_ads_to_slack.py`](examples/competitor_ads_to_slack.py) | Posts a competitor's new Facebook and Instagram ads to Slack. |
| [`new_jobs_to_csv.py`](examples/new_jobs_to_csv.py) | Appends newly posted jobs from company career pages to a CSV file. |
| [`youtube_transcript.py`](examples/youtube_transcript.py) | Prints a YouTube video's transcript as plain text. |
| [`news_digest.py`](examples/news_digest.py) | Builds a Markdown news digest for your topics from Google News. |
| [`shopify_reviews_to_slack.py`](examples/shopify_reviews_to_slack.py) | Posts every new review of your Shopify app (and competitors') to Slack. |
| [`luma_events_digest.py`](examples/luma_events_digest.py) | Builds a "what's on this week" Markdown list of AI and tech events from Luma. |

## Monitor mode

Every monitor remembers what it returned before. Set `monitorMode` to `new` (or `newOrPriceChanged` for Marketplace), give the run a stable `monitorName`, and put it on an Apify schedule. The first run returns everything; later runs return only new items, so you pay only for what is new and can pipe the output straight to Slack, Telegram, email or a spreadsheet.

## Use with AI agents

Add any of these as a tool in Claude, ChatGPT or another MCP client through the Apify MCP server, for example `eladlydev/google-news-monitor`. Input and output schemas are declared, so the agent knows every field.

## Questions and requests

Open an issue here or on the Actor's page on Apify. Requests for new sources and fields are welcome.
