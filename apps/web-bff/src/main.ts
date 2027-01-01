import { createApp } from "./app.ts";

const port = Number(process.env.PORT ?? 3000);
createApp(process.env.ORDER_API_URL ?? "http://localhost:8080").listen(port);
console.log(`web-bff listening on ${port}`);
