# @crawlora-org/mlb — MLB API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted MLB API.
It exposes 66 API endpoints for game schedules and details, box scores, standings, player and team statistics, news, and league discovery through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-homepage). It does not run a browser or scrape MLB locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by MLB or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-pricing)

## Install

```sh
npm install @crawlora-org/mlb
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MLBClient } from "@crawlora-org/mlb";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MLBClient({ apiKey });
const result1 = await client.discovery({});
console.log(result1);
const result2 = await client.editorialFeed({ slug: "mlb" });
console.log(result2);
```

The client also exports `Client` as an alias for `MLBClient`. Operation
methods are available directly in camelCase and through the `mlb`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-mlb/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-mlb/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported MLB API endpoints

This package exposes each route below as a direct method and through the `mlb` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mlb/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mlb/discovery` | `mlb-discovery` | Discover MLB sections and Stats API values |
| `GET` | `/mlb/editorial-feed` | `mlb-editorial-feed` | Get an MLB.com editorial feed |
| `GET` | `/mlb/game` | `mlb-game` | Get an MLB game feed |
| `GET` | `/mlb/game-boxscore` | `mlb-game-boxscore` | Get an MLB player boxscore |
| `GET` | `/mlb/game-play-by-play` | `mlb-game-play-by-play` | Get MLB game play-by-play |
| `GET` | `/mlb/league-leaders` | `mlb-league-leaders` | Get MLB league leaders |
| `GET` | `/mlb/league-stats` | `mlb-league-stats` | Get ranked MLB league statistics |
| `GET` | `/mlb/player` | `mlb-player` | Get an MLB player |
| `GET` | `/mlb/player-stats` | `mlb-player-stats` | Get MLB player season statistics |
| `GET` | `/mlb/prospect-rankings` | `mlb-prospect-rankings` | Get MLB Pipeline curated prospect rankings |
| `GET` | `/mlb/prospect-stats` | `mlb-prospect-stats` | Get MLB Pipeline prospect statistics and rankings |
| `GET` | `/mlb/schedule` | `mlb-schedule` | Get the MLB schedule and scores |
| `GET` | `/mlb/search` | `mlb-search` | Search MLB players, teams, and content topics |
| `GET` | `/mlb/standings` | `mlb-standings` | Get MLB standings |
| `GET` | `/mlb/statcast-abs-challenges` | `mlb-statcast-abs-challenges` | Get Baseball Savant ABS challenge rankings |
| `GET` | `/mlb/statcast-active-spin` | `mlb-statcast-active-spin` | Get Baseball Savant Active Spin rows |
| `GET` | `/mlb/statcast-arm-angle` | `mlb-statcast-arm-angle` | Get Baseball Savant Pitcher Arm Angle rows |
| `GET` | `/mlb/statcast-arm-strength` | `mlb-statcast-arm-strength` | Get Baseball Savant Arm Strength leaderboard data |
| `GET` | `/mlb/statcast-arm-strength-player` | `mlb-statcast-arm-strength-player` | Get Baseball Savant player throw details |
| `GET` | `/mlb/statcast-arm-value` | `mlb-statcast-arm-value` | Get Baseball Savant Extra Bases Run Value leaderboard data |
| `GET` | `/mlb/statcast-arm-value-details` | `mlb-statcast-arm-value-details` | Get expanded Baseball Savant Arm Value player plays |
| `GET` | `/mlb/statcast-baserunning` | `mlb-statcast-baserunning` | Get Baseball Savant baserunning leaderboard tables |
| `GET` | `/mlb/statcast-bat-tracking` | `mlb-statcast-bat-tracking` | Get Baseball Savant bat-tracking rows |
| `GET` | `/mlb/statcast-batted-ball` | `mlb-statcast-batted-ball` | Get Baseball Savant Batted Ball Profile rows |
| `GET` | `/mlb/statcast-birthday-index` | `mlb-statcast-birthday-index` | Get Baseball Savant Sarah Langs Birthday Index rows |
| `GET` | `/mlb/statcast-catcher-blocking` | `mlb-statcast-catcher-blocking` | Get Baseball Savant Catcher Blocking leaderboard rows |
| `GET` | `/mlb/statcast-catcher-blocking-details` | `mlb-statcast-catcher-blocking-details` | Get Baseball Savant Catcher Blocking play details |
| `GET` | `/mlb/statcast-catcher-framing` | `mlb-statcast-catcher-framing` | Get Baseball Savant Catcher Framing leaderboard rows |
| `GET` | `/mlb/statcast-catcher-framing-details` | `mlb-statcast-catcher-framing-details` | Get Baseball Savant Catcher Framing pitch-event details |
| `GET` | `/mlb/statcast-catcher-pop-time` | `mlb-statcast-catcher-pop-time` | Get Baseball Savant Catcher Pop Time leaderboard |
| `GET` | `/mlb/statcast-catcher-stance` | `mlb-statcast-catcher-stance` | Get Baseball Savant Catcher Stance rows |
| `GET` | `/mlb/statcast-catcher-throwing` | `mlb-statcast-catcher-throwing` | Get Baseball Savant Catcher Throwing leaderboard rows |
| `GET` | `/mlb/statcast-catcher-throwing-details` | `mlb-statcast-catcher-throwing-details` | Get Catcher Throwing attempt details |
| `GET` | `/mlb/statcast-expected` | `mlb-statcast-expected` | Get Baseball Savant Expected Statistics |
| `GET` | `/mlb/statcast-fielding-run-value` | `mlb-statcast-fielding-run-value` | Get Baseball Savant Fielding Run Value rows |
| `GET` | `/mlb/statcast-first-base-receiving` | `mlb-statcast-first-base-receiving` | Get Baseball Savant First Base Receiving leaderboards |
| `GET` | `/mlb/statcast-first-base-receiving-details` | `mlb-statcast-first-base-receiving-details` | Get a player's First Base Receiving play records |
| `GET` | `/mlb/statcast-home-runs` | `mlb-statcast-home-runs` | Get Baseball Savant Home Runs Tracking |
| `GET` | `/mlb/statcast-home-runs-details` | `mlb-statcast-home-runs-details` | Get Baseball Savant Home Runs play details |
| `GET` | `/mlb/statcast-leaders` | `mlb-statcast` | Get Baseball Savant Statcast leaderboard data |
| `GET` | `/mlb/statcast-oaa` | `mlb-statcast-oaa` | Get Baseball Savant Outs Above Average |
| `GET` | `/mlb/statcast-park-factors` | `mlb-statcast-park-factors` | Get Baseball Savant Statcast Park Factors rows |
| `GET` | `/mlb/statcast-percentile` | `mlb-statcast-percentile` | Get Baseball Savant Percentile Rankings |
| `GET` | `/mlb/statcast-pitch-arsenal` | `mlb-statcast-pitch-arsenal` | Get Baseball Savant Pitch Arsenal Stats |
| `GET` | `/mlb/statcast-pitch-arsenal-details` | `mlb-statcast-pitch-arsenal-details` | Get Baseball Savant Pitch Arsenal play details |
| `GET` | `/mlb/statcast-pitch-arsenals` | `mlb-statcast-pitch-arsenals` | Get Baseball Savant Pitch Arsenals |
| `GET` | `/mlb/statcast-pitch-movement` | `mlb-statcast-pitch-movement` | Get Baseball Savant Pitch Movement rows |
| `GET` | `/mlb/statcast-pitch-tempo` | `mlb-statcast-pitch-tempo` | Get Baseball Savant Pitch Tempo rows |
| `GET` | `/mlb/statcast-pitch-tempo-player` | `mlb-statcast-pitch-tempo-player` | Get a player's Pitch Tempo detail rows |
| `GET` | `/mlb/statcast-pitch-timer` | `mlb-statcast-pitch-timer` | Get Baseball Savant Pitch Timer infraction rows |
| `GET` | `/mlb/statcast-player-details` | `mlb-statcast-player-details` | Get expanded standard Baseball Savant Statcast player plays |
| `GET` | `/mlb/statcast-rolling` | `mlb-statcast-rolling` | Get Baseball Savant Rolling Windows rows |
| `GET` | `/mlb/statcast-run-value` | `mlb-statcast-run-value` | Get Baseball Savant Run Value rows |
| `GET` | `/mlb/statcast-running-game` | `mlb-statcast-running-game` | Get Baseball Savant Running Game leaderboards |
| `GET` | `/mlb/statcast-running-game-details` | `mlb-statcast-running-game-details` | Get Baseball Savant Running Game play details |
| `GET` | `/mlb/statcast-sprint-speed` | `mlb-statcast-sprint-speed` | Get Baseball Savant Sprint Speed player rows |
| `GET` | `/mlb/statcast-sprint-speed-teams` | `mlb-statcast-sprint-speed-teams` | Get Baseball Savant Sprint Speed team rows |
| `GET` | `/mlb/statcast-swing-path` | `mlb-statcast-swing-path` | Get Baseball Savant Swing Path and Attack Angle rows |
| `GET` | `/mlb/statcast-swing-timing` | `mlb-statcast-swing-timing` | Get Baseball Savant Swing Timing and Miss Distance rows |
| `GET` | `/mlb/statcast-swing-timing-details` | `mlb-statcast-swing-timing-details` | Get Baseball Savant Swing Timing player details |
| `GET` | `/mlb/statcast-top-performers` | `mlb-statcast-top-performers` | Get Baseball Savant Top Performers |
| `GET` | `/mlb/statcast-year-to-year` | `mlb-statcast-year-to-year` | Get Baseball Savant Year-to-Year Changes |
| `GET` | `/mlb/team-roster` | `mlb-team-roster` | Get an MLB team roster |
| `GET` | `/mlb/team-stats` | `mlb-team-stats` | Get MLB team season statistics |
| `GET` | `/mlb/teams` | `mlb-teams` | List MLB teams |
| `GET` | `/mlb/transactions` | `mlb-transactions` | List MLB transactions |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
