# Crawlora OpenF1 API client for PHP (`crawlora/openf1`)

This PHP package calls Crawlora's hosted OpenF1 API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering Formula 1 meetings, session results, lap data, telemetry, positions, and team radio. It does not call or scrape OpenF1 directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-pricing)

## Install

```sh
composer require crawlora/openf1
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Openf1\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("openf1-meetings", ['year' => 2025, 'country_name' => 'Japan']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 18 API operations.

## Supported OpenF1 API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-openf1). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md).
