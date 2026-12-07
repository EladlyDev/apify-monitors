"""YouTube -> plain text: print a video's transcript, ready to paste into an AI model.

Usage: python youtube_transcript.py https://www.youtube.com/watch?v=8jPQjjsBbIc
Env: APIFY_TOKEN
"""
import sys

from apify_run import run

videos = run('eladlydev/youtube-transcript-scraper', {'videos': sys.argv[1:], 'outputFormats': ['segments']})
for v in videos:
    print(f"# {v['title']} ({v['channelName']})\n")
    print(' '.join(s['text'] for s in v.get('segments') or []), '\n')
