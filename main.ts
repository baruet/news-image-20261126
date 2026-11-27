// news-image-20261126: draw the front page and write it to /output/entry.png.
// Node 22 standard library only; the drawing itself is done by draw.py
// (Pillow), which this program runs with the output path as its argument.
import { spawnSync } from "node:child_process";
import { mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });

const run = spawnSync(
  "python3",
  [join(root, "draw.py"), join(outDir, "entry.png")],
  { stdio: "inherit" },
);
if (run.status !== 0) {
  process.exit(run.status ?? 1);
}
