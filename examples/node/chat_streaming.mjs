/**
 * Streaming chat with Step 3.5 Flash.
 *
 * Setup:
 *   npm install openai
 *   export OPENROUTER_API_KEY="sk-or-..."
 *
 * Usage:
 *   node examples/node/chat_streaming.mjs
 */

import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.OPENROUTER_API_KEY,
  baseURL: "https://openrouter.ai/api/v1",
});

const stream = await client.chat.completions.create({
  model: "stepfun/step-3.5-flash:free",
  messages: [{ role: "user", content: "Write a haiku about programming." }],
  stream: true,
  temperature: 0.6,
  top_p: 0.95,
});

for await (const chunk of stream) {
  const content = chunk.choices[0]?.delta?.content;
  if (content) {
    process.stdout.write(content);
  }
}
console.log();
