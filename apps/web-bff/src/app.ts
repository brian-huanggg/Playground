import { createServer, type Server } from "node:http";

const MAX_BODY_BYTES = 65_536;

/** Forwards checkout requests to the Order API over HTTP, never by import. */
export function createApp(orderApiUrl: string): Server {
  return createServer(async (req, res) => {
    const reply = (status: number, body: string) => {
      res.writeHead(status, { "content-type": "application/json" }).end(body);
    };
    if (req.method !== "POST" || req.url !== "/checkout") {
      return reply(404, '{"error":"not found"}');
    }
    try {
      const chunks: Buffer[] = [];
      let size = 0;
      for await (const chunk of req) {
        size += chunk.length;
        if (size > MAX_BODY_BYTES) return reply(413, '{"error":"too large"}');
        chunks.push(chunk);
      }
      const upstream = await fetch(new URL("/v1/orders", orderApiUrl), {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: Buffer.concat(chunks).toString(),
        signal: AbortSignal.timeout(3000),
      });
      if (upstream.status === 201) return reply(201, await upstream.text());
      const status = upstream.status === 400 ? 400 : 502;
      return reply(status, '{"error":"order not placed"}');
    } catch (error) {
      console.error(error);
      return reply(502, '{"error":"order service unavailable"}');
    }
  });
}
