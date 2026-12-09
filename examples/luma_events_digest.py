"""Luma -> Markdown: a "what's on this week" list of AI and tech events in your cities.

Env: APIFY_TOKEN
"""
from collections import defaultdict

from apify_run import run

events = run('eladlydev/luma-events-monitor', {
    'sources': ['https://luma.com/sf', 'https://luma.com/nyc'],
    'topics': ['ai', 'tech'],
    'startsWithinDays': 7,
    'hideSoldOut': True,
    'maxEventsPerSource': 40,
    'monitorName': 'weekly-digest',
})

by_city = defaultdict(list)
for e in sorted(events, key=lambda e: e['startAt']):
    by_city[e['featuredCity'] or e['city'] or 'Other'].append(e)

lines = ['# Events this week', '']
for city, items in by_city.items():
    lines += [f'## {city}', '']
    for e in items:
        price = 'free' if e['isFree'] else (f"{e['price']:g} {e['currency']}" if e['price'] else 'paid')
        where = e['venue'] or e['neighborhood'] or e['city'] or ''
        lines.append(f"- {e['startAt'][:10]} · [{e['name']}]({e['url']}) · {where} · {price} · by {e['organizer']}")
    lines.append('')
open('events.md', 'w', encoding='utf-8').write('\n'.join(lines))
print(f'wrote {len(events)} events to events.md')
