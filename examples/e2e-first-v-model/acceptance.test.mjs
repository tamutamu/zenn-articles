import test from "node:test";
import assert from "node:assert/strict";
import { DatabaseSync } from "node:sqlite";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { start } from "./order.mjs";

test("商品合計5,000円の見積額と保存額", async () => {
  const dir = mkdtempSync(join(tmpdir(), "order-"));
  try {
    const file = join(dir, "orders.db");
    const app = await start(file);
    try {
      const quote = await fetch(app.base + "/quote?subtotal=5000");
      assert.equal(quote.status, 200);
      assert.equal(await quote.json(), 5000);
      const result = await fetch(app.base + "/orders?subtotal=5000", {method:"POST"});
      assert.equal(result.status, 201);
    } finally {
      app.close();
    }
    const db = new DatabaseSync(file, {readOnly:true});
    try {
      const totals = db.prepare("SELECT total FROM orders").all().map(r => r.total);
      assert.deepEqual(totals, [5000]);
    } finally {
      db.close();
    }
  } finally {
    rmSync(dir, {recursive:true, force:true});
  }
});
