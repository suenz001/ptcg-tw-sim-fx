#!/usr/bin/env node
// 還沒做的清單：node tools/todo.mjs [關鍵字]。已做的寶可夢裡，哪些招式還沒有專屬特效也會列出來
import { readFileSync } from 'node:fs';
const names = JSON.parse(readFileSync('names.json', 'utf8')), { items, effects = {} } = JSON.parse(readFileSync('index.json', 'utf8')), ok = JSON.parse(readFileSync('approved.json', 'utf8')), q = process.argv[2] ?? '', pri = JSON.parse(readFileSync('priority.json', 'utf8'));   // priority.json：站上預組用到的張數，越多越先做
const done = new Set(Object.values(items).flatMap((i) => i.cards)), mv = new Set(Object.values(effects).flatMap((e) => e.moves ?? [])), left = names.filter((n) => !done.has(n.name) && n.name.includes(q));
console.log(`動畫：做好 ${done.size}／${names.length} 個卡名，還沒做 ${left.length} 個（照這個順序做）`); for (const n of [...left].sort((a, b) => (pri[b.name] ?? 0) - (pri[a.name] ?? 0)).slice(0, 60)) console.log(`  ${n.name}${pri[n.name] ? `（預組 ${pri[n.name]} 張）` : ''}`);
console.log('已有動畫、但招式還用內建特效：'); for (const n of names) if (done.has(n.name)) for (const a of n.attacks ?? []) if (!mv.has(`${n.name}|${a}`) && !mv.has(a)) console.log(`  ${n.name}|${a}`);
const wait = [...Object.entries(items).filter(([k, v]) => ok.items[k]?.sig !== v.sig).map(([, v]) => v.name), ...Object.entries(effects).filter(([k, v]) => ok.effects?.[k]?.sig !== v.sig).map(([, v]) => '✨' + v.name)]; console.log(`等站長按通過：${wait.join('、') || '沒有'}`);
