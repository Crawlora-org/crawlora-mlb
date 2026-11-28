import { MLBClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MLBClient({ apiKey });

  const discovery = await client.discovery({  });
  console.log("discovery", discovery);
  const editorialFeed = await client.editorialFeed({ slug: "mlb" });
  console.log("editorialFeed", editorialFeed);
