import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MLBClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discovery(params?: OperationParamsMap["mlb-discovery"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialFeed(params: OperationParamsMap["mlb-editorial-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["mlb-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gameBoxscore(params: OperationParamsMap["mlb-game-boxscore"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gamePlayByPlay(params: OperationParamsMap["mlb-game-play-by-play"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagueLeaders(params: OperationParamsMap["mlb-league-leaders"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagueStats(params: OperationParamsMap["mlb-league-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["mlb-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerStats(params: OperationParamsMap["mlb-player-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  prospectRankings(params?: OperationParamsMap["mlb-prospect-rankings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  prospectStats(params?: OperationParamsMap["mlb-prospect-stats"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params?: OperationParamsMap["mlb-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["mlb-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standings(params?: OperationParamsMap["mlb-standings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastAbsChallenges(params?: OperationParamsMap["mlb-statcast-abs-challenges"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastActiveSpin(params?: OperationParamsMap["mlb-statcast-active-spin"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastArmAngle(params?: OperationParamsMap["mlb-statcast-arm-angle"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastArmStrength(params?: OperationParamsMap["mlb-statcast-arm-strength"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastArmStrengthPlayer(params: OperationParamsMap["mlb-statcast-arm-strength-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastArmValue(params?: OperationParamsMap["mlb-statcast-arm-value"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastArmValueDetails(params: OperationParamsMap["mlb-statcast-arm-value-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastBaserunning(params: OperationParamsMap["mlb-statcast-baserunning"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastBatTracking(params?: OperationParamsMap["mlb-statcast-bat-tracking"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastBattedBall(params?: OperationParamsMap["mlb-statcast-batted-ball"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastBirthdayIndex(params?: OperationParamsMap["mlb-statcast-birthday-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherBlocking(params?: OperationParamsMap["mlb-statcast-catcher-blocking"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherBlockingDetails(params: OperationParamsMap["mlb-statcast-catcher-blocking-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherFraming(params?: OperationParamsMap["mlb-statcast-catcher-framing"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherFramingDetails(params: OperationParamsMap["mlb-statcast-catcher-framing-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherPopTime(params?: OperationParamsMap["mlb-statcast-catcher-pop-time"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherStance(params?: OperationParamsMap["mlb-statcast-catcher-stance"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherThrowing(params?: OperationParamsMap["mlb-statcast-catcher-throwing"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastCatcherThrowingDetails(params: OperationParamsMap["mlb-statcast-catcher-throwing-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastExpected(params?: OperationParamsMap["mlb-statcast-expected"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastFieldingRunValue(params?: OperationParamsMap["mlb-statcast-fielding-run-value"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastFirstBaseReceiving(params?: OperationParamsMap["mlb-statcast-first-base-receiving"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastFirstBaseReceivingDetails(params: OperationParamsMap["mlb-statcast-first-base-receiving-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastHomeRuns(params?: OperationParamsMap["mlb-statcast-home-runs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastHomeRunsDetails(params: OperationParamsMap["mlb-statcast-home-runs-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcast(params?: OperationParamsMap["mlb-statcast"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastOaa(params?: OperationParamsMap["mlb-statcast-oaa"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastParkFactors(params?: OperationParamsMap["mlb-statcast-park-factors"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPercentile(params?: OperationParamsMap["mlb-statcast-percentile"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchArsenal(params?: OperationParamsMap["mlb-statcast-pitch-arsenal"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchArsenalDetails(params: OperationParamsMap["mlb-statcast-pitch-arsenal-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchArsenals(params?: OperationParamsMap["mlb-statcast-pitch-arsenals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchMovement(params?: OperationParamsMap["mlb-statcast-pitch-movement"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchTempo(params?: OperationParamsMap["mlb-statcast-pitch-tempo"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchTempoPlayer(params: OperationParamsMap["mlb-statcast-pitch-tempo-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPitchTimer(params?: OperationParamsMap["mlb-statcast-pitch-timer"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastPlayerDetails(params: OperationParamsMap["mlb-statcast-player-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastRolling(params?: OperationParamsMap["mlb-statcast-rolling"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastRunValue(params?: OperationParamsMap["mlb-statcast-run-value"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastRunningGame(params?: OperationParamsMap["mlb-statcast-running-game"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastRunningGameDetails(params: OperationParamsMap["mlb-statcast-running-game-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastSprintSpeed(params?: OperationParamsMap["mlb-statcast-sprint-speed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastSprintSpeedTeams(params?: OperationParamsMap["mlb-statcast-sprint-speed-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastSwingPath(params?: OperationParamsMap["mlb-statcast-swing-path"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastSwingTiming(params?: OperationParamsMap["mlb-statcast-swing-timing"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastSwingTimingDetails(params: OperationParamsMap["mlb-statcast-swing-timing-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastTopPerformers(params?: OperationParamsMap["mlb-statcast-top-performers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statcastYearToYear(params?: OperationParamsMap["mlb-statcast-year-to-year"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamRoster(params: OperationParamsMap["mlb-team-roster"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamStats(params: OperationParamsMap["mlb-team-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params?: OperationParamsMap["mlb-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transactions(params: OperationParamsMap["mlb-transactions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discovery(params?: OperationParamsMap["mlb-discovery"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialFeed(params: OperationParamsMap["mlb-editorial-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["mlb-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gameBoxscore(params: OperationParamsMap["mlb-game-boxscore"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gamePlayByPlay(params: OperationParamsMap["mlb-game-play-by-play"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagueLeaders(params: OperationParamsMap["mlb-league-leaders"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagueStats(params: OperationParamsMap["mlb-league-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["mlb-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerStats(params: OperationParamsMap["mlb-player-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  prospectRankings(params?: OperationParamsMap["mlb-prospect-rankings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  prospectStats(params?: OperationParamsMap["mlb-prospect-stats"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params?: OperationParamsMap["mlb-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["mlb-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standings(params?: OperationParamsMap["mlb-standings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastAbsChallenges(params?: OperationParamsMap["mlb-statcast-abs-challenges"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastActiveSpin(params?: OperationParamsMap["mlb-statcast-active-spin"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastArmAngle(params?: OperationParamsMap["mlb-statcast-arm-angle"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastArmStrength(params?: OperationParamsMap["mlb-statcast-arm-strength"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastArmStrengthPlayer(params: OperationParamsMap["mlb-statcast-arm-strength-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastArmValue(params?: OperationParamsMap["mlb-statcast-arm-value"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastArmValueDetails(params: OperationParamsMap["mlb-statcast-arm-value-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastBaserunning(params: OperationParamsMap["mlb-statcast-baserunning"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastBatTracking(params?: OperationParamsMap["mlb-statcast-bat-tracking"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastBattedBall(params?: OperationParamsMap["mlb-statcast-batted-ball"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastBirthdayIndex(params?: OperationParamsMap["mlb-statcast-birthday-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherBlocking(params?: OperationParamsMap["mlb-statcast-catcher-blocking"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherBlockingDetails(params: OperationParamsMap["mlb-statcast-catcher-blocking-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherFraming(params?: OperationParamsMap["mlb-statcast-catcher-framing"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherFramingDetails(params: OperationParamsMap["mlb-statcast-catcher-framing-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherPopTime(params?: OperationParamsMap["mlb-statcast-catcher-pop-time"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherStance(params?: OperationParamsMap["mlb-statcast-catcher-stance"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherThrowing(params?: OperationParamsMap["mlb-statcast-catcher-throwing"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastCatcherThrowingDetails(params: OperationParamsMap["mlb-statcast-catcher-throwing-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastExpected(params?: OperationParamsMap["mlb-statcast-expected"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastFieldingRunValue(params?: OperationParamsMap["mlb-statcast-fielding-run-value"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastFirstBaseReceiving(params?: OperationParamsMap["mlb-statcast-first-base-receiving"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastFirstBaseReceivingDetails(params: OperationParamsMap["mlb-statcast-first-base-receiving-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastHomeRuns(params?: OperationParamsMap["mlb-statcast-home-runs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastHomeRunsDetails(params: OperationParamsMap["mlb-statcast-home-runs-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcast(params?: OperationParamsMap["mlb-statcast"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastOaa(params?: OperationParamsMap["mlb-statcast-oaa"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastParkFactors(params?: OperationParamsMap["mlb-statcast-park-factors"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPercentile(params?: OperationParamsMap["mlb-statcast-percentile"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchArsenal(params?: OperationParamsMap["mlb-statcast-pitch-arsenal"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchArsenalDetails(params: OperationParamsMap["mlb-statcast-pitch-arsenal-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchArsenals(params?: OperationParamsMap["mlb-statcast-pitch-arsenals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchMovement(params?: OperationParamsMap["mlb-statcast-pitch-movement"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchTempo(params?: OperationParamsMap["mlb-statcast-pitch-tempo"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchTempoPlayer(params: OperationParamsMap["mlb-statcast-pitch-tempo-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPitchTimer(params?: OperationParamsMap["mlb-statcast-pitch-timer"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastPlayerDetails(params: OperationParamsMap["mlb-statcast-player-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastRolling(params?: OperationParamsMap["mlb-statcast-rolling"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastRunValue(params?: OperationParamsMap["mlb-statcast-run-value"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastRunningGame(params?: OperationParamsMap["mlb-statcast-running-game"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastRunningGameDetails(params: OperationParamsMap["mlb-statcast-running-game-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastSprintSpeed(params?: OperationParamsMap["mlb-statcast-sprint-speed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastSprintSpeedTeams(params?: OperationParamsMap["mlb-statcast-sprint-speed-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastSwingPath(params?: OperationParamsMap["mlb-statcast-swing-path"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastSwingTiming(params?: OperationParamsMap["mlb-statcast-swing-timing"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastSwingTimingDetails(params: OperationParamsMap["mlb-statcast-swing-timing-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastTopPerformers(params?: OperationParamsMap["mlb-statcast-top-performers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statcastYearToYear(params?: OperationParamsMap["mlb-statcast-year-to-year"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamRoster(params: OperationParamsMap["mlb-team-roster"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamStats(params: OperationParamsMap["mlb-team-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params?: OperationParamsMap["mlb-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transactions(params: OperationParamsMap["mlb-transactions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  discovery(...args: OperationRequestArgs<"mlb-discovery">): Promise<OperationResponseMap["mlb-discovery"]>;
  editorialFeed(...args: OperationRequestArgs<"mlb-editorial-feed">): Promise<OperationResponseMap["mlb-editorial-feed"]>;
  game(...args: OperationRequestArgs<"mlb-game">): Promise<OperationResponseMap["mlb-game"]>;
  gameBoxscore(...args: OperationRequestArgs<"mlb-game-boxscore">): Promise<OperationResponseMap["mlb-game-boxscore"]>;
  gamePlayByPlay(...args: OperationRequestArgs<"mlb-game-play-by-play">): Promise<OperationResponseMap["mlb-game-play-by-play"]>;
  leagueLeaders(...args: OperationRequestArgs<"mlb-league-leaders">): Promise<OperationResponseMap["mlb-league-leaders"]>;
  leagueStats(...args: OperationRequestArgs<"mlb-league-stats">): Promise<OperationResponseMap["mlb-league-stats"]>;
  player(...args: OperationRequestArgs<"mlb-player">): Promise<OperationResponseMap["mlb-player"]>;
  playerStats(...args: OperationRequestArgs<"mlb-player-stats">): Promise<OperationResponseMap["mlb-player-stats"]>;
  prospectRankings(...args: OperationRequestArgs<"mlb-prospect-rankings">): Promise<OperationResponseMap["mlb-prospect-rankings"]>;
  prospectStats(...args: OperationRequestArgs<"mlb-prospect-stats">): Promise<OperationResponseMap["mlb-prospect-stats"]>;
  schedule(...args: OperationRequestArgs<"mlb-schedule">): Promise<OperationResponseMap["mlb-schedule"]>;
  search(...args: OperationRequestArgs<"mlb-search">): Promise<OperationResponseMap["mlb-search"]>;
  standings(...args: OperationRequestArgs<"mlb-standings">): Promise<OperationResponseMap["mlb-standings"]>;
  statcastAbsChallenges(...args: OperationRequestArgs<"mlb-statcast-abs-challenges">): Promise<OperationResponseMap["mlb-statcast-abs-challenges"]>;
  statcastActiveSpin(...args: OperationRequestArgs<"mlb-statcast-active-spin">): Promise<OperationResponseMap["mlb-statcast-active-spin"]>;
  statcastArmAngle(...args: OperationRequestArgs<"mlb-statcast-arm-angle">): Promise<OperationResponseMap["mlb-statcast-arm-angle"]>;
  statcastArmStrength(...args: OperationRequestArgs<"mlb-statcast-arm-strength">): Promise<OperationResponseMap["mlb-statcast-arm-strength"]>;
  statcastArmStrengthPlayer(...args: OperationRequestArgs<"mlb-statcast-arm-strength-player">): Promise<OperationResponseMap["mlb-statcast-arm-strength-player"]>;
  statcastArmValue(...args: OperationRequestArgs<"mlb-statcast-arm-value">): Promise<OperationResponseMap["mlb-statcast-arm-value"]>;
  statcastArmValueDetails(...args: OperationRequestArgs<"mlb-statcast-arm-value-details">): Promise<OperationResponseMap["mlb-statcast-arm-value-details"]>;
  statcastBaserunning(...args: OperationRequestArgs<"mlb-statcast-baserunning">): Promise<OperationResponseMap["mlb-statcast-baserunning"]>;
  statcastBatTracking(...args: OperationRequestArgs<"mlb-statcast-bat-tracking">): Promise<OperationResponseMap["mlb-statcast-bat-tracking"]>;
  statcastBattedBall(...args: OperationRequestArgs<"mlb-statcast-batted-ball">): Promise<OperationResponseMap["mlb-statcast-batted-ball"]>;
  statcastBirthdayIndex(...args: OperationRequestArgs<"mlb-statcast-birthday-index">): Promise<OperationResponseMap["mlb-statcast-birthday-index"]>;
  statcastCatcherBlocking(...args: OperationRequestArgs<"mlb-statcast-catcher-blocking">): Promise<OperationResponseMap["mlb-statcast-catcher-blocking"]>;
  statcastCatcherBlockingDetails(...args: OperationRequestArgs<"mlb-statcast-catcher-blocking-details">): Promise<OperationResponseMap["mlb-statcast-catcher-blocking-details"]>;
  statcastCatcherFraming(...args: OperationRequestArgs<"mlb-statcast-catcher-framing">): Promise<OperationResponseMap["mlb-statcast-catcher-framing"]>;
  statcastCatcherFramingDetails(...args: OperationRequestArgs<"mlb-statcast-catcher-framing-details">): Promise<OperationResponseMap["mlb-statcast-catcher-framing-details"]>;
  statcastCatcherPopTime(...args: OperationRequestArgs<"mlb-statcast-catcher-pop-time">): Promise<OperationResponseMap["mlb-statcast-catcher-pop-time"]>;
  statcastCatcherStance(...args: OperationRequestArgs<"mlb-statcast-catcher-stance">): Promise<OperationResponseMap["mlb-statcast-catcher-stance"]>;
  statcastCatcherThrowing(...args: OperationRequestArgs<"mlb-statcast-catcher-throwing">): Promise<OperationResponseMap["mlb-statcast-catcher-throwing"]>;
  statcastCatcherThrowingDetails(...args: OperationRequestArgs<"mlb-statcast-catcher-throwing-details">): Promise<OperationResponseMap["mlb-statcast-catcher-throwing-details"]>;
  statcastExpected(...args: OperationRequestArgs<"mlb-statcast-expected">): Promise<OperationResponseMap["mlb-statcast-expected"]>;
  statcastFieldingRunValue(...args: OperationRequestArgs<"mlb-statcast-fielding-run-value">): Promise<OperationResponseMap["mlb-statcast-fielding-run-value"]>;
  statcastFirstBaseReceiving(...args: OperationRequestArgs<"mlb-statcast-first-base-receiving">): Promise<OperationResponseMap["mlb-statcast-first-base-receiving"]>;
  statcastFirstBaseReceivingDetails(...args: OperationRequestArgs<"mlb-statcast-first-base-receiving-details">): Promise<OperationResponseMap["mlb-statcast-first-base-receiving-details"]>;
  statcastHomeRuns(...args: OperationRequestArgs<"mlb-statcast-home-runs">): Promise<OperationResponseMap["mlb-statcast-home-runs"]>;
  statcastHomeRunsDetails(...args: OperationRequestArgs<"mlb-statcast-home-runs-details">): Promise<OperationResponseMap["mlb-statcast-home-runs-details"]>;
  statcast(...args: OperationRequestArgs<"mlb-statcast">): Promise<OperationResponseMap["mlb-statcast"]>;
  statcastOaa(...args: OperationRequestArgs<"mlb-statcast-oaa">): Promise<OperationResponseMap["mlb-statcast-oaa"]>;
  statcastParkFactors(...args: OperationRequestArgs<"mlb-statcast-park-factors">): Promise<OperationResponseMap["mlb-statcast-park-factors"]>;
  statcastPercentile(...args: OperationRequestArgs<"mlb-statcast-percentile">): Promise<OperationResponseMap["mlb-statcast-percentile"]>;
  statcastPitchArsenal(...args: OperationRequestArgs<"mlb-statcast-pitch-arsenal">): Promise<OperationResponseMap["mlb-statcast-pitch-arsenal"]>;
  statcastPitchArsenalDetails(...args: OperationRequestArgs<"mlb-statcast-pitch-arsenal-details">): Promise<OperationResponseMap["mlb-statcast-pitch-arsenal-details"]>;
  statcastPitchArsenals(...args: OperationRequestArgs<"mlb-statcast-pitch-arsenals">): Promise<OperationResponseMap["mlb-statcast-pitch-arsenals"]>;
  statcastPitchMovement(...args: OperationRequestArgs<"mlb-statcast-pitch-movement">): Promise<OperationResponseMap["mlb-statcast-pitch-movement"]>;
  statcastPitchTempo(...args: OperationRequestArgs<"mlb-statcast-pitch-tempo">): Promise<OperationResponseMap["mlb-statcast-pitch-tempo"]>;
  statcastPitchTempoPlayer(...args: OperationRequestArgs<"mlb-statcast-pitch-tempo-player">): Promise<OperationResponseMap["mlb-statcast-pitch-tempo-player"]>;
  statcastPitchTimer(...args: OperationRequestArgs<"mlb-statcast-pitch-timer">): Promise<OperationResponseMap["mlb-statcast-pitch-timer"]>;
  statcastPlayerDetails(...args: OperationRequestArgs<"mlb-statcast-player-details">): Promise<OperationResponseMap["mlb-statcast-player-details"]>;
  statcastRolling(...args: OperationRequestArgs<"mlb-statcast-rolling">): Promise<OperationResponseMap["mlb-statcast-rolling"]>;
  statcastRunValue(...args: OperationRequestArgs<"mlb-statcast-run-value">): Promise<OperationResponseMap["mlb-statcast-run-value"]>;
  statcastRunningGame(...args: OperationRequestArgs<"mlb-statcast-running-game">): Promise<OperationResponseMap["mlb-statcast-running-game"]>;
  statcastRunningGameDetails(...args: OperationRequestArgs<"mlb-statcast-running-game-details">): Promise<OperationResponseMap["mlb-statcast-running-game-details"]>;
  statcastSprintSpeed(...args: OperationRequestArgs<"mlb-statcast-sprint-speed">): Promise<OperationResponseMap["mlb-statcast-sprint-speed"]>;
  statcastSprintSpeedTeams(...args: OperationRequestArgs<"mlb-statcast-sprint-speed-teams">): Promise<OperationResponseMap["mlb-statcast-sprint-speed-teams"]>;
  statcastSwingPath(...args: OperationRequestArgs<"mlb-statcast-swing-path">): Promise<OperationResponseMap["mlb-statcast-swing-path"]>;
  statcastSwingTiming(...args: OperationRequestArgs<"mlb-statcast-swing-timing">): Promise<OperationResponseMap["mlb-statcast-swing-timing"]>;
  statcastSwingTimingDetails(...args: OperationRequestArgs<"mlb-statcast-swing-timing-details">): Promise<OperationResponseMap["mlb-statcast-swing-timing-details"]>;
  statcastTopPerformers(...args: OperationRequestArgs<"mlb-statcast-top-performers">): Promise<OperationResponseMap["mlb-statcast-top-performers"]>;
  statcastYearToYear(...args: OperationRequestArgs<"mlb-statcast-year-to-year">): Promise<OperationResponseMap["mlb-statcast-year-to-year"]>;
  teamRoster(...args: OperationRequestArgs<"mlb-team-roster">): Promise<OperationResponseMap["mlb-team-roster"]>;
  teamStats(...args: OperationRequestArgs<"mlb-team-stats">): Promise<OperationResponseMap["mlb-team-stats"]>;
  teams(...args: OperationRequestArgs<"mlb-teams">): Promise<OperationResponseMap["mlb-teams"]>;
  transactions(...args: OperationRequestArgs<"mlb-transactions">): Promise<OperationResponseMap["mlb-transactions"]>;
}
export { MLBClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MLBClient;
