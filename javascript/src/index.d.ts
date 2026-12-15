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

export class OpenF1Client extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  carData(params?: OperationParamsMap["openf1-car-data"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  championshipDrivers(params?: OperationParamsMap["openf1-championship-drivers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  championshipTeams(params?: OperationParamsMap["openf1-championship-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  drivers(params?: OperationParamsMap["openf1-drivers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  intervals(params?: OperationParamsMap["openf1-intervals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  laps(params?: OperationParamsMap["openf1-laps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  location(params?: OperationParamsMap["openf1-location"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  meetings(params?: OperationParamsMap["openf1-meetings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  overtakes(params?: OperationParamsMap["openf1-overtakes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pit(params?: OperationParamsMap["openf1-pit"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  position(params?: OperationParamsMap["openf1-position"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  raceControl(params?: OperationParamsMap["openf1-race-control"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sessionResult(params?: OperationParamsMap["openf1-session-result"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sessions(params?: OperationParamsMap["openf1-sessions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  startingGrid(params?: OperationParamsMap["openf1-starting-grid"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stints(params?: OperationParamsMap["openf1-stints"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamRadio(params?: OperationParamsMap["openf1-team-radio"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  weather(params?: OperationParamsMap["openf1-weather"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  carData(params?: OperationParamsMap["openf1-car-data"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  championshipDrivers(params?: OperationParamsMap["openf1-championship-drivers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  championshipTeams(params?: OperationParamsMap["openf1-championship-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  drivers(params?: OperationParamsMap["openf1-drivers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  intervals(params?: OperationParamsMap["openf1-intervals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  laps(params?: OperationParamsMap["openf1-laps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  location(params?: OperationParamsMap["openf1-location"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  meetings(params?: OperationParamsMap["openf1-meetings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  overtakes(params?: OperationParamsMap["openf1-overtakes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pit(params?: OperationParamsMap["openf1-pit"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  position(params?: OperationParamsMap["openf1-position"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  raceControl(params?: OperationParamsMap["openf1-race-control"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sessionResult(params?: OperationParamsMap["openf1-session-result"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sessions(params?: OperationParamsMap["openf1-sessions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  startingGrid(params?: OperationParamsMap["openf1-starting-grid"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stints(params?: OperationParamsMap["openf1-stints"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamRadio(params?: OperationParamsMap["openf1-team-radio"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  weather(params?: OperationParamsMap["openf1-weather"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  carData(...args: OperationRequestArgs<"openf1-car-data">): Promise<OperationResponseMap["openf1-car-data"]>;
  championshipDrivers(...args: OperationRequestArgs<"openf1-championship-drivers">): Promise<OperationResponseMap["openf1-championship-drivers"]>;
  championshipTeams(...args: OperationRequestArgs<"openf1-championship-teams">): Promise<OperationResponseMap["openf1-championship-teams"]>;
  drivers(...args: OperationRequestArgs<"openf1-drivers">): Promise<OperationResponseMap["openf1-drivers"]>;
  intervals(...args: OperationRequestArgs<"openf1-intervals">): Promise<OperationResponseMap["openf1-intervals"]>;
  laps(...args: OperationRequestArgs<"openf1-laps">): Promise<OperationResponseMap["openf1-laps"]>;
  location(...args: OperationRequestArgs<"openf1-location">): Promise<OperationResponseMap["openf1-location"]>;
  meetings(...args: OperationRequestArgs<"openf1-meetings">): Promise<OperationResponseMap["openf1-meetings"]>;
  overtakes(...args: OperationRequestArgs<"openf1-overtakes">): Promise<OperationResponseMap["openf1-overtakes"]>;
  pit(...args: OperationRequestArgs<"openf1-pit">): Promise<OperationResponseMap["openf1-pit"]>;
  position(...args: OperationRequestArgs<"openf1-position">): Promise<OperationResponseMap["openf1-position"]>;
  raceControl(...args: OperationRequestArgs<"openf1-race-control">): Promise<OperationResponseMap["openf1-race-control"]>;
  sessionResult(...args: OperationRequestArgs<"openf1-session-result">): Promise<OperationResponseMap["openf1-session-result"]>;
  sessions(...args: OperationRequestArgs<"openf1-sessions">): Promise<OperationResponseMap["openf1-sessions"]>;
  startingGrid(...args: OperationRequestArgs<"openf1-starting-grid">): Promise<OperationResponseMap["openf1-starting-grid"]>;
  stints(...args: OperationRequestArgs<"openf1-stints">): Promise<OperationResponseMap["openf1-stints"]>;
  teamRadio(...args: OperationRequestArgs<"openf1-team-radio">): Promise<OperationResponseMap["openf1-team-radio"]>;
  weather(...args: OperationRequestArgs<"openf1-weather">): Promise<OperationResponseMap["openf1-weather"]>;
}
export { OpenF1Client as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default OpenF1Client;
