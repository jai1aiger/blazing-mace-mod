// generate-realistic-flame.js
// Node.js script to generate a realistic flame texture for the Flame Mace.
// Pure Node (fs, zlib) - no external dependencies. Produces a 64x128 RGBA PNG.
// Usage: node generate-realistic-flame.js

const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const WIDTH = 64;
const HEIGHT = 128;
const OUT = path.join(__dirname, 'mace_flame.png');

// ---- CRC32 ----
const CRC_TABLE = new Uint32Array(256);
for (let n = 0; n < 256; n++) {
  let c = n;
  for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
  CRC_TABLE[n] = c >>> 0;
}
function crc32(buf) {
  let c = 0xFFFFFFFF >>> 0;
  for (let i = 0; i < buf.length; i++) c = (CRC_TABLE[(c ^ buf[i]) & 0xFF] ^ (c >>> 8)) >>> 0;
  return (c ^ 0xFFFFFFFF) >>> 0;
}
function chunk(type, data) {
  const lenBuf = Buffer.alloc(4);
  lenBuf.writeUInt32BE(data.length, 0);
  const typeBuf = Buffer.from(type, 'ascii');
  const crcBuf = Buffer.alloc(4);
  crcBuf.writeUInt32BE(crc32(Buffer.concat([typeBuf, data])), 0);
  return Buffer.concat([lenBuf, typeBuf, data, crcBuf]);
}

// ---- Perlin-style value noise ----
const PERM = new Uint8Array(512);
function initPerm(seed) {
  for (let i = 0; i < 256; i++) PERM[i] = i;
  let s = seed >>> 0;
  for (let i = 255; i > 0; i--) {
    s = (s * 1103515245 + 12345) >>> 0;
    const j = (s >>> 16) % (i + 1);
    [PERM[i], PERM[j]] = [PERM[j], PERM[i]];
  }
  for (let i = 0; i < 256; i++) PERM[256 + i] = PERM[i];
}
function fade(t) { return t * t * t * (t * (t * 6 - 15) + 10); }
function lerp(a, b, t) { return a + t * (b - a); }
function grad(hash, x, y) {
  const h = hash & 15;
  const u = h < 8 ? x : y;
  const v = h < 4 ? y : (h === 12 || h === 14 ? x : 0);
  return ((h & 1) ? -u : u) + ((h & 2) ? -v : v);
}
function perlin(x, y) {
  const X = Math.floor(x) & 255, Y = Math.floor(y) & 255;
  const xf = x - Math.floor(x), yf = y - Math.floor(y);
  const u = fade(xf), v = fade(yf);
  const aa = PERM[PERM[X] + Y], ab = PERM[PERM[X] + Y + 1];
  const ba = PERM[PERM[X + 1] + Y], bb = PERM[PERM[X + 1] + Y + 1];
  const g1 = grad(aa, xf, yf);
  const g2 = grad(ba, xf - 1, yf);
  const g3 = grad(ab, xf, yf - 1);
  const g4 = grad(bb, xf - 1, yf - 1);
  return lerp(lerp(g1, g2, u), lerp(g3, g4, u), v);
}
initPerm(0xC0FFEE);

function turbulence(x, y) {
  let v = 0, amp = 1.0, freq = 1.0;
  for (let o = 0; o < 4; o++) {
    v += perlin(x * freq, y * freq) * amp;
    amp *= 0.5;
    freq *= 2.0;
  }
  return v;
}

// ---- flame colour stops: [t, r, g, b, a] ----
const STOPS = [
  [0.00, 0, 0, 0, 0],
  [0.08, 20, 0, 0, 90],
  [0.22, 140, 16, 0, 190],
  [0.40, 255, 70, 0, 230],
  [0.62, 255, 160, 20, 245],
  [0.80, 255, 220, 80, 255],
  [0.92, 255, 245, 160, 255],
  [1.00, 255, 255, 230, 255],
];
function flameColor(heat) {
  heat = Math.max(0, Math.min(1, heat));
  for (let i = 0; i < STOPS.length - 1; i++) {
    const [t0, r0, g0, b0, a0] = STOPS[i];
    const [t1, r1, g1, b1, a1] = STOPS[i + 1];
    if (heat <= t1) {
      const f = (heat - t0) / (t1 - t0);
      return [Math.round(r0 + (r1 - r0) * f), Math.round(g0 + (g1 - g0) * f), Math.round(b0 + (b1 - b0) * f), Math.round(a0 + (a1 - a0) * f)];
    }
  }
  return [255, 255, 210, 255];
}

// ---- build image ----
const cx = WIDTH / 2;
const stride = WIDTH * 4;
const raw = Buffer.alloc(1 + HEIGHT * (1 + stride));
let p = 0;

for (let y = 0; y < HEIGHT; y++) {
  raw[p++] = 0; // filter: None
  for (let x = 0; x < WIDTH; x++) {
    const px = Math.floor(x / 4) * 4;
    const py = Math.floor(y / 4) * 4;
    const rise = py / (HEIGHT - 1);
    let halfWidth = 0.35 + 0.55 * (1 - rise);
    halfWidth += 0.18 * Math.sin(rise * Math.PI);
    const cx2 = WIDTH / 2;
    const dx = (px - cx2) / (WIDTH / 2);
    const dist = Math.abs(dx) / Math.max(halfWidth, 0.05);
    let intensity = dist < 1 ? (1 - dist) * (1 - rise * 0.25) : 0;
    intensity = Math.round(intensity * 4) / 4;
    const spark = perlin(px * 0.35 + 77, py * 0.25 + 99);
    if (spark > 0.72 && rise > 0.25 && dist < 1.35) intensity = Math.min(1, intensity + 0.25);
    const heat = Math.max(0, Math.min(1, intensity));
    const [r, g, b, a] = flameColor(heat);
    raw[p++] = r; raw[p++] = g; raw[p++] = b; raw[p++] = a;
  }
}

const ihdr = Buffer.alloc(13);
ihdr.writeUInt32BE(WIDTH, 0);
ihdr.writeUInt32BE(HEIGHT, 4);
ihdr[8] = 8; // bit depth
ihdr[9] = 6; // color type RGBA
ihdr[10] = 0; // compression
ihdr[11] = 0; // filter
ihdr[12] = 0; // interlace

const idat = zlib.deflateSync(raw);
const png = Buffer.concat([
  Buffer.from([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]),
  chunk('IHDR', ihdr),
  chunk('IDAT', idat),
  chunk('IEND', Buffer.alloc(0)),
]);

fs.writeFileSync(OUT, png);
console.log('Generated:', OUT);
console.log('Size:', WIDTH + 'x' + HEIGHT, 'bytes:', png.length);

// Copy into the resource pack textures folder
const packTex = path.join(__dirname, '..', 'Mace_Flame_Pack', 'assets', 'minecraft', 'textures', 'item', 'mace_flame.png');
fs.writeFileSync(packTex, png);
console.log('Copied to:', packTex);
