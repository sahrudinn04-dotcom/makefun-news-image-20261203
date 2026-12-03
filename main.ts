// World-news front page entry (Node 22, standard library only).
//
// The picture lives beside this file as entry.png — JPEG bytes under a .png
// name, because a photo-rich 1024x1024 page only stays under the 1 MiB cap
// as a JPEG, and the gate reads the format from the first bytes anyway.
// This program checks the picture against the gate limits, copies it to
// /output/entry.png, then reads the copy back and refuses to finish unless
// it matches the source byte for byte, so a truncated copy never gets graded.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const ENTRY = 'entry.png';
const OUT = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const BYTE_CAP = 1048576;
const SIDE_CAP = 1024;

const sourcePath = new URL(`./${ENTRY}`, import.meta.url);

if (!existsSync(sourcePath)) {
  console.error(`main.ts: ${ENTRY} is missing next to main.ts`);
  process.exit(1);
}
const bytes = readFileSync(sourcePath);
const size = measure(bytes);
const faults = [];
if (bytes.length > BYTE_CAP) faults.push(`${ENTRY} is ${bytes.length} bytes, past the ${BYTE_CAP}-byte cap`);
if (size === null) faults.push(`${ENTRY} is neither a PNG nor a JPEG (judged by its first bytes)`);
else if (size.w > SIDE_CAP || size.h > SIDE_CAP) faults.push(`${ENTRY} is ${size.w}x${size.h}, past the ${SIDE_CAP}x${SIDE_CAP} cap`);
if (faults.length > 0) {
  for (const fault of faults) console.error(`main.ts: ${fault}`);
  process.exit(1);
}

mkdirSync(OUT, { recursive: true });
const dest = join(OUT, ENTRY);
copyFileSync(sourcePath, dest);
const copied = readFileSync(dest);
if (!copied.equals(bytes)) {
  console.error(`main.ts: ${dest} does not match ${ENTRY} byte for byte`);
  process.exit(1);
}
console.log(`main.ts: ${ENTRY} (${bytes.length} bytes, ${size!.w}x${size!.h}) copied to ${dest}`);

/** Pixel size of a PNG (from IHDR) or a JPEG (from its first frame header). */
function measure(data: Buffer): { w: number; h: number } | null {
  const be16 = (at: number): number => (data[at] << 8) | data[at + 1];
  const be32 = (at: number): number =>
    ((data[at] << 24) | (data[at + 1] << 16) | (data[at + 2] << 8) | data[at + 3]) >>> 0;
  const pngHead = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (data.length >= 24 && pngHead.every((v, i) => data[i] === v) && data.subarray(12, 16).toString('latin1') === 'IHDR') {
    return { w: be32(16), h: be32(20) };
  }
  if (data.length < 3 || data[0] !== 0xff || data[1] !== 0xd8 || data[2] !== 0xff) return null;
  let pos = 2;
  while (pos + 9 <= data.length && data[pos] === 0xff) {
    const mark = data[pos + 1];
    if (mark === 0xff) pos += 1;
    else if (mark === 0x01 || (mark >= 0xd0 && mark <= 0xd8)) pos += 2;
    else if (mark >= 0xc0 && mark <= 0xcf && mark !== 0xc4 && mark !== 0xc8 && mark !== 0xcc) {
      return { w: be16(pos + 7), h: be16(pos + 5) };
    } else if (mark === 0xd9 || mark === 0xda) return null;
    else pos += 2 + be16(pos + 2);
  }
  return null;
}
