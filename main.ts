// news-image-20261206 — "The World in One Day", Sunday 6 December 2026.
//
// The entry is a program that writes one image of the day's news to
// /output/entry.png. The image is rendered by render.py (Pillow, no
// network, fixed coordinates) and stored beside this file as entry.png;
// this program copies it to the output directory. It runs under Node 22
// with only the standard library. Outside the grader, MAKEFUN_OUTPUT_DIR
// stands in for /output:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = join(here, 'entry.png');

const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
  process.exit(1);
}

copyFileSync(source, join(outDir, 'entry.png'));
console.log(`copied entry.png (${bytes} bytes, 1024x1024) to ${outDir}`);
