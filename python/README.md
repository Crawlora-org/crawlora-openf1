# crawlora-openf1 — OpenF1 API client for Python

Python client for Crawlora's hosted OpenF1 API. It exposes 18 API endpoints covering Formula 1 meetings, session results, lap data, telemetry, positions, and team radio. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-homepage); the package does not run a browser or scrape
OpenF1 locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
OpenF1 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-pricing)

## Install

```sh
python -m pip install crawlora-openf1
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_openf1 import OpenF1Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with OpenF1Client(api_key=api_key) as client:
    result_1 = client.meetings(year=2025, country_name='Japan')
    print(result_1)
    result_2 = client.sessions(year=2025, country_name='Japan')
    print(result_2)
```

The package also exports `Client` as an alias for `OpenF1Client`. Operation
methods are available directly in snake_case and through the `openf1`
group. The async package client is `AsyncOpenF1Client`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-openf1/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_openf1 import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.meetings(year=2025, country_name='Japan')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-openf1/blob/main/examples/python.py) for a complete usage example.

## Supported OpenF1 API endpoints

This package exposes every route below through direct snake_case methods and the `openf1` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/openf1/car-data` | `openf1-car-data` | OpenF1 Formula 1 car telemetry samples |
| `GET` | `/openf1/championship-drivers` | `openf1-championship-drivers` | OpenF1 Formula 1 driver championship standings |
| `GET` | `/openf1/championship-teams` | `openf1-championship-teams` | OpenF1 Formula 1 team championship standings |
| `GET` | `/openf1/drivers` | `openf1-drivers` | OpenF1 Formula 1 drivers in a session or meeting |
| `GET` | `/openf1/intervals` | `openf1-intervals` | OpenF1 Formula 1 interval and gap measurements |
| `GET` | `/openf1/laps` | `openf1-laps` | OpenF1 Formula 1 lap times and sectors |
| `GET` | `/openf1/location` | `openf1-location` | OpenF1 Formula 1 car position samples |
| `GET` | `/openf1/meetings` | `openf1-meetings` | OpenF1 Formula 1 meetings by season and filters |
| `GET` | `/openf1/overtakes` | `openf1-overtakes` | OpenF1 Formula 1 overtakes |
| `GET` | `/openf1/pit` | `openf1-pit` | OpenF1 Formula 1 pit lane entries |
| `GET` | `/openf1/position` | `openf1-position` | OpenF1 Formula 1 driver position changes |
| `GET` | `/openf1/race-control` | `openf1-race-control` | OpenF1 Formula 1 race control messages |
| `GET` | `/openf1/session-result` | `openf1-session-result` | OpenF1 Formula 1 session classification |
| `GET` | `/openf1/sessions` | `openf1-sessions` | OpenF1 Formula 1 sessions by season and filters |
| `GET` | `/openf1/starting-grid` | `openf1-starting-grid` | OpenF1 Formula 1 starting grid |
| `GET` | `/openf1/stints` | `openf1-stints` | OpenF1 Formula 1 stints and tyre compounds |
| `GET` | `/openf1/team-radio` | `openf1-team-radio` | OpenF1 Formula 1 team radio recordings |
| `GET` | `/openf1/weather` | `openf1-weather` | OpenF1 Formula 1 track weather samples |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
