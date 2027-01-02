#!/usr/bin/env node
/** 維護 AI 專用：把審過的（現在這一版）記進 reviewed.json，站長在檢查頁可以「一次通過」。小秘書不要執行、也不要手改 reviewed.json。
 *  node tools/reviewed.mjs <代號> …          加入（特效前面加 fx_）
 *  node tools/reviewed.mjs --all-except <代號> …   除了列出的，全部加入；列出的會移除
 *  圖一換（rev 或指紋不同）就自動失效，要重新審。 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
const X = JSON.parse(readFileSync('index.json', 'utf8')), now = Object.fromEntries([...Object.entries(X.items), ...Object.entries(X.effects ?? {}).map(([k, v]) => ['fx_' + k, v])].map(([k, v]) => [k, `${v.rev}-${v.sig}`]));
const a = process.argv.slice(2), ex = a[0] === '--all-except', ks = ex ? a.slice(1) : a, miss = ks.filter((k) => !now[k]);
if (!ks.length && !ex || miss.length) { console.error(miss.length ? '沒有這些代號：' + miss.join('、') : '要寫代號'); process.exit(1); }
const old = existsSync('reviewed.json') ? JSON.parse(readFileSync('reviewed.json', 'utf8')).ok : {};
const ok = ex ? Object.fromEntries(Object.entries(now).filter(([k]) => !ks.includes(k))) : { ...Object.fromEntries(Object.entries(old).filter(([k, v]) => now[k] === v)), ...Object.fromEntries(ks.map((k) => [k, now[k]])) };
writeFileSync('reviewed.json', JSON.stringify({ v: 1, ok: Object.fromEntries(Object.entries(ok).sort()) }, null, 1) + '\n'); console.log(`審過的共 ${Object.keys(ok).length} 項`);
