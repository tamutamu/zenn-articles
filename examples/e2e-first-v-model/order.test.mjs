import test from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { once } from "node:events";

const shipping = subtotal => subtotal >= 5000 ? 0 : 600;

test("送料の境界", () => {
  assert.deepEqual([4999, 5000, 5001].map(shipping), [600, 0, 0]);
});

test("注文確認と注文履歴の金額", async t => {
  const orders = [];
  const server = createServer((req, res) => {
    const url = new URL(req.url, "http://localhost");
    const subtotal = Number(url.searchParams.get("subtotal"));
    if (req.method === "GET" && url.pathname === "/quote") {
      return res.end(JSON.stringify(subtotal + shipping(subtotal)));
    }
    if (req.method === "POST" && url.pathname === "/orders") {
      // 旧ルールが注文確定処理にだけ残った状況を再現する
      const fee = process.env.DEMO_BUG === "1"
        ? (subtotal > 5000 ? 0 : 600)
        : shipping(subtotal);
      orders.push(subtotal + fee);
      return res.end("OK");
    }
    if (req.method === "GET" && url.pathname === "/orders") {
      return res.end(JSON.stringify(orders));
    }
    res.writeHead(404).end();
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  t.after(() => server.close());
  const base = "http://127.0.0.1:" + server.address().port;
  const quote = await fetch(base + "/quote?subtotal=5000");
  assert.equal(await quote.json(), 5000);
  const order = await fetch(base + "/orders?subtotal=5000", {method:"POST"});
  assert.equal(order.status, 200);
  const history = await fetch(base + "/orders");
  assert.deepEqual(await history.json(), [5000]);
});
