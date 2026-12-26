// Every page of every linear-algebra problem on the dev web, both languages: broken formulas, missing figures, marks left over.
//   node problems/briefs/tools/scan-all.mjs [variants, default 0,7,13,22]
import { readdirSync, readFileSync, existsSync } from 'node:fs';
const vs = (process.argv[2] ?? '0,7,13,22').split(',');
const slugs = readdirSync('problems').filter((s) => existsSync(`problems/${s}/problem.md`) && true);
const BAD = [['katex error', /class="katex-error"/g], ['missing figure', /Figure <code>[^<]*<\/code> is missing/g], ['template left', /\{\{|\{%|%\}/g], ['mark left', /&lt;!--|<!--m\+?-->|<!--\/m-->|<!-- \/?hint/g], ['dead concept', /concept:[a-z-]+\)/g], ['raw math', />[^<]*\$[^<$]{1,60}\$[^<]*</g], ['accent built of pieces', /katex-accent">[^<]*<span class="vlist-t"><span class="vlist-r"><span class="vlist"[^>]*><span[^>]*><span class="pstrut"[^>]*><\/span><span class="mord">[aeiouy]<\/span>/g]];
let pages = 0, hints = 0, concepts = 0; const out = [];
const jobs = slugs.flatMap((s) => vs.flatMap((v) => ['en', 'vi'].map((l) => [s, v, l])));
await Promise.all([...Array(4)].map(async () => {
	for (let j; (j = jobs.shift()); ) {
		const [s, v, l] = j; const r = await fetch(`http://localhost:5173/dev/pages/${s}?v=${v}&lang=${l}`); const h = await r.text();
		if (!r.ok) { if (!(v !== '0' && r.status === 404)) out.push(`${s} v${v} ${l}: ${r.status}`); continue; }
		pages += Number(/data-count="(\d+)"/.exec(h)?.[1] ?? 0); hints += (h.match(/<details><summary>/g) ?? []).length; concepts += (h.match(/data-concept="/g) ?? []).length;
		const body = h.replace(/<(script|style)[\s\S]*?<\/\1>/g, '').replace(/<annotation[\s\S]*?<\/annotation>/g, '').replace(/<code[\s\S]*?<\/code>/g, '<code></code>').replace(/<pre[\s\S]*?<\/pre>/g, '');
		for (const [name, re] of BAD) { const m = (name === 'missing figure' ? h : body).match(re); if (m) out.push(`${s} v${v} ${l}: ${m.length} × ${name}: ${m[0].replace(/\s+/g, ' ').slice(0, 90)}`); }
	}
}));
console.log(`${slugs.length} problems, ${pages} pages, ${hints} hints, ${concepts} concept links seen`); console.log(out.sort().join('\n') || 'nothing wrong');
