"""Facebook Marketplace -> Telegram: message me new listings and price drops.

Run it from cron every 15 minutes. Only listings that are new or cheaper since the last run are returned,
so every message is something you have not seen.

Env: APIFY_TOKEN, TELEGRAM_BOT_TOKEN (from @BotFather), TELEGRAM_CHAT_ID
"""
import os

from apify_run import post_json, run

items = run('eladlydev/facebook-marketplace-monitor', {
    'searchQueries': ['iphone 15 pro'],
    'locations': ['Los Angeles'],
    'maxPrice': 700,
    'maxResults': 50,
    'monitorMode': 'newOrPriceChanged',
    'monitorName': 'iphone-la',          # keep this the same between runs
})

for it in items:
    was = f" (was {it['previousPrice']})" if it.get('previousPrice') else ''
    text = f"{it['title']}\n{it['priceText']}{was} - {it.get('locationText') or ''}\n{it['url']}"
    post_json(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
              {'chat_id': os.environ['TELEGRAM_CHAT_ID'], 'text': text})
print(f'sent {len(items)} listings')
