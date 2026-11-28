import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MLBClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mlb-js/0.1.0" });
    this["discovery"] = (...args) => this.request("mlb-discovery", ...args);
    this["editorialFeed"] = (...args) => this.request("mlb-editorial-feed", ...args);
    this["game"] = (...args) => this.request("mlb-game", ...args);
    this["gameBoxscore"] = (...args) => this.request("mlb-game-boxscore", ...args);
    this["gamePlayByPlay"] = (...args) => this.request("mlb-game-play-by-play", ...args);
    this["leagueLeaders"] = (...args) => this.request("mlb-league-leaders", ...args);
    this["leagueStats"] = (...args) => this.request("mlb-league-stats", ...args);
    this["player"] = (...args) => this.request("mlb-player", ...args);
    this["playerStats"] = (...args) => this.request("mlb-player-stats", ...args);
    this["prospectRankings"] = (...args) => this.request("mlb-prospect-rankings", ...args);
    this["prospectStats"] = (...args) => this.request("mlb-prospect-stats", ...args);
    this["schedule"] = (...args) => this.request("mlb-schedule", ...args);
    this["search"] = (...args) => this.request("mlb-search", ...args);
    this["standings"] = (...args) => this.request("mlb-standings", ...args);
    this["statcastAbsChallenges"] = (...args) => this.request("mlb-statcast-abs-challenges", ...args);
    this["statcastActiveSpin"] = (...args) => this.request("mlb-statcast-active-spin", ...args);
    this["statcastArmAngle"] = (...args) => this.request("mlb-statcast-arm-angle", ...args);
    this["statcastArmStrength"] = (...args) => this.request("mlb-statcast-arm-strength", ...args);
    this["statcastArmStrengthPlayer"] = (...args) => this.request("mlb-statcast-arm-strength-player", ...args);
    this["statcastArmValue"] = (...args) => this.request("mlb-statcast-arm-value", ...args);
    this["statcastArmValueDetails"] = (...args) => this.request("mlb-statcast-arm-value-details", ...args);
    this["statcastBaserunning"] = (...args) => this.request("mlb-statcast-baserunning", ...args);
    this["statcastBatTracking"] = (...args) => this.request("mlb-statcast-bat-tracking", ...args);
    this["statcastBattedBall"] = (...args) => this.request("mlb-statcast-batted-ball", ...args);
    this["statcastBirthdayIndex"] = (...args) => this.request("mlb-statcast-birthday-index", ...args);
    this["statcastCatcherBlocking"] = (...args) => this.request("mlb-statcast-catcher-blocking", ...args);
    this["statcastCatcherBlockingDetails"] = (...args) => this.request("mlb-statcast-catcher-blocking-details", ...args);
    this["statcastCatcherFraming"] = (...args) => this.request("mlb-statcast-catcher-framing", ...args);
    this["statcastCatcherFramingDetails"] = (...args) => this.request("mlb-statcast-catcher-framing-details", ...args);
    this["statcastCatcherPopTime"] = (...args) => this.request("mlb-statcast-catcher-pop-time", ...args);
    this["statcastCatcherStance"] = (...args) => this.request("mlb-statcast-catcher-stance", ...args);
    this["statcastCatcherThrowing"] = (...args) => this.request("mlb-statcast-catcher-throwing", ...args);
    this["statcastCatcherThrowingDetails"] = (...args) => this.request("mlb-statcast-catcher-throwing-details", ...args);
    this["statcastExpected"] = (...args) => this.request("mlb-statcast-expected", ...args);
    this["statcastFieldingRunValue"] = (...args) => this.request("mlb-statcast-fielding-run-value", ...args);
    this["statcastFirstBaseReceiving"] = (...args) => this.request("mlb-statcast-first-base-receiving", ...args);
    this["statcastFirstBaseReceivingDetails"] = (...args) => this.request("mlb-statcast-first-base-receiving-details", ...args);
    this["statcastHomeRuns"] = (...args) => this.request("mlb-statcast-home-runs", ...args);
    this["statcastHomeRunsDetails"] = (...args) => this.request("mlb-statcast-home-runs-details", ...args);
    this["statcast"] = (...args) => this.request("mlb-statcast", ...args);
    this["statcastOaa"] = (...args) => this.request("mlb-statcast-oaa", ...args);
    this["statcastParkFactors"] = (...args) => this.request("mlb-statcast-park-factors", ...args);
    this["statcastPercentile"] = (...args) => this.request("mlb-statcast-percentile", ...args);
    this["statcastPitchArsenal"] = (...args) => this.request("mlb-statcast-pitch-arsenal", ...args);
    this["statcastPitchArsenalDetails"] = (...args) => this.request("mlb-statcast-pitch-arsenal-details", ...args);
    this["statcastPitchArsenals"] = (...args) => this.request("mlb-statcast-pitch-arsenals", ...args);
    this["statcastPitchMovement"] = (...args) => this.request("mlb-statcast-pitch-movement", ...args);
    this["statcastPitchTempo"] = (...args) => this.request("mlb-statcast-pitch-tempo", ...args);
    this["statcastPitchTempoPlayer"] = (...args) => this.request("mlb-statcast-pitch-tempo-player", ...args);
    this["statcastPitchTimer"] = (...args) => this.request("mlb-statcast-pitch-timer", ...args);
    this["statcastPlayerDetails"] = (...args) => this.request("mlb-statcast-player-details", ...args);
    this["statcastRolling"] = (...args) => this.request("mlb-statcast-rolling", ...args);
    this["statcastRunValue"] = (...args) => this.request("mlb-statcast-run-value", ...args);
    this["statcastRunningGame"] = (...args) => this.request("mlb-statcast-running-game", ...args);
    this["statcastRunningGameDetails"] = (...args) => this.request("mlb-statcast-running-game-details", ...args);
    this["statcastSprintSpeed"] = (...args) => this.request("mlb-statcast-sprint-speed", ...args);
    this["statcastSprintSpeedTeams"] = (...args) => this.request("mlb-statcast-sprint-speed-teams", ...args);
    this["statcastSwingPath"] = (...args) => this.request("mlb-statcast-swing-path", ...args);
    this["statcastSwingTiming"] = (...args) => this.request("mlb-statcast-swing-timing", ...args);
    this["statcastSwingTimingDetails"] = (...args) => this.request("mlb-statcast-swing-timing-details", ...args);
    this["statcastTopPerformers"] = (...args) => this.request("mlb-statcast-top-performers", ...args);
    this["statcastYearToYear"] = (...args) => this.request("mlb-statcast-year-to-year", ...args);
    this["teamRoster"] = (...args) => this.request("mlb-team-roster", ...args);
    this["teamStats"] = (...args) => this.request("mlb-team-stats", ...args);
    this["teams"] = (...args) => this.request("mlb-teams", ...args);
    this["transactions"] = (...args) => this.request("mlb-transactions", ...args);
  }
}

export { MLBClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MLBClient;
