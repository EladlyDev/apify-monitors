"""Google News -> Markdown digest: today's articles for the topics you follow, with real publisher links.

Env: APIFY_TOKEN
"""
from collections import defaultdict

from apify_run import run

articles = run('eladlydev/google-news-monitor', {
    'searches': ['artificial intelligence', 'electric vehicles'],
    'publishedWithin': 'day',
    'maxResultsPerSearch': 15,
})

by_topic = defaultdict(list)
for a in articles:
    by_topic[a['search']].append(a)
for topic, rows in by_topic.items():
    print(f'## {topic}\n')
    for a in rows:
        print(f"- [{a['title']}]({a['url']}) - {a['source']}")
    print()
