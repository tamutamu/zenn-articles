import { DatabaseSync } from "node:sqlite";
import { createServer } from "node:http";
import { once } from "node:events";

export const shipping = subtotal => subtotal >= 5000 ? 0 : 600;

export async function start(file) {
  const db = new DatabaseSync(file);
  db.exec("CREATE TABLE orders (total INTEGER NOT NULL)");
  const server = createServer((req, res) => {
    const url = new URL(req.url, "http://localhost");
    const subtotal = Number(url.searchParams.get("subtotal"));
    if (req.method === "GET" && url.pathname === "/quote") {
      return res.end(JSON.stringify(subtotal + shipping(subtotal)));
    }
    if (req.method === "POST" && url.pathname === "/orders") {
      const fee = shipping(subtotal);
      db.prepare("INSERT INTO orders VALUES (?)").run(subtotal + fee);
      return res.writeHead(201).end();
    }
    res.writeHead(404).end();
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  return {
    base: "http://127.0.0.1:" + server.address().port,
    close: () => { server.close(); db.close(); }
  };
}
