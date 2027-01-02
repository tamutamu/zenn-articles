// Standalone exercise. Run "node practice.mjs" with Node.js 22.13+.
import assert from "node:assert/strict";
import { DatabaseSync } from "node:sqlite";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const shipping = subtotal => subtotal >= 5000 ? 0 : 600;

function confirmOrder(db, subtotal) {
  const fee = subtotal > 5000 ? 0 : 600; // ここを1行だけ直す
  db.prepare("INSERT INTO orders VALUES (?)").run(subtotal + fee);
}

assert.deepEqual([4999, 5000, 5001].map(shipping), [600, 0, 0]);
console.log("単体テスト　合格");

const dir = mkdtempSync(join(tmpdir(), "practice-"));
try {
  const db = new DatabaseSync(join(dir, "orders.db"));
  try {
    db.exec("CREATE TABLE orders (total INTEGER NOT NULL)");
    confirmOrder(db, 5000);
    const { total } = db.prepare("SELECT total FROM orders").get();
    console.log("保存額　" + total + "円（期待値 5000円）");
    assert.equal(total, 5000);
    console.log("受入テスト　合格");
  } finally {
    db.close();
  }
} finally {
  rmSync(dir, { recursive: true, force: true });
}
