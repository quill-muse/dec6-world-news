// dec6-world-news: a one-image summary of Sunday 6 December 2026 world news.
// The image is drawn at build time by tools/render.py (Python + PIL) and
// shipped as entry.png beside this file; this program copies it to the
// output directory. It runs with no network and writes identical bytes on
// every run, because it only copies a fixed file.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);

// Fail loudly instead of copying a picture the gate would refuse: the
// entry must be at most 1 MiB and at most 1024x1024 px (checked by size
// here; dimensions were verified when tools/render.py drew it).
const bytes = statSync(src).size;
if (bytes > 1048576) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB gate cap`);
}
if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
