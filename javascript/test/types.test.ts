import { OpenF1Client } from "../src/index.js";

const client = new OpenF1Client({ apiKey: "test-key" });
void client.carData({});
void client.request("openf1-car-data", {});
const streamResponse: Promise<Response> = client.request("openf1-car-data", {}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("openf1-car-data", {}, { responseType: "stream" });
const directStream: Promise<Response> = client.carData({}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("openf1-car-data", {"session_key": "sample", "meeting_key": "sample", "driver_number": 1, "date_from": "sample", "date_to": "sample", "speed_gte": 1, "speed_lte": 1, "rpm_gte": 1, "rpm_lte": 1, "throttle_gte": 1, "throttle_lte": 1, "n_gear": 1, "drs": 1, "brake": 1, "filter": ["sample"]}, { responseType: "text" });
const rawText: Promise<string> = client.request("openf1-car-data", {}, { responseType: "text" });
void rawText;


void client.carData();
void client.request("openf1-car-data");
// @ts-expect-error Only operation IDs in this platform are accepted.
void client.request("__unknown_platform_operation__", {});
