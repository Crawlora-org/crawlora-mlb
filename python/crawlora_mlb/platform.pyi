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

ModelMlbTransactionsResponseDoc = TypedDict('ModelMlbTransactionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbTransactionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbTransactionsResponse = TypedDict('ModelMlbTransactionsResponse', {
    'count': NotRequired[int],
    'end_date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'start_date': NotRequired[str],
    'transactions': NotRequired[list[ModelMlbTransaction]],
}, total=False)

ModelMlbTransaction = TypedDict('ModelMlbTransaction', {
    'date': NotRequired[str],
    'description': NotRequired[str],
    'effective_date': NotRequired[str],
    'from_team': NotRequired[ModelMlbTeamRef],
    'id': NotRequired[int],
    'player': NotRequired[ModelMlbNamedRef],
    'to_team': NotRequired[ModelMlbTeamRef],
    'type': NotRequired[str],
}, total=False)

ModelMlbTeamRef = TypedDict('ModelMlbTeamRef', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMlbNamedRef = TypedDict('ModelMlbNamedRef', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMlbTeamsResponseDoc = TypedDict('ModelMlbTeamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbTeamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbTeamsResponse = TypedDict('ModelMlbTeamsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[ModelMlbTeam]],
}, total=False)

ModelMlbTeam = TypedDict('ModelMlbTeam', {
    'abbreviation': NotRequired[str],
    'active': NotRequired[bool],
    'club_name': NotRequired[str],
    'division': NotRequired[ModelMlbNamedRef],
    'first_year_of_play': NotRequired[str],
    'id': NotRequired[int],
    'league': NotRequired[ModelMlbNamedRef],
    'location_name': NotRequired[str],
    'name': NotRequired[str],
    'season': NotRequired[int],
    'venue': NotRequired[ModelMlbVenueRef],
}, total=False)

ModelMlbVenueRef = TypedDict('ModelMlbVenueRef', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMlbStatsResponseDoc = TypedDict('ModelMlbStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatsResponse = TypedDict('ModelMlbStatsResponse', {
    'fetched_at': NotRequired[str],
    'group': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'player_id': NotRequired[int],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'splits': NotRequired[list[ModelMlbStatSplit]],
    'team_id': NotRequired[int],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatSplit = TypedDict('ModelMlbStatSplit', {
    'league': NotRequired[ModelMlbNamedRef],
    'player': NotRequired[ModelMlbNamedRef],
    'position': NotRequired[str],
    'rank': NotRequired[int],
    'season': NotRequired[str],
    'stats': NotRequired[dict[str, Any]],
    'team': NotRequired[ModelMlbTeamRef],
}, total=False)

ModelMlbRosterResponseDoc = TypedDict('ModelMlbRosterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbRosterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbRosterResponse = TypedDict('ModelMlbRosterResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'players': NotRequired[list[ModelMlbRosterPlayer]],
    'roster_type': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'team_id': NotRequired[int],
}, total=False)

ModelMlbRosterPlayer = TypedDict('ModelMlbRosterPlayer', {
    'jersey_number': NotRequired[str],
    'person': NotRequired[ModelMlbNamedRef],
    'position': NotRequired[str],
    'position_code': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelMlbStatcastYearToYearResponseDoc = TypedDict('ModelMlbStatcastYearToYearResponseDoc', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'group': NotRequired[str],
    'limit': NotRequired[int],
    'next_year': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastTopPerformersResponseDoc = TypedDict('ModelMlbStatcastTopPerformersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastTopPerformersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastTopPerformersResponse = TypedDict('ModelMlbStatcastTopPerformersResponse', {
    'card_count': NotRequired[int],
    'cards': NotRequired[list[ModelMlbStatcastTopPerformerCard]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelMlbStatcastTopPerformerCard = TypedDict('ModelMlbStatcastTopPerformerCard', {
    'complete_leaderboard_url': NotRequired[str],
    'definition_url': NotRequired[str],
    'id': NotRequired[str],
    'leaders': NotRequired[list[ModelMlbStatcastTopPerformerLeader]],
    'metric': NotRequired[str],
    'player_type': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelMlbStatcastTopPerformerLeader = TypedDict('ModelMlbStatcastTopPerformerLeader', {
    'headshot_url': NotRequired[str],
    'player_id': NotRequired[str],
    'player_name': NotRequired[str],
    'player_url': NotRequired[str],
    'rank': NotRequired[int],
    'team_id': NotRequired[str],
    'team_logo_url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelMlbStatcastSwingTimingDetailsResponseDoc = TypedDict('ModelMlbStatcastSwingTimingDetailsResponseDoc', {
    'details': NotRequired[dict[str, list[dict[str, Any]]]],
    'fetched_at': NotRequired[str],
    'row_id': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastSwingTimingResponseDoc = TypedDict('ModelMlbStatcastSwingTimingResponseDoc', {
    'board': NotRequired[str],
    'game_types': NotRequired[list[str]],
    'rows': NotRequired[list[dict[str, Any]]],
    'seasons': NotRequired[list[str]],
    'splits': NotRequired[list[str]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastSwingPathResponseDoc = TypedDict('ModelMlbStatcastSwingPathResponseDoc', {
    'board': NotRequired[str],
    'game_type': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastSprintSpeedTeamsResponseDoc = TypedDict('ModelMlbStatcastSprintSpeedTeamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastSprintSpeedTeamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastSprintSpeedTeamsResponse = TypedDict('ModelMlbStatcastSprintSpeedTeamsResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'season': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastSprintSpeedResponseDoc = TypedDict('ModelMlbStatcastSprintSpeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastSprintSpeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastSprintSpeedResponse = TypedDict('ModelMlbStatcastSprintSpeedResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'max_season': NotRequired[str],
    'min_season': NotRequired[str],
    'minimum_runs': NotRequired[str],
    'offset': NotRequired[int],
    'position': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastRunningGameDetailsResponseDoc = TypedDict('ModelMlbStatcastRunningGameDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastRunningGameDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastRunningGameDetailsResponse = TypedDict('ModelMlbStatcastRunningGameDetailsResponse', {
    'board': NotRequired[str],
    'entity_id': NotRequired[int],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[ModelMlbStatcastRunningGameDetailsOption],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastRunningGameDetailsOption = TypedDict('ModelMlbStatcastRunningGameDetailsOption', {
    'entity_id': NotRequired[str],
    'game_type': NotRequired[str],
    'limit': NotRequired[int],
    'min_pitches': NotRequired[str],
    'offset': NotRequired[int],
    'pitch_hand': NotRequired[str],
    'prior_pk': NotRequired[str],
    'runner_moved': NotRequired[str],
    'season_end': NotRequired[int],
    'season_start': NotRequired[int],
    'split': NotRequired[str],
    'target_base': NotRequired[str],
    'team': NotRequired[str],
    'type': NotRequired[str],
    'with_team_only': NotRequired[bool],
}, total=False)

ModelMlbStatcastRunningGameResponseDoc = TypedDict('ModelMlbStatcastRunningGameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastRunningGameResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastRunningGameResponse = TypedDict('ModelMlbStatcastRunningGameResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[ModelMlbStatcastRunningGameOption],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastRunningGameOption = TypedDict('ModelMlbStatcastRunningGameOption', {
    'game_type': NotRequired[str],
    'limit': NotRequired[int],
    'min_pitches': NotRequired[str],
    'offset': NotRequired[int],
    'pitch_hand': NotRequired[str],
    'prior_pk': NotRequired[str],
    'runner_moved': NotRequired[str],
    'search': NotRequired[str],
    'season_end': NotRequired[int],
    'season_start': NotRequired[int],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'split': NotRequired[str],
    'target_base': NotRequired[str],
    'team': NotRequired[str],
    'type': NotRequired[str],
    'with_team_only': NotRequired[bool],
}, total=False)

ModelMlbStatcastRunValueResponseDoc = TypedDict('ModelMlbStatcastRunValueResponseDoc', {
    'board': NotRequired[str],
    'group': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastRollingResponseDoc = TypedDict('ModelMlbStatcastRollingResponseDoc', {
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelMlbStatcastRollingGroup]],
    'limit': NotRequired[int],
    'metric': NotRequired[str],
    'offset': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastRollingGroup = TypedDict('ModelMlbStatcastRollingGroup', {
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'role': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'window_pa': NotRequired[int],
}, total=False)

ModelMlbStatcastPlayerDetailsResponseDoc = TypedDict('ModelMlbStatcastPlayerDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastPlayerDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastPlayerDetailsResponse = TypedDict('ModelMlbStatcastPlayerDetailsResponse', {
    'fetched_at': NotRequired[str],
    'player_id': NotRequired[str],
    'player_type': NotRequired[str],
    'plays': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelMlbStatcastPitchTimerResponseDoc = TypedDict('ModelMlbStatcastPitchTimerResponseDoc', {
    'board': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchTempoPlayerResponseDoc = TypedDict('ModelMlbStatcastPitchTempoPlayerResponseDoc', {
    'entity_id': NotRequired[str],
    'game_type': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchTempoResponseDoc = TypedDict('ModelMlbStatcastPitchTempoResponseDoc', {
    'board': NotRequired[str],
    'game_type': NotRequired[str],
    'minimum_pitches': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchMovementResponseDoc = TypedDict('ModelMlbStatcastPitchMovementResponseDoc', {
    'board': NotRequired[str],
    'hand': NotRequired[str],
    'min': NotRequired[str],
    'pitch_type': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchArsenalsResponseDoc = TypedDict('ModelMlbStatcastPitchArsenalsResponseDoc', {
    'board': NotRequired[str],
    'hand': NotRequired[str],
    'min_pitches': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchArsenalDetailsResponseDoc = TypedDict('ModelMlbStatcastPitchArsenalDetailsResponseDoc', {
    'pitch_type': NotRequired[str],
    'player_id': NotRequired[str],
    'player_type': NotRequired[str],
    'plays': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastPitchArsenalResponseDoc = TypedDict('ModelMlbStatcastPitchArsenalResponseDoc', {
    'board': NotRequired[str],
    'min_pa': NotRequired[str],
    'min_pitches': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastPercentileResponseDoc = TypedDict('ModelMlbStatcastPercentileResponseDoc', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[list[ModelMlbStatcastPercentileFilter]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastPercentileFilter = TypedDict('ModelMlbStatcastPercentileFilter', {
    'comparator': NotRequired[str],
    'field': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelMlbStatcastParkFactorsResponseDoc = TypedDict('ModelMlbStatcastParkFactorsResponseDoc', {
    'board': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastBoardResponseDoc = TypedDict('ModelMlbStatcastBoardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastBoardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastBoardResponse = TypedDict('ModelMlbStatcastBoardResponse', {
    'board': NotRequired[str],
    'end_year': NotRequired[int],
    'fetched_at': NotRequired[str],
    'filter_type': NotRequired[str],
    'league_average': NotRequired[list[Any]],
    'limit': NotRequired[int],
    'minimum': NotRequired[str],
    'offset': NotRequired[int],
    'position': NotRequired[str],
    'range': NotRequired[str],
    'roles': NotRequired[list[str]],
    'rows': NotRequired[list[ModelMlbStatcastRow]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'split': NotRequired[str],
    'start_year': NotRequired[int],
    'team_id': NotRequired[int],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelMlbStatcastRow = TypedDict('ModelMlbStatcastRow', {
    'entity_id': NotRequired[str],
    'metrics': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'position': NotRequired[str],
    'qualified': NotRequired[bool],
    'rank': NotRequired[int],
    'team': NotRequired[str],
    'team_id': NotRequired[str],
}, total=False)

ModelMlbStatcastResponseDoc = TypedDict('ModelMlbStatcastResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastResponse = TypedDict('ModelMlbStatcastResponse', {
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'min_bbe': NotRequired[str],
    'offset': NotRequired[int],
    'position': NotRequired[str],
    'rows': NotRequired[list[ModelMlbStatcastRow]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[int],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelMlbStatcastHomeRunsDetailsResponseDoc = TypedDict('ModelMlbStatcastHomeRunsDetailsResponseDoc', {
    'cat': NotRequired[str],
    'player_id': NotRequired[str],
    'player_type': NotRequired[str],
    'plays': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastHomeRunsResponseDoc = TypedDict('ModelMlbStatcastHomeRunsResponseDoc', {
    'board': NotRequired[str],
    'cat': NotRequired[str],
    'min': NotRequired[str],
    'player_type': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastFirstBaseReceivingDetailsResponseDoc = TypedDict('ModelMlbStatcastFirstBaseReceivingDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastFirstBaseReceivingDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastFirstBaseReceivingDetailsResponse = TypedDict('ModelMlbStatcastFirstBaseReceivingDetailsResponse', {
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'player_id': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastFirstBaseReceivingResponseDoc = TypedDict('ModelMlbStatcastFirstBaseReceivingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastFirstBaseReceivingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastFirstBaseReceivingResponse = TypedDict('ModelMlbStatcastFirstBaseReceivingResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_types': NotRequired[list[str]],
    'limit': NotRequired[int],
    'minimum': NotRequired[str],
    'minimum_split': NotRequired[str],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'seasons': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_direction': NotRequired[str],
    'source_url': NotRequired[str],
    'split_year': NotRequired[str],
    'splits': NotRequired[list[str]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastFieldingRunValueResponseDoc = TypedDict('ModelMlbStatcastFieldingRunValueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastFieldingRunValueResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastFieldingRunValueResponse = TypedDict('ModelMlbStatcastFieldingRunValueResponse', {
    'board': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'group_by': NotRequired[list[str]],
    'limit': NotRequired[int],
    'minimum': NotRequired[str],
    'minimum_split': NotRequired[str],
    'offset': NotRequired[int],
    'position': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[str]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherThrowingDetailsResponseDoc = TypedDict('ModelMlbStatcastCatcherThrowingDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastCatcherThrowingDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherThrowingDetailsResponse = TypedDict('ModelMlbStatcastCatcherThrowingDetailsResponse', {
    'entity_id': NotRequired[int],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastCatcherThrowingResponseDoc = TypedDict('ModelMlbStatcastCatcherThrowingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastCatcherThrowingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherThrowingResponse = TypedDict('ModelMlbStatcastCatcherThrowingResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'limit': NotRequired[int],
    'minimum_attempts': NotRequired[str],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'split': NotRequired[str],
    'target_base': NotRequired[str],
    'team': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'with_team_only': NotRequired[bool],
}, total=False)

ModelMlbStatcastCatcherStanceResponseDoc = TypedDict('ModelMlbStatcastCatcherStanceResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastCatcherStanceResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherStanceResponse = TypedDict('ModelMlbStatcastCatcherStanceResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'group_by': NotRequired[list[str]],
    'limit': NotRequired[int],
    'min_pitches': NotRequired[str],
    'min_results': NotRequired[str],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherPopTimeResponseDoc = TypedDict('ModelMlbStatcastCatcherPopTimeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastCatcherPopTimeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherPopTimeResponse = TypedDict('ModelMlbStatcastCatcherPopTimeResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'min_2b_attempts': NotRequired[str],
    'min_3b_attempts': NotRequired[str],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[str],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherFramingDetailsResponseDoc = TypedDict('ModelMlbStatcastCatcherFramingDetailsResponseDoc', {
    'board': NotRequired[str],
    'entity_id': NotRequired[int],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastCatcherFramingResponseDoc = TypedDict('ModelMlbStatcastCatcherFramingResponseDoc', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastCatcherBlockingDetailsResponseDoc = TypedDict('ModelMlbStatcastCatcherBlockingDetailsResponseDoc', {
    'board': NotRequired[str],
    'entity_id': NotRequired[int],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastCatcherBlockingResponseDoc = TypedDict('ModelMlbStatcastCatcherBlockingResponseDoc', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'minimum': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastBirthdayIndexResponseDoc = TypedDict('ModelMlbStatcastBirthdayIndexResponseDoc', {
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'min_games': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'show_inactives': NotRequired[bool],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'today_batters': NotRequired[list[dict[str, Any]]],
    'today_pitchers': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastBattedBallResponseDoc = TypedDict('ModelMlbStatcastBattedBallResponseDoc', {
    'board': NotRequired[str],
    'game_types': NotRequired[list[str]],
    'league_average': NotRequired[list[dict[str, Any]]],
    'min': NotRequired[str],
    'min_split': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'seasons': NotRequired[list[str]],
    'show_league_average': NotRequired[bool],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastBatTrackingResponseDoc = TypedDict('ModelMlbStatcastBatTrackingResponseDoc', {
    'board': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'limit': NotRequired[int],
    'min_group_swings': NotRequired[str],
    'min_swings': NotRequired[str],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'season_end': NotRequired[str],
    'season_start': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastBaserunningResponseDoc = TypedDict('ModelMlbStatcastBaserunningResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastBaserunningResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastBaserunningResponse = TypedDict('ModelMlbStatcastBaserunningResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[ModelMlbStatcastBaserunningOption],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastBaserunningOption = TypedDict('ModelMlbStatcastBaserunningOption', {
    'board': NotRequired[str],
    'game_type': NotRequired[str],
    'key_base_out': NotRequired[str],
    'limit': NotRequired[int],
    'n': NotRequired[str],
    'offset': NotRequired[int],
    'pitch_hand': NotRequired[str],
    'prior_pk': NotRequired[str],
    'runner_moved': NotRequired[str],
    'search': NotRequired[str],
    'season_end': NotRequired[int],
    'season_start': NotRequired[int],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'split': NotRequired[str],
    'target_base': NotRequired[str],
    'team': NotRequired[str],
    'type': NotRequired[str],
    'with_team_only': NotRequired[bool],
}, total=False)

ModelMlbStatcastArmValueDetailsResponseDoc = TypedDict('ModelMlbStatcastArmValueDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastArmValueDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastArmValueDetailsResponse = TypedDict('ModelMlbStatcastArmValueDetailsResponse', {
    'entity_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'plays': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelMlbStatcastArmValueResponseDoc = TypedDict('ModelMlbStatcastArmValueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastArmValueResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastArmValueResponse = TypedDict('ModelMlbStatcastArmValueResponse', {
    'board': NotRequired[str],
    'end_year': NotRequired[int],
    'fetched_at': NotRequired[str],
    'game_type': NotRequired[str],
    'key_base_out': NotRequired[str],
    'limit': NotRequired[int],
    'minimum_opps': NotRequired[str],
    'offset': NotRequired[int],
    'q': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'split': NotRequired[str],
    'start_year': NotRequired[int],
    'team_id': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'with_team_only': NotRequired[bool],
}, total=False)

ModelMlbStatcastArmStrengthPlayerResponseDoc = TypedDict('ModelMlbStatcastArmStrengthPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastArmStrengthPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastArmStrengthPlayerResponse = TypedDict('ModelMlbStatcastArmStrengthPlayerResponse', {
    'fetched_at': NotRequired[str],
    'player_id': NotRequired[str],
    'source_url': NotRequired[str],
    'throws': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastArmStrengthResponseDoc = TypedDict('ModelMlbStatcastArmStrengthResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastArmStrengthResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastArmStrengthResponse = TypedDict('ModelMlbStatcastArmStrengthResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'min_throws': NotRequired[str],
    'offset': NotRequired[int],
    'position': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastArmAngleResponseDoc = TypedDict('ModelMlbStatcastArmAngleResponseDoc', {
    'bat_side': NotRequired[str],
    'board': NotRequired[str],
    'date_end': NotRequired[str],
    'date_start': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game_types': NotRequired[list[str]],
    'group_by': NotRequired[list[str]],
    'league_average': NotRequired[list[dict[str, Any]]],
    'limit': NotRequired[int],
    'min': NotRequired[str],
    'min_group_pitches': NotRequired[str],
    'offset': NotRequired[int],
    'pitch_hand': NotRequired[str],
    'pitch_types': NotRequired[list[str]],
    'rows': NotRequired[list[dict[str, Any]]],
    'seasons': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastActiveSpinResponseDoc = TypedDict('ModelMlbStatcastActiveSpinResponseDoc', {
    'board': NotRequired[str],
    'hand': NotRequired[str],
    'min': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelMlbStatcastAbschallengesResponseDoc = TypedDict('ModelMlbStatcastAbschallengesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStatcastAbschallengesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStatcastAbschallengesResponse = TypedDict('ModelMlbStatcastAbschallengesResponse', {
    'board': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[ModelMlbStatcastAbschallengesOption],
    'rows': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbStatcastAbschallengesOption = TypedDict('ModelMlbStatcastAbschallengesOption', {
    'ball_strike': NotRequired[str],
    'breakeven': NotRequired[str],
    'challenge_team_ids': NotRequired[list[str]],
    'challenge_type': NotRequired[str],
    'data_count': NotRequired[str],
    'data_mode': NotRequired[str],
    'game_types': NotRequired[list[str]],
    'level': NotRequired[str],
    'leverage': NotRequired[str],
    'min_challenges': NotRequired[str],
    'min_opponent_challenges': NotRequired[str],
    'opponent_team_ids': NotRequired[list[str]],
    'pitch_types': NotRequired[list[str]],
    'seasons': NotRequired[list[str]],
    'shadow_zones': NotRequired[list[str]],
    'split_year': NotRequired[str],
    'splits': NotRequired[list[str]],
}, total=False)

ModelMlbStandingsResponseDoc = TypedDict('ModelMlbStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbStandingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbStandingsResponse = TypedDict('ModelMlbStandingsResponse', {
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelMlbStandingsGroup]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelMlbStandingsGroup = TypedDict('ModelMlbStandingsGroup', {
    'division': NotRequired[ModelMlbNamedRef],
    'league': NotRequired[ModelMlbNamedRef],
    'teams': NotRequired[list[ModelMlbStandingsTeam]],
    'type': NotRequired[str],
}, total=False)

ModelMlbStandingsTeam = TypedDict('ModelMlbStandingsTeam', {
    'away_record': NotRequired[ModelMlbRecord],
    'clinched': NotRequired[bool],
    'division_leader': NotRequired[bool],
    'division_rank': NotRequired[str],
    'elimination_number': NotRequired[str],
    'expected_record': NotRequired[ModelMlbRecord],
    'games_back': NotRequired[str],
    'games_played': NotRequired[int],
    'home_record': NotRequired[ModelMlbRecord],
    'last_ten_record': NotRequired[ModelMlbRecord],
    'league_rank': NotRequired[str],
    'losses': NotRequired[int],
    'magic_number': NotRequired[str],
    'run_differential': NotRequired[int],
    'runs_allowed': NotRequired[int],
    'runs_scored': NotRequired[int],
    'streak': NotRequired[str],
    'team': NotRequired[ModelMlbTeamRef],
    'wild_card_games_back': NotRequired[str],
    'winning_percentage': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelMlbRecord = TypedDict('ModelMlbRecord', {
    'losses': NotRequired[int],
    'pct': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelMlbSearchResponseDoc = TypedDict('ModelMlbSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbSearchResponse = TypedDict('ModelMlbSearchResponse', {
    'fetched_at': NotRequired[str],
    'players': NotRequired[list[ModelMlbPlayerSuggestion]],
    'query': NotRequired[str],
    'search_terms': NotRequired[list[ModelMlbTermSuggestion]],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[ModelMlbTeamSuggestion]],
    'topics': NotRequired[list[ModelMlbTopicSuggestion]],
}, total=False)

ModelMlbTopicSuggestion = TypedDict('ModelMlbTopicSuggestion', {
    'display_name': NotRequired[str],
    'fields': NotRequired[list[int]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelMlbTeamSuggestion = TypedDict('ModelMlbTeamSuggestion', {
    'club_name': NotRequired[str],
    'display_name': NotRequired[str],
    'franchise_name': NotRequired[str],
    'id': NotRequired[int],
    'logos': NotRequired[list[ModelMlbImageRef]],
    'name': NotRequired[str],
    'sport_id': NotRequired[int],
    'team_name': NotRequired[str],
    'tri_code': NotRequired[str],
}, total=False)

ModelMlbImageRef = TypedDict('ModelMlbImageRef', {
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMlbTermSuggestion = TypedDict('ModelMlbTermSuggestion', {
    'display_name': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelMlbPlayerSuggestion = TypedDict('ModelMlbPlayerSuggestion', {
    'active': NotRequired[bool],
    'boxscore_name': NotRequired[str],
    'display_name': NotRequired[str],
    'headshots': NotRequired[list[ModelMlbImageRef]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'team_id': NotRequired[int],
    'team_tri_code': NotRequired[str],
    'use_last_name': NotRequired[str],
    'use_name': NotRequired[str],
}, total=False)

ModelMlbScheduleResponseDoc = TypedDict('ModelMlbScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbScheduleResponse = TypedDict('ModelMlbScheduleResponse', {
    'date': NotRequired[str],
    'end_date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelMlbGameSummary]],
    'source_url': NotRequired[str],
    'start_date': NotRequired[str],
    'team_id': NotRequired[int],
    'total_games': NotRequired[int],
}, total=False)

ModelMlbGameSummary = TypedDict('ModelMlbGameSummary', {
    'away': NotRequired[ModelMlbGameSide],
    'day_night': NotRequired[str],
    'double_header': NotRequired[str],
    'game_date': NotRequired[str],
    'game_number': NotRequired[int],
    'game_type': NotRequired[str],
    'home': NotRequired[ModelMlbGameSide],
    'id': NotRequired[int],
    'official_date': NotRequired[str],
    'scheduled_innings': NotRequired[int],
    'season': NotRequired[str],
    'series_description': NotRequired[str],
    'status': NotRequired[ModelMlbGameStatus],
    'venue': NotRequired[ModelMlbVenueRef],
}, total=False)

ModelMlbGameStatus = TypedDict('ModelMlbGameStatus', {
    'abstract': NotRequired[str],
    'code': NotRequired[str],
    'detailed': NotRequired[str],
    'reason': NotRequired[str],
}, total=False)

ModelMlbGameSide = TypedDict('ModelMlbGameSide', {
    'losses': NotRequired[int],
    'probable_pitcher': NotRequired[ModelMlbNamedRef],
    'score': NotRequired[int],
    'team': NotRequired[ModelMlbTeamRef],
    'wins': NotRequired[int],
}, total=False)

ModelMlbProspectStatsResponseDoc = TypedDict('ModelMlbProspectStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbProspectStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbProspectStatsResponse = TypedDict('ModelMlbProspectStatsResponse', {
    'count': NotRequired[int],
    'date_range': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'list_type': NotRequired[str],
    'min_pa': NotRequired[int],
    'offset': NotRequired[int],
    'player_type': NotRequired[str],
    'players': NotRequired[list[ModelMlbProspectStat]],
    'position': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelMlbProspectStat = TypedDict('ModelMlbProspectStat', {
    'age': NotRequired[int],
    'average': NotRequired[str],
    'batting_stats': NotRequired[dict[str, Any]],
    'blown_saves': NotRequired[int],
    'era': NotRequired[str],
    'holds': NotRequired[int],
    'losses': NotRequired[int],
    'name': NotRequired[str],
    'pitching_stats': NotRequired[dict[str, Any]],
    'player_id': NotRequired[int],
    'position': NotRequired[str],
    'rank': NotRequired[int],
    'saves': NotRequired[int],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'team_id': NotRequired[int],
    'team_level': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelMlbProspectRankingsResponseDoc = TypedDict('ModelMlbProspectRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbProspectRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbProspectRankingsResponse = TypedDict('ModelMlbProspectRankingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'players': NotRequired[list[ModelMlbProspectRanking]],
    'position': NotRequired[str],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'team_slug': NotRequired[str],
    'total': NotRequired[int],
    'view': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelMlbProspectRanking = TypedDict('ModelMlbProspectRanking', {
    'affiliate': NotRequired[str],
    'affiliate_id': NotRequired[int],
    'age': NotRequired[int],
    'bats': NotRequired[str],
    'birth_city': NotRequired[str],
    'birth_country': NotRequired[str],
    'birth_date': NotRequired[str],
    'college': NotRequired[str],
    'draft_pick': NotRequired[int],
    'draft_round': NotRequired[str],
    'draft_year': NotRequired[int],
    'eta': NotRequired[str],
    'headshot_url': NotRequired[str],
    'height': NotRequired[str],
    'level': NotRequired[str],
    'name': NotRequired[str],
    'player_id': NotRequired[int],
    'position': NotRequired[str],
    'rank': NotRequired[int],
    'school': NotRequired[str],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'team_id': NotRequired[int],
    'throws': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelMlbPlayerResponseDoc = TypedDict('ModelMlbPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbPlayerResponse = TypedDict('ModelMlbPlayerResponse', {
    'fetched_at': NotRequired[str],
    'player': NotRequired[ModelMlbPlayer],
    'source_url': NotRequired[str],
}, total=False)

ModelMlbPlayer = TypedDict('ModelMlbPlayer', {
    'active': NotRequired[bool],
    'bat_side': NotRequired[str],
    'birth_city': NotRequired[str],
    'birth_country': NotRequired[str],
    'birth_date': NotRequired[str],
    'current_age': NotRequired[int],
    'current_team': NotRequired[ModelMlbTeamRef],
    'full_name': NotRequired[str],
    'height': NotRequired[str],
    'id': NotRequired[int],
    'mlb_debut_date': NotRequired[str],
    'pitch_hand': NotRequired[str],
    'position': NotRequired[str],
    'position_code': NotRequired[str],
    'primary_number': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelMlbLeagueLeadersResponseDoc = TypedDict('ModelMlbLeagueLeadersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbLeagueLeadersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbLeagueLeadersResponse = TypedDict('ModelMlbLeagueLeadersResponse', {
    'categories': NotRequired[list[str]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'results': NotRequired[list[ModelMlbLeaderCategory]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelMlbLeaderCategory = TypedDict('ModelMlbLeaderCategory', {
    'category': NotRequired[str],
    'game_type': NotRequired[str],
    'group': NotRequired[str],
    'leaders': NotRequired[list[ModelMlbLeaderEntry]],
    'season': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbLeaderEntry = TypedDict('ModelMlbLeaderEntry', {
    'league': NotRequired[ModelMlbNamedRef],
    'player': NotRequired[ModelMlbNamedRef],
    'rank': NotRequired[int],
    'season': NotRequired[str],
    'stats': NotRequired[dict[str, Any]],
    'team': NotRequired[ModelMlbTeamRef],
    'value': NotRequired[str],
}, total=False)

ModelMlbPlayByPlayResponseDoc = TypedDict('ModelMlbPlayByPlayResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbPlayByPlayResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbPlayByPlayResponse = TypedDict('ModelMlbPlayByPlayResponse', {
    'fetched_at': NotRequired[str],
    'game_id': NotRequired[int],
    'plays': NotRequired[list[ModelMlbPlay]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMlbPlay = TypedDict('ModelMlbPlay', {
    'at_bat_index': NotRequired[int],
    'batter': NotRequired[ModelMlbNamedRef],
    'description': NotRequired[str],
    'event': NotRequired[str],
    'event_type': NotRequired[str],
    'events': NotRequired[list[ModelMlbPlayEvent]],
    'half_inning': NotRequired[str],
    'inning': NotRequired[int],
    'is_complete': NotRequired[bool],
    'pitcher': NotRequired[ModelMlbNamedRef],
}, total=False)

ModelMlbPlayEvent = TypedDict('ModelMlbPlayEvent', {
    'description': NotRequired[str],
    'details': NotRequired[dict[str, Any]],
    'end_time': NotRequired[str],
    'index': NotRequired[int],
    'is_pitch': NotRequired[bool],
    'pitch_data': NotRequired[dict[str, Any]],
    'pitch_number': NotRequired[int],
    'start_time': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelMlbBoxscoreResponseDoc = TypedDict('ModelMlbBoxscoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbBoxscoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbBoxscoreResponse = TypedDict('ModelMlbBoxscoreResponse', {
    'away': NotRequired[ModelMlbBoxscoreTeam],
    'fetched_at': NotRequired[str],
    'game_id': NotRequired[int],
    'home': NotRequired[ModelMlbBoxscoreTeam],
    'source_url': NotRequired[str],
}, total=False)

ModelMlbBoxscoreTeam = TypedDict('ModelMlbBoxscoreTeam', {
    'players': NotRequired[list[ModelMlbBoxscorePlayer]],
    'team': NotRequired[ModelMlbTeamRef],
    'team_stats': NotRequired[dict[str, dict[str, Any]]],
}, total=False)

ModelMlbBoxscorePlayer = TypedDict('ModelMlbBoxscorePlayer', {
    'batting_order': NotRequired[str],
    'person': NotRequired[ModelMlbNamedRef],
    'position': NotRequired[str],
    'stats': NotRequired[dict[str, dict[str, Any]]],
}, total=False)

ModelMlbGameResponseDoc = TypedDict('ModelMlbGameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbGameResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbGameResponse = TypedDict('ModelMlbGameResponse', {
    'away_boxscore': NotRequired[ModelMlbTeamBoxscore],
    'decisions': NotRequired[ModelMlbDecision],
    'fetched_at': NotRequired[str],
    'game': NotRequired[ModelMlbGameSummary],
    'home_boxscore': NotRequired[ModelMlbTeamBoxscore],
    'linescore': NotRequired[ModelMlbLinescore],
    'source_url': NotRequired[str],
}, total=False)

ModelMlbLinescore = TypedDict('ModelMlbLinescore', {
    'away_errors': NotRequired[int],
    'away_hits': NotRequired[int],
    'away_runs': NotRequired[int],
    'current_inning': NotRequired[int],
    'home_errors': NotRequired[int],
    'home_hits': NotRequired[int],
    'home_runs': NotRequired[int],
    'inning_state': NotRequired[str],
    'innings': NotRequired[list[ModelMlbInning]],
    'scheduled_innings': NotRequired[int],
}, total=False)

ModelMlbInning = TypedDict('ModelMlbInning', {
    'away_errors': NotRequired[int],
    'away_hits': NotRequired[int],
    'away_runs': NotRequired[int],
    'home_errors': NotRequired[int],
    'home_hits': NotRequired[int],
    'home_runs': NotRequired[int],
    'number': NotRequired[int],
}, total=False)

ModelMlbTeamBoxscore = TypedDict('ModelMlbTeamBoxscore', {
    'batters': NotRequired[list[int]],
    'pitchers': NotRequired[list[int]],
    'players_used': NotRequired[int],
    'team': NotRequired[ModelMlbTeamRef],
    'team_stats': NotRequired[dict[str, dict[str, Any]]],
}, total=False)

ModelMlbDecision = TypedDict('ModelMlbDecision', {
    'loser': NotRequired[ModelMlbNamedRef],
    'save': NotRequired[ModelMlbNamedRef],
    'winner': NotRequired[ModelMlbNamedRef],
}, total=False)

ModelMlbEditorialFeedResponseDoc = TypedDict('ModelMlbEditorialFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbEditorialFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbEditorialFeedResponse = TypedDict('ModelMlbEditorialFeedResponse', {
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelMlbDiscoveryResponseDoc = TypedDict('ModelMlbDiscoveryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMlbMlbdiscoveryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMlbMlbdiscoveryResponse = TypedDict('ModelMlbMlbdiscoveryResponse', {
    'divisions': NotRequired[list[ModelMlbNamedRef]],
    'fetched_at': NotRequired[str],
    'game_types': NotRequired[list[ModelMlbEnumValue]],
    'leader_categories': NotRequired[list[ModelMlbEnumValue]],
    'leagues': NotRequired[list[ModelMlbNamedRef]],
    'prospect_date_ranges': NotRequired[list[ModelMlbEnumValue]],
    'prospect_minimum_pa': NotRequired[list[int]],
    'prospect_positions': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_positions': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_teams': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_views': NotRequired[list[ModelMlbEnumValue]],
    'prospect_ranking_years': NotRequired[list[ModelMlbEnumValue]],
    'roster_types': NotRequired[list[ModelMlbEnumValue]],
    'sections': NotRequired[list[ModelMlbNavigationItem]],
    'source_url': NotRequired[str],
    'sports': NotRequired[list[ModelMlbNamedRef]],
    'standings_types': NotRequired[list[ModelMlbEnumValue]],
    'stat_groups': NotRequired[list[ModelMlbEnumValue]],
    'stat_hitter_positions': NotRequired[list[ModelMlbEnumValue]],
    'stat_player_pools': NotRequired[list[ModelMlbEnumValue]],
    'stat_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_abs_challenge_filters': NotRequired[ModelMlbStatcastAbschallengeFilters],
    'statcast_active_spin_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_active_spin_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_active_spin_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_active_spin_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_active_spin_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_group_by': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_group_minimum_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_angle_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_min_throws': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_strength_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_max_year': NotRequired[int],
    'statcast_arm_value_min_year': NotRequired[int],
    'statcast_arm_value_minimum_opportunities': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_situations': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_split_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_with_team_only': NotRequired[list[ModelMlbEnumValue]],
    'statcast_arm_value_years': NotRequired[list[int]],
    'statcast_baserunning_filters': NotRequired[ModelMlbStatcastBaserunningFilters],
    'statcast_bat_tracking_attack_zones': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_bat_sides': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_contact_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_counts': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_group_by': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_hard_hit_values': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_min_group_swings': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_min_swings': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_pitch_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_bat_tracking_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_max_year': NotRequired[int],
    'statcast_batted_ball_min_splits': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_min_year': NotRequired[int],
    'statcast_batted_ball_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_sides': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_split_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_splits': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_batted_ball_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_blocking_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_ball_strike': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_bat_sides': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_calls': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_min_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_min_results': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_pitch_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_framing_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_min_2b_attempts': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_min_3b_attempts': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_pop_time_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_group_by': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_knee_codes': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_min_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_min_results': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_sides': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_stance_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_minimum_attempts': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_target_bases': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_catcher_throwing_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_entity_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_expected_filter_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_expected_max_year': NotRequired[int],
    'statcast_expected_min_year': NotRequired[int],
    'statcast_expected_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_expected_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_expected_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_expected_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_batting_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_fielding_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_group_by': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_fielding_run_value_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_field_out_values': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_minimum_heights': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_minimum_split_values': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_runner_states': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_secondary_splits': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_split_year_values': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_throw_heights': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_throw_locations': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_throw_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_time_bins': NotRequired[list[ModelMlbEnumValue]],
    'statcast_first_base_receiving_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_categories': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_minimum_home_runs': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_player_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_home_runs_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_leaderboards': NotRequired[list[ModelMlbEnumValue]],
    'statcast_max_year': NotRequired[int],
    'statcast_min_year': NotRequired[int],
    'statcast_minimum_bbe': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_max_year': NotRequired[int],
    'statcast_oaa_min_year': NotRequired[int],
    'statcast_oaa_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_ranges': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_roles': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_oaa_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_bat_sides': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_conditions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_dimension_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_parks': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_rolling_windows': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_statcast_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_stats': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_park_factor_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_batter_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_batter_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_comparators': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_pitcher_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_pitcher_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_percentile_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_min_pa': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_min_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_pitch_aliases': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenal_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_minimum_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_spin_cutoff_year': NotRequired[int],
    'statcast_pitch_arsenals_team_abbreviations': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_arsenals_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_hands': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_movement_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_minimum_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_player_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_split_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_with_team_only': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_tempo_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_chart_sorts': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_include_zeroes': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_minimum_pitches': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_pitch_timer_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_player_detail_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_rolling_metrics': NotRequired[list[ModelMlbEnumValue]],
    'statcast_rolling_roles': NotRequired[list[ModelMlbEnumValue]],
    'statcast_rolling_window_pa_values': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_groups': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_leverages': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_minimums': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_subtypes': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_run_value_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_running_game_filters': NotRequired[ModelMlbStatcastRunningGameFilters],
    'statcast_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_minimum_runs': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_positions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_seasons': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_team_abbreviations': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_team_ids': NotRequired[list[ModelMlbEnumValue]],
    'statcast_sprint_speed_team_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_path_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_path_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_path_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_flags': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_game_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_groups_x': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_groups_y': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_groups_z': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_splits': NotRequired[list[ModelMlbEnumValue]],
    'statcast_swing_timing_types': NotRequired[list[ModelMlbEnumValue]],
    'statcast_top_performers_years': NotRequired[list[int]],
    'statcast_year_to_year_comparison_years': NotRequired[list[ModelMlbEnumValue]],
    'statcast_year_to_year_groups': NotRequired[list[ModelMlbEnumValue]],
    'statcast_year_to_year_sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'statcast_year_to_year_types': NotRequired[list[ModelMlbEnumValue]],
}, total=False)

ModelMlbEnumValue = TypedDict('ModelMlbEnumValue', {
    'description': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelMlbStatcastRunningGameFilters = TypedDict('ModelMlbStatcastRunningGameFilters', {
    'game_types': NotRequired[list[ModelMlbEnumValue]],
    'minimum_pitches': NotRequired[list[ModelMlbEnumValue]],
    'pitch_hands': NotRequired[list[ModelMlbEnumValue]],
    'prior_pickoffs': NotRequired[list[ModelMlbEnumValue]],
    'runner_moved': NotRequired[list[ModelMlbEnumValue]],
    'seasons': NotRequired[list[ModelMlbEnumValue]],
    'sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'sort_fields': NotRequired[list[ModelMlbEnumValue]],
    'target_bases': NotRequired[list[ModelMlbEnumValue]],
    'teams': NotRequired[list[ModelMlbEnumValue]],
    'types': NotRequired[list[ModelMlbEnumValue]],
}, total=False)

ModelMlbStatcastBaserunningFilters = TypedDict('ModelMlbStatcastBaserunningFilters', {
    'boards': NotRequired[list[ModelMlbEnumValue]],
    'game_types': NotRequired[list[ModelMlbEnumValue]],
    'groups': NotRequired[dict[str, list[ModelMlbEnumValue]]],
    'key_base_outs': NotRequired[list[ModelMlbEnumValue]],
    'minimums': NotRequired[dict[str, list[ModelMlbEnumValue]]],
    'pitch_hands': NotRequired[list[ModelMlbEnumValue]],
    'prior_pickoffs': NotRequired[list[ModelMlbEnumValue]],
    'runner_moved': NotRequired[list[ModelMlbEnumValue]],
    'seasons': NotRequired[list[ModelMlbEnumValue]],
    'sort_directions': NotRequired[list[ModelMlbEnumValue]],
    'sort_fields': NotRequired[dict[str, list[ModelMlbEnumValue]]],
    'splits': NotRequired[list[ModelMlbEnumValue]],
    'target_bases': NotRequired[list[ModelMlbEnumValue]],
    'teams': NotRequired[list[ModelMlbEnumValue]],
}, total=False)

ModelMlbStatcastAbschallengeFilters = TypedDict('ModelMlbStatcastAbschallengeFilters', {
    'ball_strike': NotRequired[list[ModelMlbEnumValue]],
    'breakeven': NotRequired[list[ModelMlbEnumValue]],
    'challenge_types': NotRequired[list[ModelMlbEnumValue]],
    'data_counts': NotRequired[list[ModelMlbEnumValue]],
    'data_modes': NotRequired[list[ModelMlbEnumValue]],
    'game_types': NotRequired[list[ModelMlbEnumValue]],
    'levels': NotRequired[list[ModelMlbEnumValue]],
    'leverage': NotRequired[list[ModelMlbEnumValue]],
    'minimum_challenges': NotRequired[list[ModelMlbEnumValue]],
    'pitch_types': NotRequired[list[ModelMlbEnumValue]],
    'seasons': NotRequired[list[ModelMlbEnumValue]],
    'shadow_zones': NotRequired[list[ModelMlbEnumValue]],
    'split_year': NotRequired[list[ModelMlbEnumValue]],
    'splits': NotRequired[list[ModelMlbEnumValue]],
    'team_ids': NotRequired[list[ModelMlbEnumValue]],
}, total=False)

ModelMlbNavigationItem = TypedDict('ModelMlbNavigationItem', {
    'children': NotRequired[list[ModelMlbNavigationItem]],
    'label': NotRequired[str],
    'url': NotRequired[str],
    'visible': NotRequired[bool],
}, total=False)

MlbDiscoveryResponse = ModelMlbDiscoveryResponseDoc
MlbDiscoveryParams = TypedDict('MlbDiscoveryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MlbEditorialFeedResponse = ModelMlbEditorialFeedResponseDoc
MlbEditorialFeedParams = TypedDict('MlbEditorialFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'language': NotRequired[Literal['EN_US', 'ES_US']],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
}, total=False)

MlbGameResponse = ModelMlbGameResponseDoc
MlbGameParams = TypedDict('MlbGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MlbGameBoxscoreResponse = ModelMlbBoxscoreResponseDoc
MlbGameBoxscoreParams = TypedDict('MlbGameBoxscoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MlbGamePlayByPlayResponse = ModelMlbPlayByPlayResponseDoc
MlbGamePlayByPlayParams = TypedDict('MlbGamePlayByPlayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MlbLeagueLeadersResponse = ModelMlbLeagueLeadersResponseDoc
MlbLeagueLeadersParams = TypedDict('MlbLeagueLeadersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'categories': Required[str],
    'season': NotRequired[int],
    'group': NotRequired[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'league_id': NotRequired[Literal['103', '104']],
    'limit': NotRequired[int],
}, total=False)

MlbLeagueStatsResponse = ModelMlbStatsResponseDoc
MlbLeagueStatsParams = TypedDict('MlbLeagueStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
    'league_id': NotRequired[Literal['103', '104']],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'OF', 'IF']],
    'player_pool': NotRequired[Literal['QUALIFIED', 'ALL']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbPlayerResponse = ModelMlbPlayerResponseDoc
MlbPlayerParams = TypedDict('MlbPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MlbPlayerStatsResponse = ModelMlbStatsResponseDoc
MlbPlayerStatsParams = TypedDict('MlbPlayerStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbProspectRankingsResponse = ModelMlbProspectRankingsResponseDoc
MlbProspectRankingsParams = TypedDict('MlbProspectRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'view': NotRequired[Literal['top100', 'team', 'position', 'draft', 'international']],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2011', '2012']],
    'team_slug': NotRequired[str],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'team_filter': NotRequired[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['rank', 'level', 'eta', 'age']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectStatsResponse = ModelMlbProspectStatsResponseDoc
MlbProspectStatsParams = TypedDict('MlbProspectStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list_type': NotRequired[Literal['top100', 'all']],
    'team_id': NotRequired[str],
    'date_range': NotRequired[Literal['today', '1day', '10day', '30day', 'springTraining', 'Year2019', 'Year2020', 'Year2021', 'Year2022', 'Year2023', 'Year2024', 'Year2025', 'Year2026']],
    'player_type': NotRequired[Literal['batters', 'pitchers']],
    'min_pa': NotRequired[Literal['1', '5', '10', '25', '50', '100', '150', '200', '250']],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'q': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbScheduleResponse = ModelMlbScheduleResponseDoc
MlbScheduleParams = TypedDict('MlbScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'team_id': NotRequired[str],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
}, total=False)

MlbSearchResponse = ModelMlbSearchResponseDoc
MlbSearchParams = TypedDict('MlbSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

MlbStandingsResponse = ModelMlbStandingsResponseDoc
MlbStandingsParams = TypedDict('MlbStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
    'type': NotRequired[Literal['regularSeason', 'wildCard', 'divisionLeaders', 'wildCardWithLeaders', 'firstHalf', 'secondHalf', 'springTraining', 'postseason', 'byDivision', 'byConference', 'byLeague', 'byOrganization', 'currentHalf']],
    'date': NotRequired[str],
}, total=False)

MlbStatcastAbsChallengesResponse = ModelMlbStatcastAbschallengesResponseDoc
MlbStatcastAbsChallengesParams = TypedDict('MlbStatcastAbsChallengesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'challenge_type': NotRequired[Literal['batter', 'batting-team', 'catcher', 'pitcher', 'catching-team', 'team-summary', 'league']],
    'seasons': NotRequired[list[Literal['2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'S', 'F', 'D', 'L', 'W']]],
    'data_mode': NotRequired[Literal['for', 'against']],
    'data_count': NotRequired[Literal['chal', 'runs']],
    'min_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'min_opponent_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'level': NotRequired[Literal['mlb', 'aaa']],
    'leverage': NotRequired[Literal['vlow', 'low', 'med', 'high']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'breakeven': NotRequired[Literal['low', 'med', 'high', 'vhigh']],
    'split_year': NotRequired[Literal['0', '1']],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'bat_position_code', 'lineup_cd', 'leverage_run_value_code', 'is_strike_calc', 'home_away', 'api_pitch_type_group03', 'gameday3_pitchzone_cd', 'abschallenge_breakeven_code']]],
    'challenge_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'opponent_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'shadow_zones': NotRequired[list[Literal['11', '12', '13', '14', '16', '17', '18', '19']]],
}, total=False)

MlbStatcastActiveSpinResponse = ModelMlbStatcastActiveSpinResponseDoc
MlbStatcastActiveSpinParams = TypedDict('MlbStatcastActiveSpinParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[Literal['2026_spin-based', '2026_observed', '2025_spin-based', '2025_observed', '2024_spin-based', '2024_observed', '2023_spin-based', '2023_observed', '2022_spin-based', '2022_observed', '2021_spin-based', '2021_observed', '2020_spin-based', '2020_observed', '2019_observed', '2018_observed', '2017_observed']],
    'min': NotRequired[Literal['50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'hand': NotRequired[Literal['R', 'L']],
    'sort': NotRequired[Literal['name_display_last_first', 'team_id', 'pitch_hand', 'formatted_active_spin_fourseam', 'formatted_active_spin_sinker', 'formatted_active_spin_cutter', 'formatted_active_spin_changeup', 'formatted_active_spin_splitter', 'formatted_active_spin_curve', 'formatted_active_spin_slider', 'formatted_active_spin_sweeper', 'formatted_active_spin_slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmAngleResponse = ModelMlbStatcastArmAngleResponseDoc
MlbStatcastArmAngleParams = TypedDict('MlbStatcastArmAngleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'seasons': NotRequired[list[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020']]],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'game_types': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'bat_side': NotRequired[Literal['L', 'R']],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000', '2500', '3000']],
    'min_group_pitches': NotRequired[Literal['1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000']],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'api_pitch_type_group03', 'game_type', 'bat_side', 'fld_team_id']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand', 'n_pitches', 'arm_angle', 'release_ball_x', 'relative_release_ball_x', 'release_ball_z', 'relative_shoulder_x', 'shoulder_z']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthResponse = ModelMlbStatcastArmStrengthResponseDoc
MlbStatcastArmStrengthParams = TypedDict('MlbStatcastArmStrengthParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['player', 'team']],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'position': NotRequired[Literal['arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'min_throws': NotRequired[Literal['50', '100', '300', '500', '1000']],
    'sort': NotRequired[Literal['fielder_name', 'team_name', 'total_throws', 'max_arm_strength', 'arm_overall', 'arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthPlayerResponse = ModelMlbStatcastArmStrengthPlayerResponseDoc
MlbStatcastArmStrengthPlayerParams = TypedDict('MlbStatcastArmStrengthPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
}, total=False)

MlbStatcastArmValueResponse = ModelMlbStatcastArmValueResponseDoc
MlbStatcastArmValueParams = TypedDict('MlbStatcastArmValueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit', 'Batting Team', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'n_att_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmValueDetailsResponse = ModelMlbStatcastArmValueDetailsResponseDoc
MlbStatcastArmValueDetailsParams = TypedDict('MlbStatcastArmValueDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
}, total=False)

MlbStatcastBaserunningResponse = ModelMlbStatcastBaserunningResponseDoc
MlbStatcastBaserunningParams = TypedDict('MlbStatcastBaserunningParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'board': Required[Literal['baserunning-run-value', 'basestealing-running-game', 'baserunning']],
    'type': NotRequired[Literal['Run', 'Bat', 'Batting Team', 'Pitching Team', 'Fld', 'Pit', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['no', 'yes']],
    'n': NotRequired[Literal['q', 'top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000', '1500', '2000']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N_runner_moved', 'N_runner_moved_SBX', 'N_runner_moved_XB', 'runner_runs_SB2', 'runner_runs_SB3', 'runner_runs_SBX', 'runner_runs_XB', 'runner_runs_XB_freeze', 'runner_runs_XB_snipe', 'runner_runs_XB_swipe', 'runner_runs_tot', 'simple_stolen_on_running_act_SB2', 'simple_stolen_on_running_act_SB3', 'bk', 'catcher_name', 'cs', 'entity_id', 'fb', 'fielder_name', 'game_date', 'n_bk', 'n_cs', 'n_fb', 'n_init', 'n_minus', 'n_pk', 'n_plus', 'n_sb', 'net_act_minus', 'net_act_plus', 'pitcher_name', 'pk', 'r_primary_lead', 'r_primary_lead_sbx', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'r_secondary_lead', 'r_secondary_lead_sbx', 'r_sprint_speed_top50percent', 'rate_sbx', 'runner_moved_cd', 'runner_name', 'runs_stolen_on_running_act', 'sb', 'sba', 'simple_stolen_on_running_act', 'target_base', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBatTrackingResponse = ModelMlbStatcastBatTrackingResponseDoc
MlbStatcastBatTrackingParams = TypedDict('MlbStatcastBatTrackingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'bat_contact_code', 'api_pitch_type_group03', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2']]],
    'sort': NotRequired[Literal['avg_batter_x_position', 'avg_batter_y_position', 'avg_intercept_x_vs_batter', 'avg_intercept_y_vs_batter', 'avg_foot_sep0', 'avg_foot_angle0', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'attack_angle', 'avg_plane_vertical_angle', 'avg_sweetspot_speed_mph', 'avg_sweetspot_speed_mph_qualified', 'avg_is_sweetspot_speed_high', 'avg_is_sweetspot_speed_high_qualified', 'squared_up', 'squared_up_qualified', 'squared_up_per_bat_contact', 'squared_up_per_swing', 'squared_up_with_speed', 'squared_up_with_speed_qualified', 'squared_up_with_speed_per_bat_contact', 'squared_up_with_speed_per_swing', 'swing_length_qualified', 'swords', 'swings_qualified', 'percent_qualified', 'hit_into_play_qualified', 'bat_contact', 'bat_contact_qualified', 'count', 'delta_run_exp', 'hit_into_play_per_swing', 'pitcher_delta_run_exp', 'strikes_swinging_qualified', 'sweetspot_speed_high_qualified', 'strike_swinging_per_swing', 'id', 'name', 'batter_name', 'b_name_display_first_last', 'savant_batter_id', 'team_id', 'team_name', 'side', 'n_sides', 'n_teams', 'bat_side_formatted']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBattedBallResponse = ModelMlbStatcastBattedBallResponseDoc
MlbStatcastBattedBallParams = TypedDict('MlbStatcastBattedBallParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'api_pitch_type_group03', 'bat_side', 'pitch_hand']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'include_league_average': NotRequired[bool],
    'sort': NotRequired[Literal['name', 'team_name', 'num_bbe', 'gb_rate', 'air_rate', 'fb_rate', 'ld_rate', 'pu_rate', 'pull_rate', 'straight_rate', 'oppo_rate', 'pull_gb_rate', 'straight_gb_rate', 'oppo_gb_rate', 'pull_air_rate', 'straight_air_rate', 'oppo_air_rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBirthdayIndexResponse = ModelMlbStatcastBirthdayIndexResponseDoc
MlbStatcastBirthdayIndexParams = TypedDict('MlbStatcastBirthdayIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'min_games': NotRequired[Literal['1', '2', '3', '5', '8', '10']],
    'date': NotRequired[str],
    'show_inactives': NotRequired[bool],
    'sort': NotRequired[Literal['player_name', 'is_player_active', 'birth_day_noyear_sort_hidden', 'age', 'daysUntil', 'birthday_index', 'birthday_games', 'birthday_pa', 'birthday_hits', 'birthday_hit_1b', 'birthday_hit_2b', 'birthday_hit_3b', 'birthday_hit_hr', 'birthday_strikeout', 'birthday_k_percent', 'birthday_walk', 'birthday_bb_percent', 'birthday_BA', 'non_birthday_BA', 'birthday_BA_diff', 'birthday_OPS', 'non_birthday_OPS', 'birthday_OPS_diff', 'birthday_wOBA', 'non_birthday_wOBA', 'birthday_wOBA_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingResponse = ModelMlbStatcastCatcherBlockingResponseDoc
MlbStatcastCatcherBlockingParams = TypedDict('MlbStatcastCatcherBlockingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'min': NotRequired[Literal['q', '1', '50', '100', '250', '500', '1000', '2000', '3000', '4000', '5000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N', 'catcher_runs', 'diff_runner_pbwp', 'N_runner_pbwp', 'x_runner_pbwp', 'diff_rate_runner_pbwp', 'freq_pbwp_1_easy', 'freq_pbwp_2_medium', 'freq_pbwp_3_tough', 'diff_runner_pbwp_1_easy', 'diff_runner_pbwp_2_medium', 'diff_runner_pbwp_3_tough']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingDetailsResponse = ModelMlbStatcastCatcherBlockingDetailsResponseDoc
MlbStatcastCatcherBlockingDetailsParams = TypedDict('MlbStatcastCatcherBlockingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingResponse = ModelMlbStatcastCatcherFramingResponseDoc
MlbStatcastCatcherFramingParams = TypedDict('MlbStatcastCatcherFramingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'sort': NotRequired[Literal['name', 'team_name', 'pitches', 'pitches_shadow', 'rv_tot', 'pct_tot', 'pitches_shadow_top', 'rv_shadow_top', 'pct_shadow_top', 'pitches_shadow_bot', 'rv_shadow_bot', 'pct_shadow_bot', 'pitches_11', 'rv_11', 'pct_11', 'pitches_12', 'rv_12', 'pct_12', 'pitches_13', 'rv_13', 'pct_13', 'pitches_14', 'rv_14', 'pct_14', 'pitches_16', 'rv_16', 'pct_16', 'pitches_17', 'rv_17', 'pct_17', 'pitches_18', 'rv_18', 'pct_18', 'pitches_19', 'rv_19', 'pct_19', 'pitches_heart', 'rv_heart', 'pct_heart', 'pitches_chwa', 'rv_chwa', 'pct_chwa', 'pitches_bin_minus10', 'pitches_bin_minus9', 'pitches_bin_minus8', 'pitches_bin_minus7', 'pitches_bin_minus6', 'pitches_bin_minus5', 'pitches_bin_minus4', 'pitches_bin_minus3', 'pitches_bin_minus2', 'pitches_bin_minus1', 'pitches_bin_0', 'pitches_bin_1', 'pitches_bin_2', 'pitches_bin_3', 'pitches_bin_4', 'pitches_bin_5', 'pitches_bin_6', 'pitches_bin_7', 'pitches_bin_8', 'pitches_bin_9', 'pct_bin_minus10', 'pct_bin_minus9', 'pct_bin_minus8', 'pct_bin_minus7', 'pct_bin_minus6', 'pct_bin_minus5', 'pct_bin_minus4', 'pct_bin_minus3', 'pct_bin_minus2', 'pct_bin_minus1', 'pct_bin_0', 'pct_bin_1', 'pct_bin_2', 'pct_bin_3', 'pct_bin_4', 'pct_bin_5', 'pct_bin_6', 'pct_bin_7', 'pct_bin_8', 'pct_bin_9']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingDetailsResponse = ModelMlbStatcastCatcherFramingDetailsResponseDoc
MlbStatcastCatcherFramingDetailsParams = TypedDict('MlbStatcastCatcherFramingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherPopTimeResponse = ModelMlbStatcastCatcherPopTimeResponseDoc
MlbStatcastCatcherPopTimeParams = TypedDict('MlbStatcastCatcherPopTimeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'min2b': NotRequired[Literal['1', '5', '10', '15', '20']],
    'min3b': NotRequired[Literal['0', '1', '5', '10', '15', '20']],
    'sort': NotRequired[Literal['catcher', 'team', 'age', 'arm', 'exchange', '2b_attempts', '2b_all', '2b_caught_stealing', '2b_stolen_bases', '3b_attempts', '3b_all', '3b_caught_stealing', '3b_stolen_bases']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherStanceResponse = ModelMlbStatcastCatcherStanceResponseDoc
MlbStatcastCatcherStanceParams = TypedDict('MlbStatcastCatcherStanceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'season_start': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'knee_code': NotRequired[Literal['9999', '4', '1', '2', '3']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'group_by': NotRequired[list[Literal['none', 'year', 'api_game_date_month_text', 'game_type', 'knee_code_overview', 'pitch_hand', 'bat_side', 'api_pitch_type_group03', 'knee_code']]],
    'sort': NotRequired[Literal['name', 'id', 'team_id', 'team_name', 'year', 'pitches', 'skeletal_pitches', 'n_both_down', 'n_both_up', 'n_inside_down', 'n_l_down', 'n_leg_extended', 'n_one_down', 'n_outside_down', 'n_r_down', 'n_teams', 'pct_both_down', 'pct_both_up', 'pct_inside_down', 'pct_l_down', 'pct_leg_extended', 'pct_one_down', 'pct_outside_down', 'pct_r_down', 'one_knee_blocking', 'one_knee_blocking_162', 'one_knee_csaa', 'one_knee_csp', 'one_knee_framing', 'one_knee_framing_162', 'one_knee_pbwp', 'one_knee_pitching', 'one_knee_pitching_162', 'one_knee_ron_num', 'one_knee_ron_pbwp', 'one_knee_sba_csaa', 'one_knee_sba_num', 'one_knee_shadow_cs', 'one_knee_shadow_num', 'one_knee_throwing', 'one_knee_throwing_162', 'other_blocking', 'other_blocking_162', 'other_csaa', 'other_csp', 'other_framing', 'other_framing_162', 'other_pbwp', 'other_pitching', 'other_pitching_162', 'other_ron_num', 'other_ron_pbwp', 'other_sba_csaa', 'other_sba_num', 'other_shadow_cs', 'other_shadow_num', 'other_throwing', 'other_throwing_162', 'total_blocking', 'total_framing', 'total_frv', 'total_throwing', 'total_untracked']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingResponse = ModelMlbStatcastCatcherThrowingResponseDoc
MlbStatcastCatcherThrowingParams = TypedDict('MlbStatcastCatcherThrowingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Cat', 'Pitching Team', 'League']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'n', 'cs_raa', 'n_cs_aa', 'n_cs', 'rate_cs', 'n_xcs', 'rate_xcs', 'rate_cs_aa', 'seasonal_sprint_speed', 'distance_to_target', 'pop_time', 'exchange_time', 'arm_strength', 'n_xcs_with_flight_over_xcs', 'n_xcs_with_exchange_over_xcs', 'n_xcs_with_accuracy_over_xcs', 'n_xcs_with_ground_other_over_xcs', 'n_xcs_with_onfly_other_over_xcs', 'n_xcs_with_untracked_other_over_xcs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingDetailsResponse = ModelMlbStatcastCatcherThrowingDetailsResponseDoc
MlbStatcastCatcherThrowingDetailsParams = TypedDict('MlbStatcastCatcherThrowingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[int],
    'year': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastExpectedResponse = ModelMlbStatcastBoardResponseDoc
MlbStatcastExpectedParams = TypedDict('MlbStatcastExpectedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'filter_type': NotRequired[Literal['bip', 'pa']],
    'minimum': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'entity_team_name', 'pa', 'bip', 'ba', 'est_ba', 'ba_minus_est_ba_diff', 'slg', 'est_slg', 'slg_minus_est_slg_diff', 'woba', 'est_woba', 'woba_minus_est_woba_diff', 'wobacon', 'est_wobacon', 'wobacon_minus_est_wobacon_diff', 'exit_velocity_avg', 'hard_hit_percent', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFieldingRunValueResponse = ModelMlbStatcastFieldingRunValueResponseDoc
MlbStatcastFieldingRunValueParams = TypedDict('MlbStatcastFieldingRunValueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['fielder', 'fielding-team', 'batter', 'batting-team', 'pitcher']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Regular', 'Playoff']],
    'minimum': NotRequired[Literal['q', '0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'minimum_split': NotRequired[Literal['0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'position': NotRequired[Literal['0', '11', '12', '111', '112', '121', '13', '2', '3', '4', '5', '6', '7', '8', '9']],
    'team_id': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'position', 'game_type']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'total_runs', 'inf_of_runs', 'range_runs', 'arm_runs', 'dp_runs', 'fielding_runs_prevented_on_rec1b', 'catching_runs', 'framing_runs', 'throwing_runs', 'blocking_runs', 'outs_total', 'outs_2', 'outs_3', 'outs_4', 'outs_5', 'outs_6', 'outs_7', 'outs_8', 'outs_9', 'tot_pa', 'year', 'api_game_date_month_mm', 'api_game_date_month_text', 'pos_id', 'game_type']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingResponse = ModelMlbStatcastFirstBaseReceivingResponseDoc
MlbStatcastFirstBaseReceivingParams = TypedDict('MlbStatcastFirstBaseReceivingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'splitYear': NotRequired[Literal['0', '1']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'sortColumn': NotRequired[Literal['entity_name', 'total_oaa', 'oaa_on_target', 'oaa_bounce', 'oaa_scoop', 'oaa_low', 'oaa_high', 'oaa_wide', 'n_on_target', 'n_bounce', 'n_scoop', 'n_low', 'n_high', 'n_wide', 'outs_on_target', 'outs_bounce', 'outs_scoop', 'outs_low', 'outs_high', 'outs_wide', 'n_outs', 'n_plays', 'avg_expected_rate_out']],
    'sortDirection': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingDetailsResponse = ModelMlbStatcastFirstBaseReceivingDetailsResponseDoc
MlbStatcastFirstBaseReceivingDetailsParams = TypedDict('MlbStatcastFirstBaseReceivingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[int],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'splitYear': NotRequired[Literal['0', '1']],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsResponse = ModelMlbStatcastHomeRunsResponseDoc
MlbStatcastHomeRunsParams = TypedDict('MlbStatcastHomeRunsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'min': NotRequired[Literal['0', '5', '10', '15', '20', '25']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'sort': NotRequired[Literal['player', 'team', 'year', 'cat', 'avg_hr_trot', 'doubters', 'mostly_gone', 'no_doubters', 'no_doubter_per', 'hr_total', 'xhr', 'xhr_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsDetailsResponse = ModelMlbStatcastHomeRunsDetailsResponseDoc
MlbStatcastHomeRunsDetailsParams = TypedDict('MlbStatcastHomeRunsDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastResponse = ModelMlbStatcastResponseDoc
MlbStatcastParams = TypedDict('MlbStatcastParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'min_bbe': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'bip', 'launch_angle_avg', 'sweet_spot_percent', 'exit_velocity_max', 'exit_velocity_avg', 'avg_best_speed', 'exit_velocity_fbld', 'distance_max', 'distance_hr_avg', 'hard_hit_ct', 'hard_hit_percent', 'hard_hit_per_swing', 'barrel_ct', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastOaaResponse = ModelMlbStatcastBoardResponseDoc
MlbStatcastOaaParams = TypedDict('MlbStatcastOaaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Fielder', 'Fielding_Team', 'Batter', 'Batting_Team', 'Pitcher']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[str],
    'range': NotRequired[Literal['year', '4', '5', '6', '7', '8', '9']],
    'minimum': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250']],
    'position': NotRequired[Literal['if', 'of', '3', '4', '5', '6', '7', '8', '9']],
    'roles': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'display_team_name', 'primary_pos_formatted', 'fielding_runs_prevented', 'outs_above_average', 'outs_above_average_infront', 'outs_above_average_lateral', 'outs_above_average_behind', 'actual_success_rate', 'adj_estimated_success_rate', 'diff_success_rate', 'n']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastParkFactorsResponse = ModelMlbStatcastParkFactorsResponseDoc
MlbStatcastParkFactorsParams = TypedDict('MlbStatcastParkFactorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['year', 'venue', 'distance', 'distance-all', 'raw', 'dimensions']],
    'year': NotRequired[str],
    'bat_side': NotRequired[Literal['R', 'L']],
    'condition': NotRequired[Literal['All', 'Day', 'Night', 'Roof Closed', 'Open Air']],
    'rolling': NotRequired[Literal['1', '2', '3']],
    'stat': NotRequired[Literal['index_wOBA', 'index_wOBAcon', 'index_xwOBAcon', 'index_BACON', 'index_xBAcon', 'index_hardhit', 'index_runs', 'index_OBP', 'index_Hits', 'index_1B', 'index_2B', 'index_3B', 'index_HR', 'index_BB', 'index_SO']],
    'parks': NotRequired[Literal['mlb', 'all']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPercentileResponse = ModelMlbStatcastPercentileResponseDoc
MlbStatcastPercentileParams = TypedDict('MlbStatcastPercentileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'pctl': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalResponse = ModelMlbStatcastPitchArsenalResponseDoc
MlbStatcastPitchArsenalParams = TypedDict('MlbStatcastPitchArsenalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['pitcher', 'batter']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[str],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'min_pa': NotRequired[Literal['1', '10', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'min_pitches': NotRequired[Literal['q', '1', '10', '50', '100', '200', '300', '500', '750']],
    'sort': NotRequired[Literal['player_name', 'team_name_alt', 'pitch_name', 'run_value_per_100', 'run_value', 'pitches', 'pitch_usage', 'pa', 'ba', 'slg', 'woba', 'whiff_percent', 'k_percent', 'put_away', 'est_ba', 'est_slg', 'est_woba', 'hard_hit_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalDetailsResponse = ModelMlbStatcastPitchArsenalDetailsResponseDoc
MlbStatcastPitchArsenalDetailsParams = TypedDict('MlbStatcastPitchArsenalDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['pitcher', 'batter']],
    'pitch_type': Required[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalsResponse = ModelMlbStatcastPitchArsenalsResponseDoc
MlbStatcastPitchArsenalsParams = TypedDict('MlbStatcastPitchArsenalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[Literal['2008', '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'type': NotRequired[Literal['avg_speed', 'n_', 'avg_spin']],
    'hand': NotRequired[Literal['R', 'L']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'team': NotRequired[Literal['ATH', 'ATL', 'AZ', 'BAL', 'BOS', 'CHC', 'CIN', 'CLE', 'COL', 'CWS', 'DET', 'HOU', 'KC', 'LAA', 'LAD', 'MIA', 'MIL', 'MIN', 'NYM', 'NYY', 'PHI', 'PIT', 'SD', 'SEA', 'SF', 'STL', 'TB', 'TEX', 'TOR', 'WSH']],
    'sort': NotRequired[Literal['player_name', 'four_seam', 'sinker', 'cutter', 'slider', 'changeup', 'curve', 'splitter', 'sweeper', 'slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchMovementResponse = ModelMlbStatcastPitchMovementResponseDoc
MlbStatcastPitchMovementParams = TypedDict('MlbStatcastPitchMovementParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'FO', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'ALL']],
    'hand': NotRequired[Literal['R', 'L']],
    'min': NotRequired[Literal['q', '50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'sort': NotRequired[Literal['pitcher_name', 'team_name_abbrev', 'pitch_hand', 'pitch_type_name', 'pitches_thrown', 'avg_speed', 'pitcher_break_z', 'diff_z', 'pitcher_break_x_hidden', 'diff_x', 'pitcher_break_z_induced', 'diff_z_induced_standard', 'diff_x_standard']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoResponse = ModelMlbStatcastPitchTempoResponseDoc
MlbStatcastPitchTempoParams = TypedDict('MlbStatcastPitchTempoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Pitching Team', 'Batting Team', 'League']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'n': NotRequired[Literal['q', '1', '10', '50', '100', '250', '500', '1000', '2000', '5000']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'split': NotRequired[Literal['yes', 'no']],
    'with_team_only': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'tot_n_empty', 'median_seconds_empty', 'empty_equiv', 'freq_hot_empty', 'freq_cold_empty', 'tot_n_onbase', 'median_seconds_onbase', 'onbase_equiv', 'freq_hot_onbase', 'freq_cold_onbase']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoPlayerResponse = ModelMlbStatcastPitchTempoPlayerResponseDoc
MlbStatcastPitchTempoPlayerParams = TypedDict('MlbStatcastPitchTempoPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Pit', 'Bat']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
}, total=False)

MlbStatcastPitchTimerResponse = ModelMlbStatcastPitchTimerResponseDoc
MlbStatcastPitchTimerParams = TypedDict('MlbStatcastPitchTimerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Cat', 'Team', 'Opp']],
    'season': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'min_pitches': NotRequired[Literal['1', '5', '25', '50', '100', '250', '500', '1000']],
    'include_zeroes': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'chart_sort': NotRequired[Literal['violating', 'violated', 'net', 'ballsAgainst', 'ballsFor', 'strikesAgainst', 'strikesFor', 'division']],
    'sort': NotRequired[Literal['entity_name', 'N_pitches', 'N_time_violations', 'N_pitcher_pitch_timer', 'N_batter_pitch_timer', 'N_batter_timeout', 'N_catcher_pitch_timer', 'N_defensive_shift', 'rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPlayerDetailsResponse = ModelMlbStatcastPlayerDetailsResponseDoc
MlbStatcastPlayerDetailsParams = TypedDict('MlbStatcastPlayerDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[int],
}, total=False)

MlbStatcastRollingResponse = ModelMlbStatcastRollingResponseDoc
MlbStatcastRollingParams = TypedDict('MlbStatcastRollingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'metric': NotRequired[Literal['xwoba', 'woba', 'ba', 'xba', 'slg', 'xslg']],
    'role': NotRequired[Literal['Batter', 'Pitcher']],
    'window_pa': NotRequired[Literal['50', '100', '250']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunValueResponse = ModelMlbStatcastRunValueResponseDoc
MlbStatcastRunValueParams = TypedDict('MlbStatcastRunValueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['All', 'Career', '2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2012', '2011', '2010', '2009', '2008']],
    'team': NotRequired[str],
    'min': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250', '500', '600', '700', '800', '900', '1000', '1500']],
    'leverage': NotRequired[Literal['Neutral', 'Leveraged']],
    'type': NotRequired[Literal['All', 'Swing-Take', 'Pitch Type', 'Attack Region', 'Bat-side']],
    'sub_type': NotRequired[Literal['Swing', 'Take', '4-Seam Fastball', 'Changeup', 'Curveball', 'Cutter', 'Knuckleball', 'Screwball', 'Sinker', 'Slider', 'Slurve', 'Split-Finger', 'Sweeper', 'Heart', 'Shadow', 'Chase', 'Waste']],
    'sort': NotRequired[Literal['player_name', 'team_name_abbrev', 'year', 'pa', 'pitches', 'runs_heart', 'runs_shadow', 'runs_chase', 'runs_waste', 'runs_all', 'runs_ff', 'runs_si', 'runs_fc', 'runs_ch', 'runs_fs', 'runs_cu', 'runs_sl', 'runs_st', 'runs_sv', 'runs_kn', 'runs_sc', 'delta_runs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameResponse = ModelMlbStatcastRunningGameResponseDoc
MlbStatcastRunningGameParams = TypedDict('MlbStatcastRunningGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'pitch_hand', 'key_pitch_hand', 'runs_prevented_on_running_attr', 'simple_prevented_on_running_attr', 'net_attr_plus', 'net_attr_minus', 'n_init', 'rate_sbx', 'n_plus', 'n_minus', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'n_sb', 'n_cs', 'n_pk', 'n_bk', 'n_fb', 'r_primary_lead', 'r_secondary_lead', 'r_primary_lead_sbx', 'r_secondary_lead_sbx']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameDetailsResponse = ModelMlbStatcastRunningGameDetailsResponseDoc
MlbStatcastRunningGameDetailsParams = TypedDict('MlbStatcastRunningGameDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[int],
    'type': NotRequired[Literal['Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedResponse = ModelMlbStatcastSprintSpeedResponseDoc
MlbStatcastSprintSpeedParams = TypedDict('MlbStatcastSprintSpeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'min_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'max_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'position': NotRequired[Literal['all', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'minimum_runs': NotRequired[Literal['0', '5', '10', '25', '50', '75', '100', '150', '200', '250']],
    'sort': NotRequired[Literal['player', 'team', 'position', 'age', 'competitive_runs', 'bolts', 'home_to_first', 'sprint_speed']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedTeamsResponse = ModelMlbStatcastSprintSpeedTeamsResponseDoc
MlbStatcastSprintSpeedTeamsParams = TypedDict('MlbStatcastSprintSpeedTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026', 'all']],
    'team': NotRequired[Literal['LAA', 'HOU', 'OAK', 'TOR', 'ATL', 'MIL', 'STL', 'CHC', 'ARI', 'LAD', 'SF', 'CLE', 'SEA', 'MIA', 'NYM', 'WSH', 'BAL', 'SD', 'PHI', 'PIT', 'TEX', 'TB', 'BOS', 'CIN', 'COL', 'KC', 'DET', 'MIN', 'CWS', 'NYY']],
    'sort': NotRequired[Literal['season', 'team', 'players', 'competitive_runs', 'average_sprint_speed', 'fastest_sprint_speed', 'slowest_sprint_speed', 'bolts', 'average_home_to_first']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingPathResponse = ModelMlbStatcastSwingPathResponseDoc
MlbStatcastSwingPathParams = TypedDict('MlbStatcastSwingPathParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'batting-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Exhibition', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'team_id': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'sort': NotRequired[Literal['name', 'team_name', 'avg_sweetspot_speed_mph', 'avg_plane_vertical_angle', 'attack_angle', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'avg_intercept_y_vs_plate', 'avg_intercept_y_vs_batter', 'avg_batter_y_position', 'avg_batter_x_position', 'avg_foot_sep0', 'avg_foot_angle0', 'n_swings']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingResponse = ModelMlbStatcastSwingTimingResponseDoc
MlbStatcastSwingTimingParams = TypedDict('MlbStatcastSwingTimingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand_type', 'bat_side_type', 'n_swings', 'competitive_swings', 'strikes_swinging', 'miss_distance', 'flails', 'centers', 'tied_ups', 'earlys', 'on_times', 'lates', 'unders', 'lined_ups', 'overs', 'delta_run_exp', 'whiff_rate', 'competitive_percent', 'perfect_percent', 'flawed_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingDetailsResponse = ModelMlbStatcastSwingTimingDetailsResponseDoc
MlbStatcastSwingTimingDetailsParams = TypedDict('MlbStatcastSwingTimingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'row_id': Required[str],
    'type': Required[Literal['batter', 'pitcher']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['0', '1']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '113', '111', '115', '118', '116', '142', '145', '147']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
}, total=False)

MlbStatcastTopPerformersResponse = ModelMlbStatcastTopPerformersResponseDoc
MlbStatcastTopPerformersParams = TypedDict('MlbStatcastTopPerformersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[int],
}, total=False)

MlbStatcastYearToYearResponse = ModelMlbStatcastYearToYearResponseDoc
MlbStatcastYearToYearParams = TypedDict('MlbStatcastYearToYearParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group': NotRequired[Literal['Batter', 'Pitcher', 'Batter Team', 'Pitcher Team']],
    'type': NotRequired[Literal['ba', 'xba', 'obp', 'xobp', 'slg', 'xslg', 'iso', 'xiso', 'babip', 'woba', 'xwoba', 'wobacon', 'xwobacon', 'bacon', 'xbacon', 'hard_hit_percent', 'exit_velocity_avg', 'sweet_spot_percent', 'barrel_batted_rate', 'launch_angle_avg', 'avg_swing_speed', 'attack_angle', 'ideal_angle_rate', 'attack_direction', 'vertical_swing_path', 'avg_swing_length', 'fastball_velo', 'breaking_velo', 'offspeed_velo', 'barrels', 'popups_percent', 'flyballs_percent', 'linedrives_percent', 'groundballs_percent', 'pull_percent', 'straightaway_percent', 'opposite_percent', 'poorlyweak_percent', 'pull_percent_airballs', 'poorlytopped_percent', 'poorlyunder_percent', 'flareburner_percent', 'solidcontact_percent', 'hr_flyballs_percent', 'popups', 'flyballs', 'linedrives', 'groundballs', 'in_zone_percent', 'out_zone_percent', 'edge_percent', 'z_swing_percent', 'oz_swing_percent', 'iz_contact_percent', 'oz_contact_percent', 'whiff_percent', 'f_strike_percent', 'f_swing_percent', 'swing_percent', 'meatball_swing_percent', 'meatball_percent', 'z_swing_miss_percent', 'oz_swing_miss_percent', 'in_zone', 'out_zone', 'edge', 'in_zone_swing', 'out_zone_swing', 'in_zone_swing_miss', 'out_zone_swing_miss', 'pitch_count', 'pa', 'ab', 'hit', 'single', 'double', 'triple', 'home_run', 'walk', 'strikeout', 'k_percent', 'bb_percent', 'hbp', 'batted_ball', 'pitch_usage_fastball', 'pitch_usage_offspeed', 'pitch_usage_breaking', 'pitch_count_fastball', 'pitch_count_offspeed', 'pitch_count_breaking']],
    'year': NotRequired[Literal['2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbTeamRosterResponse = ModelMlbRosterResponseDoc
MlbTeamRosterParams = TypedDict('MlbTeamRosterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'roster_type': NotRequired[Literal['40Man', 'fullSeason', 'fullRoster', 'nonRosterInvitees', 'active', 'allTime', 'depthChart', 'gameday', 'coach']],
}, total=False)

MlbTeamStatsResponse = ModelMlbStatsResponseDoc
MlbTeamStatsParams = TypedDict('MlbTeamStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbTeamsResponse = ModelMlbTeamsResponseDoc
MlbTeamsParams = TypedDict('MlbTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

MlbTransactionsResponse = ModelMlbTransactionsResponseDoc
MlbTransactionsParams = TypedDict('MlbTransactionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start_date': Required[str],
    'end_date': Required[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
}, total=False)

class MlbGroup:
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryTextResponseParams]) -> str: ...
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryDefaultParams]) -> MlbDiscoveryResponse: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedTextResponseParams]) -> str: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedDefaultParams]) -> MlbEditorialFeedResponse: ...
    @overload
    def game(self, **params: Unpack[MlbGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MlbGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MlbGameDefaultParams]) -> MlbGameResponse: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreTextResponseParams]) -> str: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreDefaultParams]) -> MlbGameBoxscoreResponse: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayTextResponseParams]) -> str: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayDefaultParams]) -> MlbGamePlayByPlayResponse: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersStreamParams]) -> BinaryIO: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersTextResponseParams]) -> str: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersDefaultParams]) -> MlbLeagueLeadersResponse: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsStreamParams]) -> BinaryIO: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsTextResponseParams]) -> str: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsDefaultParams]) -> MlbLeagueStatsResponse: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerDefaultParams]) -> MlbPlayerResponse: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsDefaultParams]) -> MlbPlayerStatsResponse: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsTextResponseParams]) -> str: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsDefaultParams]) -> MlbProspectRankingsResponse: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsStreamParams]) -> BinaryIO: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsTextResponseParams]) -> str: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsDefaultParams]) -> MlbProspectStatsResponse: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleDefaultParams]) -> MlbScheduleResponse: ...
    @overload
    def search(self, **params: Unpack[MlbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MlbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MlbSearchDefaultParams]) -> MlbSearchResponse: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsDefaultParams]) -> MlbStandingsResponse: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesTextResponseParams]) -> str: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesDefaultParams]) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinTextResponseParams]) -> str: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinDefaultParams]) -> MlbStatcastActiveSpinResponse: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleDefaultParams]) -> MlbStatcastArmAngleResponse: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthDefaultParams]) -> MlbStatcastArmStrengthResponse: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerDefaultParams]) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueDefaultParams]) -> MlbStatcastArmValueResponse: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsDefaultParams]) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningTextResponseParams]) -> str: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningDefaultParams]) -> MlbStatcastBaserunningResponse: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingTextResponseParams]) -> str: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingDefaultParams]) -> MlbStatcastBatTrackingResponse: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallTextResponseParams]) -> str: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallDefaultParams]) -> MlbStatcastBattedBallResponse: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexTextResponseParams]) -> str: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexDefaultParams]) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingDefaultParams]) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsDefaultParams]) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingDefaultParams]) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsDefaultParams]) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeDefaultParams]) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceDefaultParams]) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingDefaultParams]) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsDefaultParams]) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedTextResponseParams]) -> str: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedDefaultParams]) -> MlbStatcastExpectedResponse: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueTextResponseParams]) -> str: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueDefaultParams]) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingTextResponseParams]) -> str: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingDefaultParams]) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsDefaultParams]) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsTextResponseParams]) -> str: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsDefaultParams]) -> MlbStatcastHomeRunsResponse: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsDefaultParams]) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastStreamParams]) -> BinaryIO: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastTextResponseParams]) -> str: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastDefaultParams]) -> MlbStatcastResponse: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaTextResponseParams]) -> str: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaDefaultParams]) -> MlbStatcastOaaResponse: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsTextResponseParams]) -> str: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsDefaultParams]) -> MlbStatcastParkFactorsResponse: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileTextResponseParams]) -> str: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileDefaultParams]) -> MlbStatcastPercentileResponse: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalDefaultParams]) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsDefaultParams]) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsDefaultParams]) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementDefaultParams]) -> MlbStatcastPitchMovementResponse: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoDefaultParams]) -> MlbStatcastPitchTempoResponse: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerDefaultParams]) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerDefaultParams]) -> MlbStatcastPitchTimerResponse: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsDefaultParams]) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingTextResponseParams]) -> str: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingDefaultParams]) -> MlbStatcastRollingResponse: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueTextResponseParams]) -> str: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueDefaultParams]) -> MlbStatcastRunValueResponse: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameTextResponseParams]) -> str: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameDefaultParams]) -> MlbStatcastRunningGameResponse: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsDefaultParams]) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedTextResponseParams]) -> str: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedDefaultParams]) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsTextResponseParams]) -> str: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsDefaultParams]) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathDefaultParams]) -> MlbStatcastSwingPathResponse: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingDefaultParams]) -> MlbStatcastSwingTimingResponse: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsDefaultParams]) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersTextResponseParams]) -> str: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersDefaultParams]) -> MlbStatcastTopPerformersResponse: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearTextResponseParams]) -> str: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearDefaultParams]) -> MlbStatcastYearToYearResponse: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterDefaultParams]) -> MlbTeamRosterResponse: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsTextResponseParams]) -> str: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsDefaultParams]) -> MlbTeamStatsResponse: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsDefaultParams]) -> MlbTeamsResponse: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsDefaultParams]) -> MlbTransactionsResponse: ...

OperationId = Literal[
    'mlb-discovery',
    'mlb-editorial-feed',
    'mlb-game',
    'mlb-game-boxscore',
    'mlb-game-play-by-play',
    'mlb-league-leaders',
    'mlb-league-stats',
    'mlb-player',
    'mlb-player-stats',
    'mlb-prospect-rankings',
    'mlb-prospect-stats',
    'mlb-schedule',
    'mlb-search',
    'mlb-standings',
    'mlb-statcast-abs-challenges',
    'mlb-statcast-active-spin',
    'mlb-statcast-arm-angle',
    'mlb-statcast-arm-strength',
    'mlb-statcast-arm-strength-player',
    'mlb-statcast-arm-value',
    'mlb-statcast-arm-value-details',
    'mlb-statcast-baserunning',
    'mlb-statcast-bat-tracking',
    'mlb-statcast-batted-ball',
    'mlb-statcast-birthday-index',
    'mlb-statcast-catcher-blocking',
    'mlb-statcast-catcher-blocking-details',
    'mlb-statcast-catcher-framing',
    'mlb-statcast-catcher-framing-details',
    'mlb-statcast-catcher-pop-time',
    'mlb-statcast-catcher-stance',
    'mlb-statcast-catcher-throwing',
    'mlb-statcast-catcher-throwing-details',
    'mlb-statcast-expected',
    'mlb-statcast-fielding-run-value',
    'mlb-statcast-first-base-receiving',
    'mlb-statcast-first-base-receiving-details',
    'mlb-statcast-home-runs',
    'mlb-statcast-home-runs-details',
    'mlb-statcast',
    'mlb-statcast-oaa',
    'mlb-statcast-park-factors',
    'mlb-statcast-percentile',
    'mlb-statcast-pitch-arsenal',
    'mlb-statcast-pitch-arsenal-details',
    'mlb-statcast-pitch-arsenals',
    'mlb-statcast-pitch-movement',
    'mlb-statcast-pitch-tempo',
    'mlb-statcast-pitch-tempo-player',
    'mlb-statcast-pitch-timer',
    'mlb-statcast-player-details',
    'mlb-statcast-rolling',
    'mlb-statcast-run-value',
    'mlb-statcast-running-game',
    'mlb-statcast-running-game-details',
    'mlb-statcast-sprint-speed',
    'mlb-statcast-sprint-speed-teams',
    'mlb-statcast-swing-path',
    'mlb-statcast-swing-timing',
    'mlb-statcast-swing-timing-details',
    'mlb-statcast-top-performers',
    'mlb-statcast-year-to-year',
    'mlb-team-roster',
    'mlb-team-stats',
    'mlb-teams',
    'mlb-transactions',
]

class CrawloraClient:
    mlb: MlbGroup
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
        operation_id: Literal['mlb-discovery'],
        params: MlbDiscoveryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbDiscoveryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-editorial-feed'],
        params: MlbEditorialFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbEditorialFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-game'],
        params: MlbGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-game-boxscore'],
        params: MlbGameBoxscoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGameBoxscoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-game-play-by-play'],
        params: MlbGamePlayByPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGamePlayByPlayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-league-leaders'],
        params: MlbLeagueLeadersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbLeagueLeadersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-league-stats'],
        params: MlbLeagueStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbLeagueStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-player'],
        params: MlbPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-player-stats'],
        params: MlbPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbPlayerStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-prospect-rankings'],
        params: MlbProspectRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbProspectRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-prospect-stats'],
        params: MlbProspectStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbProspectStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-schedule'],
        params: MlbScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-search'],
        params: MlbSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-standings'],
        params: MlbStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-abs-challenges'],
        params: MlbStatcastAbsChallengesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-active-spin'],
        params: MlbStatcastActiveSpinParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastActiveSpinResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-arm-angle'],
        params: MlbStatcastArmAngleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmAngleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-arm-strength'],
        params: MlbStatcastArmStrengthParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmStrengthResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-arm-strength-player'],
        params: MlbStatcastArmStrengthPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-arm-value'],
        params: MlbStatcastArmValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmValueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-arm-value-details'],
        params: MlbStatcastArmValueDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-baserunning'],
        params: MlbStatcastBaserunningParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBaserunningResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-bat-tracking'],
        params: MlbStatcastBatTrackingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBatTrackingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-batted-ball'],
        params: MlbStatcastBattedBallParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBattedBallResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-birthday-index'],
        params: MlbStatcastBirthdayIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-blocking'],
        params: MlbStatcastCatcherBlockingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-blocking-details'],
        params: MlbStatcastCatcherBlockingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-framing'],
        params: MlbStatcastCatcherFramingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-framing-details'],
        params: MlbStatcastCatcherFramingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-pop-time'],
        params: MlbStatcastCatcherPopTimeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-stance'],
        params: MlbStatcastCatcherStanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-throwing'],
        params: MlbStatcastCatcherThrowingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-catcher-throwing-details'],
        params: MlbStatcastCatcherThrowingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-expected'],
        params: MlbStatcastExpectedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastExpectedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-fielding-run-value'],
        params: MlbStatcastFieldingRunValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-first-base-receiving'],
        params: MlbStatcastFirstBaseReceivingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-first-base-receiving-details'],
        params: MlbStatcastFirstBaseReceivingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-home-runs'],
        params: MlbStatcastHomeRunsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastHomeRunsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-home-runs-details'],
        params: MlbStatcastHomeRunsDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast'],
        params: MlbStatcastParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-oaa'],
        params: MlbStatcastOaaParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastOaaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-park-factors'],
        params: MlbStatcastParkFactorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastParkFactorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-percentile'],
        params: MlbStatcastPercentileParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPercentileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenal'],
        params: MlbStatcastPitchArsenalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenal-details'],
        params: MlbStatcastPitchArsenalDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenals'],
        params: MlbStatcastPitchArsenalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-movement'],
        params: MlbStatcastPitchMovementParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchMovementResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-tempo'],
        params: MlbStatcastPitchTempoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTempoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-tempo-player'],
        params: MlbStatcastPitchTempoPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-pitch-timer'],
        params: MlbStatcastPitchTimerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTimerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-player-details'],
        params: MlbStatcastPlayerDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-rolling'],
        params: MlbStatcastRollingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRollingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-run-value'],
        params: MlbStatcastRunValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunValueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-running-game'],
        params: MlbStatcastRunningGameParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunningGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-running-game-details'],
        params: MlbStatcastRunningGameDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-sprint-speed'],
        params: MlbStatcastSprintSpeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-sprint-speed-teams'],
        params: MlbStatcastSprintSpeedTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-swing-path'],
        params: MlbStatcastSwingPathParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingPathResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-swing-timing'],
        params: MlbStatcastSwingTimingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingTimingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-swing-timing-details'],
        params: MlbStatcastSwingTimingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-top-performers'],
        params: MlbStatcastTopPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastTopPerformersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-statcast-year-to-year'],
        params: MlbStatcastYearToYearParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastYearToYearResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-team-roster'],
        params: MlbTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamRosterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-team-stats'],
        params: MlbTeamStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-teams'],
        params: MlbTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mlb-transactions'],
        params: MlbTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTransactionsResponse: ...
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
        operation_id: Literal['mlb-discovery'],
        params: MlbDiscoveryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbDiscoveryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-editorial-feed'],
        params: MlbEditorialFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbEditorialFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-game'],
        params: MlbGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-game-boxscore'],
        params: MlbGameBoxscoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGameBoxscoreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-game-play-by-play'],
        params: MlbGamePlayByPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbGamePlayByPlayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-league-leaders'],
        params: MlbLeagueLeadersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbLeagueLeadersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-league-stats'],
        params: MlbLeagueStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbLeagueStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-player'],
        params: MlbPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-player-stats'],
        params: MlbPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbPlayerStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-prospect-rankings'],
        params: MlbProspectRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbProspectRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-prospect-stats'],
        params: MlbProspectStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbProspectStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-schedule'],
        params: MlbScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-search'],
        params: MlbSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-standings'],
        params: MlbStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-abs-challenges'],
        params: MlbStatcastAbsChallengesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-active-spin'],
        params: MlbStatcastActiveSpinParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastActiveSpinResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-arm-angle'],
        params: MlbStatcastArmAngleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmAngleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-arm-strength'],
        params: MlbStatcastArmStrengthParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmStrengthResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-arm-strength-player'],
        params: MlbStatcastArmStrengthPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-arm-value'],
        params: MlbStatcastArmValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmValueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-arm-value-details'],
        params: MlbStatcastArmValueDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-baserunning'],
        params: MlbStatcastBaserunningParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBaserunningResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-bat-tracking'],
        params: MlbStatcastBatTrackingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBatTrackingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-batted-ball'],
        params: MlbStatcastBattedBallParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBattedBallResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-birthday-index'],
        params: MlbStatcastBirthdayIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-blocking'],
        params: MlbStatcastCatcherBlockingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-blocking-details'],
        params: MlbStatcastCatcherBlockingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-framing'],
        params: MlbStatcastCatcherFramingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-framing-details'],
        params: MlbStatcastCatcherFramingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-pop-time'],
        params: MlbStatcastCatcherPopTimeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-stance'],
        params: MlbStatcastCatcherStanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-throwing'],
        params: MlbStatcastCatcherThrowingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-catcher-throwing-details'],
        params: MlbStatcastCatcherThrowingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-expected'],
        params: MlbStatcastExpectedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastExpectedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-fielding-run-value'],
        params: MlbStatcastFieldingRunValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-first-base-receiving'],
        params: MlbStatcastFirstBaseReceivingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-first-base-receiving-details'],
        params: MlbStatcastFirstBaseReceivingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-home-runs'],
        params: MlbStatcastHomeRunsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastHomeRunsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-home-runs-details'],
        params: MlbStatcastHomeRunsDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast'],
        params: MlbStatcastParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-oaa'],
        params: MlbStatcastOaaParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastOaaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-park-factors'],
        params: MlbStatcastParkFactorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastParkFactorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-percentile'],
        params: MlbStatcastPercentileParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPercentileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenal'],
        params: MlbStatcastPitchArsenalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenal-details'],
        params: MlbStatcastPitchArsenalDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-arsenals'],
        params: MlbStatcastPitchArsenalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-movement'],
        params: MlbStatcastPitchMovementParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchMovementResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-tempo'],
        params: MlbStatcastPitchTempoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTempoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-tempo-player'],
        params: MlbStatcastPitchTempoPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-pitch-timer'],
        params: MlbStatcastPitchTimerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPitchTimerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-player-details'],
        params: MlbStatcastPlayerDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-rolling'],
        params: MlbStatcastRollingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRollingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-run-value'],
        params: MlbStatcastRunValueParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunValueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-running-game'],
        params: MlbStatcastRunningGameParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunningGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-running-game-details'],
        params: MlbStatcastRunningGameDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-sprint-speed'],
        params: MlbStatcastSprintSpeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-sprint-speed-teams'],
        params: MlbStatcastSprintSpeedTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-swing-path'],
        params: MlbStatcastSwingPathParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingPathResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-swing-timing'],
        params: MlbStatcastSwingTimingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingTimingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-swing-timing-details'],
        params: MlbStatcastSwingTimingDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-top-performers'],
        params: MlbStatcastTopPerformersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastTopPerformersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-statcast-year-to-year'],
        params: MlbStatcastYearToYearParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbStatcastYearToYearResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-team-roster'],
        params: MlbTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamRosterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-team-stats'],
        params: MlbTeamStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-teams'],
        params: MlbTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mlb-transactions'],
        params: MlbTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MlbTransactionsResponse: ...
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

class MLBClient(CrawloraClient):
    def __enter__(self) -> MLBClient: ...
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryTextResponseParams]) -> str: ...
    @overload
    def discovery(self, **params: Unpack[MlbDiscoveryDefaultParams]) -> MlbDiscoveryResponse: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedStreamParams]) -> BinaryIO: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedTextResponseParams]) -> str: ...
    @overload
    def editorial_feed(self, **params: Unpack[MlbEditorialFeedDefaultParams]) -> MlbEditorialFeedResponse: ...
    @overload
    def game(self, **params: Unpack[MlbGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[MlbGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[MlbGameDefaultParams]) -> MlbGameResponse: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreTextResponseParams]) -> str: ...
    @overload
    def game_boxscore(self, **params: Unpack[MlbGameBoxscoreDefaultParams]) -> MlbGameBoxscoreResponse: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayTextResponseParams]) -> str: ...
    @overload
    def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayDefaultParams]) -> MlbGamePlayByPlayResponse: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersStreamParams]) -> BinaryIO: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersTextResponseParams]) -> str: ...
    @overload
    def league_leaders(self, **params: Unpack[MlbLeagueLeadersDefaultParams]) -> MlbLeagueLeadersResponse: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsStreamParams]) -> BinaryIO: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsTextResponseParams]) -> str: ...
    @overload
    def league_stats(self, **params: Unpack[MlbLeagueStatsDefaultParams]) -> MlbLeagueStatsResponse: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[MlbPlayerDefaultParams]) -> MlbPlayerResponse: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[MlbPlayerStatsDefaultParams]) -> MlbPlayerStatsResponse: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsTextResponseParams]) -> str: ...
    @overload
    def prospect_rankings(self, **params: Unpack[MlbProspectRankingsDefaultParams]) -> MlbProspectRankingsResponse: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsStreamParams]) -> BinaryIO: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsTextResponseParams]) -> str: ...
    @overload
    def prospect_stats(self, **params: Unpack[MlbProspectStatsDefaultParams]) -> MlbProspectStatsResponse: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[MlbScheduleDefaultParams]) -> MlbScheduleResponse: ...
    @overload
    def search(self, **params: Unpack[MlbSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MlbSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MlbSearchDefaultParams]) -> MlbSearchResponse: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[MlbStandingsDefaultParams]) -> MlbStandingsResponse: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesTextResponseParams]) -> str: ...
    @overload
    def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesDefaultParams]) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinTextResponseParams]) -> str: ...
    @overload
    def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinDefaultParams]) -> MlbStatcastActiveSpinResponse: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleDefaultParams]) -> MlbStatcastArmAngleResponse: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthDefaultParams]) -> MlbStatcastArmStrengthResponse: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerDefaultParams]) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueDefaultParams]) -> MlbStatcastArmValueResponse: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsDefaultParams]) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningTextResponseParams]) -> str: ...
    @overload
    def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningDefaultParams]) -> MlbStatcastBaserunningResponse: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingTextResponseParams]) -> str: ...
    @overload
    def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingDefaultParams]) -> MlbStatcastBatTrackingResponse: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallTextResponseParams]) -> str: ...
    @overload
    def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallDefaultParams]) -> MlbStatcastBattedBallResponse: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexTextResponseParams]) -> str: ...
    @overload
    def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexDefaultParams]) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingDefaultParams]) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsDefaultParams]) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingDefaultParams]) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsDefaultParams]) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeDefaultParams]) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceDefaultParams]) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingDefaultParams]) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsDefaultParams]) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedTextResponseParams]) -> str: ...
    @overload
    def statcast_expected(self, **params: Unpack[MlbStatcastExpectedDefaultParams]) -> MlbStatcastExpectedResponse: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueTextResponseParams]) -> str: ...
    @overload
    def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueDefaultParams]) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingTextResponseParams]) -> str: ...
    @overload
    def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingDefaultParams]) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsDefaultParams]) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsTextResponseParams]) -> str: ...
    @overload
    def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsDefaultParams]) -> MlbStatcastHomeRunsResponse: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsDefaultParams]) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastStreamParams]) -> BinaryIO: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastTextResponseParams]) -> str: ...
    @overload
    def statcast(self, **params: Unpack[MlbStatcastDefaultParams]) -> MlbStatcastResponse: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaTextResponseParams]) -> str: ...
    @overload
    def statcast_oaa(self, **params: Unpack[MlbStatcastOaaDefaultParams]) -> MlbStatcastOaaResponse: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsTextResponseParams]) -> str: ...
    @overload
    def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsDefaultParams]) -> MlbStatcastParkFactorsResponse: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileTextResponseParams]) -> str: ...
    @overload
    def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileDefaultParams]) -> MlbStatcastPercentileResponse: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalDefaultParams]) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsDefaultParams]) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsDefaultParams]) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementDefaultParams]) -> MlbStatcastPitchMovementResponse: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoDefaultParams]) -> MlbStatcastPitchTempoResponse: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerDefaultParams]) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerTextResponseParams]) -> str: ...
    @overload
    def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerDefaultParams]) -> MlbStatcastPitchTimerResponse: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsDefaultParams]) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingTextResponseParams]) -> str: ...
    @overload
    def statcast_rolling(self, **params: Unpack[MlbStatcastRollingDefaultParams]) -> MlbStatcastRollingResponse: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueTextResponseParams]) -> str: ...
    @overload
    def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueDefaultParams]) -> MlbStatcastRunValueResponse: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameTextResponseParams]) -> str: ...
    @overload
    def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameDefaultParams]) -> MlbStatcastRunningGameResponse: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsDefaultParams]) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedTextResponseParams]) -> str: ...
    @overload
    def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedDefaultParams]) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsTextResponseParams]) -> str: ...
    @overload
    def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsDefaultParams]) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathDefaultParams]) -> MlbStatcastSwingPathResponse: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingDefaultParams]) -> MlbStatcastSwingTimingResponse: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsTextResponseParams]) -> str: ...
    @overload
    def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsDefaultParams]) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersTextResponseParams]) -> str: ...
    @overload
    def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersDefaultParams]) -> MlbStatcastTopPerformersResponse: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearStreamParams]) -> BinaryIO: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearTextResponseParams]) -> str: ...
    @overload
    def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearDefaultParams]) -> MlbStatcastYearToYearResponse: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[MlbTeamRosterDefaultParams]) -> MlbTeamRosterResponse: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsTextResponseParams]) -> str: ...
    @overload
    def team_stats(self, **params: Unpack[MlbTeamStatsDefaultParams]) -> MlbTeamStatsResponse: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[MlbTeamsDefaultParams]) -> MlbTeamsResponse: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[MlbTransactionsDefaultParams]) -> MlbTransactionsResponse: ...

class AsyncMLBClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMLBClient: ...
    mlb: _AsyncMlbGroup
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryDefaultParams]) -> MlbDiscoveryResponse: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedTextResponseParams]) -> str: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedDefaultParams]) -> MlbEditorialFeedResponse: ...
    @overload
    async def game(self, **params: Unpack[MlbGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MlbGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MlbGameDefaultParams]) -> MlbGameResponse: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreTextResponseParams]) -> str: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreDefaultParams]) -> MlbGameBoxscoreResponse: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayTextResponseParams]) -> str: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayDefaultParams]) -> MlbGamePlayByPlayResponse: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersStreamParams]) -> BinaryIO: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersTextResponseParams]) -> str: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersDefaultParams]) -> MlbLeagueLeadersResponse: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsTextResponseParams]) -> str: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsDefaultParams]) -> MlbLeagueStatsResponse: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerDefaultParams]) -> MlbPlayerResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsDefaultParams]) -> MlbPlayerStatsResponse: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsTextResponseParams]) -> str: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsDefaultParams]) -> MlbProspectRankingsResponse: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsTextResponseParams]) -> str: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsDefaultParams]) -> MlbProspectStatsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleDefaultParams]) -> MlbScheduleResponse: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchDefaultParams]) -> MlbSearchResponse: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsDefaultParams]) -> MlbStandingsResponse: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesTextResponseParams]) -> str: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesDefaultParams]) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinTextResponseParams]) -> str: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinDefaultParams]) -> MlbStatcastActiveSpinResponse: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleDefaultParams]) -> MlbStatcastArmAngleResponse: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthDefaultParams]) -> MlbStatcastArmStrengthResponse: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerDefaultParams]) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueDefaultParams]) -> MlbStatcastArmValueResponse: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsDefaultParams]) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningTextResponseParams]) -> str: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningDefaultParams]) -> MlbStatcastBaserunningResponse: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingTextResponseParams]) -> str: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingDefaultParams]) -> MlbStatcastBatTrackingResponse: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallTextResponseParams]) -> str: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallDefaultParams]) -> MlbStatcastBattedBallResponse: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexTextResponseParams]) -> str: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexDefaultParams]) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingDefaultParams]) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsDefaultParams]) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingDefaultParams]) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsDefaultParams]) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeDefaultParams]) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceDefaultParams]) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingDefaultParams]) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsDefaultParams]) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedTextResponseParams]) -> str: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedDefaultParams]) -> MlbStatcastExpectedResponse: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueDefaultParams]) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingTextResponseParams]) -> str: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingDefaultParams]) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsDefaultParams]) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsTextResponseParams]) -> str: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsDefaultParams]) -> MlbStatcastHomeRunsResponse: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsDefaultParams]) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastTextResponseParams]) -> str: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastDefaultParams]) -> MlbStatcastResponse: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaTextResponseParams]) -> str: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaDefaultParams]) -> MlbStatcastOaaResponse: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsTextResponseParams]) -> str: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsDefaultParams]) -> MlbStatcastParkFactorsResponse: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileTextResponseParams]) -> str: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileDefaultParams]) -> MlbStatcastPercentileResponse: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalDefaultParams]) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsDefaultParams]) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsDefaultParams]) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementDefaultParams]) -> MlbStatcastPitchMovementResponse: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoDefaultParams]) -> MlbStatcastPitchTempoResponse: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerDefaultParams]) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerDefaultParams]) -> MlbStatcastPitchTimerResponse: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsDefaultParams]) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingTextResponseParams]) -> str: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingDefaultParams]) -> MlbStatcastRollingResponse: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueDefaultParams]) -> MlbStatcastRunValueResponse: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameTextResponseParams]) -> str: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameDefaultParams]) -> MlbStatcastRunningGameResponse: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsDefaultParams]) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedTextResponseParams]) -> str: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedDefaultParams]) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsTextResponseParams]) -> str: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsDefaultParams]) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathDefaultParams]) -> MlbStatcastSwingPathResponse: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingDefaultParams]) -> MlbStatcastSwingTimingResponse: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsDefaultParams]) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersTextResponseParams]) -> str: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersDefaultParams]) -> MlbStatcastTopPerformersResponse: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearTextResponseParams]) -> str: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearDefaultParams]) -> MlbStatcastYearToYearResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterDefaultParams]) -> MlbTeamRosterResponse: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsTextResponseParams]) -> str: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsDefaultParams]) -> MlbTeamStatsResponse: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsDefaultParams]) -> MlbTeamsResponse: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsDefaultParams]) -> MlbTransactionsResponse: ...

class _AsyncMlbGroup:
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def discovery(self, **params: Unpack[MlbDiscoveryDefaultParams]) -> MlbDiscoveryResponse: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedTextResponseParams]) -> str: ...
    @overload
    async def editorial_feed(self, **params: Unpack[MlbEditorialFeedDefaultParams]) -> MlbEditorialFeedResponse: ...
    @overload
    async def game(self, **params: Unpack[MlbGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[MlbGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[MlbGameDefaultParams]) -> MlbGameResponse: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreStreamParams]) -> BinaryIO: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreTextResponseParams]) -> str: ...
    @overload
    async def game_boxscore(self, **params: Unpack[MlbGameBoxscoreDefaultParams]) -> MlbGameBoxscoreResponse: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayTextResponseParams]) -> str: ...
    @overload
    async def game_play_by_play(self, **params: Unpack[MlbGamePlayByPlayDefaultParams]) -> MlbGamePlayByPlayResponse: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersStreamParams]) -> BinaryIO: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersTextResponseParams]) -> str: ...
    @overload
    async def league_leaders(self, **params: Unpack[MlbLeagueLeadersDefaultParams]) -> MlbLeagueLeadersResponse: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsTextResponseParams]) -> str: ...
    @overload
    async def league_stats(self, **params: Unpack[MlbLeagueStatsDefaultParams]) -> MlbLeagueStatsResponse: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[MlbPlayerDefaultParams]) -> MlbPlayerResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[MlbPlayerStatsDefaultParams]) -> MlbPlayerStatsResponse: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsTextResponseParams]) -> str: ...
    @overload
    async def prospect_rankings(self, **params: Unpack[MlbProspectRankingsDefaultParams]) -> MlbProspectRankingsResponse: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsTextResponseParams]) -> str: ...
    @overload
    async def prospect_stats(self, **params: Unpack[MlbProspectStatsDefaultParams]) -> MlbProspectStatsResponse: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[MlbScheduleDefaultParams]) -> MlbScheduleResponse: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MlbSearchDefaultParams]) -> MlbSearchResponse: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[MlbStandingsDefaultParams]) -> MlbStandingsResponse: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesTextResponseParams]) -> str: ...
    @overload
    async def statcast_abs_challenges(self, **params: Unpack[MlbStatcastAbsChallengesDefaultParams]) -> MlbStatcastAbsChallengesResponse: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinTextResponseParams]) -> str: ...
    @overload
    async def statcast_active_spin(self, **params: Unpack[MlbStatcastActiveSpinDefaultParams]) -> MlbStatcastActiveSpinResponse: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_angle(self, **params: Unpack[MlbStatcastArmAngleDefaultParams]) -> MlbStatcastArmAngleResponse: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_strength(self, **params: Unpack[MlbStatcastArmStrengthDefaultParams]) -> MlbStatcastArmStrengthResponse: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_strength_player(self, **params: Unpack[MlbStatcastArmStrengthPlayerDefaultParams]) -> MlbStatcastArmStrengthPlayerResponse: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_value(self, **params: Unpack[MlbStatcastArmValueDefaultParams]) -> MlbStatcastArmValueResponse: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_arm_value_details(self, **params: Unpack[MlbStatcastArmValueDetailsDefaultParams]) -> MlbStatcastArmValueDetailsResponse: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningTextResponseParams]) -> str: ...
    @overload
    async def statcast_baserunning(self, **params: Unpack[MlbStatcastBaserunningDefaultParams]) -> MlbStatcastBaserunningResponse: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingTextResponseParams]) -> str: ...
    @overload
    async def statcast_bat_tracking(self, **params: Unpack[MlbStatcastBatTrackingDefaultParams]) -> MlbStatcastBatTrackingResponse: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallTextResponseParams]) -> str: ...
    @overload
    async def statcast_batted_ball(self, **params: Unpack[MlbStatcastBattedBallDefaultParams]) -> MlbStatcastBattedBallResponse: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexTextResponseParams]) -> str: ...
    @overload
    async def statcast_birthday_index(self, **params: Unpack[MlbStatcastBirthdayIndexDefaultParams]) -> MlbStatcastBirthdayIndexResponse: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_blocking(self, **params: Unpack[MlbStatcastCatcherBlockingDefaultParams]) -> MlbStatcastCatcherBlockingResponse: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_blocking_details(self, **params: Unpack[MlbStatcastCatcherBlockingDetailsDefaultParams]) -> MlbStatcastCatcherBlockingDetailsResponse: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_framing(self, **params: Unpack[MlbStatcastCatcherFramingDefaultParams]) -> MlbStatcastCatcherFramingResponse: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_framing_details(self, **params: Unpack[MlbStatcastCatcherFramingDetailsDefaultParams]) -> MlbStatcastCatcherFramingDetailsResponse: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_pop_time(self, **params: Unpack[MlbStatcastCatcherPopTimeDefaultParams]) -> MlbStatcastCatcherPopTimeResponse: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_stance(self, **params: Unpack[MlbStatcastCatcherStanceDefaultParams]) -> MlbStatcastCatcherStanceResponse: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_throwing(self, **params: Unpack[MlbStatcastCatcherThrowingDefaultParams]) -> MlbStatcastCatcherThrowingResponse: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_catcher_throwing_details(self, **params: Unpack[MlbStatcastCatcherThrowingDetailsDefaultParams]) -> MlbStatcastCatcherThrowingDetailsResponse: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedTextResponseParams]) -> str: ...
    @overload
    async def statcast_expected(self, **params: Unpack[MlbStatcastExpectedDefaultParams]) -> MlbStatcastExpectedResponse: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_fielding_run_value(self, **params: Unpack[MlbStatcastFieldingRunValueDefaultParams]) -> MlbStatcastFieldingRunValueResponse: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingTextResponseParams]) -> str: ...
    @overload
    async def statcast_first_base_receiving(self, **params: Unpack[MlbStatcastFirstBaseReceivingDefaultParams]) -> MlbStatcastFirstBaseReceivingResponse: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_first_base_receiving_details(self, **params: Unpack[MlbStatcastFirstBaseReceivingDetailsDefaultParams]) -> MlbStatcastFirstBaseReceivingDetailsResponse: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsTextResponseParams]) -> str: ...
    @overload
    async def statcast_home_runs(self, **params: Unpack[MlbStatcastHomeRunsDefaultParams]) -> MlbStatcastHomeRunsResponse: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_home_runs_details(self, **params: Unpack[MlbStatcastHomeRunsDetailsDefaultParams]) -> MlbStatcastHomeRunsDetailsResponse: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastTextResponseParams]) -> str: ...
    @overload
    async def statcast(self, **params: Unpack[MlbStatcastDefaultParams]) -> MlbStatcastResponse: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaTextResponseParams]) -> str: ...
    @overload
    async def statcast_oaa(self, **params: Unpack[MlbStatcastOaaDefaultParams]) -> MlbStatcastOaaResponse: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsTextResponseParams]) -> str: ...
    @overload
    async def statcast_park_factors(self, **params: Unpack[MlbStatcastParkFactorsDefaultParams]) -> MlbStatcastParkFactorsResponse: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileTextResponseParams]) -> str: ...
    @overload
    async def statcast_percentile(self, **params: Unpack[MlbStatcastPercentileDefaultParams]) -> MlbStatcastPercentileResponse: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenal(self, **params: Unpack[MlbStatcastPitchArsenalDefaultParams]) -> MlbStatcastPitchArsenalResponse: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenal_details(self, **params: Unpack[MlbStatcastPitchArsenalDetailsDefaultParams]) -> MlbStatcastPitchArsenalDetailsResponse: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_arsenals(self, **params: Unpack[MlbStatcastPitchArsenalsDefaultParams]) -> MlbStatcastPitchArsenalsResponse: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_movement(self, **params: Unpack[MlbStatcastPitchMovementDefaultParams]) -> MlbStatcastPitchMovementResponse: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_tempo(self, **params: Unpack[MlbStatcastPitchTempoDefaultParams]) -> MlbStatcastPitchTempoResponse: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_tempo_player(self, **params: Unpack[MlbStatcastPitchTempoPlayerDefaultParams]) -> MlbStatcastPitchTempoPlayerResponse: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerTextResponseParams]) -> str: ...
    @overload
    async def statcast_pitch_timer(self, **params: Unpack[MlbStatcastPitchTimerDefaultParams]) -> MlbStatcastPitchTimerResponse: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_player_details(self, **params: Unpack[MlbStatcastPlayerDetailsDefaultParams]) -> MlbStatcastPlayerDetailsResponse: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingTextResponseParams]) -> str: ...
    @overload
    async def statcast_rolling(self, **params: Unpack[MlbStatcastRollingDefaultParams]) -> MlbStatcastRollingResponse: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueTextResponseParams]) -> str: ...
    @overload
    async def statcast_run_value(self, **params: Unpack[MlbStatcastRunValueDefaultParams]) -> MlbStatcastRunValueResponse: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameTextResponseParams]) -> str: ...
    @overload
    async def statcast_running_game(self, **params: Unpack[MlbStatcastRunningGameDefaultParams]) -> MlbStatcastRunningGameResponse: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_running_game_details(self, **params: Unpack[MlbStatcastRunningGameDetailsDefaultParams]) -> MlbStatcastRunningGameDetailsResponse: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedTextResponseParams]) -> str: ...
    @overload
    async def statcast_sprint_speed(self, **params: Unpack[MlbStatcastSprintSpeedDefaultParams]) -> MlbStatcastSprintSpeedResponse: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsTextResponseParams]) -> str: ...
    @overload
    async def statcast_sprint_speed_teams(self, **params: Unpack[MlbStatcastSprintSpeedTeamsDefaultParams]) -> MlbStatcastSprintSpeedTeamsResponse: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_path(self, **params: Unpack[MlbStatcastSwingPathDefaultParams]) -> MlbStatcastSwingPathResponse: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_timing(self, **params: Unpack[MlbStatcastSwingTimingDefaultParams]) -> MlbStatcastSwingTimingResponse: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsTextResponseParams]) -> str: ...
    @overload
    async def statcast_swing_timing_details(self, **params: Unpack[MlbStatcastSwingTimingDetailsDefaultParams]) -> MlbStatcastSwingTimingDetailsResponse: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersTextResponseParams]) -> str: ...
    @overload
    async def statcast_top_performers(self, **params: Unpack[MlbStatcastTopPerformersDefaultParams]) -> MlbStatcastTopPerformersResponse: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearStreamParams]) -> BinaryIO: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearTextResponseParams]) -> str: ...
    @overload
    async def statcast_year_to_year(self, **params: Unpack[MlbStatcastYearToYearDefaultParams]) -> MlbStatcastYearToYearResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[MlbTeamRosterDefaultParams]) -> MlbTeamRosterResponse: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsTextResponseParams]) -> str: ...
    @overload
    async def team_stats(self, **params: Unpack[MlbTeamStatsDefaultParams]) -> MlbTeamStatsResponse: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[MlbTeamsDefaultParams]) -> MlbTeamsResponse: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[MlbTransactionsDefaultParams]) -> MlbTransactionsResponse: ...

MlbDiscoveryDefaultParams = TypedDict('MlbDiscoveryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MlbDiscoveryTextResponseParams = TypedDict('MlbDiscoveryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MlbDiscoveryStreamParams = TypedDict('MlbDiscoveryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MlbEditorialFeedDefaultParams = TypedDict('MlbEditorialFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'language': NotRequired[Literal['EN_US', 'ES_US']],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
}, total=False)

MlbEditorialFeedTextResponseParams = TypedDict('MlbEditorialFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'language': NotRequired[Literal['EN_US', 'ES_US']],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
}, total=False)

MlbEditorialFeedStreamParams = TypedDict('MlbEditorialFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'language': NotRequired[Literal['EN_US', 'ES_US']],
    'limit': NotRequired[int],
    'skip': NotRequired[int],
}, total=False)

MlbGameDefaultParams = TypedDict('MlbGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MlbGameTextResponseParams = TypedDict('MlbGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MlbGameStreamParams = TypedDict('MlbGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MlbGameBoxscoreDefaultParams = TypedDict('MlbGameBoxscoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MlbGameBoxscoreTextResponseParams = TypedDict('MlbGameBoxscoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MlbGameBoxscoreStreamParams = TypedDict('MlbGameBoxscoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MlbGamePlayByPlayDefaultParams = TypedDict('MlbGamePlayByPlayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MlbGamePlayByPlayTextResponseParams = TypedDict('MlbGamePlayByPlayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MlbGamePlayByPlayStreamParams = TypedDict('MlbGamePlayByPlayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MlbLeagueLeadersDefaultParams = TypedDict('MlbLeagueLeadersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'categories': Required[str],
    'season': NotRequired[int],
    'group': NotRequired[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'league_id': NotRequired[Literal['103', '104']],
    'limit': NotRequired[int],
}, total=False)

MlbLeagueLeadersTextResponseParams = TypedDict('MlbLeagueLeadersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'categories': Required[str],
    'season': NotRequired[int],
    'group': NotRequired[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'league_id': NotRequired[Literal['103', '104']],
    'limit': NotRequired[int],
}, total=False)

MlbLeagueLeadersStreamParams = TypedDict('MlbLeagueLeadersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'categories': Required[str],
    'season': NotRequired[int],
    'group': NotRequired[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'league_id': NotRequired[Literal['103', '104']],
    'limit': NotRequired[int],
}, total=False)

MlbLeagueStatsDefaultParams = TypedDict('MlbLeagueStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
    'league_id': NotRequired[Literal['103', '104']],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'OF', 'IF']],
    'player_pool': NotRequired[Literal['QUALIFIED', 'ALL']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbLeagueStatsTextResponseParams = TypedDict('MlbLeagueStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
    'league_id': NotRequired[Literal['103', '104']],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'OF', 'IF']],
    'player_pool': NotRequired[Literal['QUALIFIED', 'ALL']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbLeagueStatsStreamParams = TypedDict('MlbLeagueStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
    'league_id': NotRequired[Literal['103', '104']],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'OF', 'IF']],
    'player_pool': NotRequired[Literal['QUALIFIED', 'ALL']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbPlayerDefaultParams = TypedDict('MlbPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MlbPlayerTextResponseParams = TypedDict('MlbPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MlbPlayerStreamParams = TypedDict('MlbPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MlbPlayerStatsDefaultParams = TypedDict('MlbPlayerStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbPlayerStatsTextResponseParams = TypedDict('MlbPlayerStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbPlayerStatsStreamParams = TypedDict('MlbPlayerStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbProspectRankingsDefaultParams = TypedDict('MlbProspectRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'view': NotRequired[Literal['top100', 'team', 'position', 'draft', 'international']],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2011', '2012']],
    'team_slug': NotRequired[str],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'team_filter': NotRequired[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['rank', 'level', 'eta', 'age']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectRankingsTextResponseParams = TypedDict('MlbProspectRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'view': NotRequired[Literal['top100', 'team', 'position', 'draft', 'international']],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2011', '2012']],
    'team_slug': NotRequired[str],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'team_filter': NotRequired[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['rank', 'level', 'eta', 'age']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectRankingsStreamParams = TypedDict('MlbProspectRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'view': NotRequired[Literal['top100', 'team', 'position', 'draft', 'international']],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2011', '2012']],
    'team_slug': NotRequired[str],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'team_filter': NotRequired[str],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['rank', 'level', 'eta', 'age']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectStatsDefaultParams = TypedDict('MlbProspectStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list_type': NotRequired[Literal['top100', 'all']],
    'team_id': NotRequired[str],
    'date_range': NotRequired[Literal['today', '1day', '10day', '30day', 'springTraining', 'Year2019', 'Year2020', 'Year2021', 'Year2022', 'Year2023', 'Year2024', 'Year2025', 'Year2026']],
    'player_type': NotRequired[Literal['batters', 'pitchers']],
    'min_pa': NotRequired[Literal['1', '5', '10', '25', '50', '100', '150', '200', '250']],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'q': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectStatsTextResponseParams = TypedDict('MlbProspectStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list_type': NotRequired[Literal['top100', 'all']],
    'team_id': NotRequired[str],
    'date_range': NotRequired[Literal['today', '1day', '10day', '30day', 'springTraining', 'Year2019', 'Year2020', 'Year2021', 'Year2022', 'Year2023', 'Year2024', 'Year2025', 'Year2026']],
    'player_type': NotRequired[Literal['batters', 'pitchers']],
    'min_pa': NotRequired[Literal['1', '5', '10', '25', '50', '100', '150', '200', '250']],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'q': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbProspectStatsStreamParams = TypedDict('MlbProspectStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list_type': NotRequired[Literal['top100', 'all']],
    'team_id': NotRequired[str],
    'date_range': NotRequired[Literal['today', '1day', '10day', '30day', 'springTraining', 'Year2019', 'Year2020', 'Year2021', 'Year2022', 'Year2023', 'Year2024', 'Year2025', 'Year2026']],
    'player_type': NotRequired[Literal['batters', 'pitchers']],
    'min_pa': NotRequired[Literal['1', '5', '10', '25', '50', '100', '150', '200', '250']],
    'position': NotRequired[Literal['1b', '2b', 'ss', '3b', 'c', 'of', 'rhp', 'lhp']],
    'q': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbScheduleDefaultParams = TypedDict('MlbScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'team_id': NotRequired[str],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
}, total=False)

MlbScheduleTextResponseParams = TypedDict('MlbScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'team_id': NotRequired[str],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
}, total=False)

MlbScheduleStreamParams = TypedDict('MlbScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'team_id': NotRequired[str],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
}, total=False)

MlbSearchDefaultParams = TypedDict('MlbSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

MlbSearchTextResponseParams = TypedDict('MlbSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

MlbSearchStreamParams = TypedDict('MlbSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

MlbStandingsDefaultParams = TypedDict('MlbStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
    'type': NotRequired[Literal['regularSeason', 'wildCard', 'divisionLeaders', 'wildCardWithLeaders', 'firstHalf', 'secondHalf', 'springTraining', 'postseason', 'byDivision', 'byConference', 'byLeague', 'byOrganization', 'currentHalf']],
    'date': NotRequired[str],
}, total=False)

MlbStandingsTextResponseParams = TypedDict('MlbStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
    'type': NotRequired[Literal['regularSeason', 'wildCard', 'divisionLeaders', 'wildCardWithLeaders', 'firstHalf', 'secondHalf', 'springTraining', 'postseason', 'byDivision', 'byConference', 'byLeague', 'byOrganization', 'currentHalf']],
    'date': NotRequired[str],
}, total=False)

MlbStandingsStreamParams = TypedDict('MlbStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
    'type': NotRequired[Literal['regularSeason', 'wildCard', 'divisionLeaders', 'wildCardWithLeaders', 'firstHalf', 'secondHalf', 'springTraining', 'postseason', 'byDivision', 'byConference', 'byLeague', 'byOrganization', 'currentHalf']],
    'date': NotRequired[str],
}, total=False)

MlbStatcastAbsChallengesDefaultParams = TypedDict('MlbStatcastAbsChallengesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'challenge_type': NotRequired[Literal['batter', 'batting-team', 'catcher', 'pitcher', 'catching-team', 'team-summary', 'league']],
    'seasons': NotRequired[list[Literal['2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'S', 'F', 'D', 'L', 'W']]],
    'data_mode': NotRequired[Literal['for', 'against']],
    'data_count': NotRequired[Literal['chal', 'runs']],
    'min_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'min_opponent_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'level': NotRequired[Literal['mlb', 'aaa']],
    'leverage': NotRequired[Literal['vlow', 'low', 'med', 'high']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'breakeven': NotRequired[Literal['low', 'med', 'high', 'vhigh']],
    'split_year': NotRequired[Literal['0', '1']],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'bat_position_code', 'lineup_cd', 'leverage_run_value_code', 'is_strike_calc', 'home_away', 'api_pitch_type_group03', 'gameday3_pitchzone_cd', 'abschallenge_breakeven_code']]],
    'challenge_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'opponent_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'shadow_zones': NotRequired[list[Literal['11', '12', '13', '14', '16', '17', '18', '19']]],
}, total=False)

MlbStatcastAbsChallengesTextResponseParams = TypedDict('MlbStatcastAbsChallengesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'challenge_type': NotRequired[Literal['batter', 'batting-team', 'catcher', 'pitcher', 'catching-team', 'team-summary', 'league']],
    'seasons': NotRequired[list[Literal['2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'S', 'F', 'D', 'L', 'W']]],
    'data_mode': NotRequired[Literal['for', 'against']],
    'data_count': NotRequired[Literal['chal', 'runs']],
    'min_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'min_opponent_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'level': NotRequired[Literal['mlb', 'aaa']],
    'leverage': NotRequired[Literal['vlow', 'low', 'med', 'high']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'breakeven': NotRequired[Literal['low', 'med', 'high', 'vhigh']],
    'split_year': NotRequired[Literal['0', '1']],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'bat_position_code', 'lineup_cd', 'leverage_run_value_code', 'is_strike_calc', 'home_away', 'api_pitch_type_group03', 'gameday3_pitchzone_cd', 'abschallenge_breakeven_code']]],
    'challenge_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'opponent_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'shadow_zones': NotRequired[list[Literal['11', '12', '13', '14', '16', '17', '18', '19']]],
}, total=False)

MlbStatcastAbsChallengesStreamParams = TypedDict('MlbStatcastAbsChallengesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'challenge_type': NotRequired[Literal['batter', 'batting-team', 'catcher', 'pitcher', 'catching-team', 'team-summary', 'league']],
    'seasons': NotRequired[list[Literal['2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'S', 'F', 'D', 'L', 'W']]],
    'data_mode': NotRequired[Literal['for', 'against']],
    'data_count': NotRequired[Literal['chal', 'runs']],
    'min_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'min_opponent_challenges': NotRequired[Literal['0', '1', '2', '5', '10', '20']],
    'level': NotRequired[Literal['mlb', 'aaa']],
    'leverage': NotRequired[Literal['vlow', 'low', 'med', 'high']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'breakeven': NotRequired[Literal['low', 'med', 'high', 'vhigh']],
    'split_year': NotRequired[Literal['0', '1']],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'bat_position_code', 'lineup_cd', 'leverage_run_value_code', 'is_strike_calc', 'home_away', 'api_pitch_type_group03', 'gameday3_pitchzone_cd', 'abschallenge_breakeven_code']]],
    'challenge_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'opponent_team_ids': NotRequired[list[Literal['141', '110', '139', '111', '147', '114', '118', '116', '142', '145', '108', '117', '133', '136', '140', '144', '146', '121', '120', '143', '158', '138', '112', '134', '113', '109', '119', '137', '135', '115']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'shadow_zones': NotRequired[list[Literal['11', '12', '13', '14', '16', '17', '18', '19']]],
}, total=False)

MlbStatcastActiveSpinDefaultParams = TypedDict('MlbStatcastActiveSpinDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[Literal['2026_spin-based', '2026_observed', '2025_spin-based', '2025_observed', '2024_spin-based', '2024_observed', '2023_spin-based', '2023_observed', '2022_spin-based', '2022_observed', '2021_spin-based', '2021_observed', '2020_spin-based', '2020_observed', '2019_observed', '2018_observed', '2017_observed']],
    'min': NotRequired[Literal['50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'hand': NotRequired[Literal['R', 'L']],
    'sort': NotRequired[Literal['name_display_last_first', 'team_id', 'pitch_hand', 'formatted_active_spin_fourseam', 'formatted_active_spin_sinker', 'formatted_active_spin_cutter', 'formatted_active_spin_changeup', 'formatted_active_spin_splitter', 'formatted_active_spin_curve', 'formatted_active_spin_slider', 'formatted_active_spin_sweeper', 'formatted_active_spin_slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastActiveSpinTextResponseParams = TypedDict('MlbStatcastActiveSpinTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[Literal['2026_spin-based', '2026_observed', '2025_spin-based', '2025_observed', '2024_spin-based', '2024_observed', '2023_spin-based', '2023_observed', '2022_spin-based', '2022_observed', '2021_spin-based', '2021_observed', '2020_spin-based', '2020_observed', '2019_observed', '2018_observed', '2017_observed']],
    'min': NotRequired[Literal['50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'hand': NotRequired[Literal['R', 'L']],
    'sort': NotRequired[Literal['name_display_last_first', 'team_id', 'pitch_hand', 'formatted_active_spin_fourseam', 'formatted_active_spin_sinker', 'formatted_active_spin_cutter', 'formatted_active_spin_changeup', 'formatted_active_spin_splitter', 'formatted_active_spin_curve', 'formatted_active_spin_slider', 'formatted_active_spin_sweeper', 'formatted_active_spin_slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastActiveSpinStreamParams = TypedDict('MlbStatcastActiveSpinStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[Literal['2026_spin-based', '2026_observed', '2025_spin-based', '2025_observed', '2024_spin-based', '2024_observed', '2023_spin-based', '2023_observed', '2022_spin-based', '2022_observed', '2021_spin-based', '2021_observed', '2020_spin-based', '2020_observed', '2019_observed', '2018_observed', '2017_observed']],
    'min': NotRequired[Literal['50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'hand': NotRequired[Literal['R', 'L']],
    'sort': NotRequired[Literal['name_display_last_first', 'team_id', 'pitch_hand', 'formatted_active_spin_fourseam', 'formatted_active_spin_sinker', 'formatted_active_spin_cutter', 'formatted_active_spin_changeup', 'formatted_active_spin_splitter', 'formatted_active_spin_curve', 'formatted_active_spin_slider', 'formatted_active_spin_sweeper', 'formatted_active_spin_slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmAngleDefaultParams = TypedDict('MlbStatcastArmAngleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'seasons': NotRequired[list[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020']]],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'game_types': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'bat_side': NotRequired[Literal['L', 'R']],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000', '2500', '3000']],
    'min_group_pitches': NotRequired[Literal['1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000']],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'api_pitch_type_group03', 'game_type', 'bat_side', 'fld_team_id']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand', 'n_pitches', 'arm_angle', 'release_ball_x', 'relative_release_ball_x', 'release_ball_z', 'relative_shoulder_x', 'shoulder_z']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmAngleTextResponseParams = TypedDict('MlbStatcastArmAngleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'seasons': NotRequired[list[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020']]],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'game_types': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'bat_side': NotRequired[Literal['L', 'R']],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000', '2500', '3000']],
    'min_group_pitches': NotRequired[Literal['1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000']],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'api_pitch_type_group03', 'game_type', 'bat_side', 'fld_team_id']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand', 'n_pitches', 'arm_angle', 'release_ball_x', 'relative_release_ball_x', 'release_ball_z', 'relative_shoulder_x', 'shoulder_z']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmAngleStreamParams = TypedDict('MlbStatcastArmAngleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'seasons': NotRequired[list[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020']]],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'game_types': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'bat_side': NotRequired[Literal['L', 'R']],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000', '2500', '3000']],
    'min_group_pitches': NotRequired[Literal['1', '5', '10', '25', '50', '100', '300', '500', '1000', '1500', '2000']],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'api_pitch_type_group03', 'game_type', 'bat_side', 'fld_team_id']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand', 'n_pitches', 'arm_angle', 'release_ball_x', 'relative_release_ball_x', 'release_ball_z', 'relative_shoulder_x', 'shoulder_z']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthDefaultParams = TypedDict('MlbStatcastArmStrengthDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['player', 'team']],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'position': NotRequired[Literal['arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'min_throws': NotRequired[Literal['50', '100', '300', '500', '1000']],
    'sort': NotRequired[Literal['fielder_name', 'team_name', 'total_throws', 'max_arm_strength', 'arm_overall', 'arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthTextResponseParams = TypedDict('MlbStatcastArmStrengthTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['player', 'team']],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'position': NotRequired[Literal['arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'min_throws': NotRequired[Literal['50', '100', '300', '500', '1000']],
    'sort': NotRequired[Literal['fielder_name', 'team_name', 'total_throws', 'max_arm_strength', 'arm_overall', 'arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthStreamParams = TypedDict('MlbStatcastArmStrengthStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['player', 'team']],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'position': NotRequired[Literal['arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'min_throws': NotRequired[Literal['50', '100', '300', '500', '1000']],
    'sort': NotRequired[Literal['fielder_name', 'team_name', 'total_throws', 'max_arm_strength', 'arm_overall', 'arm_inf', 'arm_of', 'arm_1b', 'arm_2b', 'arm_3b', 'arm_ss', 'arm_lf', 'arm_cf', 'arm_rf']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmStrengthPlayerDefaultParams = TypedDict('MlbStatcastArmStrengthPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
}, total=False)

MlbStatcastArmStrengthPlayerTextResponseParams = TypedDict('MlbStatcastArmStrengthPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
}, total=False)

MlbStatcastArmStrengthPlayerStreamParams = TypedDict('MlbStatcastArmStrengthPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'year': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026', '9999']],
}, total=False)

MlbStatcastArmValueDefaultParams = TypedDict('MlbStatcastArmValueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit', 'Batting Team', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'n_att_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmValueTextResponseParams = TypedDict('MlbStatcastArmValueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit', 'Batting Team', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'n_att_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmValueStreamParams = TypedDict('MlbStatcastArmValueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit', 'Batting Team', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'n_att_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastArmValueDetailsDefaultParams = TypedDict('MlbStatcastArmValueDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
}, total=False)

MlbStatcastArmValueDetailsTextResponseParams = TypedDict('MlbStatcastArmValueDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
}, total=False)

MlbStatcastArmValueDetailsStreamParams = TypedDict('MlbStatcastArmValueDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Run', 'Fld', 'Pit']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'minimum_opps': NotRequired[Literal['top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147', 'split']],
    'with_team_only': NotRequired[Literal['1', '0']],
}, total=False)

MlbStatcastBaserunningDefaultParams = TypedDict('MlbStatcastBaserunningDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'board': Required[Literal['baserunning-run-value', 'basestealing-running-game', 'baserunning']],
    'type': NotRequired[Literal['Run', 'Bat', 'Batting Team', 'Pitching Team', 'Fld', 'Pit', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['no', 'yes']],
    'n': NotRequired[Literal['q', 'top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000', '1500', '2000']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N_runner_moved', 'N_runner_moved_SBX', 'N_runner_moved_XB', 'runner_runs_SB2', 'runner_runs_SB3', 'runner_runs_SBX', 'runner_runs_XB', 'runner_runs_XB_freeze', 'runner_runs_XB_snipe', 'runner_runs_XB_swipe', 'runner_runs_tot', 'simple_stolen_on_running_act_SB2', 'simple_stolen_on_running_act_SB3', 'bk', 'catcher_name', 'cs', 'entity_id', 'fb', 'fielder_name', 'game_date', 'n_bk', 'n_cs', 'n_fb', 'n_init', 'n_minus', 'n_pk', 'n_plus', 'n_sb', 'net_act_minus', 'net_act_plus', 'pitcher_name', 'pk', 'r_primary_lead', 'r_primary_lead_sbx', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'r_secondary_lead', 'r_secondary_lead_sbx', 'r_sprint_speed_top50percent', 'rate_sbx', 'runner_moved_cd', 'runner_name', 'runs_stolen_on_running_act', 'sb', 'sba', 'simple_stolen_on_running_act', 'target_base', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBaserunningTextResponseParams = TypedDict('MlbStatcastBaserunningTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'board': Required[Literal['baserunning-run-value', 'basestealing-running-game', 'baserunning']],
    'type': NotRequired[Literal['Run', 'Bat', 'Batting Team', 'Pitching Team', 'Fld', 'Pit', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['no', 'yes']],
    'n': NotRequired[Literal['q', 'top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000', '1500', '2000']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N_runner_moved', 'N_runner_moved_SBX', 'N_runner_moved_XB', 'runner_runs_SB2', 'runner_runs_SB3', 'runner_runs_SBX', 'runner_runs_XB', 'runner_runs_XB_freeze', 'runner_runs_XB_snipe', 'runner_runs_XB_swipe', 'runner_runs_tot', 'simple_stolen_on_running_act_SB2', 'simple_stolen_on_running_act_SB3', 'bk', 'catcher_name', 'cs', 'entity_id', 'fb', 'fielder_name', 'game_date', 'n_bk', 'n_cs', 'n_fb', 'n_init', 'n_minus', 'n_pk', 'n_plus', 'n_sb', 'net_act_minus', 'net_act_plus', 'pitcher_name', 'pk', 'r_primary_lead', 'r_primary_lead_sbx', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'r_secondary_lead', 'r_secondary_lead_sbx', 'r_sprint_speed_top50percent', 'rate_sbx', 'runner_moved_cd', 'runner_name', 'runs_stolen_on_running_act', 'sb', 'sba', 'simple_stolen_on_running_act', 'target_base', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBaserunningStreamParams = TypedDict('MlbStatcastBaserunningStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'board': Required[Literal['baserunning-run-value', 'basestealing-running-game', 'baserunning']],
    'type': NotRequired[Literal['Run', 'Bat', 'Batting Team', 'Pitching Team', 'Fld', 'Pit', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['no', 'yes']],
    'n': NotRequired[Literal['q', 'top', '1', '5', '10', '20', '30', '40', '50', '75', '100', '250', '500', '1000', '1500', '2000']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'key_base_out': NotRequired[Literal['All', 'r10_to_2b_210', 'r10_to_3b_210', 'r11_to_3b_10', 'r11_to_3b_2', 'r11_to_hp_10', 'r11_to_hp_2', 'r12_to_hp_10', 'r12_to_hp_2', 'r13_to_hp_0', 'r13_to_hp_1']],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N_runner_moved', 'N_runner_moved_SBX', 'N_runner_moved_XB', 'runner_runs_SB2', 'runner_runs_SB3', 'runner_runs_SBX', 'runner_runs_XB', 'runner_runs_XB_freeze', 'runner_runs_XB_snipe', 'runner_runs_XB_swipe', 'runner_runs_tot', 'simple_stolen_on_running_act_SB2', 'simple_stolen_on_running_act_SB3', 'bk', 'catcher_name', 'cs', 'entity_id', 'fb', 'fielder_name', 'game_date', 'n_bk', 'n_cs', 'n_fb', 'n_init', 'n_minus', 'n_pk', 'n_plus', 'n_sb', 'net_act_minus', 'net_act_plus', 'pitcher_name', 'pk', 'r_primary_lead', 'r_primary_lead_sbx', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'r_secondary_lead', 'r_secondary_lead_sbx', 'r_sprint_speed_top50percent', 'rate_sbx', 'runner_moved_cd', 'runner_name', 'runs_stolen_on_running_act', 'sb', 'sba', 'simple_stolen_on_running_act', 'target_base', 'runner_runs', 'fielder_runs', 'runner_runs_swipe', 'runner_runs_snipe', 'runner_runs_freeze', 'fielder_runs_swipe', 'fielder_runs_snipe', 'fielder_runs_freeze', 'n_opp_xb', 'rate_att_xb', 'est_rate_att_generic_runner', 'est_rate_att_generic_fielder', 'rate_att_xb_diff_runner', 'rate_att_xb_diff_fielder', 'n_safe', 'rate_safe', 'rate_safe_per_attempt']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBatTrackingDefaultParams = TypedDict('MlbStatcastBatTrackingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'bat_contact_code', 'api_pitch_type_group03', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2']]],
    'sort': NotRequired[Literal['avg_batter_x_position', 'avg_batter_y_position', 'avg_intercept_x_vs_batter', 'avg_intercept_y_vs_batter', 'avg_foot_sep0', 'avg_foot_angle0', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'attack_angle', 'avg_plane_vertical_angle', 'avg_sweetspot_speed_mph', 'avg_sweetspot_speed_mph_qualified', 'avg_is_sweetspot_speed_high', 'avg_is_sweetspot_speed_high_qualified', 'squared_up', 'squared_up_qualified', 'squared_up_per_bat_contact', 'squared_up_per_swing', 'squared_up_with_speed', 'squared_up_with_speed_qualified', 'squared_up_with_speed_per_bat_contact', 'squared_up_with_speed_per_swing', 'swing_length_qualified', 'swords', 'swings_qualified', 'percent_qualified', 'hit_into_play_qualified', 'bat_contact', 'bat_contact_qualified', 'count', 'delta_run_exp', 'hit_into_play_per_swing', 'pitcher_delta_run_exp', 'strikes_swinging_qualified', 'sweetspot_speed_high_qualified', 'strike_swinging_per_swing', 'id', 'name', 'batter_name', 'b_name_display_first_last', 'savant_batter_id', 'team_id', 'team_name', 'side', 'n_sides', 'n_teams', 'bat_side_formatted']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBatTrackingTextResponseParams = TypedDict('MlbStatcastBatTrackingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'bat_contact_code', 'api_pitch_type_group03', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2']]],
    'sort': NotRequired[Literal['avg_batter_x_position', 'avg_batter_y_position', 'avg_intercept_x_vs_batter', 'avg_intercept_y_vs_batter', 'avg_foot_sep0', 'avg_foot_angle0', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'attack_angle', 'avg_plane_vertical_angle', 'avg_sweetspot_speed_mph', 'avg_sweetspot_speed_mph_qualified', 'avg_is_sweetspot_speed_high', 'avg_is_sweetspot_speed_high_qualified', 'squared_up', 'squared_up_qualified', 'squared_up_per_bat_contact', 'squared_up_per_swing', 'squared_up_with_speed', 'squared_up_with_speed_qualified', 'squared_up_with_speed_per_bat_contact', 'squared_up_with_speed_per_swing', 'swing_length_qualified', 'swords', 'swings_qualified', 'percent_qualified', 'hit_into_play_qualified', 'bat_contact', 'bat_contact_qualified', 'count', 'delta_run_exp', 'hit_into_play_per_swing', 'pitcher_delta_run_exp', 'strikes_swinging_qualified', 'sweetspot_speed_high_qualified', 'strike_swinging_per_swing', 'id', 'name', 'batter_name', 'b_name_display_first_last', 'savant_batter_id', 'team_id', 'team_name', 'side', 'n_sides', 'n_teams', 'bat_side_formatted']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBatTrackingStreamParams = TypedDict('MlbStatcastBatTrackingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'bat_contact_code', 'api_pitch_type_group03', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2']]],
    'sort': NotRequired[Literal['avg_batter_x_position', 'avg_batter_y_position', 'avg_intercept_x_vs_batter', 'avg_intercept_y_vs_batter', 'avg_foot_sep0', 'avg_foot_angle0', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'attack_angle', 'avg_plane_vertical_angle', 'avg_sweetspot_speed_mph', 'avg_sweetspot_speed_mph_qualified', 'avg_is_sweetspot_speed_high', 'avg_is_sweetspot_speed_high_qualified', 'squared_up', 'squared_up_qualified', 'squared_up_per_bat_contact', 'squared_up_per_swing', 'squared_up_with_speed', 'squared_up_with_speed_qualified', 'squared_up_with_speed_per_bat_contact', 'squared_up_with_speed_per_swing', 'swing_length_qualified', 'swords', 'swings_qualified', 'percent_qualified', 'hit_into_play_qualified', 'bat_contact', 'bat_contact_qualified', 'count', 'delta_run_exp', 'hit_into_play_per_swing', 'pitcher_delta_run_exp', 'strikes_swinging_qualified', 'sweetspot_speed_high_qualified', 'strike_swinging_per_swing', 'id', 'name', 'batter_name', 'b_name_display_first_last', 'savant_batter_id', 'team_id', 'team_name', 'side', 'n_sides', 'n_teams', 'bat_side_formatted']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBattedBallDefaultParams = TypedDict('MlbStatcastBattedBallDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'api_pitch_type_group03', 'bat_side', 'pitch_hand']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'include_league_average': NotRequired[bool],
    'sort': NotRequired[Literal['name', 'team_name', 'num_bbe', 'gb_rate', 'air_rate', 'fb_rate', 'ld_rate', 'pu_rate', 'pull_rate', 'straight_rate', 'oppo_rate', 'pull_gb_rate', 'straight_gb_rate', 'oppo_gb_rate', 'pull_air_rate', 'straight_air_rate', 'oppo_air_rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBattedBallTextResponseParams = TypedDict('MlbStatcastBattedBallTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'api_pitch_type_group03', 'bat_side', 'pitch_hand']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'include_league_average': NotRequired[bool],
    'sort': NotRequired[Literal['name', 'team_name', 'num_bbe', 'gb_rate', 'air_rate', 'fb_rate', 'ld_rate', 'pu_rate', 'pull_rate', 'straight_rate', 'oppo_rate', 'pull_gb_rate', 'straight_gb_rate', 'oppo_gb_rate', 'pull_air_rate', 'straight_air_rate', 'oppo_air_rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBattedBallStreamParams = TypedDict('MlbStatcastBattedBallStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_game_date_month_text', 'game_type', 'api_pitch_type_group03', 'bat_side', 'pitch_hand']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'include_league_average': NotRequired[bool],
    'sort': NotRequired[Literal['name', 'team_name', 'num_bbe', 'gb_rate', 'air_rate', 'fb_rate', 'ld_rate', 'pu_rate', 'pull_rate', 'straight_rate', 'oppo_rate', 'pull_gb_rate', 'straight_gb_rate', 'oppo_gb_rate', 'pull_air_rate', 'straight_air_rate', 'oppo_air_rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBirthdayIndexDefaultParams = TypedDict('MlbStatcastBirthdayIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'min_games': NotRequired[Literal['1', '2', '3', '5', '8', '10']],
    'date': NotRequired[str],
    'show_inactives': NotRequired[bool],
    'sort': NotRequired[Literal['player_name', 'is_player_active', 'birth_day_noyear_sort_hidden', 'age', 'daysUntil', 'birthday_index', 'birthday_games', 'birthday_pa', 'birthday_hits', 'birthday_hit_1b', 'birthday_hit_2b', 'birthday_hit_3b', 'birthday_hit_hr', 'birthday_strikeout', 'birthday_k_percent', 'birthday_walk', 'birthday_bb_percent', 'birthday_BA', 'non_birthday_BA', 'birthday_BA_diff', 'birthday_OPS', 'non_birthday_OPS', 'birthday_OPS_diff', 'birthday_wOBA', 'non_birthday_wOBA', 'birthday_wOBA_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBirthdayIndexTextResponseParams = TypedDict('MlbStatcastBirthdayIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'min_games': NotRequired[Literal['1', '2', '3', '5', '8', '10']],
    'date': NotRequired[str],
    'show_inactives': NotRequired[bool],
    'sort': NotRequired[Literal['player_name', 'is_player_active', 'birth_day_noyear_sort_hidden', 'age', 'daysUntil', 'birthday_index', 'birthday_games', 'birthday_pa', 'birthday_hits', 'birthday_hit_1b', 'birthday_hit_2b', 'birthday_hit_3b', 'birthday_hit_hr', 'birthday_strikeout', 'birthday_k_percent', 'birthday_walk', 'birthday_bb_percent', 'birthday_BA', 'non_birthday_BA', 'birthday_BA_diff', 'birthday_OPS', 'non_birthday_OPS', 'birthday_OPS_diff', 'birthday_wOBA', 'non_birthday_wOBA', 'birthday_wOBA_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastBirthdayIndexStreamParams = TypedDict('MlbStatcastBirthdayIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'min_games': NotRequired[Literal['1', '2', '3', '5', '8', '10']],
    'date': NotRequired[str],
    'show_inactives': NotRequired[bool],
    'sort': NotRequired[Literal['player_name', 'is_player_active', 'birth_day_noyear_sort_hidden', 'age', 'daysUntil', 'birthday_index', 'birthday_games', 'birthday_pa', 'birthday_hits', 'birthday_hit_1b', 'birthday_hit_2b', 'birthday_hit_3b', 'birthday_hit_hr', 'birthday_strikeout', 'birthday_k_percent', 'birthday_walk', 'birthday_bb_percent', 'birthday_BA', 'non_birthday_BA', 'birthday_BA_diff', 'birthday_OPS', 'non_birthday_OPS', 'birthday_OPS_diff', 'birthday_wOBA', 'non_birthday_wOBA', 'birthday_wOBA_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingDefaultParams = TypedDict('MlbStatcastCatcherBlockingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'min': NotRequired[Literal['q', '1', '50', '100', '250', '500', '1000', '2000', '3000', '4000', '5000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N', 'catcher_runs', 'diff_runner_pbwp', 'N_runner_pbwp', 'x_runner_pbwp', 'diff_rate_runner_pbwp', 'freq_pbwp_1_easy', 'freq_pbwp_2_medium', 'freq_pbwp_3_tough', 'diff_runner_pbwp_1_easy', 'diff_runner_pbwp_2_medium', 'diff_runner_pbwp_3_tough']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingTextResponseParams = TypedDict('MlbStatcastCatcherBlockingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'min': NotRequired[Literal['q', '1', '50', '100', '250', '500', '1000', '2000', '3000', '4000', '5000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N', 'catcher_runs', 'diff_runner_pbwp', 'N_runner_pbwp', 'x_runner_pbwp', 'diff_rate_runner_pbwp', 'freq_pbwp_1_easy', 'freq_pbwp_2_medium', 'freq_pbwp_3_tough', 'diff_runner_pbwp_1_easy', 'diff_runner_pbwp_2_medium', 'diff_runner_pbwp_3_tough']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingStreamParams = TypedDict('MlbStatcastCatcherBlockingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'min': NotRequired[Literal['q', '1', '50', '100', '250', '500', '1000', '2000', '3000', '4000', '5000']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'N', 'catcher_runs', 'diff_runner_pbwp', 'N_runner_pbwp', 'x_runner_pbwp', 'diff_rate_runner_pbwp', 'freq_pbwp_1_easy', 'freq_pbwp_2_medium', 'freq_pbwp_3_tough', 'diff_runner_pbwp_1_easy', 'diff_runner_pbwp_2_medium', 'diff_runner_pbwp_3_tough']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingDetailsDefaultParams = TypedDict('MlbStatcastCatcherBlockingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingDetailsTextResponseParams = TypedDict('MlbStatcastCatcherBlockingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherBlockingDetailsStreamParams = TypedDict('MlbStatcastCatcherBlockingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Cat', 'Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[str],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingDefaultParams = TypedDict('MlbStatcastCatcherFramingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'sort': NotRequired[Literal['name', 'team_name', 'pitches', 'pitches_shadow', 'rv_tot', 'pct_tot', 'pitches_shadow_top', 'rv_shadow_top', 'pct_shadow_top', 'pitches_shadow_bot', 'rv_shadow_bot', 'pct_shadow_bot', 'pitches_11', 'rv_11', 'pct_11', 'pitches_12', 'rv_12', 'pct_12', 'pitches_13', 'rv_13', 'pct_13', 'pitches_14', 'rv_14', 'pct_14', 'pitches_16', 'rv_16', 'pct_16', 'pitches_17', 'rv_17', 'pct_17', 'pitches_18', 'rv_18', 'pct_18', 'pitches_19', 'rv_19', 'pct_19', 'pitches_heart', 'rv_heart', 'pct_heart', 'pitches_chwa', 'rv_chwa', 'pct_chwa', 'pitches_bin_minus10', 'pitches_bin_minus9', 'pitches_bin_minus8', 'pitches_bin_minus7', 'pitches_bin_minus6', 'pitches_bin_minus5', 'pitches_bin_minus4', 'pitches_bin_minus3', 'pitches_bin_minus2', 'pitches_bin_minus1', 'pitches_bin_0', 'pitches_bin_1', 'pitches_bin_2', 'pitches_bin_3', 'pitches_bin_4', 'pitches_bin_5', 'pitches_bin_6', 'pitches_bin_7', 'pitches_bin_8', 'pitches_bin_9', 'pct_bin_minus10', 'pct_bin_minus9', 'pct_bin_minus8', 'pct_bin_minus7', 'pct_bin_minus6', 'pct_bin_minus5', 'pct_bin_minus4', 'pct_bin_minus3', 'pct_bin_minus2', 'pct_bin_minus1', 'pct_bin_0', 'pct_bin_1', 'pct_bin_2', 'pct_bin_3', 'pct_bin_4', 'pct_bin_5', 'pct_bin_6', 'pct_bin_7', 'pct_bin_8', 'pct_bin_9']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingTextResponseParams = TypedDict('MlbStatcastCatcherFramingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'sort': NotRequired[Literal['name', 'team_name', 'pitches', 'pitches_shadow', 'rv_tot', 'pct_tot', 'pitches_shadow_top', 'rv_shadow_top', 'pct_shadow_top', 'pitches_shadow_bot', 'rv_shadow_bot', 'pct_shadow_bot', 'pitches_11', 'rv_11', 'pct_11', 'pitches_12', 'rv_12', 'pct_12', 'pitches_13', 'rv_13', 'pct_13', 'pitches_14', 'rv_14', 'pct_14', 'pitches_16', 'rv_16', 'pct_16', 'pitches_17', 'rv_17', 'pct_17', 'pitches_18', 'rv_18', 'pct_18', 'pitches_19', 'rv_19', 'pct_19', 'pitches_heart', 'rv_heart', 'pct_heart', 'pitches_chwa', 'rv_chwa', 'pct_chwa', 'pitches_bin_minus10', 'pitches_bin_minus9', 'pitches_bin_minus8', 'pitches_bin_minus7', 'pitches_bin_minus6', 'pitches_bin_minus5', 'pitches_bin_minus4', 'pitches_bin_minus3', 'pitches_bin_minus2', 'pitches_bin_minus1', 'pitches_bin_0', 'pitches_bin_1', 'pitches_bin_2', 'pitches_bin_3', 'pitches_bin_4', 'pitches_bin_5', 'pitches_bin_6', 'pitches_bin_7', 'pitches_bin_8', 'pitches_bin_9', 'pct_bin_minus10', 'pct_bin_minus9', 'pct_bin_minus8', 'pct_bin_minus7', 'pct_bin_minus6', 'pct_bin_minus5', 'pct_bin_minus4', 'pct_bin_minus3', 'pct_bin_minus2', 'pct_bin_minus1', 'pct_bin_0', 'pct_bin_1', 'pct_bin_2', 'pct_bin_3', 'pct_bin_4', 'pct_bin_5', 'pct_bin_6', 'pct_bin_7', 'pct_bin_8', 'pct_bin_9']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingStreamParams = TypedDict('MlbStatcastCatcherFramingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'sort': NotRequired[Literal['name', 'team_name', 'pitches', 'pitches_shadow', 'rv_tot', 'pct_tot', 'pitches_shadow_top', 'rv_shadow_top', 'pct_shadow_top', 'pitches_shadow_bot', 'rv_shadow_bot', 'pct_shadow_bot', 'pitches_11', 'rv_11', 'pct_11', 'pitches_12', 'rv_12', 'pct_12', 'pitches_13', 'rv_13', 'pct_13', 'pitches_14', 'rv_14', 'pct_14', 'pitches_16', 'rv_16', 'pct_16', 'pitches_17', 'rv_17', 'pct_17', 'pitches_18', 'rv_18', 'pct_18', 'pitches_19', 'rv_19', 'pct_19', 'pitches_heart', 'rv_heart', 'pct_heart', 'pitches_chwa', 'rv_chwa', 'pct_chwa', 'pitches_bin_minus10', 'pitches_bin_minus9', 'pitches_bin_minus8', 'pitches_bin_minus7', 'pitches_bin_minus6', 'pitches_bin_minus5', 'pitches_bin_minus4', 'pitches_bin_minus3', 'pitches_bin_minus2', 'pitches_bin_minus1', 'pitches_bin_0', 'pitches_bin_1', 'pitches_bin_2', 'pitches_bin_3', 'pitches_bin_4', 'pitches_bin_5', 'pitches_bin_6', 'pitches_bin_7', 'pitches_bin_8', 'pitches_bin_9', 'pct_bin_minus10', 'pct_bin_minus9', 'pct_bin_minus8', 'pct_bin_minus7', 'pct_bin_minus6', 'pct_bin_minus5', 'pct_bin_minus4', 'pct_bin_minus3', 'pct_bin_minus2', 'pct_bin_minus1', 'pct_bin_0', 'pct_bin_1', 'pct_bin_2', 'pct_bin_3', 'pct_bin_4', 'pct_bin_5', 'pct_bin_6', 'pct_bin_7', 'pct_bin_8', 'pct_bin_9']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingDetailsDefaultParams = TypedDict('MlbStatcastCatcherFramingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingDetailsTextResponseParams = TypedDict('MlbStatcastCatcherFramingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherFramingDetailsStreamParams = TypedDict('MlbStatcastCatcherFramingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1250', '1500']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '1250', '1500']],
    'season_start': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_type': NotRequired[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']],
    'ball_strike': NotRequired[Literal['in', 'out']],
    'call': NotRequired[Literal['original', 'final']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherPopTimeDefaultParams = TypedDict('MlbStatcastCatcherPopTimeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'min2b': NotRequired[Literal['1', '5', '10', '15', '20']],
    'min3b': NotRequired[Literal['0', '1', '5', '10', '15', '20']],
    'sort': NotRequired[Literal['catcher', 'team', 'age', 'arm', 'exchange', '2b_attempts', '2b_all', '2b_caught_stealing', '2b_stolen_bases', '3b_attempts', '3b_all', '3b_caught_stealing', '3b_stolen_bases']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherPopTimeTextResponseParams = TypedDict('MlbStatcastCatcherPopTimeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'min2b': NotRequired[Literal['1', '5', '10', '15', '20']],
    'min3b': NotRequired[Literal['0', '1', '5', '10', '15', '20']],
    'sort': NotRequired[Literal['catcher', 'team', 'age', 'arm', 'exchange', '2b_attempts', '2b_all', '2b_caught_stealing', '2b_stolen_bases', '3b_attempts', '3b_all', '3b_caught_stealing', '3b_stolen_bases']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherPopTimeStreamParams = TypedDict('MlbStatcastCatcherPopTimeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'min2b': NotRequired[Literal['1', '5', '10', '15', '20']],
    'min3b': NotRequired[Literal['0', '1', '5', '10', '15', '20']],
    'sort': NotRequired[Literal['catcher', 'team', 'age', 'arm', 'exchange', '2b_attempts', '2b_all', '2b_caught_stealing', '2b_stolen_bases', '3b_attempts', '3b_all', '3b_caught_stealing', '3b_stolen_bases']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherStanceDefaultParams = TypedDict('MlbStatcastCatcherStanceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'season_start': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'knee_code': NotRequired[Literal['9999', '4', '1', '2', '3']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'group_by': NotRequired[list[Literal['none', 'year', 'api_game_date_month_text', 'game_type', 'knee_code_overview', 'pitch_hand', 'bat_side', 'api_pitch_type_group03', 'knee_code']]],
    'sort': NotRequired[Literal['name', 'id', 'team_id', 'team_name', 'year', 'pitches', 'skeletal_pitches', 'n_both_down', 'n_both_up', 'n_inside_down', 'n_l_down', 'n_leg_extended', 'n_one_down', 'n_outside_down', 'n_r_down', 'n_teams', 'pct_both_down', 'pct_both_up', 'pct_inside_down', 'pct_l_down', 'pct_leg_extended', 'pct_one_down', 'pct_outside_down', 'pct_r_down', 'one_knee_blocking', 'one_knee_blocking_162', 'one_knee_csaa', 'one_knee_csp', 'one_knee_framing', 'one_knee_framing_162', 'one_knee_pbwp', 'one_knee_pitching', 'one_knee_pitching_162', 'one_knee_ron_num', 'one_knee_ron_pbwp', 'one_knee_sba_csaa', 'one_knee_sba_num', 'one_knee_shadow_cs', 'one_knee_shadow_num', 'one_knee_throwing', 'one_knee_throwing_162', 'other_blocking', 'other_blocking_162', 'other_csaa', 'other_csp', 'other_framing', 'other_framing_162', 'other_pbwp', 'other_pitching', 'other_pitching_162', 'other_ron_num', 'other_ron_pbwp', 'other_sba_csaa', 'other_sba_num', 'other_shadow_cs', 'other_shadow_num', 'other_throwing', 'other_throwing_162', 'total_blocking', 'total_framing', 'total_frv', 'total_throwing', 'total_untracked']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherStanceTextResponseParams = TypedDict('MlbStatcastCatcherStanceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'season_start': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'knee_code': NotRequired[Literal['9999', '4', '1', '2', '3']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'group_by': NotRequired[list[Literal['none', 'year', 'api_game_date_month_text', 'game_type', 'knee_code_overview', 'pitch_hand', 'bat_side', 'api_pitch_type_group03', 'knee_code']]],
    'sort': NotRequired[Literal['name', 'id', 'team_id', 'team_name', 'year', 'pitches', 'skeletal_pitches', 'n_both_down', 'n_both_up', 'n_inside_down', 'n_l_down', 'n_leg_extended', 'n_one_down', 'n_outside_down', 'n_r_down', 'n_teams', 'pct_both_down', 'pct_both_up', 'pct_inside_down', 'pct_l_down', 'pct_leg_extended', 'pct_one_down', 'pct_outside_down', 'pct_r_down', 'one_knee_blocking', 'one_knee_blocking_162', 'one_knee_csaa', 'one_knee_csp', 'one_knee_framing', 'one_knee_framing_162', 'one_knee_pbwp', 'one_knee_pitching', 'one_knee_pitching_162', 'one_knee_ron_num', 'one_knee_ron_pbwp', 'one_knee_sba_csaa', 'one_knee_sba_num', 'one_knee_shadow_cs', 'one_knee_shadow_num', 'one_knee_throwing', 'one_knee_throwing_162', 'other_blocking', 'other_blocking_162', 'other_csaa', 'other_csp', 'other_framing', 'other_framing_162', 'other_pbwp', 'other_pitching', 'other_pitching_162', 'other_ron_num', 'other_ron_pbwp', 'other_sba_csaa', 'other_sba_num', 'other_shadow_cs', 'other_shadow_num', 'other_throwing', 'other_throwing_162', 'total_blocking', 'total_framing', 'total_frv', 'total_throwing', 'total_untracked']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherStanceStreamParams = TypedDict('MlbStatcastCatcherStanceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['catcher', 'catching-team', 'batter', 'batting-team', 'pitcher', 'league']],
    'season_start': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Playoff', 'Regular']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'min_results': NotRequired[Literal['1', '25', '50', '100', '250', '500', '750', '1000', '2500', '5000', '7500', '10000', '15000', '20000']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'knee_code': NotRequired[Literal['9999', '4', '1', '2', '3']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'group_by': NotRequired[list[Literal['none', 'year', 'api_game_date_month_text', 'game_type', 'knee_code_overview', 'pitch_hand', 'bat_side', 'api_pitch_type_group03', 'knee_code']]],
    'sort': NotRequired[Literal['name', 'id', 'team_id', 'team_name', 'year', 'pitches', 'skeletal_pitches', 'n_both_down', 'n_both_up', 'n_inside_down', 'n_l_down', 'n_leg_extended', 'n_one_down', 'n_outside_down', 'n_r_down', 'n_teams', 'pct_both_down', 'pct_both_up', 'pct_inside_down', 'pct_l_down', 'pct_leg_extended', 'pct_one_down', 'pct_outside_down', 'pct_r_down', 'one_knee_blocking', 'one_knee_blocking_162', 'one_knee_csaa', 'one_knee_csp', 'one_knee_framing', 'one_knee_framing_162', 'one_knee_pbwp', 'one_knee_pitching', 'one_knee_pitching_162', 'one_knee_ron_num', 'one_knee_ron_pbwp', 'one_knee_sba_csaa', 'one_knee_sba_num', 'one_knee_shadow_cs', 'one_knee_shadow_num', 'one_knee_throwing', 'one_knee_throwing_162', 'other_blocking', 'other_blocking_162', 'other_csaa', 'other_csp', 'other_framing', 'other_framing_162', 'other_pbwp', 'other_pitching', 'other_pitching_162', 'other_ron_num', 'other_ron_pbwp', 'other_sba_csaa', 'other_sba_num', 'other_shadow_cs', 'other_shadow_num', 'other_throwing', 'other_throwing_162', 'total_blocking', 'total_framing', 'total_frv', 'total_throwing', 'total_untracked']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingDefaultParams = TypedDict('MlbStatcastCatcherThrowingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Cat', 'Pitching Team', 'League']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'n', 'cs_raa', 'n_cs_aa', 'n_cs', 'rate_cs', 'n_xcs', 'rate_xcs', 'rate_cs_aa', 'seasonal_sprint_speed', 'distance_to_target', 'pop_time', 'exchange_time', 'arm_strength', 'n_xcs_with_flight_over_xcs', 'n_xcs_with_exchange_over_xcs', 'n_xcs_with_accuracy_over_xcs', 'n_xcs_with_ground_other_over_xcs', 'n_xcs_with_onfly_other_over_xcs', 'n_xcs_with_untracked_other_over_xcs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingTextResponseParams = TypedDict('MlbStatcastCatcherThrowingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Cat', 'Pitching Team', 'League']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'n', 'cs_raa', 'n_cs_aa', 'n_cs', 'rate_cs', 'n_xcs', 'rate_xcs', 'rate_cs_aa', 'seasonal_sprint_speed', 'distance_to_target', 'pop_time', 'exchange_time', 'arm_strength', 'n_xcs_with_flight_over_xcs', 'n_xcs_with_exchange_over_xcs', 'n_xcs_with_accuracy_over_xcs', 'n_xcs_with_ground_other_over_xcs', 'n_xcs_with_onfly_other_over_xcs', 'n_xcs_with_untracked_other_over_xcs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingStreamParams = TypedDict('MlbStatcastCatcherThrowingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Cat', 'Pitching Team', 'League']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'n', 'cs_raa', 'n_cs_aa', 'n_cs', 'rate_cs', 'n_xcs', 'rate_xcs', 'rate_cs_aa', 'seasonal_sprint_speed', 'distance_to_target', 'pop_time', 'exchange_time', 'arm_strength', 'n_xcs_with_flight_over_xcs', 'n_xcs_with_exchange_over_xcs', 'n_xcs_with_accuracy_over_xcs', 'n_xcs_with_ground_other_over_xcs', 'n_xcs_with_onfly_other_over_xcs', 'n_xcs_with_untracked_other_over_xcs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingDetailsDefaultParams = TypedDict('MlbStatcastCatcherThrowingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[int],
    'year': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingDetailsTextResponseParams = TypedDict('MlbStatcastCatcherThrowingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[int],
    'year': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastCatcherThrowingDetailsStreamParams = TypedDict('MlbStatcastCatcherThrowingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[int],
    'year': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'minimum': NotRequired[Literal['q', '1', '5', '10', '20', '30', '40', '50', '75', '100']],
    'target_base': NotRequired[Literal['2B', '3B', 'All']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastExpectedDefaultParams = TypedDict('MlbStatcastExpectedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'filter_type': NotRequired[Literal['bip', 'pa']],
    'minimum': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'entity_team_name', 'pa', 'bip', 'ba', 'est_ba', 'ba_minus_est_ba_diff', 'slg', 'est_slg', 'slg_minus_est_slg_diff', 'woba', 'est_woba', 'woba_minus_est_woba_diff', 'wobacon', 'est_wobacon', 'wobacon_minus_est_wobacon_diff', 'exit_velocity_avg', 'hard_hit_percent', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastExpectedTextResponseParams = TypedDict('MlbStatcastExpectedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'filter_type': NotRequired[Literal['bip', 'pa']],
    'minimum': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'entity_team_name', 'pa', 'bip', 'ba', 'est_ba', 'ba_minus_est_ba_diff', 'slg', 'est_slg', 'slg_minus_est_slg_diff', 'woba', 'est_woba', 'woba_minus_est_woba_diff', 'wobacon', 'est_wobacon', 'wobacon_minus_est_wobacon_diff', 'exit_velocity_avg', 'hard_hit_percent', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastExpectedStreamParams = TypedDict('MlbStatcastExpectedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'filter_type': NotRequired[Literal['bip', 'pa']],
    'minimum': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'entity_team_name', 'pa', 'bip', 'ba', 'est_ba', 'ba_minus_est_ba_diff', 'slg', 'est_slg', 'slg_minus_est_slg_diff', 'woba', 'est_woba', 'woba_minus_est_woba_diff', 'wobacon', 'est_wobacon', 'wobacon_minus_est_wobacon_diff', 'exit_velocity_avg', 'hard_hit_percent', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFieldingRunValueDefaultParams = TypedDict('MlbStatcastFieldingRunValueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['fielder', 'fielding-team', 'batter', 'batting-team', 'pitcher']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Regular', 'Playoff']],
    'minimum': NotRequired[Literal['q', '0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'minimum_split': NotRequired[Literal['0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'position': NotRequired[Literal['0', '11', '12', '111', '112', '121', '13', '2', '3', '4', '5', '6', '7', '8', '9']],
    'team_id': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'position', 'game_type']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'total_runs', 'inf_of_runs', 'range_runs', 'arm_runs', 'dp_runs', 'fielding_runs_prevented_on_rec1b', 'catching_runs', 'framing_runs', 'throwing_runs', 'blocking_runs', 'outs_total', 'outs_2', 'outs_3', 'outs_4', 'outs_5', 'outs_6', 'outs_7', 'outs_8', 'outs_9', 'tot_pa', 'year', 'api_game_date_month_mm', 'api_game_date_month_text', 'pos_id', 'game_type']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFieldingRunValueTextResponseParams = TypedDict('MlbStatcastFieldingRunValueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['fielder', 'fielding-team', 'batter', 'batting-team', 'pitcher']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Regular', 'Playoff']],
    'minimum': NotRequired[Literal['q', '0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'minimum_split': NotRequired[Literal['0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'position': NotRequired[Literal['0', '11', '12', '111', '112', '121', '13', '2', '3', '4', '5', '6', '7', '8', '9']],
    'team_id': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'position', 'game_type']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'total_runs', 'inf_of_runs', 'range_runs', 'arm_runs', 'dp_runs', 'fielding_runs_prevented_on_rec1b', 'catching_runs', 'framing_runs', 'throwing_runs', 'blocking_runs', 'outs_total', 'outs_2', 'outs_3', 'outs_4', 'outs_5', 'outs_6', 'outs_7', 'outs_8', 'outs_9', 'tot_pa', 'year', 'api_game_date_month_mm', 'api_game_date_month_text', 'pos_id', 'game_type']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFieldingRunValueStreamParams = TypedDict('MlbStatcastFieldingRunValueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['fielder', 'fielding-team', 'batter', 'batting-team', 'pitcher']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Regular', 'Playoff']],
    'minimum': NotRequired[Literal['q', '0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'minimum_split': NotRequired[Literal['0.1', '1', '10', '25', '50', '100', '200', '500', '750', '1000', '2500', '5000']],
    'position': NotRequired[Literal['0', '11', '12', '111', '112', '121', '13', '2', '3', '4', '5', '6', '7', '8', '9']],
    'team_id': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'group_by': NotRequired[list[Literal['year', 'api_game_date_month_text', 'position', 'game_type']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'sort': NotRequired[Literal['name', 'team_name', 'total_runs', 'inf_of_runs', 'range_runs', 'arm_runs', 'dp_runs', 'fielding_runs_prevented_on_rec1b', 'catching_runs', 'framing_runs', 'throwing_runs', 'blocking_runs', 'outs_total', 'outs_2', 'outs_3', 'outs_4', 'outs_5', 'outs_6', 'outs_7', 'outs_8', 'outs_9', 'tot_pa', 'year', 'api_game_date_month_mm', 'api_game_date_month_text', 'pos_id', 'game_type']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingDefaultParams = TypedDict('MlbStatcastFirstBaseReceivingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'splitYear': NotRequired[Literal['0', '1']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'sortColumn': NotRequired[Literal['entity_name', 'total_oaa', 'oaa_on_target', 'oaa_bounce', 'oaa_scoop', 'oaa_low', 'oaa_high', 'oaa_wide', 'n_on_target', 'n_bounce', 'n_scoop', 'n_low', 'n_high', 'n_wide', 'outs_on_target', 'outs_bounce', 'outs_scoop', 'outs_low', 'outs_high', 'outs_wide', 'n_outs', 'n_plays', 'avg_expected_rate_out']],
    'sortDirection': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingTextResponseParams = TypedDict('MlbStatcastFirstBaseReceivingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'splitYear': NotRequired[Literal['0', '1']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'sortColumn': NotRequired[Literal['entity_name', 'total_oaa', 'oaa_on_target', 'oaa_bounce', 'oaa_scoop', 'oaa_low', 'oaa_high', 'oaa_wide', 'n_on_target', 'n_bounce', 'n_scoop', 'n_low', 'n_high', 'n_wide', 'outs_on_target', 'outs_bounce', 'outs_scoop', 'outs_low', 'outs_high', 'outs_wide', 'n_outs', 'n_plays', 'avg_expected_rate_out']],
    'sortDirection': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingStreamParams = TypedDict('MlbStatcastFirstBaseReceivingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'splitYear': NotRequired[Literal['0', '1']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'sortColumn': NotRequired[Literal['entity_name', 'total_oaa', 'oaa_on_target', 'oaa_bounce', 'oaa_scoop', 'oaa_low', 'oaa_high', 'oaa_wide', 'n_on_target', 'n_bounce', 'n_scoop', 'n_low', 'n_high', 'n_wide', 'outs_on_target', 'outs_bounce', 'outs_scoop', 'outs_low', 'outs_high', 'outs_wide', 'n_outs', 'n_plays', 'avg_expected_rate_out']],
    'sortDirection': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingDetailsDefaultParams = TypedDict('MlbStatcastFirstBaseReceivingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[int],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'splitYear': NotRequired[Literal['0', '1']],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingDetailsTextResponseParams = TypedDict('MlbStatcastFirstBaseReceivingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[int],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'splitYear': NotRequired[Literal['0', '1']],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastFirstBaseReceivingDetailsStreamParams = TypedDict('MlbStatcastFirstBaseReceivingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[int],
    'type': NotRequired[Literal['fielder_3', 'throw_fielder_id', 'pitching-team', 'batting-team', 'league']],
    'season[]': NotRequired[list[Literal['2021', '2022', '2023', '2024', '2025', '2026']]],
    'gameType[]': NotRequired[list[Literal['R', 'F', 'D', 'L', 'W']]],
    'min': NotRequired[Literal['q', '1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'minSplit': NotRequired[Literal['1', '5', '10', '25', '50', '75', '100', '200', '300', '400', '500', '750', '1000']],
    'split[]': NotRequired[list[Literal['throw_height_code', 'throw_location_code_full', 'runners_on_cd']]],
    'splitYear': NotRequired[Literal['0', '1']],
    'team[]': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '111', '113', '115', '118', '116', '142', '145', '147']]],
    'dateStart': NotRequired[str],
    'dateEnd': NotRequired[str],
    'fielder_3_hand': NotRequired[Literal['L', 'R']],
    'min_height_in_inches': NotRequired[Literal['70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80']],
    'is_hit_into_play_field_out': NotRequired[Literal['0', '1']],
    'runners_on_cd[]': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7']]],
    'throw_pos_id[]': NotRequired[list[Literal['4', '5', '6']]],
    'throw_height_code[]': NotRequired[list[Literal['1_Low', '2_Mid', '3_High']]],
    'throw_location_code_full[]': NotRequired[list[Literal['A. On Target', 'B. Scoop', 'C. Bounce', 'D. Low', 'E. Wide', 'F. High']]],
    'bin_time_X10[]': NotRequired[list[Literal['-1', '0', '1', '2', '3', '4', '5']]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsDefaultParams = TypedDict('MlbStatcastHomeRunsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'min': NotRequired[Literal['0', '5', '10', '15', '20', '25']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'sort': NotRequired[Literal['player', 'team', 'year', 'cat', 'avg_hr_trot', 'doubters', 'mostly_gone', 'no_doubters', 'no_doubter_per', 'hr_total', 'xhr', 'xhr_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsTextResponseParams = TypedDict('MlbStatcastHomeRunsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'min': NotRequired[Literal['0', '5', '10', '15', '20', '25']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'sort': NotRequired[Literal['player', 'team', 'year', 'cat', 'avg_hr_trot', 'doubters', 'mostly_gone', 'no_doubters', 'no_doubter_per', 'hr_total', 'xhr', 'xhr_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsStreamParams = TypedDict('MlbStatcastHomeRunsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'min': NotRequired[Literal['0', '5', '10', '15', '20', '25']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'sort': NotRequired[Literal['player', 'team', 'year', 'cat', 'avg_hr_trot', 'doubters', 'mostly_gone', 'no_doubters', 'no_doubter_per', 'hr_total', 'xhr', 'xhr_diff']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsDetailsDefaultParams = TypedDict('MlbStatcastHomeRunsDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsDetailsTextResponseParams = TypedDict('MlbStatcastHomeRunsDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastHomeRunsDetailsStreamParams = TypedDict('MlbStatcastHomeRunsDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'cat': NotRequired[Literal['adj_xhr', 'xhr']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastDefaultParams = TypedDict('MlbStatcastDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'min_bbe': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'bip', 'launch_angle_avg', 'sweet_spot_percent', 'exit_velocity_max', 'exit_velocity_avg', 'avg_best_speed', 'exit_velocity_fbld', 'distance_max', 'distance_hr_avg', 'hard_hit_ct', 'hard_hit_percent', 'hard_hit_per_swing', 'barrel_ct', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastTextResponseParams = TypedDict('MlbStatcastTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'min_bbe': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'bip', 'launch_angle_avg', 'sweet_spot_percent', 'exit_velocity_max', 'exit_velocity_avg', 'avg_best_speed', 'exit_velocity_fbld', 'distance_max', 'distance_hr_avg', 'hard_hit_ct', 'hard_hit_percent', 'hard_hit_per_swing', 'barrel_ct', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastStreamParams = TypedDict('MlbStatcastStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'pitcher', 'batter-team', 'pitcher-team']],
    'year': NotRequired[int],
    'team_id': NotRequired[str],
    'position': NotRequired[Literal['C', '1B', '2B', 'SS', '3B', 'LF', 'CF', 'RF', 'DH']],
    'min_bbe': NotRequired[Literal['q', '1', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'sort': NotRequired[Literal['entity_name', 'bip', 'launch_angle_avg', 'sweet_spot_percent', 'exit_velocity_max', 'exit_velocity_avg', 'avg_best_speed', 'exit_velocity_fbld', 'distance_max', 'distance_hr_avg', 'hard_hit_ct', 'hard_hit_percent', 'hard_hit_per_swing', 'barrel_ct', 'barrels_per_bip', 'barrels_per_pa']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastOaaDefaultParams = TypedDict('MlbStatcastOaaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Fielder', 'Fielding_Team', 'Batter', 'Batting_Team', 'Pitcher']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[str],
    'range': NotRequired[Literal['year', '4', '5', '6', '7', '8', '9']],
    'minimum': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250']],
    'position': NotRequired[Literal['if', 'of', '3', '4', '5', '6', '7', '8', '9']],
    'roles': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'display_team_name', 'primary_pos_formatted', 'fielding_runs_prevented', 'outs_above_average', 'outs_above_average_infront', 'outs_above_average_lateral', 'outs_above_average_behind', 'actual_success_rate', 'adj_estimated_success_rate', 'diff_success_rate', 'n']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastOaaTextResponseParams = TypedDict('MlbStatcastOaaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Fielder', 'Fielding_Team', 'Batter', 'Batting_Team', 'Pitcher']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[str],
    'range': NotRequired[Literal['year', '4', '5', '6', '7', '8', '9']],
    'minimum': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250']],
    'position': NotRequired[Literal['if', 'of', '3', '4', '5', '6', '7', '8', '9']],
    'roles': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'display_team_name', 'primary_pos_formatted', 'fielding_runs_prevented', 'outs_above_average', 'outs_above_average_infront', 'outs_above_average_lateral', 'outs_above_average_behind', 'actual_success_rate', 'adj_estimated_success_rate', 'diff_success_rate', 'n']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastOaaStreamParams = TypedDict('MlbStatcastOaaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Fielder', 'Fielding_Team', 'Batter', 'Batting_Team', 'Pitcher']],
    'start_year': NotRequired[int],
    'end_year': NotRequired[int],
    'split': NotRequired[Literal['no', 'yes']],
    'team_id': NotRequired[str],
    'range': NotRequired[Literal['year', '4', '5', '6', '7', '8', '9']],
    'minimum': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250']],
    'position': NotRequired[Literal['if', 'of', '3', '4', '5', '6', '7', '8', '9']],
    'roles': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'display_team_name', 'primary_pos_formatted', 'fielding_runs_prevented', 'outs_above_average', 'outs_above_average_infront', 'outs_above_average_lateral', 'outs_above_average_behind', 'actual_success_rate', 'adj_estimated_success_rate', 'diff_success_rate', 'n']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastParkFactorsDefaultParams = TypedDict('MlbStatcastParkFactorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['year', 'venue', 'distance', 'distance-all', 'raw', 'dimensions']],
    'year': NotRequired[str],
    'bat_side': NotRequired[Literal['R', 'L']],
    'condition': NotRequired[Literal['All', 'Day', 'Night', 'Roof Closed', 'Open Air']],
    'rolling': NotRequired[Literal['1', '2', '3']],
    'stat': NotRequired[Literal['index_wOBA', 'index_wOBAcon', 'index_xwOBAcon', 'index_BACON', 'index_xBAcon', 'index_hardhit', 'index_runs', 'index_OBP', 'index_Hits', 'index_1B', 'index_2B', 'index_3B', 'index_HR', 'index_BB', 'index_SO']],
    'parks': NotRequired[Literal['mlb', 'all']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastParkFactorsTextResponseParams = TypedDict('MlbStatcastParkFactorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['year', 'venue', 'distance', 'distance-all', 'raw', 'dimensions']],
    'year': NotRequired[str],
    'bat_side': NotRequired[Literal['R', 'L']],
    'condition': NotRequired[Literal['All', 'Day', 'Night', 'Roof Closed', 'Open Air']],
    'rolling': NotRequired[Literal['1', '2', '3']],
    'stat': NotRequired[Literal['index_wOBA', 'index_wOBAcon', 'index_xwOBAcon', 'index_BACON', 'index_xBAcon', 'index_hardhit', 'index_runs', 'index_OBP', 'index_Hits', 'index_1B', 'index_2B', 'index_3B', 'index_HR', 'index_BB', 'index_SO']],
    'parks': NotRequired[Literal['mlb', 'all']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastParkFactorsStreamParams = TypedDict('MlbStatcastParkFactorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['year', 'venue', 'distance', 'distance-all', 'raw', 'dimensions']],
    'year': NotRequired[str],
    'bat_side': NotRequired[Literal['R', 'L']],
    'condition': NotRequired[Literal['All', 'Day', 'Night', 'Roof Closed', 'Open Air']],
    'rolling': NotRequired[Literal['1', '2', '3']],
    'stat': NotRequired[Literal['index_wOBA', 'index_wOBAcon', 'index_xwOBAcon', 'index_BACON', 'index_xBAcon', 'index_hardhit', 'index_runs', 'index_OBP', 'index_Hits', 'index_1B', 'index_2B', 'index_3B', 'index_HR', 'index_BB', 'index_SO']],
    'parks': NotRequired[Literal['mlb', 'all']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPercentileDefaultParams = TypedDict('MlbStatcastPercentileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'pctl': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPercentileTextResponseParams = TypedDict('MlbStatcastPercentileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'pctl': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPercentileStreamParams = TypedDict('MlbStatcastPercentileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'pctl': NotRequired[list[str]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalDefaultParams = TypedDict('MlbStatcastPitchArsenalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['pitcher', 'batter']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[str],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'min_pa': NotRequired[Literal['1', '10', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'min_pitches': NotRequired[Literal['q', '1', '10', '50', '100', '200', '300', '500', '750']],
    'sort': NotRequired[Literal['player_name', 'team_name_alt', 'pitch_name', 'run_value_per_100', 'run_value', 'pitches', 'pitch_usage', 'pa', 'ba', 'slg', 'woba', 'whiff_percent', 'k_percent', 'put_away', 'est_ba', 'est_slg', 'est_woba', 'hard_hit_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalTextResponseParams = TypedDict('MlbStatcastPitchArsenalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['pitcher', 'batter']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[str],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'min_pa': NotRequired[Literal['1', '10', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'min_pitches': NotRequired[Literal['q', '1', '10', '50', '100', '200', '300', '500', '750']],
    'sort': NotRequired[Literal['player_name', 'team_name_alt', 'pitch_name', 'run_value_per_100', 'run_value', 'pitches', 'pitch_usage', 'pa', 'ba', 'slg', 'woba', 'whiff_percent', 'k_percent', 'put_away', 'est_ba', 'est_slg', 'est_woba', 'hard_hit_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalStreamParams = TypedDict('MlbStatcastPitchArsenalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['pitcher', 'batter']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'team_id': NotRequired[str],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'min_pa': NotRequired[Literal['1', '10', '25', '50', '100', '150', '200', '250', '350', '450', '500', '600']],
    'min_pitches': NotRequired[Literal['q', '1', '10', '50', '100', '200', '300', '500', '750']],
    'sort': NotRequired[Literal['player_name', 'team_name_alt', 'pitch_name', 'run_value_per_100', 'run_value', 'pitches', 'pitch_usage', 'pa', 'ba', 'slg', 'woba', 'whiff_percent', 'k_percent', 'put_away', 'est_ba', 'est_slg', 'est_woba', 'hard_hit_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalDetailsDefaultParams = TypedDict('MlbStatcastPitchArsenalDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['pitcher', 'batter']],
    'pitch_type': Required[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalDetailsTextResponseParams = TypedDict('MlbStatcastPitchArsenalDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['pitcher', 'batter']],
    'pitch_type': Required[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalDetailsStreamParams = TypedDict('MlbStatcastPitchArsenalDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['pitcher', 'batter']],
    'pitch_type': Required[Literal['FF', 'CH', 'CU', 'FC', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'CUKC', 'SIFT']],
    'year': NotRequired[Literal['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalsDefaultParams = TypedDict('MlbStatcastPitchArsenalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[Literal['2008', '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'type': NotRequired[Literal['avg_speed', 'n_', 'avg_spin']],
    'hand': NotRequired[Literal['R', 'L']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'team': NotRequired[Literal['ATH', 'ATL', 'AZ', 'BAL', 'BOS', 'CHC', 'CIN', 'CLE', 'COL', 'CWS', 'DET', 'HOU', 'KC', 'LAA', 'LAD', 'MIA', 'MIL', 'MIN', 'NYM', 'NYY', 'PHI', 'PIT', 'SD', 'SEA', 'SF', 'STL', 'TB', 'TEX', 'TOR', 'WSH']],
    'sort': NotRequired[Literal['player_name', 'four_seam', 'sinker', 'cutter', 'slider', 'changeup', 'curve', 'splitter', 'sweeper', 'slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalsTextResponseParams = TypedDict('MlbStatcastPitchArsenalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[Literal['2008', '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'type': NotRequired[Literal['avg_speed', 'n_', 'avg_spin']],
    'hand': NotRequired[Literal['R', 'L']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'team': NotRequired[Literal['ATH', 'ATL', 'AZ', 'BAL', 'BOS', 'CHC', 'CIN', 'CLE', 'COL', 'CWS', 'DET', 'HOU', 'KC', 'LAA', 'LAD', 'MIA', 'MIL', 'MIN', 'NYM', 'NYY', 'PHI', 'PIT', 'SD', 'SEA', 'SF', 'STL', 'TB', 'TEX', 'TOR', 'WSH']],
    'sort': NotRequired[Literal['player_name', 'four_seam', 'sinker', 'cutter', 'slider', 'changeup', 'curve', 'splitter', 'sweeper', 'slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchArsenalsStreamParams = TypedDict('MlbStatcastPitchArsenalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[Literal['2008', '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'type': NotRequired[Literal['avg_speed', 'n_', 'avg_spin']],
    'hand': NotRequired[Literal['R', 'L']],
    'min_pitches': NotRequired[Literal['q', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'team': NotRequired[Literal['ATH', 'ATL', 'AZ', 'BAL', 'BOS', 'CHC', 'CIN', 'CLE', 'COL', 'CWS', 'DET', 'HOU', 'KC', 'LAA', 'LAD', 'MIA', 'MIL', 'MIN', 'NYM', 'NYY', 'PHI', 'PIT', 'SD', 'SEA', 'SF', 'STL', 'TB', 'TEX', 'TOR', 'WSH']],
    'sort': NotRequired[Literal['player_name', 'four_seam', 'sinker', 'cutter', 'slider', 'changeup', 'curve', 'splitter', 'sweeper', 'slurve']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchMovementDefaultParams = TypedDict('MlbStatcastPitchMovementDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'FO', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'ALL']],
    'hand': NotRequired[Literal['R', 'L']],
    'min': NotRequired[Literal['q', '50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'sort': NotRequired[Literal['pitcher_name', 'team_name_abbrev', 'pitch_hand', 'pitch_type_name', 'pitches_thrown', 'avg_speed', 'pitcher_break_z', 'diff_z', 'pitcher_break_x_hidden', 'diff_x', 'pitcher_break_z_induced', 'diff_z_induced_standard', 'diff_x_standard']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchMovementTextResponseParams = TypedDict('MlbStatcastPitchMovementTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'FO', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'ALL']],
    'hand': NotRequired[Literal['R', 'L']],
    'min': NotRequired[Literal['q', '50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'sort': NotRequired[Literal['pitcher_name', 'team_name_abbrev', 'pitch_hand', 'pitch_type_name', 'pitches_thrown', 'avg_speed', 'pitcher_break_z', 'diff_z', 'pitcher_break_x_hidden', 'diff_x', 'pitcher_break_z_induced', 'diff_z_induced_standard', 'diff_x_standard']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchMovementStreamParams = TypedDict('MlbStatcastPitchMovementStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[Literal['2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'pitch_type': NotRequired[Literal['FF', 'CH', 'CU', 'FC', 'FO', 'KN', 'SC', 'SI', 'SL', 'SV', 'FS', 'ST', 'ALL']],
    'hand': NotRequired[Literal['R', 'L']],
    'min': NotRequired[Literal['q', '50', '100', '250', '500', '750', '1000', '1500', '2000', '2500', '3000']],
    'sort': NotRequired[Literal['pitcher_name', 'team_name_abbrev', 'pitch_hand', 'pitch_type_name', 'pitches_thrown', 'avg_speed', 'pitcher_break_z', 'diff_z', 'pitcher_break_x_hidden', 'diff_x', 'pitcher_break_z_induced', 'diff_z_induced_standard', 'diff_x_standard']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoDefaultParams = TypedDict('MlbStatcastPitchTempoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Pitching Team', 'Batting Team', 'League']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'n': NotRequired[Literal['q', '1', '10', '50', '100', '250', '500', '1000', '2000', '5000']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'split': NotRequired[Literal['yes', 'no']],
    'with_team_only': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'tot_n_empty', 'median_seconds_empty', 'empty_equiv', 'freq_hot_empty', 'freq_cold_empty', 'tot_n_onbase', 'median_seconds_onbase', 'onbase_equiv', 'freq_hot_onbase', 'freq_cold_onbase']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoTextResponseParams = TypedDict('MlbStatcastPitchTempoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Pitching Team', 'Batting Team', 'League']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'n': NotRequired[Literal['q', '1', '10', '50', '100', '250', '500', '1000', '2000', '5000']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'split': NotRequired[Literal['yes', 'no']],
    'with_team_only': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'tot_n_empty', 'median_seconds_empty', 'empty_equiv', 'freq_hot_empty', 'freq_cold_empty', 'tot_n_onbase', 'median_seconds_onbase', 'onbase_equiv', 'freq_hot_onbase', 'freq_cold_onbase']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoStreamParams = TypedDict('MlbStatcastPitchTempoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Pitching Team', 'Batting Team', 'League']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'n': NotRequired[Literal['q', '1', '10', '50', '100', '250', '500', '1000', '2000', '5000']],
    'team': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'split': NotRequired[Literal['yes', 'no']],
    'with_team_only': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['entity_name', 'start_year', 'tot_n_empty', 'median_seconds_empty', 'empty_equiv', 'freq_hot_empty', 'freq_cold_empty', 'tot_n_onbase', 'median_seconds_onbase', 'onbase_equiv', 'freq_hot_onbase', 'freq_cold_onbase']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTempoPlayerDefaultParams = TypedDict('MlbStatcastPitchTempoPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Pit', 'Bat']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
}, total=False)

MlbStatcastPitchTempoPlayerTextResponseParams = TypedDict('MlbStatcastPitchTempoPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Pit', 'Bat']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
}, total=False)

MlbStatcastPitchTempoPlayerStreamParams = TypedDict('MlbStatcastPitchTempoPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'type': NotRequired[Literal['Pit', 'Bat']],
    'season_start': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
}, total=False)

MlbStatcastPitchTimerDefaultParams = TypedDict('MlbStatcastPitchTimerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Cat', 'Team', 'Opp']],
    'season': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'min_pitches': NotRequired[Literal['1', '5', '25', '50', '100', '250', '500', '1000']],
    'include_zeroes': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'chart_sort': NotRequired[Literal['violating', 'violated', 'net', 'ballsAgainst', 'ballsFor', 'strikesAgainst', 'strikesFor', 'division']],
    'sort': NotRequired[Literal['entity_name', 'N_pitches', 'N_time_violations', 'N_pitcher_pitch_timer', 'N_batter_pitch_timer', 'N_batter_timeout', 'N_catcher_pitch_timer', 'N_defensive_shift', 'rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTimerTextResponseParams = TypedDict('MlbStatcastPitchTimerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Cat', 'Team', 'Opp']],
    'season': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'min_pitches': NotRequired[Literal['1', '5', '25', '50', '100', '250', '500', '1000']],
    'include_zeroes': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'chart_sort': NotRequired[Literal['violating', 'violated', 'net', 'ballsAgainst', 'ballsFor', 'strikesAgainst', 'strikesFor', 'division']],
    'sort': NotRequired[Literal['entity_name', 'N_pitches', 'N_time_violations', 'N_pitcher_pitch_timer', 'N_batter_pitch_timer', 'N_batter_timeout', 'N_catcher_pitch_timer', 'N_defensive_shift', 'rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPitchTimerStreamParams = TypedDict('MlbStatcastPitchTimerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Pit', 'Bat', 'Cat', 'Team', 'Opp']],
    'season': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'min_pitches': NotRequired[Literal['1', '5', '25', '50', '100', '250', '500', '1000']],
    'include_zeroes': NotRequired[Literal['0', '1']],
    'q': NotRequired[str],
    'chart_sort': NotRequired[Literal['violating', 'violated', 'net', 'ballsAgainst', 'ballsFor', 'strikesAgainst', 'strikesFor', 'division']],
    'sort': NotRequired[Literal['entity_name', 'N_pitches', 'N_time_violations', 'N_pitcher_pitch_timer', 'N_batter_pitch_timer', 'N_batter_timeout', 'N_catcher_pitch_timer', 'N_defensive_shift', 'rate']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastPlayerDetailsDefaultParams = TypedDict('MlbStatcastPlayerDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[int],
}, total=False)

MlbStatcastPlayerDetailsTextResponseParams = TypedDict('MlbStatcastPlayerDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[int],
}, total=False)

MlbStatcastPlayerDetailsStreamParams = TypedDict('MlbStatcastPlayerDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'player_type': NotRequired[Literal['batter', 'pitcher']],
    'year': NotRequired[int],
}, total=False)

MlbStatcastRollingDefaultParams = TypedDict('MlbStatcastRollingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'metric': NotRequired[Literal['xwoba', 'woba', 'ba', 'xba', 'slg', 'xslg']],
    'role': NotRequired[Literal['Batter', 'Pitcher']],
    'window_pa': NotRequired[Literal['50', '100', '250']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRollingTextResponseParams = TypedDict('MlbStatcastRollingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'metric': NotRequired[Literal['xwoba', 'woba', 'ba', 'xba', 'slg', 'xslg']],
    'role': NotRequired[Literal['Batter', 'Pitcher']],
    'window_pa': NotRequired[Literal['50', '100', '250']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRollingStreamParams = TypedDict('MlbStatcastRollingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'metric': NotRequired[Literal['xwoba', 'woba', 'ba', 'xba', 'slg', 'xslg']],
    'role': NotRequired[Literal['Batter', 'Pitcher']],
    'window_pa': NotRequired[Literal['50', '100', '250']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunValueDefaultParams = TypedDict('MlbStatcastRunValueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['All', 'Career', '2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2012', '2011', '2010', '2009', '2008']],
    'team': NotRequired[str],
    'min': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250', '500', '600', '700', '800', '900', '1000', '1500']],
    'leverage': NotRequired[Literal['Neutral', 'Leveraged']],
    'type': NotRequired[Literal['All', 'Swing-Take', 'Pitch Type', 'Attack Region', 'Bat-side']],
    'sub_type': NotRequired[Literal['Swing', 'Take', '4-Seam Fastball', 'Changeup', 'Curveball', 'Cutter', 'Knuckleball', 'Screwball', 'Sinker', 'Slider', 'Slurve', 'Split-Finger', 'Sweeper', 'Heart', 'Shadow', 'Chase', 'Waste']],
    'sort': NotRequired[Literal['player_name', 'team_name_abbrev', 'year', 'pa', 'pitches', 'runs_heart', 'runs_shadow', 'runs_chase', 'runs_waste', 'runs_all', 'runs_ff', 'runs_si', 'runs_fc', 'runs_ch', 'runs_fs', 'runs_cu', 'runs_sl', 'runs_st', 'runs_sv', 'runs_kn', 'runs_sc', 'delta_runs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunValueTextResponseParams = TypedDict('MlbStatcastRunValueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['All', 'Career', '2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2012', '2011', '2010', '2009', '2008']],
    'team': NotRequired[str],
    'min': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250', '500', '600', '700', '800', '900', '1000', '1500']],
    'leverage': NotRequired[Literal['Neutral', 'Leveraged']],
    'type': NotRequired[Literal['All', 'Swing-Take', 'Pitch Type', 'Attack Region', 'Bat-side']],
    'sub_type': NotRequired[Literal['Swing', 'Take', '4-Seam Fastball', 'Changeup', 'Curveball', 'Cutter', 'Knuckleball', 'Screwball', 'Sinker', 'Slider', 'Slurve', 'Split-Finger', 'Sweeper', 'Heart', 'Shadow', 'Chase', 'Waste']],
    'sort': NotRequired[Literal['player_name', 'team_name_abbrev', 'year', 'pa', 'pitches', 'runs_heart', 'runs_shadow', 'runs_chase', 'runs_waste', 'runs_all', 'runs_ff', 'runs_si', 'runs_fc', 'runs_ch', 'runs_fs', 'runs_cu', 'runs_sl', 'runs_st', 'runs_sv', 'runs_kn', 'runs_sc', 'delta_runs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunValueStreamParams = TypedDict('MlbStatcastRunValueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group': NotRequired[Literal['Batter', 'Pitcher']],
    'year': NotRequired[Literal['All', 'Career', '2026', '2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2012', '2011', '2010', '2009', '2008']],
    'team': NotRequired[str],
    'min': NotRequired[Literal['q', '10', '25', '50', '75', '100', '150', '200', '250', '500', '600', '700', '800', '900', '1000', '1500']],
    'leverage': NotRequired[Literal['Neutral', 'Leveraged']],
    'type': NotRequired[Literal['All', 'Swing-Take', 'Pitch Type', 'Attack Region', 'Bat-side']],
    'sub_type': NotRequired[Literal['Swing', 'Take', '4-Seam Fastball', 'Changeup', 'Curveball', 'Cutter', 'Knuckleball', 'Screwball', 'Sinker', 'Slider', 'Slurve', 'Split-Finger', 'Sweeper', 'Heart', 'Shadow', 'Chase', 'Waste']],
    'sort': NotRequired[Literal['player_name', 'team_name_abbrev', 'year', 'pa', 'pitches', 'runs_heart', 'runs_shadow', 'runs_chase', 'runs_waste', 'runs_all', 'runs_ff', 'runs_si', 'runs_fc', 'runs_ch', 'runs_fs', 'runs_cu', 'runs_sl', 'runs_st', 'runs_sv', 'runs_kn', 'runs_sc', 'delta_runs']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameDefaultParams = TypedDict('MlbStatcastRunningGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'pitch_hand', 'key_pitch_hand', 'runs_prevented_on_running_attr', 'simple_prevented_on_running_attr', 'net_attr_plus', 'net_attr_minus', 'n_init', 'rate_sbx', 'n_plus', 'n_minus', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'n_sb', 'n_cs', 'n_pk', 'n_bk', 'n_fb', 'r_primary_lead', 'r_secondary_lead', 'r_primary_lead_sbx', 'r_secondary_lead_sbx']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameTextResponseParams = TypedDict('MlbStatcastRunningGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'pitch_hand', 'key_pitch_hand', 'runs_prevented_on_running_attr', 'simple_prevented_on_running_attr', 'net_attr_plus', 'net_attr_minus', 'n_init', 'rate_sbx', 'n_plus', 'n_minus', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'n_sb', 'n_cs', 'n_pk', 'n_bk', 'n_fb', 'r_primary_lead', 'r_secondary_lead', 'r_primary_lead_sbx', 'r_secondary_lead_sbx']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameStreamParams = TypedDict('MlbStatcastRunningGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['Pit', 'Pitching Team', 'League']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['split', '108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'sort': NotRequired[Literal['entity_name', 'team_name', 'start_year', 'pitch_hand', 'key_pitch_hand', 'runs_prevented_on_running_attr', 'simple_prevented_on_running_attr', 'net_attr_plus', 'net_attr_minus', 'n_init', 'rate_sbx', 'n_plus', 'n_minus', 'r_sec_minus_prim_lead', 'r_sec_minus_prim_lead_sbx', 'n_sb', 'n_cs', 'n_pk', 'n_bk', 'n_fb', 'r_primary_lead', 'r_secondary_lead', 'r_primary_lead_sbx', 'r_secondary_lead_sbx']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameDetailsDefaultParams = TypedDict('MlbStatcastRunningGameDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[int],
    'type': NotRequired[Literal['Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameDetailsTextResponseParams = TypedDict('MlbStatcastRunningGameDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[int],
    'type': NotRequired[Literal['Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastRunningGameDetailsStreamParams = TypedDict('MlbStatcastRunningGameDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[int],
    'type': NotRequired[Literal['Pit', 'Pitching Team']],
    'game_type': NotRequired[Literal['Regular', 'Playoff', 'All']],
    'pitch_hand': NotRequired[Literal['all', 'L', 'R']],
    'runner_moved': NotRequired[Literal['All', 'Advance', 'Out', 'Hold']],
    'target_base': NotRequired[Literal['All', '2B', '3B']],
    'prior_pk': NotRequired[Literal['All', '0', '1', '2', '3']],
    'n': NotRequired[Literal['q', '1', '50', '100', '200', '500', '1000', '1500', '2000']],
    'season_start': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'split': NotRequired[Literal['yes', 'no']],
    'team': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'with_team_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedDefaultParams = TypedDict('MlbStatcastSprintSpeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'min_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'max_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'position': NotRequired[Literal['all', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'minimum_runs': NotRequired[Literal['0', '5', '10', '25', '50', '75', '100', '150', '200', '250']],
    'sort': NotRequired[Literal['player', 'team', 'position', 'age', 'competitive_runs', 'bolts', 'home_to_first', 'sprint_speed']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedTextResponseParams = TypedDict('MlbStatcastSprintSpeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'min_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'max_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'position': NotRequired[Literal['all', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'minimum_runs': NotRequired[Literal['0', '5', '10', '25', '50', '75', '100', '150', '200', '250']],
    'sort': NotRequired[Literal['player', 'team', 'position', 'age', 'competitive_runs', 'bolts', 'home_to_first', 'sprint_speed']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedStreamParams = TypedDict('MlbStatcastSprintSpeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'min_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'max_season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026']],
    'position': NotRequired[Literal['all', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']],
    'team_id': NotRequired[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '140', '139', '113', '111', '115', '118', '116', '142', '145', '147']],
    'minimum_runs': NotRequired[Literal['0', '5', '10', '25', '50', '75', '100', '150', '200', '250']],
    'sort': NotRequired[Literal['player', 'team', 'position', 'age', 'competitive_runs', 'bolts', 'home_to_first', 'sprint_speed']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedTeamsDefaultParams = TypedDict('MlbStatcastSprintSpeedTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026', 'all']],
    'team': NotRequired[Literal['LAA', 'HOU', 'OAK', 'TOR', 'ATL', 'MIL', 'STL', 'CHC', 'ARI', 'LAD', 'SF', 'CLE', 'SEA', 'MIA', 'NYM', 'WSH', 'BAL', 'SD', 'PHI', 'PIT', 'TEX', 'TB', 'BOS', 'CIN', 'COL', 'KC', 'DET', 'MIN', 'CWS', 'NYY']],
    'sort': NotRequired[Literal['season', 'team', 'players', 'competitive_runs', 'average_sprint_speed', 'fastest_sprint_speed', 'slowest_sprint_speed', 'bolts', 'average_home_to_first']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedTeamsTextResponseParams = TypedDict('MlbStatcastSprintSpeedTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026', 'all']],
    'team': NotRequired[Literal['LAA', 'HOU', 'OAK', 'TOR', 'ATL', 'MIL', 'STL', 'CHC', 'ARI', 'LAD', 'SF', 'CLE', 'SEA', 'MIA', 'NYM', 'WSH', 'BAL', 'SD', 'PHI', 'PIT', 'TEX', 'TB', 'BOS', 'CIN', 'COL', 'KC', 'DET', 'MIN', 'CWS', 'NYY']],
    'sort': NotRequired[Literal['season', 'team', 'players', 'competitive_runs', 'average_sprint_speed', 'fastest_sprint_speed', 'slowest_sprint_speed', 'bolts', 'average_home_to_first']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSprintSpeedTeamsStreamParams = TypedDict('MlbStatcastSprintSpeedTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[Literal['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026', 'all']],
    'team': NotRequired[Literal['LAA', 'HOU', 'OAK', 'TOR', 'ATL', 'MIL', 'STL', 'CHC', 'ARI', 'LAD', 'SF', 'CLE', 'SEA', 'MIA', 'NYM', 'WSH', 'BAL', 'SD', 'PHI', 'PIT', 'TEX', 'TB', 'BOS', 'CIN', 'COL', 'KC', 'DET', 'MIN', 'CWS', 'NYY']],
    'sort': NotRequired[Literal['season', 'team', 'players', 'competitive_runs', 'average_sprint_speed', 'fastest_sprint_speed', 'slowest_sprint_speed', 'bolts', 'average_home_to_first']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingPathDefaultParams = TypedDict('MlbStatcastSwingPathDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Exhibition', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'team_id': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'sort': NotRequired[Literal['name', 'team_name', 'avg_sweetspot_speed_mph', 'avg_plane_vertical_angle', 'attack_angle', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'avg_intercept_y_vs_plate', 'avg_intercept_y_vs_batter', 'avg_batter_y_position', 'avg_batter_x_position', 'avg_foot_sep0', 'avg_foot_angle0', 'n_swings']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingPathTextResponseParams = TypedDict('MlbStatcastSwingPathTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Exhibition', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'team_id': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'sort': NotRequired[Literal['name', 'team_name', 'avg_sweetspot_speed_mph', 'avg_plane_vertical_angle', 'attack_angle', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'avg_intercept_y_vs_plate', 'avg_intercept_y_vs_batter', 'avg_batter_y_position', 'avg_batter_x_position', 'avg_foot_sep0', 'avg_foot_angle0', 'n_swings']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingPathStreamParams = TypedDict('MlbStatcastSwingPathStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'league']],
    'season_start': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'season_end': NotRequired[Literal['2023', '2024', '2025', '2026']],
    'game_type': NotRequired[Literal['Any', 'Exhibition', 'Playoff', 'Regular']],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_group_swings': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'team_id': NotRequired[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'is_hard_hit': NotRequired[Literal['1', '0']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'sort': NotRequired[Literal['name', 'team_name', 'avg_sweetspot_speed_mph', 'avg_plane_vertical_angle', 'attack_angle', 'attack_direction_pullopp', 'rate_ideal_attack_angle', 'avg_intercept_y_vs_plate', 'avg_intercept_y_vs_batter', 'avg_batter_y_position', 'avg_batter_x_position', 'avg_foot_sep0', 'avg_foot_angle0', 'n_swings']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingDefaultParams = TypedDict('MlbStatcastSwingTimingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand_type', 'bat_side_type', 'n_swings', 'competitive_swings', 'strikes_swinging', 'miss_distance', 'flails', 'centers', 'tied_ups', 'earlys', 'on_times', 'lates', 'unders', 'lined_ups', 'overs', 'delta_run_exp', 'whiff_rate', 'competitive_percent', 'perfect_percent', 'flawed_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingTextResponseParams = TypedDict('MlbStatcastSwingTimingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand_type', 'bat_side_type', 'n_swings', 'competitive_swings', 'strikes_swinging', 'miss_distance', 'flails', 'centers', 'tied_ups', 'earlys', 'on_times', 'lates', 'unders', 'lined_ups', 'overs', 'delta_run_exp', 'whiff_rate', 'competitive_percent', 'perfect_percent', 'flawed_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingStreamParams = TypedDict('MlbStatcastSwingTimingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['batter', 'batting-team', 'pitcher', 'pitching-team', 'league']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['1', '0']],
    'teams': NotRequired[list[Literal['108', '109', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '158']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'sort': NotRequired[Literal['name', 'team_name', 'pitch_hand_type', 'bat_side_type', 'n_swings', 'competitive_swings', 'strikes_swinging', 'miss_distance', 'flails', 'centers', 'tied_ups', 'earlys', 'on_times', 'lates', 'unders', 'lined_ups', 'overs', 'delta_run_exp', 'whiff_rate', 'competitive_percent', 'perfect_percent', 'flawed_percent']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastSwingTimingDetailsDefaultParams = TypedDict('MlbStatcastSwingTimingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'row_id': Required[str],
    'type': Required[Literal['batter', 'pitcher']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['0', '1']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '113', '111', '115', '118', '116', '142', '145', '147']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
}, total=False)

MlbStatcastSwingTimingDetailsTextResponseParams = TypedDict('MlbStatcastSwingTimingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'row_id': Required[str],
    'type': Required[Literal['batter', 'pitcher']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['0', '1']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '113', '111', '115', '118', '116', '142', '145', '147']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
}, total=False)

MlbStatcastSwingTimingDetailsStreamParams = TypedDict('MlbStatcastSwingTimingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'row_id': Required[str],
    'type': Required[Literal['batter', 'pitcher']],
    'seasons': NotRequired[list[Literal['2023', '2024', '2025', '2026']]],
    'game_types': NotRequired[list[Literal['R', 'A', 'F', 'D', 'L', 'W']]],
    'splits': NotRequired[list[Literal['api_pitch_type_group03', 'api_pitch_type_group09', 'api_game_date_month_text', 'bat_contact_code', 'game_type', 'is_hit_into_play_hardhit', 'is_best_speed', 'timing_x_tiedupflail', 'timing_y_earlylate', 'timing_z_overunder', 'pitch_hand', 'bat_side', 'is_pre_ball_count_3', 'is_pre_strike_count_2', 'pitchzone_height_code', 'is_starter_pitcher']]],
    'min_swings': NotRequired[Literal['q', '1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'min_split': NotRequired[Literal['1', '5', '10', '25', '50', '100', '200', '500', '1000']],
    'split_year': NotRequired[Literal['0', '1']],
    'teams': NotRequired[list[Literal['108', '117', '133', '141', '144', '158', '138', '112', '109', '119', '137', '114', '136', '146', '121', '120', '110', '135', '143', '134', '113', '111', '115', '118', '116', '142', '145', '147']]],
    'date_start': NotRequired[str],
    'date_end': NotRequired[str],
    'bat_side': NotRequired[Literal['L', 'R']],
    'contact_type': NotRequired[Literal['2', '4', '9']],
    'attack_zone': NotRequired[Literal['0', '1', '1.1', '2', '3']],
    'pitch_hand': NotRequired[Literal['L', 'R']],
    'pitch_types': NotRequired[list[Literal['FF', 'SI', 'FC', 'CH', 'FS', 'FO', 'SC', 'CU', 'SL', 'ST', 'SV', 'KN']]],
    'counts': NotRequired[list[Literal['00', '01', '02', '10', '11', '12', '20', '21', '22', '30', '31', '32']]],
    'swing_timing_x': NotRequired[list[Literal['Tiedup', 'Centered', 'Flail']]],
    'swing_timing_y': NotRequired[list[Literal['Early', 'OnTime', 'Late']]],
    'swing_timing_z': NotRequired[list[Literal['Under', 'Linedup', 'Over']]],
    'flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
    'not_flags': NotRequired[list[Literal['is_timing_xyz_flawed', 'is_timing_xyz_perfect']]],
}, total=False)

MlbStatcastTopPerformersDefaultParams = TypedDict('MlbStatcastTopPerformersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[int],
}, total=False)

MlbStatcastTopPerformersTextResponseParams = TypedDict('MlbStatcastTopPerformersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[int],
}, total=False)

MlbStatcastTopPerformersStreamParams = TypedDict('MlbStatcastTopPerformersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[int],
}, total=False)

MlbStatcastYearToYearDefaultParams = TypedDict('MlbStatcastYearToYearDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group': NotRequired[Literal['Batter', 'Pitcher', 'Batter Team', 'Pitcher Team']],
    'type': NotRequired[Literal['ba', 'xba', 'obp', 'xobp', 'slg', 'xslg', 'iso', 'xiso', 'babip', 'woba', 'xwoba', 'wobacon', 'xwobacon', 'bacon', 'xbacon', 'hard_hit_percent', 'exit_velocity_avg', 'sweet_spot_percent', 'barrel_batted_rate', 'launch_angle_avg', 'avg_swing_speed', 'attack_angle', 'ideal_angle_rate', 'attack_direction', 'vertical_swing_path', 'avg_swing_length', 'fastball_velo', 'breaking_velo', 'offspeed_velo', 'barrels', 'popups_percent', 'flyballs_percent', 'linedrives_percent', 'groundballs_percent', 'pull_percent', 'straightaway_percent', 'opposite_percent', 'poorlyweak_percent', 'pull_percent_airballs', 'poorlytopped_percent', 'poorlyunder_percent', 'flareburner_percent', 'solidcontact_percent', 'hr_flyballs_percent', 'popups', 'flyballs', 'linedrives', 'groundballs', 'in_zone_percent', 'out_zone_percent', 'edge_percent', 'z_swing_percent', 'oz_swing_percent', 'iz_contact_percent', 'oz_contact_percent', 'whiff_percent', 'f_strike_percent', 'f_swing_percent', 'swing_percent', 'meatball_swing_percent', 'meatball_percent', 'z_swing_miss_percent', 'oz_swing_miss_percent', 'in_zone', 'out_zone', 'edge', 'in_zone_swing', 'out_zone_swing', 'in_zone_swing_miss', 'out_zone_swing_miss', 'pitch_count', 'pa', 'ab', 'hit', 'single', 'double', 'triple', 'home_run', 'walk', 'strikeout', 'k_percent', 'bb_percent', 'hbp', 'batted_ball', 'pitch_usage_fastball', 'pitch_usage_offspeed', 'pitch_usage_breaking', 'pitch_count_fastball', 'pitch_count_offspeed', 'pitch_count_breaking']],
    'year': NotRequired[Literal['2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastYearToYearTextResponseParams = TypedDict('MlbStatcastYearToYearTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group': NotRequired[Literal['Batter', 'Pitcher', 'Batter Team', 'Pitcher Team']],
    'type': NotRequired[Literal['ba', 'xba', 'obp', 'xobp', 'slg', 'xslg', 'iso', 'xiso', 'babip', 'woba', 'xwoba', 'wobacon', 'xwobacon', 'bacon', 'xbacon', 'hard_hit_percent', 'exit_velocity_avg', 'sweet_spot_percent', 'barrel_batted_rate', 'launch_angle_avg', 'avg_swing_speed', 'attack_angle', 'ideal_angle_rate', 'attack_direction', 'vertical_swing_path', 'avg_swing_length', 'fastball_velo', 'breaking_velo', 'offspeed_velo', 'barrels', 'popups_percent', 'flyballs_percent', 'linedrives_percent', 'groundballs_percent', 'pull_percent', 'straightaway_percent', 'opposite_percent', 'poorlyweak_percent', 'pull_percent_airballs', 'poorlytopped_percent', 'poorlyunder_percent', 'flareburner_percent', 'solidcontact_percent', 'hr_flyballs_percent', 'popups', 'flyballs', 'linedrives', 'groundballs', 'in_zone_percent', 'out_zone_percent', 'edge_percent', 'z_swing_percent', 'oz_swing_percent', 'iz_contact_percent', 'oz_contact_percent', 'whiff_percent', 'f_strike_percent', 'f_swing_percent', 'swing_percent', 'meatball_swing_percent', 'meatball_percent', 'z_swing_miss_percent', 'oz_swing_miss_percent', 'in_zone', 'out_zone', 'edge', 'in_zone_swing', 'out_zone_swing', 'in_zone_swing_miss', 'out_zone_swing_miss', 'pitch_count', 'pa', 'ab', 'hit', 'single', 'double', 'triple', 'home_run', 'walk', 'strikeout', 'k_percent', 'bb_percent', 'hbp', 'batted_ball', 'pitch_usage_fastball', 'pitch_usage_offspeed', 'pitch_usage_breaking', 'pitch_count_fastball', 'pitch_count_offspeed', 'pitch_count_breaking']],
    'year': NotRequired[Literal['2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbStatcastYearToYearStreamParams = TypedDict('MlbStatcastYearToYearStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group': NotRequired[Literal['Batter', 'Pitcher', 'Batter Team', 'Pitcher Team']],
    'type': NotRequired[Literal['ba', 'xba', 'obp', 'xobp', 'slg', 'xslg', 'iso', 'xiso', 'babip', 'woba', 'xwoba', 'wobacon', 'xwobacon', 'bacon', 'xbacon', 'hard_hit_percent', 'exit_velocity_avg', 'sweet_spot_percent', 'barrel_batted_rate', 'launch_angle_avg', 'avg_swing_speed', 'attack_angle', 'ideal_angle_rate', 'attack_direction', 'vertical_swing_path', 'avg_swing_length', 'fastball_velo', 'breaking_velo', 'offspeed_velo', 'barrels', 'popups_percent', 'flyballs_percent', 'linedrives_percent', 'groundballs_percent', 'pull_percent', 'straightaway_percent', 'opposite_percent', 'poorlyweak_percent', 'pull_percent_airballs', 'poorlytopped_percent', 'poorlyunder_percent', 'flareburner_percent', 'solidcontact_percent', 'hr_flyballs_percent', 'popups', 'flyballs', 'linedrives', 'groundballs', 'in_zone_percent', 'out_zone_percent', 'edge_percent', 'z_swing_percent', 'oz_swing_percent', 'iz_contact_percent', 'oz_contact_percent', 'whiff_percent', 'f_strike_percent', 'f_swing_percent', 'swing_percent', 'meatball_swing_percent', 'meatball_percent', 'z_swing_miss_percent', 'oz_swing_miss_percent', 'in_zone', 'out_zone', 'edge', 'in_zone_swing', 'out_zone_swing', 'in_zone_swing_miss', 'out_zone_swing_miss', 'pitch_count', 'pa', 'ab', 'hit', 'single', 'double', 'triple', 'home_run', 'walk', 'strikeout', 'k_percent', 'bb_percent', 'hbp', 'batted_ball', 'pitch_usage_fastball', 'pitch_usage_offspeed', 'pitch_usage_breaking', 'pitch_count_fastball', 'pitch_count_offspeed', 'pitch_count_breaking']],
    'year': NotRequired[Literal['2025', '2024', '2023', '2022', '2021', '2020', '2019', '2018', '2017']],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

MlbTeamRosterDefaultParams = TypedDict('MlbTeamRosterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'roster_type': NotRequired[Literal['40Man', 'fullSeason', 'fullRoster', 'nonRosterInvitees', 'active', 'allTime', 'depthChart', 'gameday', 'coach']],
}, total=False)

MlbTeamRosterTextResponseParams = TypedDict('MlbTeamRosterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'roster_type': NotRequired[Literal['40Man', 'fullSeason', 'fullRoster', 'nonRosterInvitees', 'active', 'allTime', 'depthChart', 'gameday', 'coach']],
}, total=False)

MlbTeamRosterStreamParams = TypedDict('MlbTeamRosterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'roster_type': NotRequired[Literal['40Man', 'fullSeason', 'fullRoster', 'nonRosterInvitees', 'active', 'allTime', 'depthChart', 'gameday', 'coach']],
}, total=False)

MlbTeamStatsDefaultParams = TypedDict('MlbTeamStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbTeamStatsTextResponseParams = TypedDict('MlbTeamStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbTeamStatsStreamParams = TypedDict('MlbTeamStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team_id': Required[str],
    'season': NotRequired[int],
    'group': Required[Literal['hitting', 'pitching', 'fielding', 'catching', 'running', 'game', 'team', 'streak']],
    'stat_type': NotRequired[Literal['projected', 'projectedRos', 'yearByYear', 'yearByYearAdvanced', 'yearByYearPlayoffs', 'season', 'standard', 'advanced', 'career', 'careerRegularSeason', 'careerAdvanced', 'seasonAdvanced', 'careerStatSplits', 'careerPlayoffs', 'gameLog', 'playLog', 'pitchLog', 'pitchArsenal', 'outsAboveAverage', 'expectedStatistics', 'sabermetrics', 'sprayChart', 'tracking', 'vsPlayer', 'vsPlayerTotal', 'vsPlayer5Y', 'vsTeam', 'vsTeam5Y', 'vsTeamTotal', 'lastXGames', 'byDateRange', 'byDateRangeAdvanced', 'byMonth', 'byMonthPlayoffs', 'byDayOfWeek', 'byDayOfWeekPlayoffs', 'homeAndAway', 'homeAndAwayPlayoffs', 'winLoss', 'winLossPlayoffs', 'rankings', 'rankingsByYear', 'statsSingleSeason', 'statsSingleSeasonAdvanced', 'hotColdZones', 'availableStats', 'opponentsFaced', 'gameTypeStats', 'firstYearStats', 'lastYearStats', 'statSplits', 'statSplitsAdvanced', 'atGameStart', 'vsOpponents', 'sabermetricsMultiTeam', 'projected_Zips', 'projected_ZipsRos', 'projected_Zips2YR', 'projected_Zips3YR']],
    'game_type': NotRequired[Literal['S', 'R', 'F', 'D', 'L', 'W', 'C', 'P', 'A', 'I', 'E']],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'opponent_team_id': NotRequired[str],
    'opponent_player_id': NotRequired[str],
}, total=False)

MlbTeamsDefaultParams = TypedDict('MlbTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

MlbTeamsTextResponseParams = TypedDict('MlbTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

MlbTeamsStreamParams = TypedDict('MlbTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

MlbTransactionsDefaultParams = TypedDict('MlbTransactionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start_date': Required[str],
    'end_date': Required[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
}, total=False)

MlbTransactionsTextResponseParams = TypedDict('MlbTransactionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start_date': Required[str],
    'end_date': Required[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
}, total=False)

MlbTransactionsStreamParams = TypedDict('MlbTransactionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start_date': Required[str],
    'end_date': Required[str],
    'team_id': NotRequired[str],
    'player_id': NotRequired[str],
}, total=False)
