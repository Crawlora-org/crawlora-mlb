"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class MLBClient(CrawloraClient):
    """Synchronous MLB API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mlb-python/0.1.0')
        super().__init__(*args, **kwargs)

    def discovery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-discovery', params, response_type=response_type, timeout=timeout, headers=headers)

    def editorial_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-editorial-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def game_boxscore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-game-boxscore', params, response_type=response_type, timeout=timeout, headers=headers)

    def game_play_by_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-game-play-by-play', params, response_type=response_type, timeout=timeout, headers=headers)

    def league_leaders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-league-leaders', params, response_type=response_type, timeout=timeout, headers=headers)

    def league_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-league-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def prospect_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-prospect-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def prospect_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-prospect-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_abs_challenges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-abs-challenges', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_active_spin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-active-spin', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_arm_angle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-arm-angle', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_arm_strength(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-arm-strength', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_arm_strength_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-arm-strength-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_arm_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-arm-value', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_arm_value_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-arm-value-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_baserunning(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-baserunning', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_bat_tracking(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-bat-tracking', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_batted_ball(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-batted-ball', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_birthday_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-birthday-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_blocking(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-blocking', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_blocking_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-blocking-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_framing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-framing', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_framing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-framing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_pop_time(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-pop-time', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_stance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-stance', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_throwing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-throwing', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_catcher_throwing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-catcher-throwing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_expected(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-expected', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_fielding_run_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-fielding-run-value', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_first_base_receiving(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-first-base-receiving', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_first_base_receiving_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-first-base-receiving-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_home_runs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-home-runs', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_home_runs_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-home-runs-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_oaa(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-oaa', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_park_factors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-park-factors', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_percentile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-percentile', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_arsenal(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-arsenal', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_arsenal_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-arsenal-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_arsenals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-arsenals', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_movement(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-movement', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_tempo(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-tempo', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_tempo_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-tempo-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_pitch_timer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-pitch-timer', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_player_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-player-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_rolling(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-rolling', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_run_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-run-value', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_running_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-running-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_running_game_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-running-game-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_sprint_speed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-sprint-speed', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_sprint_speed_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-sprint-speed-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_swing_path(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-swing-path', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_swing_timing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-swing-timing', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_swing_timing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-swing-timing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_top_performers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-top-performers', params, response_type=response_type, timeout=timeout, headers=headers)

    def statcast_year_to_year(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-statcast-year-to-year', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-team-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-team-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mlb-transactions', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMLBClient(AsyncCrawloraClient):
    """Asynchronous MLB API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mlb-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def discovery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-discovery', params, response_type=response_type, timeout=timeout, headers=headers)

    async def editorial_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-editorial-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game_boxscore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-game-boxscore', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game_play_by_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-game-play-by-play', params, response_type=response_type, timeout=timeout, headers=headers)

    async def league_leaders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-league-leaders', params, response_type=response_type, timeout=timeout, headers=headers)

    async def league_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-league-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def prospect_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-prospect-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def prospect_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-prospect-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_abs_challenges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-abs-challenges', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_active_spin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-active-spin', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_arm_angle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-arm-angle', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_arm_strength(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-arm-strength', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_arm_strength_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-arm-strength-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_arm_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-arm-value', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_arm_value_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-arm-value-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_baserunning(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-baserunning', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_bat_tracking(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-bat-tracking', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_batted_ball(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-batted-ball', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_birthday_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-birthday-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_blocking(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-blocking', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_blocking_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-blocking-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_framing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-framing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_framing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-framing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_pop_time(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-pop-time', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_stance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-stance', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_throwing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-throwing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_catcher_throwing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-catcher-throwing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_expected(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-expected', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_fielding_run_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-fielding-run-value', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_first_base_receiving(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-first-base-receiving', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_first_base_receiving_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-first-base-receiving-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_home_runs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-home-runs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_home_runs_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-home-runs-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_oaa(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-oaa', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_park_factors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-park-factors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_percentile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-percentile', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_arsenal(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-arsenal', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_arsenal_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-arsenal-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_arsenals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-arsenals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_movement(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-movement', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_tempo(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-tempo', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_tempo_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-tempo-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_pitch_timer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-pitch-timer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_player_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-player-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_rolling(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-rolling', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_run_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-run-value', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_running_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-running-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_running_game_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-running-game-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_sprint_speed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-sprint-speed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_sprint_speed_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-sprint-speed-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_swing_path(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-swing-path', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_swing_timing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-swing-timing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_swing_timing_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-swing-timing-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_top_performers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-top-performers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statcast_year_to_year(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-statcast-year-to-year', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-team-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-team-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mlb-transactions', params, response_type=response_type, timeout=timeout, headers=headers)
