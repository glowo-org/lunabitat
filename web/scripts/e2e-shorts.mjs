// Walk the short questions (F-012) through a running dev web as the dev test account: right, wrong,
// "I don't remember" and malformed answers, what each does to the memory, the reports, and the page.
// The account must have learnt a skill that has questions (walk a problem with e2e-attempt-refs.mjs).
//
//   node --env-file=web/.env web/scripts/e2e-shorts.mjs [base] [repo] [how many, default 14]
import { execFileSync } from 'node:child_process';
import path from 'node:path';

const [base = 'http://localhost:5173', repo = '.', many = '14'] = process.argv.slice(2);
const { DEV_TEST_USER: user, DEV_TEST_PASSWORD: pass } = process.env;
if (!user || !pass) throw new Error('DEV_TEST_USER and DEV_TEST_PASSWORD must be in web/.env');
const python = path.join(repo, '.venv/bin/python');
const bank = new Map(JSON.parse(execFileSync(python, [path.join(repo, 'judge/judge.py'), 'shorts'], { encoding: 'utf8', maxBuffer: 1 << 28 })).questions.map((q) => [q.id, q]));

let cookie = '';
let failed = 0;
const check = (ok, what) => {
	console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}`);
	if (!ok) failed++;
};
const req = async (url, body, type = 'json') => {
	const res = await fetch(base + url, {
		method: body ? 'POST' : 'GET', redirect: 'manual',
		headers: { cookie, origin: base, ...(body ? { 'content-type': type === 'json' ? 'application/json' : 'application/x-www-form-urlencoded' } : {}) },
		body: body && (type === 'json' ? JSON.stringify(body) : new URLSearchParams(body))
	});
	const set = res.headers.getSetCookie().map((c) => c.split(';')[0]).find((c) => c.startsWith('session='));
	if (set) cookie = set;
	const text = await res.text();
	return { status: res.status, json: res.headers.get('content-type')?.includes('json') ? JSON.parse(text) : null, text };
};

check((await req('/shorts/next')).status === 303, 'signed out, the questions stay shut');
check((await req('/submissions/shorts/1')).status === 303, 'and so do the answers given');
await req('/login', { username: user, password: pass }, 'form');
check(cookie.startsWith('session='), 'log in');
const page = await req('/shorts');
check(page.status === 200 && page.text.includes('class="ask'), 'the page opens on a question');
check(!page.text.includes('katex-error'), 'its formulas render');

const start = (await req('/shorts/next')).json.today.answered;
let last = null;
const given = [];
for (let i = 0; i < Number(many); i++) {
	const { card } = (await req('/shorts/next')).json;
	if (!card) {
		console.log('     nothing left to ask today');
		break;
	}
	const q = bank.get(card.id);
	const v = q.versions[card.version];
	if (last) check(card.id !== last.id, `${card.id} is not the question just asked`);
	if (JSON.stringify(card).includes('"key"')) check(false, 'the key stays on the server');
	// a wrong one every fourth, an honest blank every seventh
	const mode = i % 7 === 6 ? 'blank' : i % 4 === 1 ? 'wrong' : 'right';
	let answer = null;
	if (mode === 'right') answer = q.kind === 'number' ? String(v.key).replace('.', ',') : v.key;
	if (mode === 'wrong') {
		const n = v.en.options?.length ?? 0;
		answer = q.kind === 'number' ? String(v.en.slips[0]?.[0] ?? v.key + 1) : q.kind === 'order' ? [...v.key].reverse() : [[...Array(n).keys()].find((k) => !v.key.includes(k))];
	}
	if (i === 0) check((await req('/shorts/answer', { id: card.id, version: card.version, answer: q.kind === 'number' ? 'abc' : [99], ms: 1 })).status === 422, 'a malformed answer is refused and not kept');
	const r = (await req('/shorts/answer', { id: card.id, version: card.version, answer, ms: q.seconds * 900, hints: i % 3 === 2 ? 1 : 0 })).json;
	const ok = r.correct === (mode === 'right') && (q.kind === 'number' ? Number(r.value) === v.key : JSON.stringify(r.key) === JSON.stringify(v.key));
	check(ok && !r.whyHtml.includes('katex-error'), `${card.id}#${card.version} (${card.kind}, ${card.reason}) ${mode}: ${r.correct ? 'right' : 'wrong'}, fades ${r.fadesIn === null ? 'unchanged' : `in ${r.fadesIn.toFixed(1)}`}${r.slipHtml ? ', names the slip' : ''}${r.review ? `, review ${r.review.slug}` : ''}`);
	const why = (await req(`/concepts/${r.skill}`)).json; // what See why opens
	check(!!why.problems.length && !!why.html, `${q.skill}: See why has a summary, and ${why.problems.map((p) => p.slug).join(', ')}`);
	if (r.correct && i % 5 === 0) {
		const rated = await req('/shorts/next', { answerId: r.answerId, sure: 'guess' });
		check(rated.status === 200 && !!rated.json.today, 'a right answer can be called a lucky guess');
	}
	given.push({ answerId: r.answerId, name: `${card.id}#${card.version}`, answer: q.kind === 'number' && answer !== null ? String(Number(Number(answer.replace(',', '.')).toFixed(6))) : answer, r });
	last = { id: card.id };
}
const end = (await req('/shorts/next')).json;
check(end.today.answered > start, `the day counts the answers (${start} → ${end.today.answered}, ${end.today.correct} right)`);
const list = await req('/submissions?view=shorts');
check(list.status === 200 && list.text.includes('Today') && !list.text.includes('katex-error'), 'Submissions lists the short questions of the day');
for (const g of given) {
	const v = (await req(`/submissions/shorts/${g.answerId}`)).json;
	const as = (x) => JSON.stringify(x);
	check(!v.changed && as(v.answer) === as(g.answer) && ['key', 'value', 'slipHtml', 'whyHtml'].every((k) => as(v[k]) === as(g.r[k])), `${g.name} opens there as it was answered`);
}
check((await req('/submissions/shorts/999999999')).status === 404, 'an answer that is not there is not found');
const { card } = end;
if (card) {
	check(card.hints.length >= 1 && !card.hints.some((h) => h.includes('{{')), 'a question comes with hints');
	check((await req('/shorts/report', { id: card.id, version: card.version, reason: 'bored' })).status === 400, 'a report needs a known reason');
	check((await req('/shorts/report', { id: card.id, version: card.version, reason: 'unclear', note: 'e2e' })).status === 200, `${card.id} can be reported before it is answered`);
	const after = [];
	for (let i = 0; i < 25; i++) after.push((await req('/shorts/next')).json.card?.id);
	check(!after.includes(card.id), 'and is not asked again');
	const skill = bank.get(card.id).skill;
	const gone = await req('/shorts/report', { id: card.id, version: card.version, reason: 'unlearnt' });
	check(gone.json.skill === skill && !!gone.json.problem, `${skill} can be reported as never learnt, with a problem to learn it`);
	const rest = [];
	for (let i = 0; i < 25; i++) rest.push((await req('/shorts/next')).json.card);
	check(rest.every((c) => !c || bank.get(c.id).skill !== skill), 'and is not asked any more');
}
check((await req('/roadmap?view=memory')).status === 200, 'the memory view still opens');
console.log(failed ? `${failed} checks failed` : 'all checks passed');
process.exit(failed ? 1 : 0);
