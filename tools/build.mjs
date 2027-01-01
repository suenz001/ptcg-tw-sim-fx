#!/usr/bin/env node
// 檢查 fx/*/meta.json 與圖片，全部正確才寫 index.json。用法：node tools/build.mjs
import { existsSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), errs = [], warns = [], items = {}, owner = new Map();
const moveNames = (() => { try { const a = JSON.parse(readFileSync(join(ROOT, 'names.json'), 'utf8')); return a.some((x) => x.attacks?.length) ? new Set(a.flatMap((x) => (x.attacks ?? []).flatMap((m) => [m, `${x.name}|${m}`]))) : null; } catch { return null; } })();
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
  const o = old[key]; if (o && d.rev < o.rev) bad(`rev 變小了（之前 ${o.rev}）`); else if (o && o.rev === d.rev && o.sig !== sig) bad(`圖片換了但 rev 沒有加 1（目前 ${d.rev}）`);
  items[key] = { ...d, body: body?.[key], sig, sizes };
}
// ── 特效 effects/<代號>/ ──
const effects = {}, used = new Map(), TYPES = ['Fire', 'Water', 'Lightning', 'Grass', 'Psychic', 'Fighting', 'Darkness', 'Metal', 'Dragon', 'Colorless'], oldE = JSON.parse(readFileSync(join(ROOT, 'index.json'), 'utf8')).effects ?? {};
for (const key of existsSync(join(ROOT, 'effects')) ? readdirSync(join(ROOT, 'effects')).sort() : []) {
  const dir = join(ROOT, 'effects', key); if (!statSync(dir).isDirectory()) continue;
  const bad = (m) => errs.push(`effects/${key}：${m}`), hash = createHash('sha256'); let d, total = 0, px = 0;
  if (!/^[a-z0-9][a-z0-9-]{0,63}$/.test(key)) { bad('代號只能用小寫英文、數字、-'); continue; }
  try { d = JSON.parse(readFileSync(join(dir, 'meta.json'), 'utf8')); } catch (e) { bad('meta.json 讀不到或格式錯：' + e.message); continue; }
  if (typeof d.name !== 'string' || !d.name.trim()) bad('沒有 name'); if (!int(d.rev, 1, 9999)) bad('rev 要是 1 以上的整數');
  if (!d.types?.length && !d.moves?.length) bad('沒有寫用在哪裡（types 或 moves）');
  for (const t of d.types ?? []) if (!TYPES.includes(t)) bad(`屬性「${t}」不對，只能是 ${TYPES.join('、')}`);
  for (const x of [...(d.types ?? []).map((t) => '屬性 ' + t), ...(d.moves ?? [])]) { if (used.has(x)) bad(`「${x}」已經由 ${used.get(x)} 使用`); else used.set(x, key); }
  for (const x of d.moves ?? []) if (moveNames && !moveNames.has(x)) bad(`「${x}」跟卡面對不上（要寫「卡名|招式」，一字不差；新卡先跑 node tools/names.mjs）`);
  for (const x of d.moves ?? []) if (x.includes('|') && names && !names.has(x.split('|')[0])) bad(`「${x.split('|')[0]}」不在 names.json`);
  const s = d.style ?? {}; for (const k of Object.keys(s)) if (!['colors', 'mode', 'slash', 'stop', 'shake', 'builtin'].includes(k)) bad(`style 沒有 ${k} 這個設定`);
  if (s.colors && !(s.colors.length === 3 && s.colors.every((c) => /^#[0-9a-f]{6}$/i.test(c)))) bad('colors 要是三個 #rrggbb'); if (s.mode && !['shot', 'rush', 'still'].includes(s.mode)) bad('mode 只能是 shot、rush、still');
  if (s.stop != null && !(s.stop >= 0 && s.stop <= 600)) bad('stop 要在 0～600'); if (s.shake != null && !(s.shake >= 0 && s.shake <= 30)) bad('shake 要在 0～30');
  if ((d.layers ?? []).length > 6) bad('最多 6 層');
  for (const [i, l] of (d.layers ?? []).entries()) {
    const n = `第 ${i + 1} 層`, [w, h] = l.cell ?? [], f = join(dir, l.file ?? '');
    if (!/^[a-z0-9][a-z0-9-]*\.(webp|png)$/.test(l.file ?? '') || !existsSync(f)) { bad(`${n} 找不到圖 ${l.file}`); continue; }
    if (!int(w, 16, 1024) || !int(h, 16, 1024) || !int(l.frames, 1, 60) || !int(l.cols, 1, 60) || !int(l.fps, 1, 60)) { bad(`${n} 的 cell／frames／cols／fps 不對`); continue; }
    if (!['charge', 'shot', 'hit'].includes(l.at)) bad(`${n} 的 at 只能是 charge、shot、hit`); if (l.on && !['attacker', 'target', 'ground', 'screen'].includes(l.on)) bad(`${n} 的 on 不對`);
    for (const [k, lo, hi] of [['scale', .1, 6], ['dx', -3, 3], ['dy', -3, 3], ['delay', 0, 1500]]) if (l[k] != null && !(typeof l[k] === 'number' && l[k] >= lo && l[k] <= hi)) bad(`${n} 的 ${k} 要在 ${lo}～${hi}`);
    if (l.blend != null && !['add', 'normal'].includes(l.blend)) bad(`${n} 的 blend 只能是 add 或 normal`);
    const g = info(f), ew = l.cols * w, eh = Math.ceil(l.frames / l.cols) * h; total += statSync(f).size; px += ew * eh; hash.update(readFileSync(f));
    if (!g) bad(`${l.file} 不是 WebP／PNG`); else { if (g.w !== ew || g.h !== eh) bad(`${l.file} 是 ${g.w}×${g.h}，應該是 ${ew}×${eh}`); if (g.w > 4096 || g.h > 4096) bad(`${l.file} 超過 4096`); if (!g.alpha) bad(`${l.file} 沒有透明背景`); }
  }
  if (px > 12e6) bad(`圖太大：合計 ${Math.round(px / 1e4)} 萬像素，不可以超過 1200 萬（每格縮小或減少幀數）`);
  if (total > 500 * 1024) warns.push(`effects/${key}：合計 ${Math.round(total / 1024)}KB，太大（建議 300KB 以內）`);
  // 設定也算進指紋：改了設定一樣要加 rev、重新給站長看。moves 只算第一招：後面再加「共用的招式」不用加 rev，也不用站長重按通過
  const { rev, note, ...rest } = d; if (rest.moves) rest.moves = rest.moves.slice(0, 1);
  const sig = hash.update(JSON.stringify(rest)).digest('hex').slice(0, 12), o = oldE[key]; if (o && d.rev < o.rev) bad(`rev 變小了（之前 ${o.rev}）`); else if (o && o.rev === d.rev && o.sig !== sig) bad(`內容換了但 rev 沒有加 1（目前 ${d.rev}）`);
  effects[key] = { ...d, sig };
}
for (const w of warns) console.log('⚠ ' + w);
if (errs.length) { for (const e of errs) console.error('✗ ' + e); console.error(`共 ${errs.length} 個錯誤，index.json 沒有更新。`); process.exit(1); }
writeFileSync(join(ROOT, 'index.json'), JSON.stringify({ v: 1, items, effects }) + '\n'); console.log(`✓ ${Object.keys(items).length} 隻、${Object.keys(effects).length} 個特效，index.json 已更新。`);
