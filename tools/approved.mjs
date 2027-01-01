#!/usr/bin/env node
/**
 * 產生 approved.json：只留站長在「動畫檢查」頁按過「通過」、而且 rev 與圖片指紋都跟現在一樣的那些。
 * 網站只播這個檔裡的動畫。由 .github/workflows/approved.yml 執行，不用手動跑，也不要手改 approved.json。
 * 讀不到檢查結果就保留原檔（不會把已通過的清空）。
 */
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const URL_ = 'https://firestore.googleapis.com/v1/projects/ptcg-tw-sim/databases/(default)/documents/config/fxReview';
export function pickApproved(index, doc) {
  const rv = doc?.fields?.items?.mapValue?.fields ?? {}, items = {};
  for (const [k, it] of Object.entries(index.items ?? {})) {
    const f = rv[k]?.mapValue?.fields; if (!f) continue;
    if (f.v?.stringValue === 'pass' && Number(f.rev?.integerValue) === it.rev && f.sig?.stringValue === it.sig) items[k] = it;
  }
  return { v: 1, items };
}
if (process.argv[1]?.endsWith('approved.mjs')) {
  const r = await fetch(URL_, { signal: AbortSignal.timeout(20000) });
  if (!r.ok && r.status !== 404) { console.error('讀不到檢查結果：HTTP ' + r.status); process.exit(1); }
  const out = JSON.stringify(pickApproved(JSON.parse(readFileSync('index.json', 'utf8')), r.ok ? await r.json() : null)) + '\n';
  if (existsSync('approved.json') && readFileSync('approved.json', 'utf8') === out) console.log('沒有變動');
  else { writeFileSync('approved.json', out); console.log('已更新：' + (Object.keys(JSON.parse(out).items).join('、') || '沒有通過的動畫')); }
}
