from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelOpenf1WeatherResponse = TypedDict('ModelOpenf1WeatherResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'weather': NotRequired[list[ModelOpenf1Weather]],
}, total=False)

ModelOpenf1Weather = TypedDict('ModelOpenf1Weather', {
    'air_temperature': NotRequired[float],
    'date': NotRequired[str],
    'humidity': NotRequired[float],
    'meeting_key': NotRequired[int],
    'pressure': NotRequired[float],
    'rainfall': NotRequired[int],
    'session_key': NotRequired[int],
    'track_temperature': NotRequired[float],
    'wind_direction': NotRequired[int],
    'wind_speed': NotRequired[float],
}, total=False)

ModelOpenf1TeamRadioResponse = TypedDict('ModelOpenf1TeamRadioResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'team_radio': NotRequired[list[ModelOpenf1TeamRadio]],
}, total=False)

ModelOpenf1TeamRadio = TypedDict('ModelOpenf1TeamRadio', {
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'recording_url': NotRequired[str],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1StintsResponse = TypedDict('ModelOpenf1StintsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'stints': NotRequired[list[ModelOpenf1Stint]],
}, total=False)

ModelOpenf1Stint = TypedDict('ModelOpenf1Stint', {
    'compound': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_end': NotRequired[int],
    'lap_start': NotRequired[int],
    'meeting_key': NotRequired[int],
    'session_key': NotRequired[int],
    'stint_number': NotRequired[int],
    'tyre_age_at_start': NotRequired[int],
}, total=False)

ModelOpenf1StartingGridResponse = TypedDict('ModelOpenf1StartingGridResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'starting_grid': NotRequired[list[ModelOpenf1StartingGrid]],
}, total=False)

ModelOpenf1StartingGrid = TypedDict('ModelOpenf1StartingGrid', {
    'driver_number': NotRequired[int],
    'lap_duration': NotRequired[float],
    'meeting_key': NotRequired[int],
    'position': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1SessionsResponse = TypedDict('ModelOpenf1SessionsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'sessions': NotRequired[list[ModelOpenf1Session]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Session = TypedDict('ModelOpenf1Session', {
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'country_code': NotRequired[str],
    'country_key': NotRequired[int],
    'country_name': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'gmt_offset': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'location': NotRequired[str],
    'meeting_key': NotRequired[int],
    'session_key': NotRequired[int],
    'session_name': NotRequired[str],
    'session_type': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelOpenf1SessionResultResponse = TypedDict('ModelOpenf1SessionResultResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'session_result': NotRequired[list[ModelOpenf1SessionResult]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1SessionResult = TypedDict('ModelOpenf1SessionResult', {
    'dnf': NotRequired[bool],
    'dns': NotRequired[bool],
    'driver_number': NotRequired[int],
    'dsq': NotRequired[bool],
    'duration': NotRequired[Any],
    'gap_to_leader': NotRequired[Any],
    'meeting_key': NotRequired[int],
    'number_of_laps': NotRequired[int],
    'points': NotRequired[float],
    'position': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1RaceControlResponse = TypedDict('ModelOpenf1RaceControlResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'race_control': NotRequired[list[ModelOpenf1RaceControl]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1RaceControl = TypedDict('ModelOpenf1RaceControl', {
    'category': NotRequired[str],
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'flag': NotRequired[str],
    'lap_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'message': NotRequired[str],
    'qualifying_phase': NotRequired[int],
    'scope': NotRequired[str],
    'sector': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1PositionResponse = TypedDict('ModelOpenf1PositionResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'position': NotRequired[list[ModelOpenf1Position]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Position = TypedDict('ModelOpenf1Position', {
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'position': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1PitResponse = TypedDict('ModelOpenf1PitResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'pit': NotRequired[list[ModelOpenf1Pit]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Pit = TypedDict('ModelOpenf1Pit', {
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'lane_duration': NotRequired[float],
    'lap_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'pit_duration': NotRequired[float],
    'session_key': NotRequired[int],
    'stop_duration': NotRequired[float],
}, total=False)

ModelOpenf1OvertakesResponse = TypedDict('ModelOpenf1OvertakesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'overtakes': NotRequired[list[ModelOpenf1Overtake]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Overtake = TypedDict('ModelOpenf1Overtake', {
    'date': NotRequired[str],
    'meeting_key': NotRequired[int],
    'overtaken_driver_number': NotRequired[int],
    'overtaking_driver_number': NotRequired[int],
    'position': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1MeetingsResponse = TypedDict('ModelOpenf1MeetingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'meetings': NotRequired[list[ModelOpenf1Meeting]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Meeting = TypedDict('ModelOpenf1Meeting', {
    'circuit_image': NotRequired[str],
    'circuit_info_url': NotRequired[str],
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'circuit_type': NotRequired[str],
    'country_code': NotRequired[str],
    'country_flag': NotRequired[str],
    'country_key': NotRequired[int],
    'country_name': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'gmt_offset': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'location': NotRequired[str],
    'meeting_key': NotRequired[int],
    'meeting_name': NotRequired[str],
    'meeting_official_name': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelOpenf1LocationResponse = TypedDict('ModelOpenf1LocationResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'location': NotRequired[list[ModelOpenf1Location]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Location = TypedDict('ModelOpenf1Location', {
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'session_key': NotRequired[int],
    'x': NotRequired[int],
    'y': NotRequired[int],
    'z': NotRequired[int],
}, total=False)

ModelOpenf1LapsResponse = TypedDict('ModelOpenf1LapsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'laps': NotRequired[list[ModelOpenf1Lap]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Lap = TypedDict('ModelOpenf1Lap', {
    'date_start': NotRequired[str],
    'driver_number': NotRequired[int],
    'duration_sector_1': NotRequired[float],
    'duration_sector_2': NotRequired[float],
    'duration_sector_3': NotRequired[float],
    'i1_speed': NotRequired[int],
    'i2_speed': NotRequired[int],
    'is_pit_out_lap': NotRequired[bool],
    'lap_duration': NotRequired[float],
    'lap_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'segments_sector_1': NotRequired[list[int]],
    'segments_sector_2': NotRequired[list[int]],
    'segments_sector_3': NotRequired[list[int]],
    'session_key': NotRequired[int],
    'st_speed': NotRequired[int],
}, total=False)

ModelOpenf1IntervalsResponse = TypedDict('ModelOpenf1IntervalsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'intervals': NotRequired[list[ModelOpenf1Interval]],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Interval = TypedDict('ModelOpenf1Interval', {
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'gap_to_leader': NotRequired[Any],
    'interval': NotRequired[Any],
    'meeting_key': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1DriversResponse = TypedDict('ModelOpenf1DriversResponse', {
    'count': NotRequired[int],
    'drivers': NotRequired[list[ModelOpenf1Driver]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1Driver = TypedDict('ModelOpenf1Driver', {
    'broadcast_name': NotRequired[str],
    'country_code': NotRequired[str],
    'driver_number': NotRequired[int],
    'first_name': NotRequired[str],
    'full_name': NotRequired[str],
    'headshot_url': NotRequired[str],
    'last_name': NotRequired[str],
    'meeting_key': NotRequired[int],
    'name_acronym': NotRequired[str],
    'session_key': NotRequired[int],
    'team_colour': NotRequired[str],
    'team_name': NotRequired[str],
}, total=False)

ModelOpenf1ChampionshipTeamsResponse = TypedDict('ModelOpenf1ChampionshipTeamsResponse', {
    'championship_teams': NotRequired[list[ModelOpenf1ChampionshipTeam]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1ChampionshipTeam = TypedDict('ModelOpenf1ChampionshipTeam', {
    'meeting_key': NotRequired[int],
    'points_current': NotRequired[float],
    'points_start': NotRequired[float],
    'position_current': NotRequired[int],
    'position_start': NotRequired[int],
    'session_key': NotRequired[int],
    'team_name': NotRequired[str],
}, total=False)

ModelOpenf1ChampionshipDriversResponse = TypedDict('ModelOpenf1ChampionshipDriversResponse', {
    'championship_drivers': NotRequired[list[ModelOpenf1ChampionshipDriver]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1ChampionshipDriver = TypedDict('ModelOpenf1ChampionshipDriver', {
    'driver_number': NotRequired[int],
    'meeting_key': NotRequired[int],
    'points_current': NotRequired[float],
    'points_start': NotRequired[float],
    'position_current': NotRequired[int],
    'position_start': NotRequired[int],
    'session_key': NotRequired[int],
}, total=False)

ModelOpenf1CarDataResponse = TypedDict('ModelOpenf1CarDataResponse', {
    'car_data': NotRequired[list[ModelOpenf1CarData]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelOpenf1CarData = TypedDict('ModelOpenf1CarData', {
    'brake': NotRequired[int],
    'date': NotRequired[str],
    'driver_number': NotRequired[int],
    'drs': NotRequired[int],
    'meeting_key': NotRequired[int],
    'n_gear': NotRequired[int],
    'rpm': NotRequired[int],
    'session_key': NotRequired[int],
    'speed': NotRequired[int],
    'throttle': NotRequired[int],
}, total=False)

Openf1CarDataResponse = Any
Openf1CarDataParams = TypedDict('Openf1CarDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'speed_gte': NotRequired[int],
    'speed_lte': NotRequired[int],
    'rpm_gte': NotRequired[int],
    'rpm_lte': NotRequired[int],
    'throttle_gte': NotRequired[int],
    'throttle_lte': NotRequired[int],
    'n_gear': NotRequired[int],
    'drs': NotRequired[int],
    'brake': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipDriversResponse = Any
Openf1ChampionshipDriversParams = TypedDict('Openf1ChampionshipDriversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipTeamsResponse = Any
Openf1ChampionshipTeamsParams = TypedDict('Openf1ChampionshipTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'team_name': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1DriversResponse = Any
Openf1DriversParams = TypedDict('Openf1DriversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'team_name': NotRequired[str],
    'name_acronym': NotRequired[str],
    'full_name': NotRequired[str],
    'country_code': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1IntervalsResponse = Any
Openf1IntervalsParams = TypedDict('Openf1IntervalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'interval_gt': NotRequired[float],
    'interval_lt': NotRequired[float],
    'gap_to_leader_gt': NotRequired[float],
    'gap_to_leader_lt': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LapsResponse = Any
Openf1LapsParams = TypedDict('Openf1LapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'is_pit_out_lap': NotRequired[bool],
    'lap_duration_gte': NotRequired[float],
    'lap_duration_lte': NotRequired[float],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LocationResponse = Any
Openf1LocationParams = TypedDict('Openf1LocationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1MeetingsResponse = Any
Openf1MeetingsParams = TypedDict('Openf1MeetingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'meeting_name': NotRequired[str],
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'circuit_type': NotRequired[Literal['Permanent', 'Temporary - Road', 'Temporary - Street']],
    'location': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1OvertakesResponse = Any
Openf1OvertakesParams = TypedDict('Openf1OvertakesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'overtaking_driver_number': NotRequired[int],
    'overtaken_driver_number': NotRequired[int],
    'position': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PitResponse = Any
Openf1PitParams = TypedDict('Openf1PitParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'stop_duration_lt': NotRequired[float],
    'stop_duration_lte': NotRequired[float],
    'lane_duration_gte': NotRequired[float],
    'lane_duration_lte': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PositionResponse = Any
Openf1PositionParams = TypedDict('Openf1PositionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1RaceControlResponse = Any
Openf1RaceControlParams = TypedDict('Openf1RaceControlParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'category': NotRequired[Literal['CarEvent', 'Drs', 'Flag', 'Other', 'SafetyCar', 'SessionStatus']],
    'flag': NotRequired[Literal['BLACK AND WHITE', 'BLUE', 'CHEQUERED', 'CLEAR', 'DOUBLE YELLOW', 'GREEN', 'RED', 'YELLOW']],
    'scope': NotRequired[Literal['Track', 'Driver', 'Sector']],
    'sector': NotRequired[int],
    'lap_number': NotRequired[int],
    'qualifying_phase': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionResultResponse = Any
Openf1SessionResultParams = TypedDict('Openf1SessionResultParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'dnf': NotRequired[bool],
    'dns': NotRequired[bool],
    'dsq': NotRequired[bool],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionsResponse = Any
Openf1SessionsParams = TypedDict('Openf1SessionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'session_name': NotRequired[str],
    'session_type': NotRequired[Literal['Practice', 'Qualifying', 'Race']],
    'meeting_key': NotRequired[str],
    'circuit_key': NotRequired[int],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StartingGridResponse = Any
Openf1StartingGridParams = TypedDict('Openf1StartingGridParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StintsResponse = Any
Openf1StintsParams = TypedDict('Openf1StintsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'compound': NotRequired[Literal['SOFT', 'MEDIUM', 'HARD', 'INTERMEDIATE', 'WET']],
    'stint_number': NotRequired[int],
    'tyre_age_at_start_gte': NotRequired[int],
    'tyre_age_at_start_lte': NotRequired[int],
    'lap_start_gte': NotRequired[int],
    'lap_start_lte': NotRequired[int],
    'lap_end_gte': NotRequired[int],
    'lap_end_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1TeamRadioResponse = Any
Openf1TeamRadioParams = TypedDict('Openf1TeamRadioParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1WeatherResponse = Any
Openf1WeatherParams = TypedDict('Openf1WeatherParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'air_temperature_gte': NotRequired[float],
    'air_temperature_lte': NotRequired[float],
    'track_temperature_gte': NotRequired[float],
    'track_temperature_lte': NotRequired[float],
    'humidity_gte': NotRequired[float],
    'humidity_lte': NotRequired[float],
    'pressure_gte': NotRequired[float],
    'pressure_lte': NotRequired[float],
    'wind_direction_gte': NotRequired[float],
    'wind_direction_lte': NotRequired[float],
    'wind_speed_gte': NotRequired[float],
    'wind_speed_lte': NotRequired[float],
    'rainfall': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

class Openf1Group:
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataStreamParams]) -> BinaryIO: ...
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataTextResponseParams]) -> str: ...
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataDefaultParams]) -> Openf1CarDataResponse: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversStreamParams]) -> BinaryIO: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversTextResponseParams]) -> str: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversDefaultParams]) -> Openf1ChampionshipDriversResponse: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsTextResponseParams]) -> str: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsDefaultParams]) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversStreamParams]) -> BinaryIO: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversTextResponseParams]) -> str: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversDefaultParams]) -> Openf1DriversResponse: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsStreamParams]) -> BinaryIO: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsTextResponseParams]) -> str: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsDefaultParams]) -> Openf1IntervalsResponse: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsStreamParams]) -> BinaryIO: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsTextResponseParams]) -> str: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsDefaultParams]) -> Openf1LapsResponse: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationStreamParams]) -> BinaryIO: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationTextResponseParams]) -> str: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationDefaultParams]) -> Openf1LocationResponse: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsTextResponseParams]) -> str: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsDefaultParams]) -> Openf1MeetingsResponse: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesStreamParams]) -> BinaryIO: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesTextResponseParams]) -> str: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesDefaultParams]) -> Openf1OvertakesResponse: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitStreamParams]) -> BinaryIO: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitTextResponseParams]) -> str: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitDefaultParams]) -> Openf1PitResponse: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionStreamParams]) -> BinaryIO: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionTextResponseParams]) -> str: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionDefaultParams]) -> Openf1PositionResponse: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlStreamParams]) -> BinaryIO: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlTextResponseParams]) -> str: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlDefaultParams]) -> Openf1RaceControlResponse: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultStreamParams]) -> BinaryIO: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultTextResponseParams]) -> str: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultDefaultParams]) -> Openf1SessionResultResponse: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsStreamParams]) -> BinaryIO: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsTextResponseParams]) -> str: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsDefaultParams]) -> Openf1SessionsResponse: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridStreamParams]) -> BinaryIO: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridTextResponseParams]) -> str: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridDefaultParams]) -> Openf1StartingGridResponse: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsStreamParams]) -> BinaryIO: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsTextResponseParams]) -> str: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsDefaultParams]) -> Openf1StintsResponse: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioStreamParams]) -> BinaryIO: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioTextResponseParams]) -> str: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioDefaultParams]) -> Openf1TeamRadioResponse: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherStreamParams]) -> BinaryIO: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherTextResponseParams]) -> str: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherDefaultParams]) -> Openf1WeatherResponse: ...

OperationId = Literal[
    'openf1-car-data',
    'openf1-championship-drivers',
    'openf1-championship-teams',
    'openf1-drivers',
    'openf1-intervals',
    'openf1-laps',
    'openf1-location',
    'openf1-meetings',
    'openf1-overtakes',
    'openf1-pit',
    'openf1-position',
    'openf1-race-control',
    'openf1-session-result',
    'openf1-sessions',
    'openf1-starting-grid',
    'openf1-stints',
    'openf1-team-radio',
    'openf1-weather',
]

class CrawloraClient:
    openf1: Openf1Group
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-car-data'],
        params: Openf1CarDataParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1CarDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-championship-drivers'],
        params: Openf1ChampionshipDriversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1ChampionshipDriversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-championship-teams'],
        params: Openf1ChampionshipTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-drivers'],
        params: Openf1DriversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1DriversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-intervals'],
        params: Openf1IntervalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1IntervalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-laps'],
        params: Openf1LapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1LapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-location'],
        params: Openf1LocationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1LocationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-meetings'],
        params: Openf1MeetingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1MeetingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-overtakes'],
        params: Openf1OvertakesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1OvertakesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-pit'],
        params: Openf1PitParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1PitResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-position'],
        params: Openf1PositionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1PositionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-race-control'],
        params: Openf1RaceControlParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1RaceControlResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-session-result'],
        params: Openf1SessionResultParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1SessionResultResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-sessions'],
        params: Openf1SessionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1SessionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-starting-grid'],
        params: Openf1StartingGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1StartingGridResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-stints'],
        params: Openf1StintsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1StintsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-team-radio'],
        params: Openf1TeamRadioParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1TeamRadioResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['openf1-weather'],
        params: Openf1WeatherParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1WeatherResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-car-data'],
        params: Openf1CarDataParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1CarDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-championship-drivers'],
        params: Openf1ChampionshipDriversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1ChampionshipDriversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-championship-teams'],
        params: Openf1ChampionshipTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-drivers'],
        params: Openf1DriversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1DriversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-intervals'],
        params: Openf1IntervalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1IntervalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-laps'],
        params: Openf1LapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1LapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-location'],
        params: Openf1LocationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1LocationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-meetings'],
        params: Openf1MeetingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1MeetingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-overtakes'],
        params: Openf1OvertakesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1OvertakesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-pit'],
        params: Openf1PitParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1PitResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-position'],
        params: Openf1PositionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1PositionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-race-control'],
        params: Openf1RaceControlParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1RaceControlResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-session-result'],
        params: Openf1SessionResultParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1SessionResultResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-sessions'],
        params: Openf1SessionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1SessionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-starting-grid'],
        params: Openf1StartingGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1StartingGridResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-stints'],
        params: Openf1StintsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1StintsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-team-radio'],
        params: Openf1TeamRadioParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1TeamRadioResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['openf1-weather'],
        params: Openf1WeatherParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Openf1WeatherResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class OpenF1Client(CrawloraClient):
    def __enter__(self) -> OpenF1Client: ...
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataStreamParams]) -> BinaryIO: ...
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataTextResponseParams]) -> str: ...
    @overload
    def car_data(self, **params: Unpack[Openf1CarDataDefaultParams]) -> Openf1CarDataResponse: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversStreamParams]) -> BinaryIO: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversTextResponseParams]) -> str: ...
    @overload
    def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversDefaultParams]) -> Openf1ChampionshipDriversResponse: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsTextResponseParams]) -> str: ...
    @overload
    def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsDefaultParams]) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversStreamParams]) -> BinaryIO: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversTextResponseParams]) -> str: ...
    @overload
    def drivers(self, **params: Unpack[Openf1DriversDefaultParams]) -> Openf1DriversResponse: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsStreamParams]) -> BinaryIO: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsTextResponseParams]) -> str: ...
    @overload
    def intervals(self, **params: Unpack[Openf1IntervalsDefaultParams]) -> Openf1IntervalsResponse: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsStreamParams]) -> BinaryIO: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsTextResponseParams]) -> str: ...
    @overload
    def laps(self, **params: Unpack[Openf1LapsDefaultParams]) -> Openf1LapsResponse: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationStreamParams]) -> BinaryIO: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationTextResponseParams]) -> str: ...
    @overload
    def location(self, **params: Unpack[Openf1LocationDefaultParams]) -> Openf1LocationResponse: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsTextResponseParams]) -> str: ...
    @overload
    def meetings(self, **params: Unpack[Openf1MeetingsDefaultParams]) -> Openf1MeetingsResponse: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesStreamParams]) -> BinaryIO: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesTextResponseParams]) -> str: ...
    @overload
    def overtakes(self, **params: Unpack[Openf1OvertakesDefaultParams]) -> Openf1OvertakesResponse: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitStreamParams]) -> BinaryIO: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitTextResponseParams]) -> str: ...
    @overload
    def pit(self, **params: Unpack[Openf1PitDefaultParams]) -> Openf1PitResponse: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionStreamParams]) -> BinaryIO: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionTextResponseParams]) -> str: ...
    @overload
    def position(self, **params: Unpack[Openf1PositionDefaultParams]) -> Openf1PositionResponse: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlStreamParams]) -> BinaryIO: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlTextResponseParams]) -> str: ...
    @overload
    def race_control(self, **params: Unpack[Openf1RaceControlDefaultParams]) -> Openf1RaceControlResponse: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultStreamParams]) -> BinaryIO: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultTextResponseParams]) -> str: ...
    @overload
    def session_result(self, **params: Unpack[Openf1SessionResultDefaultParams]) -> Openf1SessionResultResponse: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsStreamParams]) -> BinaryIO: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsTextResponseParams]) -> str: ...
    @overload
    def sessions(self, **params: Unpack[Openf1SessionsDefaultParams]) -> Openf1SessionsResponse: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridStreamParams]) -> BinaryIO: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridTextResponseParams]) -> str: ...
    @overload
    def starting_grid(self, **params: Unpack[Openf1StartingGridDefaultParams]) -> Openf1StartingGridResponse: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsStreamParams]) -> BinaryIO: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsTextResponseParams]) -> str: ...
    @overload
    def stints(self, **params: Unpack[Openf1StintsDefaultParams]) -> Openf1StintsResponse: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioStreamParams]) -> BinaryIO: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioTextResponseParams]) -> str: ...
    @overload
    def team_radio(self, **params: Unpack[Openf1TeamRadioDefaultParams]) -> Openf1TeamRadioResponse: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherStreamParams]) -> BinaryIO: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherTextResponseParams]) -> str: ...
    @overload
    def weather(self, **params: Unpack[Openf1WeatherDefaultParams]) -> Openf1WeatherResponse: ...

class AsyncOpenF1Client(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncOpenF1Client: ...
    openf1: _AsyncOpenf1Group
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataStreamParams]) -> BinaryIO: ...
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataTextResponseParams]) -> str: ...
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataDefaultParams]) -> Openf1CarDataResponse: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversStreamParams]) -> BinaryIO: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversTextResponseParams]) -> str: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversDefaultParams]) -> Openf1ChampionshipDriversResponse: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsTextResponseParams]) -> str: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsDefaultParams]) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversStreamParams]) -> BinaryIO: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversTextResponseParams]) -> str: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversDefaultParams]) -> Openf1DriversResponse: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsStreamParams]) -> BinaryIO: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsTextResponseParams]) -> str: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsDefaultParams]) -> Openf1IntervalsResponse: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsStreamParams]) -> BinaryIO: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsTextResponseParams]) -> str: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsDefaultParams]) -> Openf1LapsResponse: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationStreamParams]) -> BinaryIO: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationTextResponseParams]) -> str: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationDefaultParams]) -> Openf1LocationResponse: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsTextResponseParams]) -> str: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsDefaultParams]) -> Openf1MeetingsResponse: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesStreamParams]) -> BinaryIO: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesTextResponseParams]) -> str: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesDefaultParams]) -> Openf1OvertakesResponse: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitStreamParams]) -> BinaryIO: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitTextResponseParams]) -> str: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitDefaultParams]) -> Openf1PitResponse: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionStreamParams]) -> BinaryIO: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionTextResponseParams]) -> str: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionDefaultParams]) -> Openf1PositionResponse: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlStreamParams]) -> BinaryIO: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlTextResponseParams]) -> str: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlDefaultParams]) -> Openf1RaceControlResponse: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultStreamParams]) -> BinaryIO: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultTextResponseParams]) -> str: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultDefaultParams]) -> Openf1SessionResultResponse: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsTextResponseParams]) -> str: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsDefaultParams]) -> Openf1SessionsResponse: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridStreamParams]) -> BinaryIO: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridTextResponseParams]) -> str: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridDefaultParams]) -> Openf1StartingGridResponse: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsStreamParams]) -> BinaryIO: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsTextResponseParams]) -> str: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsDefaultParams]) -> Openf1StintsResponse: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioStreamParams]) -> BinaryIO: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioTextResponseParams]) -> str: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioDefaultParams]) -> Openf1TeamRadioResponse: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherStreamParams]) -> BinaryIO: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherTextResponseParams]) -> str: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherDefaultParams]) -> Openf1WeatherResponse: ...

class _AsyncOpenf1Group:
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataStreamParams]) -> BinaryIO: ...
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataTextResponseParams]) -> str: ...
    @overload
    async def car_data(self, **params: Unpack[Openf1CarDataDefaultParams]) -> Openf1CarDataResponse: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversStreamParams]) -> BinaryIO: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversTextResponseParams]) -> str: ...
    @overload
    async def championship_drivers(self, **params: Unpack[Openf1ChampionshipDriversDefaultParams]) -> Openf1ChampionshipDriversResponse: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsTextResponseParams]) -> str: ...
    @overload
    async def championship_teams(self, **params: Unpack[Openf1ChampionshipTeamsDefaultParams]) -> Openf1ChampionshipTeamsResponse: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversStreamParams]) -> BinaryIO: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversTextResponseParams]) -> str: ...
    @overload
    async def drivers(self, **params: Unpack[Openf1DriversDefaultParams]) -> Openf1DriversResponse: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsStreamParams]) -> BinaryIO: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsTextResponseParams]) -> str: ...
    @overload
    async def intervals(self, **params: Unpack[Openf1IntervalsDefaultParams]) -> Openf1IntervalsResponse: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsStreamParams]) -> BinaryIO: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsTextResponseParams]) -> str: ...
    @overload
    async def laps(self, **params: Unpack[Openf1LapsDefaultParams]) -> Openf1LapsResponse: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationStreamParams]) -> BinaryIO: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationTextResponseParams]) -> str: ...
    @overload
    async def location(self, **params: Unpack[Openf1LocationDefaultParams]) -> Openf1LocationResponse: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsTextResponseParams]) -> str: ...
    @overload
    async def meetings(self, **params: Unpack[Openf1MeetingsDefaultParams]) -> Openf1MeetingsResponse: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesStreamParams]) -> BinaryIO: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesTextResponseParams]) -> str: ...
    @overload
    async def overtakes(self, **params: Unpack[Openf1OvertakesDefaultParams]) -> Openf1OvertakesResponse: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitStreamParams]) -> BinaryIO: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitTextResponseParams]) -> str: ...
    @overload
    async def pit(self, **params: Unpack[Openf1PitDefaultParams]) -> Openf1PitResponse: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionStreamParams]) -> BinaryIO: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionTextResponseParams]) -> str: ...
    @overload
    async def position(self, **params: Unpack[Openf1PositionDefaultParams]) -> Openf1PositionResponse: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlStreamParams]) -> BinaryIO: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlTextResponseParams]) -> str: ...
    @overload
    async def race_control(self, **params: Unpack[Openf1RaceControlDefaultParams]) -> Openf1RaceControlResponse: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultStreamParams]) -> BinaryIO: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultTextResponseParams]) -> str: ...
    @overload
    async def session_result(self, **params: Unpack[Openf1SessionResultDefaultParams]) -> Openf1SessionResultResponse: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsTextResponseParams]) -> str: ...
    @overload
    async def sessions(self, **params: Unpack[Openf1SessionsDefaultParams]) -> Openf1SessionsResponse: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridStreamParams]) -> BinaryIO: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridTextResponseParams]) -> str: ...
    @overload
    async def starting_grid(self, **params: Unpack[Openf1StartingGridDefaultParams]) -> Openf1StartingGridResponse: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsStreamParams]) -> BinaryIO: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsTextResponseParams]) -> str: ...
    @overload
    async def stints(self, **params: Unpack[Openf1StintsDefaultParams]) -> Openf1StintsResponse: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioStreamParams]) -> BinaryIO: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioTextResponseParams]) -> str: ...
    @overload
    async def team_radio(self, **params: Unpack[Openf1TeamRadioDefaultParams]) -> Openf1TeamRadioResponse: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherStreamParams]) -> BinaryIO: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherTextResponseParams]) -> str: ...
    @overload
    async def weather(self, **params: Unpack[Openf1WeatherDefaultParams]) -> Openf1WeatherResponse: ...

Openf1CarDataDefaultParams = TypedDict('Openf1CarDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'speed_gte': NotRequired[int],
    'speed_lte': NotRequired[int],
    'rpm_gte': NotRequired[int],
    'rpm_lte': NotRequired[int],
    'throttle_gte': NotRequired[int],
    'throttle_lte': NotRequired[int],
    'n_gear': NotRequired[int],
    'drs': NotRequired[int],
    'brake': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1CarDataTextResponseParams = TypedDict('Openf1CarDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'speed_gte': NotRequired[int],
    'speed_lte': NotRequired[int],
    'rpm_gte': NotRequired[int],
    'rpm_lte': NotRequired[int],
    'throttle_gte': NotRequired[int],
    'throttle_lte': NotRequired[int],
    'n_gear': NotRequired[int],
    'drs': NotRequired[int],
    'brake': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1CarDataStreamParams = TypedDict('Openf1CarDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'speed_gte': NotRequired[int],
    'speed_lte': NotRequired[int],
    'rpm_gte': NotRequired[int],
    'rpm_lte': NotRequired[int],
    'throttle_gte': NotRequired[int],
    'throttle_lte': NotRequired[int],
    'n_gear': NotRequired[int],
    'drs': NotRequired[int],
    'brake': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipDriversDefaultParams = TypedDict('Openf1ChampionshipDriversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipDriversTextResponseParams = TypedDict('Openf1ChampionshipDriversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipDriversStreamParams = TypedDict('Openf1ChampionshipDriversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipTeamsDefaultParams = TypedDict('Openf1ChampionshipTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'team_name': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipTeamsTextResponseParams = TypedDict('Openf1ChampionshipTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'team_name': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1ChampionshipTeamsStreamParams = TypedDict('Openf1ChampionshipTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'team_name': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1DriversDefaultParams = TypedDict('Openf1DriversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'team_name': NotRequired[str],
    'name_acronym': NotRequired[str],
    'full_name': NotRequired[str],
    'country_code': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1DriversTextResponseParams = TypedDict('Openf1DriversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'team_name': NotRequired[str],
    'name_acronym': NotRequired[str],
    'full_name': NotRequired[str],
    'country_code': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1DriversStreamParams = TypedDict('Openf1DriversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'team_name': NotRequired[str],
    'name_acronym': NotRequired[str],
    'full_name': NotRequired[str],
    'country_code': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1IntervalsDefaultParams = TypedDict('Openf1IntervalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'interval_gt': NotRequired[float],
    'interval_lt': NotRequired[float],
    'gap_to_leader_gt': NotRequired[float],
    'gap_to_leader_lt': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1IntervalsTextResponseParams = TypedDict('Openf1IntervalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'interval_gt': NotRequired[float],
    'interval_lt': NotRequired[float],
    'gap_to_leader_gt': NotRequired[float],
    'gap_to_leader_lt': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1IntervalsStreamParams = TypedDict('Openf1IntervalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'interval_gt': NotRequired[float],
    'interval_lt': NotRequired[float],
    'gap_to_leader_gt': NotRequired[float],
    'gap_to_leader_lt': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LapsDefaultParams = TypedDict('Openf1LapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'is_pit_out_lap': NotRequired[bool],
    'lap_duration_gte': NotRequired[float],
    'lap_duration_lte': NotRequired[float],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LapsTextResponseParams = TypedDict('Openf1LapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'is_pit_out_lap': NotRequired[bool],
    'lap_duration_gte': NotRequired[float],
    'lap_duration_lte': NotRequired[float],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LapsStreamParams = TypedDict('Openf1LapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'is_pit_out_lap': NotRequired[bool],
    'lap_duration_gte': NotRequired[float],
    'lap_duration_lte': NotRequired[float],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LocationDefaultParams = TypedDict('Openf1LocationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LocationTextResponseParams = TypedDict('Openf1LocationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1LocationStreamParams = TypedDict('Openf1LocationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1MeetingsDefaultParams = TypedDict('Openf1MeetingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'meeting_name': NotRequired[str],
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'circuit_type': NotRequired[Literal['Permanent', 'Temporary - Road', 'Temporary - Street']],
    'location': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1MeetingsTextResponseParams = TypedDict('Openf1MeetingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'meeting_name': NotRequired[str],
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'circuit_type': NotRequired[Literal['Permanent', 'Temporary - Road', 'Temporary - Street']],
    'location': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1MeetingsStreamParams = TypedDict('Openf1MeetingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'meeting_name': NotRequired[str],
    'circuit_key': NotRequired[int],
    'circuit_short_name': NotRequired[str],
    'circuit_type': NotRequired[Literal['Permanent', 'Temporary - Road', 'Temporary - Street']],
    'location': NotRequired[str],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1OvertakesDefaultParams = TypedDict('Openf1OvertakesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'overtaking_driver_number': NotRequired[int],
    'overtaken_driver_number': NotRequired[int],
    'position': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1OvertakesTextResponseParams = TypedDict('Openf1OvertakesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'overtaking_driver_number': NotRequired[int],
    'overtaken_driver_number': NotRequired[int],
    'position': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1OvertakesStreamParams = TypedDict('Openf1OvertakesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'overtaking_driver_number': NotRequired[int],
    'overtaken_driver_number': NotRequired[int],
    'position': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PitDefaultParams = TypedDict('Openf1PitDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'stop_duration_lt': NotRequired[float],
    'stop_duration_lte': NotRequired[float],
    'lane_duration_gte': NotRequired[float],
    'lane_duration_lte': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PitTextResponseParams = TypedDict('Openf1PitTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'stop_duration_lt': NotRequired[float],
    'stop_duration_lte': NotRequired[float],
    'lane_duration_gte': NotRequired[float],
    'lane_duration_lte': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PitStreamParams = TypedDict('Openf1PitStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'lap_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'stop_duration_lt': NotRequired[float],
    'stop_duration_lte': NotRequired[float],
    'lane_duration_gte': NotRequired[float],
    'lane_duration_lte': NotRequired[float],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PositionDefaultParams = TypedDict('Openf1PositionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PositionTextResponseParams = TypedDict('Openf1PositionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1PositionStreamParams = TypedDict('Openf1PositionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1RaceControlDefaultParams = TypedDict('Openf1RaceControlDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'category': NotRequired[Literal['CarEvent', 'Drs', 'Flag', 'Other', 'SafetyCar', 'SessionStatus']],
    'flag': NotRequired[Literal['BLACK AND WHITE', 'BLUE', 'CHEQUERED', 'CLEAR', 'DOUBLE YELLOW', 'GREEN', 'RED', 'YELLOW']],
    'scope': NotRequired[Literal['Track', 'Driver', 'Sector']],
    'sector': NotRequired[int],
    'lap_number': NotRequired[int],
    'qualifying_phase': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1RaceControlTextResponseParams = TypedDict('Openf1RaceControlTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'category': NotRequired[Literal['CarEvent', 'Drs', 'Flag', 'Other', 'SafetyCar', 'SessionStatus']],
    'flag': NotRequired[Literal['BLACK AND WHITE', 'BLUE', 'CHEQUERED', 'CLEAR', 'DOUBLE YELLOW', 'GREEN', 'RED', 'YELLOW']],
    'scope': NotRequired[Literal['Track', 'Driver', 'Sector']],
    'sector': NotRequired[int],
    'lap_number': NotRequired[int],
    'qualifying_phase': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1RaceControlStreamParams = TypedDict('Openf1RaceControlStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'category': NotRequired[Literal['CarEvent', 'Drs', 'Flag', 'Other', 'SafetyCar', 'SessionStatus']],
    'flag': NotRequired[Literal['BLACK AND WHITE', 'BLUE', 'CHEQUERED', 'CLEAR', 'DOUBLE YELLOW', 'GREEN', 'RED', 'YELLOW']],
    'scope': NotRequired[Literal['Track', 'Driver', 'Sector']],
    'sector': NotRequired[int],
    'lap_number': NotRequired[int],
    'qualifying_phase': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionResultDefaultParams = TypedDict('Openf1SessionResultDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'dnf': NotRequired[bool],
    'dns': NotRequired[bool],
    'dsq': NotRequired[bool],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionResultTextResponseParams = TypedDict('Openf1SessionResultTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'dnf': NotRequired[bool],
    'dns': NotRequired[bool],
    'dsq': NotRequired[bool],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionResultStreamParams = TypedDict('Openf1SessionResultStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'dnf': NotRequired[bool],
    'dns': NotRequired[bool],
    'dsq': NotRequired[bool],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionsDefaultParams = TypedDict('Openf1SessionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'session_name': NotRequired[str],
    'session_type': NotRequired[Literal['Practice', 'Qualifying', 'Race']],
    'meeting_key': NotRequired[str],
    'circuit_key': NotRequired[int],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionsTextResponseParams = TypedDict('Openf1SessionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'session_name': NotRequired[str],
    'session_type': NotRequired[Literal['Practice', 'Qualifying', 'Race']],
    'meeting_key': NotRequired[str],
    'circuit_key': NotRequired[int],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1SessionsStreamParams = TypedDict('Openf1SessionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[int],
    'country_name': NotRequired[str],
    'country_code': NotRequired[str],
    'session_name': NotRequired[str],
    'session_type': NotRequired[Literal['Practice', 'Qualifying', 'Race']],
    'meeting_key': NotRequired[str],
    'circuit_key': NotRequired[int],
    'is_cancelled': NotRequired[bool],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StartingGridDefaultParams = TypedDict('Openf1StartingGridDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StartingGridTextResponseParams = TypedDict('Openf1StartingGridTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StartingGridStreamParams = TypedDict('Openf1StartingGridStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'position_gte': NotRequired[int],
    'position_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StintsDefaultParams = TypedDict('Openf1StintsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'compound': NotRequired[Literal['SOFT', 'MEDIUM', 'HARD', 'INTERMEDIATE', 'WET']],
    'stint_number': NotRequired[int],
    'tyre_age_at_start_gte': NotRequired[int],
    'tyre_age_at_start_lte': NotRequired[int],
    'lap_start_gte': NotRequired[int],
    'lap_start_lte': NotRequired[int],
    'lap_end_gte': NotRequired[int],
    'lap_end_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StintsTextResponseParams = TypedDict('Openf1StintsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'compound': NotRequired[Literal['SOFT', 'MEDIUM', 'HARD', 'INTERMEDIATE', 'WET']],
    'stint_number': NotRequired[int],
    'tyre_age_at_start_gte': NotRequired[int],
    'tyre_age_at_start_lte': NotRequired[int],
    'lap_start_gte': NotRequired[int],
    'lap_start_lte': NotRequired[int],
    'lap_end_gte': NotRequired[int],
    'lap_end_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1StintsStreamParams = TypedDict('Openf1StintsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'compound': NotRequired[Literal['SOFT', 'MEDIUM', 'HARD', 'INTERMEDIATE', 'WET']],
    'stint_number': NotRequired[int],
    'tyre_age_at_start_gte': NotRequired[int],
    'tyre_age_at_start_lte': NotRequired[int],
    'lap_start_gte': NotRequired[int],
    'lap_start_lte': NotRequired[int],
    'lap_end_gte': NotRequired[int],
    'lap_end_lte': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1TeamRadioDefaultParams = TypedDict('Openf1TeamRadioDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1TeamRadioTextResponseParams = TypedDict('Openf1TeamRadioTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1TeamRadioStreamParams = TypedDict('Openf1TeamRadioStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'driver_number': NotRequired[int],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1WeatherDefaultParams = TypedDict('Openf1WeatherDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'air_temperature_gte': NotRequired[float],
    'air_temperature_lte': NotRequired[float],
    'track_temperature_gte': NotRequired[float],
    'track_temperature_lte': NotRequired[float],
    'humidity_gte': NotRequired[float],
    'humidity_lte': NotRequired[float],
    'pressure_gte': NotRequired[float],
    'pressure_lte': NotRequired[float],
    'wind_direction_gte': NotRequired[float],
    'wind_direction_lte': NotRequired[float],
    'wind_speed_gte': NotRequired[float],
    'wind_speed_lte': NotRequired[float],
    'rainfall': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1WeatherTextResponseParams = TypedDict('Openf1WeatherTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'air_temperature_gte': NotRequired[float],
    'air_temperature_lte': NotRequired[float],
    'track_temperature_gte': NotRequired[float],
    'track_temperature_lte': NotRequired[float],
    'humidity_gte': NotRequired[float],
    'humidity_lte': NotRequired[float],
    'pressure_gte': NotRequired[float],
    'pressure_lte': NotRequired[float],
    'wind_direction_gte': NotRequired[float],
    'wind_direction_lte': NotRequired[float],
    'wind_speed_gte': NotRequired[float],
    'wind_speed_lte': NotRequired[float],
    'rainfall': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)

Openf1WeatherStreamParams = TypedDict('Openf1WeatherStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_key': NotRequired[str],
    'meeting_key': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
    'air_temperature_gte': NotRequired[float],
    'air_temperature_lte': NotRequired[float],
    'track_temperature_gte': NotRequired[float],
    'track_temperature_lte': NotRequired[float],
    'humidity_gte': NotRequired[float],
    'humidity_lte': NotRequired[float],
    'pressure_gte': NotRequired[float],
    'pressure_lte': NotRequired[float],
    'wind_direction_gte': NotRequired[float],
    'wind_direction_lte': NotRequired[float],
    'wind_speed_gte': NotRequired[float],
    'wind_speed_lte': NotRequired[float],
    'rainfall': NotRequired[int],
    'filter': NotRequired[list[str]],
}, total=False)
