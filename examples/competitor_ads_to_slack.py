"""Meta Ad Library -> Slack: post the new Facebook and Instagram ads a competitor launched.

Run it once a day. Only ads that were not in the library on the previous run are returned.

Env: APIFY_TOKEN, SLACK_WEBHOOK_URL (an incoming webhook)
"""
import os

from apify_run import post_json, run

BRANDS = ['gymshark', 'allbirds']

ads = run('eladlydev/meta-ad-library-monitor', {
    'searches': BRANDS,
    'monitorMode': 'new',
    'maxResultsPerSearch': 30,
    'monitorName': 'competitor-ads',
})

for ad in ads:
    body = (ad.get('bodyText') or '')[:300]
    post_json(os.environ['SLACK_WEBHOOK_URL'], {
        'text': f"*{ad['pageName']}* started a new {ad.get('displayFormat', 'ad').lower()} ad\n>{body}\n{ad['url']}",
    })
print(f'posted {len(ads)} new ads')
