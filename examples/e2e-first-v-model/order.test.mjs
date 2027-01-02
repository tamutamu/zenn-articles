import test from "node:test";
import assert from "node:assert/strict";
import { shipping } from "./order.mjs";

test("送料の境界", () => {
  assert.deepEqual([4999, 5000, 5001].map(shipping), [600, 0, 0]);
});
