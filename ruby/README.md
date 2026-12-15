# Crawlora OpenF1 API client for Ruby (`crawlora-openf1`)

This Ruby gem calls Crawlora's hosted OpenF1 API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering Formula 1 meetings, session results, lap data, telemetry, positions, and team radio; it does not call or scrape OpenF1 directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-pricing)

## Install

```ruby
gem "crawlora-openf1"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/openf1"

client = Crawlora::Openf1::Client.new
result = client.request("openf1-meetings", JSON.parse("{\"year\": 2025, \"country_name\": \"Japan\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 18 API operations.

```ruby
client = Crawlora::Openf1::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported OpenF1 API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-openf1) for account setup, the API operation reference, and release history.
