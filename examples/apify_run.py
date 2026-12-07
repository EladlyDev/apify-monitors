"""Tiny helper: run an Apify Actor and return its results. Standard library only.

Set APIFY_TOKEN in the environment (get one at https://console.apify.com/settings/integrations).
"""
import json
import os
import urllib.request


def run(actor: str, run_input: dict, timeout: int = 300) -> list[dict]:
    """Runs e.g. 'eladlydev/google-news-monitor' and returns the dataset items."""
    url = f"https://api.apify.com/v2/acts/{actor.replace('/', '~')}/run-sync-get-dataset-items"
    req = urllib.request.Request(
        url,
        data=json.dumps(run_input).encode(),
        headers={'Content-Type': 'application/json', 'Authorization': f"Bearer {os.environ['APIFY_TOKEN']}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def post_json(url: str, payload: dict) -> None:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
    urllib.request.urlopen(req, timeout=30).read()
