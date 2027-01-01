import assert from "node:assert/strict";
import { once } from "node:events";
import { createServer, type Server } from "node:http";
import type { AddressInfo } from "node:net";
import { test } from "node:test";
import { createApp } from "./app.ts";

async function start(server: Server): Promise<string> {
  await once(server.listen(0), "listening");
  return `http://127.0.0.1:${(server.address() as AddressInfo).port}`;
}

test("checkout maps Order API responses", async (t) => {
  let upstreamStatus = 201;
  const received: string[] = [];
  const orderApi = createServer(async (req, res) => {
    let body = "";
    for await (const chunk of req) body += chunk;
    received.push(`${req.method} ${req.url} ${body}`);
    res.writeHead(upstreamStatus).end('{"orderId":"o-1"}');
  });
  const app = createApp(await start(orderApi));
  const appUrl = await start(app);
  t.after(() => {
    app.close();
    orderApi.close();
  });

  for (const [from, to] of [[201, 201], [400, 400], [500, 502]]) {
    upstreamStatus = from;
    const res = await fetch(`${appUrl}/checkout`, { method: "POST", body: '{"amountCents":1}' });
    assert.equal(res.status, to);
    assert.equal(received.at(-1), 'POST /v1/orders {"amountCents":1}');
    if (to === 201) assert.equal(await res.text(), '{"orderId":"o-1"}');
  }
});
