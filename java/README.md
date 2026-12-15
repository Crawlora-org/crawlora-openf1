# Crawlora OpenF1 API client for Java

The official Java client for Crawlora's hosted OpenF1 API. It exposes 18 endpoints covering Formula 1 meetings, session results, lap data, telemetry, positions, and team radio. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-openf1</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-console) to get an API key.

```java
import net.crawlora.openf1.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.meetings(Map.ofEntries(Map.entry("year", 2025), Map.entry("country_name", "Japan")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported OpenF1 API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-openf1/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-openf1)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-java-api-docs)
