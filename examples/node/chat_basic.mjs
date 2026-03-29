/**
 * Basic chat with Step 3.5 Flash via OpenRouter.
 *
 * Setup:
 *   npm install openai
 *   export OPENROUTER_API_KEY="sk-or-..."
 *
 * Usage:
 *   node examples/node/chat_basic.mjs
 */

import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.OPENROUTER_API_KEY,
  baseURL: "https://openrouter.ai/api/v1",
});

const resp = await client.chat.completions.create({
  model: "stepfun/step-3.5-flash:free",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain quantum computing in 3 sentences." },
  ],
  temperature: 0.6,
  top_p: 0.95,
});

console.log(resp.choices[0].message.content);
