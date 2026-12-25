// Answers every short question of the skills named, right and wrong, through the running dev web as the dev test
// account, then removes those answers: SKILLS="intersection-over-union histograms-and-tone-curves" node --env-file=web/.env problems/briefs/tools/walk-shorts.mjs
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
const base = process.env.BASE ?? 'http://localhost:5173';
const bank = JSON.parse(execFileSync('.venv/bin/python', ['judge/judge.py', 'shorts', ...process.env.SKILLS.split(/\s+/)], { encoding: 'utf8', maxBuffer: 1 << 28 })).questions;
const sql = createRequire(process.cwd() + '/web/package.json')('postgres')(process.env.DATABASE_URL, { max: 1 });
if (!new URL(process.env.DATABASE_URL).pathname.endsWith('_dev')) throw new Error('not the dev database');
const login = await fetch(base + '/login', { method: 'POST', redirect: 'manual', headers: { origin: base, 'content-type': 'application/x-www-form-urlencoded', accept: 'text/html' }, body: new URLSearchParams({ username: process.env.DEV_TEST_USER, password: process.env.DEV_TEST_PASSWORD }) });
const cookie = login.headers.getSetCookie().map((c) => c.split(';')[0]).find((c) => c.startsWith('session='));
const ids = [], faults = [], stat = { answers: 0, slips: 0, noSlip: [] };
const post = async (body, lang) => (await fetch(base + '/shorts/answer', { method: 'POST', headers: { cookie: `${cookie}; content_lang=${lang}`, origin: base, 'content-type': 'application/json' }, body: JSON.stringify(body) })).json();
try {
	for (const q of bank) for (const [n, version] of [0, q.versions.length - 1].entries()) {
		const v = q.versions[version], lang = n ? 'vi' : 'en', opts = v.en.options?.length ?? 0;
		const wrongs = q.kind === 'number' ? (v.en.slips?.length ? v.en.slips.map((s) => String(s[0])) : [String(v.key + 1)]) : q.kind === 'order' ? [[...v.key].reverse()] : [[[...Array(opts).keys()].find((k) => !v.key.includes(k))]];
		for (const [answer, right] of [[q.kind === 'number' ? String(v.key) : v.key, true], ...wrongs.map((w) => [w, false])]) {
			const r = await post({ id: q.id, version, answer, ms: 9000, hints: 0 }, lang);
			stat.answers++;
			if (r.answerId) ids.push(r.answerId);
			if (r.correct !== right) faults.push(`${q.id}#${version} ${JSON.stringify(answer)}: graded ${r.correct} ${r.refused ?? ''}`);
			if (/katex-error|\{\{|undefined/.test((r.whyHtml ?? '') + (r.slipHtml ?? ''))) faults.push(`${q.id}#${version}: broken text`);
			if (r.composer !== q.composer) faults.push(`${q.id}: credit ${r.composer}`);
			if (!right) r.slipHtml ? stat.slips++ : stat.noSlip.push(q.id);
		}
	}
	for (const s of new Set(bank.map((q) => q.skill))) {
		const c = await (await fetch(`${base}/concepts/${s}`, { headers: { cookie } })).json();
		console.log(`See why ${s}: "${c.title}", ${c.html ? 'opens' : 'SHUT'}, ${c.problems.map((p) => p.slug).join(', ')}`);
	}
	console.log(bank.length, 'questions,', stat.answers, 'answers;', stat.slips, 'wrong ones name the slip, not:', [...new Set(stat.noSlip)].join(', ') || 'none');
	console.log(faults.length ? 'FAULTS\n' + faults.join('\n') : 'no fault');
} finally {
	console.log((await sql`delete from short_answers where id = any(${ids}) and user_id = (select id from users where username = ${process.env.DEV_TEST_USER})`).count, 'answers of this walk removed');
	await sql.end();
}
