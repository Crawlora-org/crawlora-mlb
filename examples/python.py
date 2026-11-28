import os

from crawlora_mlb import MLBClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MLBClient(api_key=api_key) as client:
    discovery = client.discovery()
    print('discovery', discovery)
    editorial_feed = client.editorial_feed(slug='mlb')
    print('editorial_feed', editorial_feed)
