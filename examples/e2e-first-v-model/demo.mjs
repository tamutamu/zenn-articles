// Inject faults in temporary copies only. Normal test files stay unchanged.
import { mkdtempSync, readFileSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const cases = [
  ["A", true, true, 0],
  ["B", true, false, 1],
  ["C", false, false, 0],
];
for (const [name, bug, drift, expected] of cases) {
  const dir = mkdtempSync(join(tmpdir(), "order-demo-"));
  try {
    for (const file of ["order.mjs", "order.test.mjs", "acceptance.test.mjs"]) {
      let src = readFileSync(new URL(file, import.meta.url), "utf8");
      if (bug && file === "order.mjs")
        src = src.replace("const fee = shipping(subtotal);", "const fee = subtotal > 5000 ? 0 : 600;");
      if (drift && file === "acceptance.test.mjs")
        src = src.replace("totals, [5000]", "totals, [5600]");
      writeFileSync(join(dir, file), src);
    }
    const result = spawnSync(process.execPath,
      ["--test", "--test-reporter=tap", "order.test.mjs", "acceptance.test.mjs"],
      {cwd:dir, encoding:"utf8"});
    console.log(name, result.stdout);
    if (result.status !== expected || !result.stdout.includes("# pass " + (2-expected)) ||
        (expected && !/not ok .*商品合計/.test(result.stdout)) ||
        (expected && !result.stdout.includes("5600"))) {
      throw new Error(result.stderr || "Unexpected test result");
    }
  } finally {
    rmSync(dir, {recursive:true, force:true});
  }
}
