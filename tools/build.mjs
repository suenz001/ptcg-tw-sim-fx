#!/usr/bin/env node
// 檢查 fx/*/meta.json 與圖片，全部正確才寫 index.json。用法：node tools/build.mjs
import { existsSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), errs = [], warns = [], items = {}, owner = new Map();
const names = existsSync(join(ROOT, 'names.json')) ? new Set(JSON.parse(readFileSync(join(ROOT, 'names.json'), 'utf8')).map((x) => x.name)) : null;
const old = JSON.parse(readFileSync(join(ROOT, 'index.json'), 'utf8')).items ?? {};
/** 每隻在圖裡的身體 px（tools/size.py 量的），網站用它和官方身高算大小 */
let body = null, why = ''; for (const py of ['python3', 'python']) { try { body = JSON.parse(execFileSync(py, [join(ROOT, 'tools/size.py'), '--json'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] })); break; } catch (e) { why = String(e.stderr || '').trim().split('\n').pop() || why || e.message; } }
if (!body) errs.push('量不到身體大小（要有 python3 和 Pillow）：' + why);
const int = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi;
/** WebP／PNG 的寬高與有沒有透明 */
function info(f) {
  const b = readFileSync(f);
  if (b.toString('latin1', 1, 4) === 'PNG') return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), alpha: b[25] === 6 || b[25] === 4 };
  if (b.toString('latin1', 0, 4) !== 'RIFF' || b.toString('latin1', 8, 12) !== 'WEBP') return null;
  const t = b.toString('latin1', 12, 16);
  if (t === 'VP8X') return { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3), alpha: !!(b[20] & 16) };
  if (t === 'VP8L') { const n = b.readUInt32LE(21); return { w: 1 + (n & 0x3fff), h: 1 + ((n >>> 14) & 0x3fff), alpha: !!((n >>> 28) & 1) }; }
  return { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff, alpha: false };
}
for (const key of readdirSync(join(ROOT, 'fx')).sort()) {
  if (key === '.gitkeep') continue;
  const dir = join(ROOT, 'fx', key); if (!statSync(dir).isDirectory()) continue;
  const bad = (m) => errs.push(`${key}：${m}`); let d;
  if (!/^[a-z0-9][a-z0-9-]{0,63}$/.test(key)) { bad('代號只能用小寫英文、數字、-'); continue; }
  try { d = JSON.parse(readFileSync(join(dir, 'meta.json'), 'utf8')); } catch (e) { bad('meta.json 讀不到或格式錯：' + e.message); continue; }
  if (typeof d.name !== 'string' || !d.name.trim()) bad('沒有 name');
  if (!Array.isArray(d.cards) || !d.cards.length) bad('沒有 cards');
  for (const c of d.cards ?? []) { if (names && !names.has(c)) bad(`「${c}」不在 names.json（卡名要一字不差）`); if (owner.has(c)) bad(`「${c}」已經對應到 ${owner.get(c)}`); else owner.set(c, key); }
  if (!int(d.rev, 1, 9999)) bad('rev 要是 1 以上的整數');
  const [w, h] = d.cell ?? []; if (!int(w, 16, 1024) || !int(h, 16, 1024)) bad('cell 不對'); else if (w !== h) bad('cell 要是正方形');
  if (!int(d.anchor?.[0], 0, w) || !int(d.anchor?.[1], 0, h)) bad('anchor 不對');
  if (d.facing !== 'right' && d.facing !== 'left') bad('facing 要是 right 或 left');
  if (typeof d.height !== 'number' || !(d.height >= .1 && d.height <= 100)) bad('沒有 height（官方身高，公尺；到 https://zukan.pokemon.co.jp 查）');
  if (d.measure != null && d.measure !== 'length') bad('measure 只能是 length，或不寫');
  if (d.top != null && !int(d.top, 1, h - 1)) bad('top 要是格子裡頭頂的 y 座標');
  if (body && !int(body[key], 8, 1024)) bad('量不到身體大小'); else if (body && body[key] < h * 0.425) bad(`身體只有 ${body[key]}px，畫太小（至少 ${Math.ceil(h * 0.425)}px），放大會糊、身高比例也會不準`);
  for (const need of ['attack', 'hurt']) if (!d.actions?.[need]) bad('沒有 ' + need);
  const sizes = {}, hash = createHash('sha256');
  for (const [n, a] of Object.entries(d.actions ?? {})) {
    if (!/^[a-z][a-z0-9-]{0,23}$/.test(n) || !/^[a-z0-9][a-z0-9-]*\.(webp|png)$/.test(a.file ?? '') || !int(a.frames, 1, 60) || !int(a.cols, 1, 60) || !int(a.fps, 1, 60)) { bad(`動作 ${n} 的資料不對`); continue; }
    if (a.hit != null && !int(a.hit, 1, a.frames)) bad(`${n} 的 hit 超出幀數`);
    const f = join(dir, a.file); if (!existsSync(f)) { bad(`找不到 ${a.file}`); continue; }
    const i = info(f), ew = a.cols * w, eh = Math.ceil(a.frames / a.cols) * h; sizes[n] = statSync(f).size; hash.update(n).update(readFileSync(f));
    if (!i) bad(`${a.file} 不是 WebP／PNG`); else { if (i.w !== ew || i.h !== eh) bad(`${a.file} 是 ${i.w}×${i.h}，應該是 ${ew}×${eh}`); if (i.w > 4096 || i.h > 4096) bad(`${a.file} 超過 4096`); if (!i.alpha) bad(`${a.file} 沒有透明背景`); }
    if (sizes[n] > (n === 'attack' ? 600 : 300) * 1024) warns.push(`${key}：${a.file} ${Math.round(sizes[n] / 1024)}KB，太大`);
    if (n === 'attack' && !int(a.frames, 15, 20)) warns.push(`${key}：attack 是 ${a.frames} 幀（建議 15～20）`);
  }
  const sig = hash.digest('hex').slice(0, 12);   // 圖片指紋：圖一換就不同
  const o = old[key]; if (o && o.rev === d.rev && o.sig !== sig) bad(`圖片換了但 rev 沒有加 1（目前 ${d.rev}）`);
  items[key] = { ...d, body: body?.[key], sig, sizes };
}
for (const w of warns) console.log('⚠ ' + w);
if (errs.length) { for (const e of errs) console.error('✗ ' + e); console.error(`共 ${errs.length} 個錯誤，index.json 沒有更新。`); process.exit(1); }
writeFileSync(join(ROOT, 'index.json'), JSON.stringify({ v: 1, items }) + '\n'); console.log(`✓ ${Object.keys(items).length} 隻，index.json 已更新。`);
