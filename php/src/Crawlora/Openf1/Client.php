<?php

declare(strict_types=1);

namespace Crawlora\Openf1;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'openf1';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 18;
    public const OPERATION_IDS = ["openf1-car-data", "openf1-championship-drivers", "openf1-championship-teams", "openf1-drivers", "openf1-intervals", "openf1-laps", "openf1-location", "openf1-meetings", "openf1-overtakes", "openf1-pit", "openf1-position", "openf1-race-control", "openf1-session-result", "openf1-sessions", "openf1-starting-grid", "openf1-stints", "openf1-team-radio", "openf1-weather"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"openf1-car-data": {"bodyParam": null, "bodyRequired": false, "id": "openf1-car-data", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"description": "Inclusive minimum speed in km/h example(315)", "in": "query", "name": "speed_gte", "type": "integer", "x-example": 315}, {"description": "Inclusive maximum speed in km/h", "in": "query", "name": "speed_lte", "type": "integer"}, {"description": "Inclusive minimum engine RPM", "in": "query", "name": "rpm_gte", "type": "integer"}, {"description": "Inclusive maximum engine RPM", "in": "query", "name": "rpm_lte", "type": "integer"}, {"description": "Inclusive minimum throttle percentage", "in": "query", "name": "throttle_gte", "type": "integer"}, {"description": "Inclusive maximum throttle percentage", "in": "query", "name": "throttle_lte", "type": "integer"}, {"description": "Exact gear, 0 to 8", "in": "query", "name": "n_gear", "type": "integer"}, {"description": "Exact DRS status code", "in": "query", "name": "drs", "type": "integer"}, {"description": "Brake flag, 0 or 1", "in": "query", "name": "brake", "type": "integer"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, date, rpm, speed, n_gear, throttle, brake, drs.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/car-data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "speed_gte", "type": "integer"}, {"in": "query", "name": "speed_lte", "type": "integer"}, {"in": "query", "name": "rpm_gte", "type": "integer"}, {"in": "query", "name": "rpm_lte", "type": "integer"}, {"in": "query", "name": "throttle_gte", "type": "integer"}, {"in": "query", "name": "throttle_lte", "type": "integer"}, {"in": "query", "name": "n_gear", "type": "integer"}, {"in": "query", "name": "drs", "type": "integer"}, {"in": "query", "name": "brake", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-championship-drivers": {"bodyParam": null, "bodyRequired": false, "id": "openf1-championship-drivers", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, position_start, position_current, points_start, points_current.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/championship-drivers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-championship-teams": {"bodyParam": null, "bodyRequired": false, "id": "openf1-championship-teams", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Team name exactly as the source reports it example(McLaren)", "in": "query", "name": "team_name", "type": "string", "x-example": "McLaren"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, team_name, position_start, position_current, points_start, points_current.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/championship-teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "team_name", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-drivers": {"bodyParam": null, "bodyRequired": false, "id": "openf1-drivers", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Team name exactly as the source reports it example(McLaren)", "in": "query", "name": "team_name", "type": "string", "x-example": "McLaren"}, {"description": "Three-letter driver acronym example(NOR)", "in": "query", "name": "name_acronym", "type": "string", "x-example": "NOR"}, {"description": "Full driver name example(Lando NORRIS)", "in": "query", "name": "full_name", "type": "string", "x-example": "Lando NORRIS"}, {"description": "Three-letter country code example(BRA)", "in": "query", "name": "country_code", "type": "string", "x-example": "BRA"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, broadcast_name, full_name, name_acronym, team_name, team_colour, first_name, last_name, headshot_url, country_code.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/drivers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "team_name", "type": "string"}, {"in": "query", "name": "name_acronym", "type": "string"}, {"in": "query", "name": "full_name", "type": "string"}, {"in": "query", "name": "country_code", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-intervals": {"bodyParam": null, "bodyRequired": false, "id": "openf1-intervals", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"description": "Exclusive minimum gap to the car ahead, in seconds", "in": "query", "name": "interval_gt", "type": "number"}, {"description": "Exclusive maximum gap to the car ahead, in seconds", "in": "query", "name": "interval_lt", "type": "number"}, {"description": "Exclusive minimum gap to the leader, in seconds", "in": "query", "name": "gap_to_leader_gt", "type": "number"}, {"description": "Exclusive maximum gap to the leader, in seconds", "in": "query", "name": "gap_to_leader_lt", "type": "number"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, gap_to_leader, interval, date.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/intervals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "interval_gt", "type": "number"}, {"in": "query", "name": "interval_lt", "type": "number"}, {"in": "query", "name": "gap_to_leader_gt", "type": "number"}, {"in": "query", "name": "gap_to_leader_lt", "type": "number"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-laps": {"bodyParam": null, "bodyRequired": false, "id": "openf1-laps", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Lap number within the session, starting at 1 example(8)", "in": "query", "name": "lap_number", "type": "integer", "x-example": 8}, {"description": "Only pit-out laps", "in": "query", "name": "is_pit_out_lap", "type": "boolean"}, {"description": "Inclusive minimum lap duration, in seconds", "in": "query", "name": "lap_duration_gte", "type": "number"}, {"description": "Inclusive maximum lap duration, in seconds", "in": "query", "name": "lap_duration_lte", "type": "number"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, lap_number, date_start, duration_sector_1, duration_sector_2, duration_sector_3, i1_speed, i2_speed, is_pit_out_lap, lap_duration, st_speed.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/laps", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "lap_number", "type": "integer"}, {"in": "query", "name": "is_pit_out_lap", "type": "boolean"}, {"in": "query", "name": "lap_duration_gte", "type": "number"}, {"in": "query", "name": "lap_duration_lte", "type": "number"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-location": {"bodyParam": null, "bodyRequired": false, "id": "openf1-location", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, date, x, y, z.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/location", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-meetings": {"bodyParam": null, "bodyRequired": false, "id": "openf1-meetings", "method": "GET", "params": [{"description": "Four-digit season year; the source serves 2023 onwards example(2024)", "in": "query", "name": "year", "type": "integer", "x-example": 2024}, {"description": "Country name exactly as the source reports it example(Brazil)", "in": "query", "name": "country_name", "type": "string", "x-example": "Brazil"}, {"description": "Three-letter country code example(BRA)", "in": "query", "name": "country_code", "type": "string", "x-example": "BRA"}, {"description": "Meeting name exactly as the source reports it example(Singapore Grand Prix)", "in": "query", "name": "meeting_name", "type": "string", "x-example": "Singapore Grand Prix"}, {"description": "Circuit key from openf1-meetings example(14)", "in": "query", "name": "circuit_key", "type": "integer", "x-example": 14}, {"description": "Circuit short name example(Interlagos)", "in": "query", "name": "circuit_short_name", "type": "string", "x-example": "Interlagos"}, {"description": "Circuit type, one of Permanent, Temporary - Road, Temporary - Street", "enum": ["Permanent", "Temporary - Road", "Temporary - Street"], "in": "query", "name": "circuit_type", "type": "string"}, {"description": "City or geographical location of the meeting example(São Paulo)", "in": "query", "name": "location", "type": "string", "x-example": "São Paulo"}, {"description": "Cancelled flag filter", "in": "query", "name": "is_cancelled", "type": "boolean"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, meeting_name, meeting_official_name, location, country_key, country_code, country_name, country_flag, circuit_key, circuit_short_name, circuit_type, circuit_info_url, circuit_image, gmt_offset, date_start, date_end, year, is_cancelled.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/meetings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "country_name", "type": "string"}, {"in": "query", "name": "country_code", "type": "string"}, {"in": "query", "name": "meeting_name", "type": "string"}, {"in": "query", "name": "circuit_key", "type": "integer"}, {"in": "query", "name": "circuit_short_name", "type": "string"}, {"enum": ["Permanent", "Temporary - Road", "Temporary - Street"], "in": "query", "name": "circuit_type", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "is_cancelled", "type": "boolean"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-overtakes": {"bodyParam": null, "bodyRequired": false, "id": "openf1-overtakes", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Number of the driver who gained the position example(63)", "in": "query", "name": "overtaking_driver_number", "type": "integer", "x-example": 63}, {"description": "Number of the driver who lost the position example(4)", "in": "query", "name": "overtaken_driver_number", "type": "integer", "x-example": 4}, {"description": "Exact position, starting at 1", "in": "query", "name": "position", "type": "integer"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, overtaking_driver_number, overtaken_driver_number, date, position.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/overtakes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "overtaking_driver_number", "type": "integer"}, {"in": "query", "name": "overtaken_driver_number", "type": "integer"}, {"in": "query", "name": "position", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-pit": {"bodyParam": null, "bodyRequired": false, "id": "openf1-pit", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Lap number within the session, starting at 1 example(8)", "in": "query", "name": "lap_number", "type": "integer", "x-example": 8}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"description": "Exclusive maximum stationary stop time, in seconds example(2.3)", "in": "query", "name": "stop_duration_lt", "type": "number", "x-example": 2.3}, {"description": "Inclusive maximum stationary stop time, in seconds", "in": "query", "name": "stop_duration_lte", "type": "number"}, {"description": "Inclusive minimum pit-lane time, in seconds", "in": "query", "name": "lane_duration_gte", "type": "number"}, {"description": "Inclusive maximum pit-lane time, in seconds", "in": "query", "name": "lane_duration_lte", "type": "number"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, lap_number, driver_number, date, pit_duration, lane_duration, stop_duration.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/pit", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "lap_number", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "stop_duration_lt", "type": "number"}, {"in": "query", "name": "stop_duration_lte", "type": "number"}, {"in": "query", "name": "lane_duration_gte", "type": "number"}, {"in": "query", "name": "lane_duration_lte", "type": "number"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-position": {"bodyParam": null, "bodyRequired": false, "id": "openf1-position", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive minimum position, starting at 1", "in": "query", "name": "position_gte", "type": "integer"}, {"description": "Inclusive maximum position, starting at 1 example(3)", "in": "query", "name": "position_lte", "type": "integer", "x-example": 3}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, date, position.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/position", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "position_gte", "type": "integer"}, {"in": "query", "name": "position_lte", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-race-control": {"bodyParam": null, "bodyRequired": false, "id": "openf1-race-control", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Race-control category, one of CarEvent, Drs, Flag, Other, SafetyCar, SessionStatus Enums(CarEvent,Drs,Flag,Other,SafetyCar,SessionStatus) example(Flag)", "enum": ["CarEvent", "Drs", "Flag", "Other", "SafetyCar", "SessionStatus"], "in": "query", "name": "category", "type": "string", "x-example": "Flag"}, {"description": "Flag type, one of BLACK AND WHITE, BLUE, CHEQUERED, CLEAR, DOUBLE YELLOW, GREEN, RED, YELLOW Enums(BLACK AND WHITE,BLUE,CHEQUERED,CLEAR,DOUBLE YELLOW,GREEN,RED,YELLOW) example(BLACK AND WHITE)", "enum": ["BLACK AND WHITE", "BLUE", "CHEQUERED", "CLEAR", "DOUBLE YELLOW", "GREEN", "RED", "YELLOW"], "in": "query", "name": "flag", "type": "string", "x-example": "BLACK AND WHITE"}, {"description": "Event scope; one of Track, Driver, Sector Enums(Track,Driver,Sector)", "enum": ["Track", "Driver", "Sector"], "in": "query", "name": "scope", "type": "string"}, {"description": "Track sector the message refers to, starting at 1", "in": "query", "name": "sector", "type": "integer"}, {"description": "Lap number within the session, starting at 1 example(8)", "in": "query", "name": "lap_number", "type": "integer", "x-example": 8}, {"description": "Qualifying phase, 1 to 3", "in": "query", "name": "qualifying_phase", "type": "integer"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, date, driver_number, lap_number, category, flag, scope, sector, qualifying_phase, message.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/race-control", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"enum": ["CarEvent", "Drs", "Flag", "Other", "SafetyCar", "SessionStatus"], "in": "query", "name": "category", "type": "string"}, {"enum": ["BLACK AND WHITE", "BLUE", "CHEQUERED", "CLEAR", "DOUBLE YELLOW", "GREEN", "RED", "YELLOW"], "in": "query", "name": "flag", "type": "string"}, {"enum": ["Track", "Driver", "Sector"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "sector", "type": "integer"}, {"in": "query", "name": "lap_number", "type": "integer"}, {"in": "query", "name": "qualifying_phase", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-session-result": {"bodyParam": null, "bodyRequired": false, "id": "openf1-session-result", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive minimum position, starting at 1", "in": "query", "name": "position_gte", "type": "integer"}, {"description": "Inclusive maximum position, starting at 1 example(3)", "in": "query", "name": "position_lte", "type": "integer", "x-example": 3}, {"description": "Only drivers who did not finish", "in": "query", "name": "dnf", "type": "boolean"}, {"description": "Only drivers who did not start", "in": "query", "name": "dns", "type": "boolean"}, {"description": "Only disqualified drivers", "in": "query", "name": "dsq", "type": "boolean"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, position, driver_number, number_of_laps, points, dnf, dns, dsq.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/session-result", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "position_gte", "type": "integer"}, {"in": "query", "name": "position_lte", "type": "integer"}, {"in": "query", "name": "dnf", "type": "boolean"}, {"in": "query", "name": "dns", "type": "boolean"}, {"in": "query", "name": "dsq", "type": "boolean"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-sessions": {"bodyParam": null, "bodyRequired": false, "id": "openf1-sessions", "method": "GET", "params": [{"description": "Four-digit season year; the source serves 2023 onwards example(2024)", "in": "query", "name": "year", "type": "integer", "x-example": 2024}, {"description": "Country name exactly as the source reports it example(Brazil)", "in": "query", "name": "country_name", "type": "string", "x-example": "Brazil"}, {"description": "Three-letter country code example(BRA)", "in": "query", "name": "country_code", "type": "string", "x-example": "BRA"}, {"description": "Session name exactly as the source reports it example(Qualifying)", "in": "query", "name": "session_name", "type": "string", "x-example": "Qualifying"}, {"description": "Session type; one of Practice, Qualifying, Race Enums(Practice,Qualifying,Race) example(Qualifying)", "enum": ["Practice", "Qualifying", "Race"], "in": "query", "name": "session_type", "type": "string", "x-example": "Qualifying"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Circuit key from openf1-meetings example(14)", "in": "query", "name": "circuit_key", "type": "integer", "x-example": 14}, {"description": "Cancelled flag filter", "in": "query", "name": "is_cancelled", "type": "boolean"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: session_key, session_type, session_name, date_start, date_end, meeting_key, circuit_key, circuit_short_name, country_key, country_code, country_name, location, gmt_offset, year, is_cancelled.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/sessions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "country_name", "type": "string"}, {"in": "query", "name": "country_code", "type": "string"}, {"in": "query", "name": "session_name", "type": "string"}, {"enum": ["Practice", "Qualifying", "Race"], "in": "query", "name": "session_type", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "circuit_key", "type": "integer"}, {"in": "query", "name": "is_cancelled", "type": "boolean"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-starting-grid": {"bodyParam": null, "bodyRequired": false, "id": "openf1-starting-grid", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive minimum position, starting at 1", "in": "query", "name": "position_gte", "type": "integer"}, {"description": "Inclusive maximum position, starting at 1 example(3)", "in": "query", "name": "position_lte", "type": "integer", "x-example": 3}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, position, driver_number, lap_duration.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/starting-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "position_gte", "type": "integer"}, {"in": "query", "name": "position_lte", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-stints": {"bodyParam": null, "bodyRequired": false, "id": "openf1-stints", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Tyre compound; one of SOFT, MEDIUM, HARD, INTERMEDIATE, WET Enums(SOFT,MEDIUM,HARD,INTERMEDIATE,WET) example(SOFT)", "enum": ["SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"], "in": "query", "name": "compound", "type": "string", "x-example": "SOFT"}, {"description": "Stint number within the session, starting at 1", "in": "query", "name": "stint_number", "type": "integer"}, {"description": "Inclusive minimum tyre age at stint start, in laps example(3)", "in": "query", "name": "tyre_age_at_start_gte", "type": "integer", "x-example": 3}, {"description": "Inclusive maximum tyre age at stint start, in laps", "in": "query", "name": "tyre_age_at_start_lte", "type": "integer"}, {"description": "Inclusive minimum stint starting lap", "in": "query", "name": "lap_start_gte", "type": "integer"}, {"description": "Inclusive maximum stint starting lap", "in": "query", "name": "lap_start_lte", "type": "integer"}, {"description": "Inclusive minimum stint ending lap", "in": "query", "name": "lap_end_gte", "type": "integer"}, {"description": "Inclusive maximum stint ending lap", "in": "query", "name": "lap_end_lte", "type": "integer"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, stint_number, driver_number, lap_start, lap_end, compound, tyre_age_at_start.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/stints", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"enum": ["SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"], "in": "query", "name": "compound", "type": "string"}, {"in": "query", "name": "stint_number", "type": "integer"}, {"in": "query", "name": "tyre_age_at_start_gte", "type": "integer"}, {"in": "query", "name": "tyre_age_at_start_lte", "type": "integer"}, {"in": "query", "name": "lap_start_gte", "type": "integer"}, {"in": "query", "name": "lap_start_lte", "type": "integer"}, {"in": "query", "name": "lap_end_gte", "type": "integer"}, {"in": "query", "name": "lap_end_lte", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-team-radio": {"bodyParam": null, "bodyRequired": false, "id": "openf1-team-radio", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Positive permanent driver number (see openf1-drivers) example(1)", "in": "query", "name": "driver_number", "type": "integer", "x-example": 1}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, driver_number, date, recording_url.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/team-radio", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "driver_number", "type": "integer"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "openf1-weather": {"bodyParam": null, "bodyRequired": false, "id": "openf1-weather", "method": "GET", "params": [{"description": "Positive session key from openf1-sessions, or `latest` for the current session example(11408)", "in": "query", "name": "session_key", "type": "string", "x-example": "11408"}, {"description": "Positive meeting key from openf1-meetings, or `latest` for the current meeting example(1299)", "in": "query", "name": "meeting_key", "type": "string", "x-example": "1299"}, {"description": "Inclusive lower bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-07)", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-11-07"}, {"description": "Inclusive upper bound; RFC3339 timestamp or YYYY-MM-DD example(2026-11-08)", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-08"}, {"description": "Inclusive minimum air temperature in Celsius", "in": "query", "name": "air_temperature_gte", "type": "number"}, {"description": "Inclusive maximum air temperature in Celsius", "in": "query", "name": "air_temperature_lte", "type": "number"}, {"description": "Inclusive minimum track temperature in Celsius example(52)", "in": "query", "name": "track_temperature_gte", "type": "number", "x-example": 52}, {"description": "Inclusive maximum track temperature in Celsius", "in": "query", "name": "track_temperature_lte", "type": "number"}, {"description": "Inclusive minimum relative humidity percentage", "in": "query", "name": "humidity_gte", "type": "number"}, {"description": "Inclusive maximum relative humidity percentage", "in": "query", "name": "humidity_lte", "type": "number"}, {"description": "Inclusive minimum air pressure in mbar", "in": "query", "name": "pressure_gte", "type": "number"}, {"description": "Inclusive maximum air pressure in mbar", "in": "query", "name": "pressure_lte", "type": "number"}, {"description": "Inclusive minimum wind direction in degrees example(130)", "in": "query", "name": "wind_direction_gte", "type": "number", "x-example": 130}, {"description": "Inclusive maximum wind direction in degrees", "in": "query", "name": "wind_direction_lte", "type": "number"}, {"description": "Inclusive minimum wind speed in m/s", "in": "query", "name": "wind_speed_gte", "type": "number"}, {"description": "Inclusive maximum wind speed in m/s", "in": "query", "name": "wind_speed_lte", "type": "number"}, {"description": "Rainfall flag, 0 or 1", "in": "query", "name": "rainfall", "type": "integer"}, {"collectionFormat": "multi", "description": "Repeatable upstream filter written as <attribute><operator><value>, with operators >=, <=, =, > and <. Repeated filters on the same attribute are OR'ed, a lower and upper bound form an inclusive range, and different attributes are AND'ed. Filterable attributes on this route: meeting_key, session_key, date, air_temperature, humidity, pressure, rainfall, track_temperature, wind_direction, wind_speed.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}], "path": "/openf1/weather", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_key", "type": "string"}, {"in": "query", "name": "meeting_key", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "air_temperature_gte", "type": "number"}, {"in": "query", "name": "air_temperature_lte", "type": "number"}, {"in": "query", "name": "track_temperature_gte", "type": "number"}, {"in": "query", "name": "track_temperature_lte", "type": "number"}, {"in": "query", "name": "humidity_gte", "type": "number"}, {"in": "query", "name": "humidity_lte", "type": "number"}, {"in": "query", "name": "pressure_gte", "type": "number"}, {"in": "query", "name": "pressure_lte", "type": "number"}, {"in": "query", "name": "wind_direction_gte", "type": "number"}, {"in": "query", "name": "wind_direction_lte", "type": "number"}, {"in": "query", "name": "wind_speed_gte", "type": "number"}, {"in": "query", "name": "wind_speed_lte", "type": "number"}, {"in": "query", "name": "rainfall", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-openf1-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function car_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-car-data", $params, $responseType);
    }
    public function championship_drivers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-championship-drivers", $params, $responseType);
    }
    public function championship_teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-championship-teams", $params, $responseType);
    }
    public function drivers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-drivers", $params, $responseType);
    }
    public function intervals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-intervals", $params, $responseType);
    }
    public function laps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-laps", $params, $responseType);
    }
    public function location(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-location", $params, $responseType);
    }
    public function meetings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-meetings", $params, $responseType);
    }
    public function overtakes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-overtakes", $params, $responseType);
    }
    public function pit(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-pit", $params, $responseType);
    }
    public function position(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-position", $params, $responseType);
    }
    public function race_control(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-race-control", $params, $responseType);
    }
    public function session_result(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-session-result", $params, $responseType);
    }
    public function sessions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-sessions", $params, $responseType);
    }
    public function starting_grid(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-starting-grid", $params, $responseType);
    }
    public function stints(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-stints", $params, $responseType);
    }
    public function team_radio(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-team-radio", $params, $responseType);
    }
    public function weather(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("openf1-weather", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
