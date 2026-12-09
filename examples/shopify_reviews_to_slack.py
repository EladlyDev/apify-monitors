"""Shopify App Store -> Slack: post every new review of your app (and your competitors').

Run it on a schedule (cron, GitHub Actions). Each run returns only reviews not seen before.

Env: APIFY_TOKEN, SLACK_WEBHOOK_URL (optional: without it the reviews are printed)
"""
import os

from apify_run import post_json, run

reviews = run('eladlydev/shopify-app-reviews-monitor', {
    'apps': ['https://apps.shopify.com/klaviyo-email-marketing', 'judgeme'],
    'monitorMode': 'new',
    'maxReviewsPerApp': 30,
    'onlyWithText': True,
    'monitorName': 'my-review-watch',
})

hook = os.environ.get('SLACK_WEBHOOK_URL')
for r in reviews:
    stars = '★' * r['rating'] + '☆' * (5 - r['rating'])
    line = f"{stars} {r['appName']} | {r['storeName']} ({r['storeCountry']}, {r['date']})\n{r['text']}\n{r['reviewUrl']}"
    if hook:
        post_json(hook, {'text': line})
    else:
        print(line, end='\n\n')
print(f'{len(reviews)} new reviews')
