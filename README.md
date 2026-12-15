# OpenF1 clients for Crawlora

Official Crawlora client packages for the hosted OpenF1 API. Access 18 API endpoints covering Formula 1 meetings, session results, lap data, telemetry, positions, and team radio from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape OpenF1 locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by OpenF1 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/openf1`](javascript/README.md)
- Python: [`crawlora-openf1`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-openf1`](go.mod)
- Ruby: [`crawlora-openf1`](ruby/README.md)
- Java: [`net.crawlora:crawlora-openf1:0.1.0`](java/README.md)
- PHP: [`crawlora/openf1`](php/README.md)
- Rust: [`crawlora-openf1`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 18 selected public OpenF1 API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
