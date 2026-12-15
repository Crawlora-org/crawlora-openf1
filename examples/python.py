import os

from crawlora_openf1 import OpenF1Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with OpenF1Client(api_key=api_key) as client:
    meetings = client.meetings(year=2025, country_name='Japan')
    print('meetings', meetings)
    sessions = client.sessions(year=2025, country_name='Japan')
    print('sessions', sessions)
