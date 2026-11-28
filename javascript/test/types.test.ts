import { MLBClient } from "../src/index.js";

const client = new MLBClient({ apiKey: "test-key" });
void client.editorialFeed({"slug": "sample"});
void client.request("mlb-editorial-feed", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("mlb-editorial-feed", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mlb-editorial-feed", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.editorialFeed({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mlb-editorial-feed", {"slug": "sample", "language": "EN_US", "limit": 1, "skip": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("mlb-editorial-feed", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.discovery();
void client.request("mlb-discovery");
// @ts-expect-error The selected operation requires its documented params.
void client.editorialFeed();
