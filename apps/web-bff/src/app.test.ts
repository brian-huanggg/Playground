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
  const orderApi = createServer((_req, res) => res.writeHead(upstreamStatus).end("{}"));
  const app = createApp(await start(orderApi));
  const appUrl = await start(app);
  t.after(() => {
    app.close();
    orderApi.close();
  });

  for (const [from, to] of [[201, 201], [400, 400], [500, 502]]) {
    upstreamStatus = from;
    const res = await fetch(`${appUrl}/checkout`, { method: "POST", body: "{}" });
    assert.equal(res.status, to);
  }
});
