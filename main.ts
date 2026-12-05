// Entrypoint for the make.fun bounty "Sum up 5 December's world news in one
// image" (news-image-20261205). Copies the front page drawn by
// tools/render.py into the output folder, byte for byte, so both grader
// runs write identical output. The output directory is created only when
// missing and is never deleted: the grader mounts it.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(outDir)) {
  mkdirSync(outDir, { recursive: true });
}
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
