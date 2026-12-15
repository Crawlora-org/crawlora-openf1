package net.crawlora.openf1;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the OpenF1 endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 18;
    public static final List<String> OPERATION_IDS = List.of(
            "openf1-car-data",
            "openf1-championship-drivers",
            "openf1-championship-teams",
            "openf1-drivers",
            "openf1-intervals",
            "openf1-laps",
            "openf1-location",
            "openf1-meetings",
            "openf1-overtakes",
            "openf1-pit",
            "openf1-position",
            "openf1-race-control",
            "openf1-session-result",
            "openf1-sessions",
            "openf1-starting-grid",
            "openf1-stints",
            "openf1-team-radio",
            "openf1-weather"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("openf1-car-data", new Operation("openf1-car-data", "GET", "/openf1/car-data", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("speed_gte", new Param("speed_gte", "query", false, "integer", List.of(), "csv")), Map.entry("speed_lte", new Param("speed_lte", "query", false, "integer", List.of(), "csv")), Map.entry("rpm_gte", new Param("rpm_gte", "query", false, "integer", List.of(), "csv")), Map.entry("rpm_lte", new Param("rpm_lte", "query", false, "integer", List.of(), "csv")), Map.entry("throttle_gte", new Param("throttle_gte", "query", false, "integer", List.of(), "csv")), Map.entry("throttle_lte", new Param("throttle_lte", "query", false, "integer", List.of(), "csv")), Map.entry("n_gear", new Param("n_gear", "query", false, "integer", List.of(), "csv")), Map.entry("drs", new Param("drs", "query", false, "integer", List.of(), "csv")), Map.entry("brake", new Param("brake", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-championship-drivers", new Operation("openf1-championship-drivers", "GET", "/openf1/championship-drivers", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-championship-teams", new Operation("openf1-championship-teams", "GET", "/openf1/championship-teams", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("team_name", new Param("team_name", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-drivers", new Operation("openf1-drivers", "GET", "/openf1/drivers", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("team_name", new Param("team_name", "query", false, "string", List.of(), "csv")), Map.entry("name_acronym", new Param("name_acronym", "query", false, "string", List.of(), "csv")), Map.entry("full_name", new Param("full_name", "query", false, "string", List.of(), "csv")), Map.entry("country_code", new Param("country_code", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-intervals", new Operation("openf1-intervals", "GET", "/openf1/intervals", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("interval_gt", new Param("interval_gt", "query", false, "number", List.of(), "csv")), Map.entry("interval_lt", new Param("interval_lt", "query", false, "number", List.of(), "csv")), Map.entry("gap_to_leader_gt", new Param("gap_to_leader_gt", "query", false, "number", List.of(), "csv")), Map.entry("gap_to_leader_lt", new Param("gap_to_leader_lt", "query", false, "number", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-laps", new Operation("openf1-laps", "GET", "/openf1/laps", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("lap_number", new Param("lap_number", "query", false, "integer", List.of(), "csv")), Map.entry("is_pit_out_lap", new Param("is_pit_out_lap", "query", false, "boolean", List.of(), "csv")), Map.entry("lap_duration_gte", new Param("lap_duration_gte", "query", false, "number", List.of(), "csv")), Map.entry("lap_duration_lte", new Param("lap_duration_lte", "query", false, "number", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-location", new Operation("openf1-location", "GET", "/openf1/location", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-meetings", new Operation("openf1-meetings", "GET", "/openf1/meetings", Map.ofEntries(Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("country_name", new Param("country_name", "query", false, "string", List.of(), "csv")), Map.entry("country_code", new Param("country_code", "query", false, "string", List.of(), "csv")), Map.entry("meeting_name", new Param("meeting_name", "query", false, "string", List.of(), "csv")), Map.entry("circuit_key", new Param("circuit_key", "query", false, "integer", List.of(), "csv")), Map.entry("circuit_short_name", new Param("circuit_short_name", "query", false, "string", List.of(), "csv")), Map.entry("circuit_type", new Param("circuit_type", "query", false, "string", List.of("Permanent", "Temporary - Road", "Temporary - Street"), "csv")), Map.entry("location", new Param("location", "query", false, "string", List.of(), "csv")), Map.entry("is_cancelled", new Param("is_cancelled", "query", false, "boolean", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-overtakes", new Operation("openf1-overtakes", "GET", "/openf1/overtakes", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("overtaking_driver_number", new Param("overtaking_driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("overtaken_driver_number", new Param("overtaken_driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("position", new Param("position", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-pit", new Operation("openf1-pit", "GET", "/openf1/pit", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("lap_number", new Param("lap_number", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("stop_duration_lt", new Param("stop_duration_lt", "query", false, "number", List.of(), "csv")), Map.entry("stop_duration_lte", new Param("stop_duration_lte", "query", false, "number", List.of(), "csv")), Map.entry("lane_duration_gte", new Param("lane_duration_gte", "query", false, "number", List.of(), "csv")), Map.entry("lane_duration_lte", new Param("lane_duration_lte", "query", false, "number", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-position", new Operation("openf1-position", "GET", "/openf1/position", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("position_gte", new Param("position_gte", "query", false, "integer", List.of(), "csv")), Map.entry("position_lte", new Param("position_lte", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-race-control", new Operation("openf1-race-control", "GET", "/openf1/race-control", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("CarEvent", "Drs", "Flag", "Other", "SafetyCar", "SessionStatus"), "csv")), Map.entry("flag", new Param("flag", "query", false, "string", List.of("BLACK AND WHITE", "BLUE", "CHEQUERED", "CLEAR", "DOUBLE YELLOW", "GREEN", "RED", "YELLOW"), "csv")), Map.entry("scope", new Param("scope", "query", false, "string", List.of("Track", "Driver", "Sector"), "csv")), Map.entry("sector", new Param("sector", "query", false, "integer", List.of(), "csv")), Map.entry("lap_number", new Param("lap_number", "query", false, "integer", List.of(), "csv")), Map.entry("qualifying_phase", new Param("qualifying_phase", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-session-result", new Operation("openf1-session-result", "GET", "/openf1/session-result", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("position_gte", new Param("position_gte", "query", false, "integer", List.of(), "csv")), Map.entry("position_lte", new Param("position_lte", "query", false, "integer", List.of(), "csv")), Map.entry("dnf", new Param("dnf", "query", false, "boolean", List.of(), "csv")), Map.entry("dns", new Param("dns", "query", false, "boolean", List.of(), "csv")), Map.entry("dsq", new Param("dsq", "query", false, "boolean", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-sessions", new Operation("openf1-sessions", "GET", "/openf1/sessions", Map.ofEntries(Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("country_name", new Param("country_name", "query", false, "string", List.of(), "csv")), Map.entry("country_code", new Param("country_code", "query", false, "string", List.of(), "csv")), Map.entry("session_name", new Param("session_name", "query", false, "string", List.of(), "csv")), Map.entry("session_type", new Param("session_type", "query", false, "string", List.of("Practice", "Qualifying", "Race"), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("circuit_key", new Param("circuit_key", "query", false, "integer", List.of(), "csv")), Map.entry("is_cancelled", new Param("is_cancelled", "query", false, "boolean", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-starting-grid", new Operation("openf1-starting-grid", "GET", "/openf1/starting-grid", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("position_gte", new Param("position_gte", "query", false, "integer", List.of(), "csv")), Map.entry("position_lte", new Param("position_lte", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-stints", new Operation("openf1-stints", "GET", "/openf1/stints", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("compound", new Param("compound", "query", false, "string", List.of("SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"), "csv")), Map.entry("stint_number", new Param("stint_number", "query", false, "integer", List.of(), "csv")), Map.entry("tyre_age_at_start_gte", new Param("tyre_age_at_start_gte", "query", false, "integer", List.of(), "csv")), Map.entry("tyre_age_at_start_lte", new Param("tyre_age_at_start_lte", "query", false, "integer", List.of(), "csv")), Map.entry("lap_start_gte", new Param("lap_start_gte", "query", false, "integer", List.of(), "csv")), Map.entry("lap_start_lte", new Param("lap_start_lte", "query", false, "integer", List.of(), "csv")), Map.entry("lap_end_gte", new Param("lap_end_gte", "query", false, "integer", List.of(), "csv")), Map.entry("lap_end_lte", new Param("lap_end_lte", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-team-radio", new Operation("openf1-team-radio", "GET", "/openf1/team-radio", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("driver_number", new Param("driver_number", "query", false, "integer", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        operations.put("openf1-weather", new Operation("openf1-weather", "GET", "/openf1/weather", Map.ofEntries(Map.entry("session_key", new Param("session_key", "query", false, "string", List.of(), "csv")), Map.entry("meeting_key", new Param("meeting_key", "query", false, "string", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("air_temperature_gte", new Param("air_temperature_gte", "query", false, "number", List.of(), "csv")), Map.entry("air_temperature_lte", new Param("air_temperature_lte", "query", false, "number", List.of(), "csv")), Map.entry("track_temperature_gte", new Param("track_temperature_gte", "query", false, "number", List.of(), "csv")), Map.entry("track_temperature_lte", new Param("track_temperature_lte", "query", false, "number", List.of(), "csv")), Map.entry("humidity_gte", new Param("humidity_gte", "query", false, "number", List.of(), "csv")), Map.entry("humidity_lte", new Param("humidity_lte", "query", false, "number", List.of(), "csv")), Map.entry("pressure_gte", new Param("pressure_gte", "query", false, "number", List.of(), "csv")), Map.entry("pressure_lte", new Param("pressure_lte", "query", false, "number", List.of(), "csv")), Map.entry("wind_direction_gte", new Param("wind_direction_gte", "query", false, "number", List.of(), "csv")), Map.entry("wind_direction_lte", new Param("wind_direction_lte", "query", false, "number", List.of(), "csv")), Map.entry("wind_speed_gte", new Param("wind_speed_gte", "query", false, "number", List.of(), "csv")), Map.entry("wind_speed_lte", new Param("wind_speed_lte", "query", false, "number", List.of(), "csv")), Map.entry("rainfall", new Param("rainfall", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown OpenF1 operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object carData(Map<String, ?> params) { return request("openf1-car-data", params); }
    public Object championshipDrivers(Map<String, ?> params) { return request("openf1-championship-drivers", params); }
    public Object championshipTeams(Map<String, ?> params) { return request("openf1-championship-teams", params); }
    public Object drivers(Map<String, ?> params) { return request("openf1-drivers", params); }
    public Object intervals(Map<String, ?> params) { return request("openf1-intervals", params); }
    public Object laps(Map<String, ?> params) { return request("openf1-laps", params); }
    public Object location(Map<String, ?> params) { return request("openf1-location", params); }
    public Object meetings(Map<String, ?> params) { return request("openf1-meetings", params); }
    public Object overtakes(Map<String, ?> params) { return request("openf1-overtakes", params); }
    public Object pit(Map<String, ?> params) { return request("openf1-pit", params); }
    public Object position(Map<String, ?> params) { return request("openf1-position", params); }
    public Object raceControl(Map<String, ?> params) { return request("openf1-race-control", params); }
    public Object sessionResult(Map<String, ?> params) { return request("openf1-session-result", params); }
    public Object sessions(Map<String, ?> params) { return request("openf1-sessions", params); }
    public Object startingGrid(Map<String, ?> params) { return request("openf1-starting-grid", params); }
    public Object stints(Map<String, ?> params) { return request("openf1-stints", params); }
    public Object teamRadio(Map<String, ?> params) { return request("openf1-team-radio", params); }
    public Object weather(Map<String, ?> params) { return request("openf1-weather", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
