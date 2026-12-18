// Short questions (F-012): the bank from the judge, the next question, and grading. The key stays here.
import { execFile } from 'node:child_process';
import { readdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { promisify } from 'node:util';
import { dayOf } from '$lib/memory/replay';
import { pickNext, stuck, type Reason } from '$lib/memory/shorts';
import type { ContentLang, ShortCard, ShortPage, ShortQuestion, ShortResult } from '$lib/types';
import { db } from './db';
import { renderMarkdown } from './markdown';
import { fadesIn, shortAnswers } from './memory';
import { JUDGE, PYTHON, ROOT } from './paths';
import { listProblems } from './problems';
import { solvedSlugs } from './submissions';

const run = promisify(execFile);
const DIR = path.join(ROOT, 'shorts');
let cache: { stamp: string; bank: Promise<Map<string, ShortQuestion>> } | null = null;

/** Changes when a question file does, so an edit shows without a restart and nothing else re-renders. */
async function stampOf(): Promise<string> {
	const files = (await readdir(DIR, { recursive: true }).catch(() => [])).filter((f) => f.endsWith('.py')).sort();
	const times = await Promise.all(files.map(async (f) => (await stat(path.join(DIR, f))).mtimeMs));
	return files.map((f, i) => `${f}:${times[i]}`).join('\n');
}

export async function listShorts(): Promise<Map<string, ShortQuestion>> {
	const stamp = await stampOf();
	if (cache?.stamp === stamp) return cache.bank;
	const bank = run(PYTHON, [JUDGE, 'shorts'], { cwd: ROOT, maxBuffer: 256 * 1024 * 1024 }).then(({ stdout, stderr }) => {
		if (stderr.trim()) console.warn(stderr.trim());
		return new Map((JSON.parse(stdout) as ShortQuestion[]).map((q) => [q.id, q]));
	});
	cache = { stamp, bank };
	bank.catch(() => (cache = null));
	return bank;
}

/** A one-paragraph text without the paragraph around it. */
export const inline = (text: string, page: ShortPage) => renderMarkdown(text, page.figures).trim().replace(/^<p>([\s\S]*)<\/p>$/, '$1');

function cardOf(q: ShortQuestion, version: number, reason: Reason, lang: ContentLang): ShortCard {
	const page = q.versions[version][lang];
	return { id: q.id, version, kind: q.kind, reason, askHtml: renderMarkdown(page.ask, page.figures), options: page.options?.map((o) => inline(o, page)) ?? null };
}

export type Session = {
	card: ShortCard | null;
	/** Today's answers, and how many learnt skills have questions or have faded. */
	today: { answered: number; correct: number };
	skills: { asked: number; faded: number };
};

/** The next question for the user, and where the day stands. */
export async function nextShort(userId: number, lang: ContentLang): Promise<Session> {
	const [bank, answers] = await Promise.all([listShorts(), shortAnswers(userId)]);
	const [fades, flagged] = await Promise.all([
		fadesIn(userId, answers),
		db()<{ question: string; version: number }[]>`select question, version from short_answers where user_id = ${userId} and flag is not null`
	]);
	const questions = [...bank.values()].map((q) => ({ id: q.id, skill: q.skill, also: q.also, kind: q.kind, versions: q.versions.length }));
	const today = dayOf(Date.now());
	const picked = pickNext({ questions, fades, answers, today, skip: new Set(flagged.map((f) => `${f.question}#${f.version}`)) });
	const todays = answers.filter((a) => a.day === today);
	const covered = new Set(questions.map((q) => q.skill).filter((s) => s in fades));
	return {
		card: picked && cardOf(bank.get(picked.id)!, picked.version, picked.reason, lang),
		today: { answered: todays.length, correct: todays.filter((a) => a.correct).length },
		skills: { asked: covered.size, faded: [...covered].filter((s) => fades[s] < 0).length }
	};
}

/** A number as typed: a decimal point or comma, a minus of any kind, or a fraction. */
export function readNumber(text: string): number | null {
	const t = text.trim().replace(/[−–]/g, '-').replace(',', '.').replace(/\s+/g, '');
	const m = /^([+-]?(?:\d+\.?\d*|\.\d+))(?:\/(\d+\.?\d*))?$/.exec(t);
	if (!m) return null;
	const v = Number(m[1]) / (m[2] ? Number(m[2]) : 1);
	return Number.isFinite(v) ? v : null;
}

const same = (a: number[], b: number[]) => a.length === b.length && a.every((x, i) => x === b[i]);

/** Grade an answer and keep it. `answer` is null for "I don't remember". */
export async function answerShort(
	userId: number,
	lang: ContentLang,
	sent: { id: string; version: number; answer: number[] | string | null; ms: number }
): Promise<ShortResult | { refused: string }> {
	const q = (await listShorts()).get(sent.id);
	const version = q?.versions[sent.version];
	if (!q || !version) return { refused: 'This question has changed. Load the next one.' };
	const page = version[lang];

	let correct = false;
	let slip: string | null = null;
	let kept: number[] | number | null = null;
	if (q.kind === 'number') {
		if (sent.answer !== null) {
			const x = typeof sent.answer === 'string' ? readNumber(sent.answer) : null;
			if (x === null) return { refused: 'Type a number, such as -3, 2.5 or 1/2.' };
			kept = x;
			correct = Math.abs(x - (version.key as number)) < 1e-6;
			// a wrong value is recognised when it is typed rounded, to two decimals or more
			const near = Number.isInteger(x) ? 1e-6 : 0.0051;
			if (!correct) slip = (page.slips as [number, string][] | undefined)?.find(([v]) => Math.abs(v - x) < near)?.[1] ?? null;
		}
	} else if (sent.answer !== null) {
		const key = version.key as number[];
		const picked = Array.isArray(sent.answer) ? sent.answer : [];
		const n = page.options!.length;
		if (!picked.length || new Set(picked).size !== picked.length || picked.some((i) => !Number.isInteger(i) || i < 0 || i >= n)) return { refused: 'Pick an answer first.' };
		kept = q.kind === 'multi' ? picked.toSorted((a, b) => a - b) : picked;
		correct = same(kept, key);
		if (!correct && page.slips) slip = kept.filter((i) => !key.includes(i)).map((i) => (page.slips as (string | null)[])[i]).filter(Boolean).join(' ') || null;
	}

	const skills = [q.skill, ...q.also];
	const ms = Math.round(Math.min(Math.max(0, sent.ms || 0), 3_600_000));
	const [row] = await db()<{ id: number }[]>`
		insert into short_answers (user_id, question, version, kind, skills, answer, correct, ms, seconds)
		values (${userId}, ${q.id}, ${sent.version}, ${q.kind}, ${skills}, ${kept === null ? null : db().json(kept)}, ${correct}, ${ms}, ${q.seconds})
		returning id`;

	const answers = await shortAnswers(userId);
	const today = dayOf(Date.now());
	const mine = answers.filter((a) => a.day === today && a.skills[0] === q.skill);
	const misses = mine.filter((a) => !a.correct).length;
	const counts = correct || mine.some((a) => a.correct) || misses > 1;
	return {
		answerId: row.id,
		correct,
		key: q.kind === 'number' ? null : (version.key as number[]),
		value: q.kind === 'number' ? String(Number((version.key as number).toFixed(6))) : null,
		slipHtml: slip && inline(slip, page),
		whyHtml: renderMarkdown(page.why, page.figures),
		skill: q.skill,
		fadesIn: counts ? ((await fadesIn(userId, answers))[q.skill] ?? null) : null,
		review: !correct && stuck(mine) ? await problemFor(userId, q.skill) : null
	};
}

/** A problem to go over a skill with: the easiest the user solved, else the easiest. */
async function problemFor(userId: number, skill: string): Promise<ShortResult['review']> {
	const [all, solved] = await Promise.all([listProblems(), solvedSlugs(userId)]);
	const ps = all.filter((p) => p.skills?.includes(skill));
	const p = ps.find((x) => solved.has(x.slug)) ?? ps[0];
	return p ? { slug: p.slug, title: p.title } : null;
}

/** Say that something is wrong with a question answered: that version is not asked again. */
export async function flagShort(userId: number, answerId: number, note: string): Promise<void> {
	await db()`update short_answers set flag = ${note.trim().slice(0, 500)} where id = ${answerId} and user_id = ${userId}`;
}
