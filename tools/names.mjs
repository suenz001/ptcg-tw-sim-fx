#!/usr/bin/env node
// 更新 names.json（卡名、屬性、官方卡圖、招式）。有新卡包時跑一次：node tools/names.mjs。資料來自網站公開的卡表，不碰主機。
import { readFileSync, writeFileSync } from 'node:fs';
const B = 'https://suenz001.github.io/ptcg-tw-sim/cards/', get = async (f) => { const r = await fetch(B + f, { signal: AbortSignal.timeout(30000) }); if (!r.ok) throw new Error(`${f}：HTTP ${r.status}`); return r.json(); };
const old = JSON.parse(readFileSync('names.json', 'utf8')), m = new Map(old.map((x) => [x.name, { ...x, attacks: [] }])); let added = 0;
for (const s of await get('index.json')) for (const c of await get(`${s.code}.json`)) {
  if (c.supertype !== 'Pokemon' || !c.imageUrl || !['H', 'I', 'J'].includes(c.regulationMark)) continue;
  let e = m.get(c.name); if (!e) { m.set(c.name, e = { name: c.name, types: [], image: c.imageUrl, attacks: [] }); added++; console.log('新卡名：' + c.name); }
  if (c.pokemonType && !e.types.includes(c.pokemonType)) e.types.push(c.pokemonType);
  for (const a of c.attacks ?? []) if (!e.attacks.includes(a.name)) e.attacks.push(a.name);
}
writeFileSync('names.json', '[\n' + [...m.values()].map((x) => JSON.stringify(x)).join(',\n') + '\n]\n'); console.log(`共 ${m.size} 個卡名，新增 ${added} 個`);
