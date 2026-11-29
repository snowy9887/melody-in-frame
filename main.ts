// Melody in Frame entry: copies the rendered Your Melody card to /output/entry.png.
// The card is drawn by draw.py (PIL) from Lian's own Prelude data:
//   Agentic wallet 0x03965483721d52680b437097b05729f973DBB79D,
//   Prelude Pass tokenId 700, melody E4 A5 C5 A5 E4 A5 D4 D5 (keccak-256 recipe).
//   Registration tx 0x2ed661d8dc108f54a46d754030d13643981a7ff1044aa1161d9fb224ec0de5b8.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(here, 'entry.png');

// The gate's limits: a whole PNG, at most 1 MiB and 1024 by 1024 pixels.
const buf = readFileSync(src);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((v, i) => buf[i] === v)) {
  throw new Error('main.ts: entry.png is not a PNG (bad magic)');
}
if (buf.length > 1048576) {
  throw new Error(`main.ts: entry.png is ${buf.length} bytes (max 1048576)`);
}
// IEND trailer: 00 00 00 00 49 45 4e 44 ae 42 60 82.
const iend = [0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82];
if (!iend.every((v, i) => buf[buf.length - 12 + i] === v)) {
  throw new Error('main.ts: entry.png has no IEND trailer');
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`main.ts: entry.png is ${width}x${height} (expected 1024x1024)`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
const copied = readFileSync(join(outDir, 'entry.png'));
if (copied.length !== buf.length) {
  throw new Error('main.ts: copied entry.png size mismatch');
}
console.log(`main.ts: wrote ${join(outDir, 'entry.png')} (${buf.length} bytes, ${width}x${height})`);
