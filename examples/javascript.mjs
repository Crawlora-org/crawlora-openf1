import { OpenF1Client } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new OpenF1Client({ apiKey });

  const meetings = await client.meetings({ year: 2025, country_name: "Japan" });
  console.log("meetings", meetings);
  const sessions = await client.sessions({ year: 2025, country_name: "Japan" });
  console.log("sessions", sessions);
