import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class OpenF1Client extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-openf1-js/0.1.0" });
    this["carData"] = (...args) => this.request("openf1-car-data", ...args);
    this["championshipDrivers"] = (...args) => this.request("openf1-championship-drivers", ...args);
    this["championshipTeams"] = (...args) => this.request("openf1-championship-teams", ...args);
    this["drivers"] = (...args) => this.request("openf1-drivers", ...args);
    this["intervals"] = (...args) => this.request("openf1-intervals", ...args);
    this["laps"] = (...args) => this.request("openf1-laps", ...args);
    this["location"] = (...args) => this.request("openf1-location", ...args);
    this["meetings"] = (...args) => this.request("openf1-meetings", ...args);
    this["overtakes"] = (...args) => this.request("openf1-overtakes", ...args);
    this["pit"] = (...args) => this.request("openf1-pit", ...args);
    this["position"] = (...args) => this.request("openf1-position", ...args);
    this["raceControl"] = (...args) => this.request("openf1-race-control", ...args);
    this["sessionResult"] = (...args) => this.request("openf1-session-result", ...args);
    this["sessions"] = (...args) => this.request("openf1-sessions", ...args);
    this["startingGrid"] = (...args) => this.request("openf1-starting-grid", ...args);
    this["stints"] = (...args) => this.request("openf1-stints", ...args);
    this["teamRadio"] = (...args) => this.request("openf1-team-radio", ...args);
    this["weather"] = (...args) => this.request("openf1-weather", ...args);
  }
}

export { OpenF1Client as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default OpenF1Client;
