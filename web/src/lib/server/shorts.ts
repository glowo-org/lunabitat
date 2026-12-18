// Short questions (F-012): the bank from the judge, the next question, and grading. The key stays here.
import { execFile } from 'node:child_process';
import { readdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { promisify } from 'node:util';
import { dayOf } from '$lib/memory/replay';
import { pickNext, stuck, type Reason, type Sure } from '$lib/memory/shorts';
import type { ContentLang, ShortCard, ShortPage, ShortQuestion, ShortReason, ShortResult } from '$lib/types';
import { db } from './db';
import { renderMarkdown } from './markdown';
import { fadesIn, shortAnswers } from './memory';
import { JUDGE, PYTHON, ROOT } from './paths';
import { listProblems } from './problems';
import { solvedSlugs } from './submissions';

const run = promisify(execFile);
const DIR = path.join(ROOT, 'shorts');
type Summary = Record<ContentLang, { text: string; figures: Record<string, string> }>;
export type ShortBank = { questions: Map<string, ShortQuestion>; summaries: Record<string, Summary> };
let cache: { stamp: string; bank: Promise<ShortBank> } | null = null;

/** Changes when a question file does, so an edit shows without a restart and nothing else re-renders. */
async function stampOf(): Promise<string> {
	const files = (await readdir(DIR, { recursive: true }).catch(() => [])).filter((f) => f.endsWith('.py')).sort();
	const times = await Promise.all(files.map(async (f) => (await stat(path.join(DIR, f))).mtimeMs));
	return files.map((f, i) => `${f}:${times[i]}`).join('\n');
}

export async function listShorts(): Promise<ShortBank> {
	const stamp = await stampOf();
	if (cache?.stamp === stamp) return cache.bank;
	const bank = run(PYTHON, [JUDGE, 'shorts'], { cwd: ROOT, maxBuffer: 256 * 1024 * 1024 }).then(({ stdout, stderr }) => {
		if (stderr.trim()) console.warn(stderr.trim());
		const { questions, summaries } = JSON.parse(stdout) as { questions: ShortQuestion[]; summaries: Record<string, Summary> };
		return { questions: new Map(questions.map((q) => [q.id, q])), summaries };
	});
	cache = { stamp, bank };
	bank.catch(() => (cache = null));
	return bank;
}

/** A one-paragraph text without the paragraph around it. */
export const inline = (text: string, page: ShortPage) => renderMarkdown(text, page.figures).trim().replace(/^<p>([\s\S]*)<\/p>$/, '$1');

export function summaryHtml(bank: ShortBank, skill: string, lang: ContentLang): string | null {
	const r = bank.summaries[skill]?.[lang];
	return r ? renderMarkdown(r.text, r.figures) : null;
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
	const [fades, reported] = await Promise.all([
		fadesIn(userId, answers),
		db()<{ question: string; rev: string }[]>`
			select distinct question, rev from short_reports where user_id = ${userId} and reason <> 'unlearnt'`
	]);
	const questions = [...bank.questions.values()].map((q) => ({ id: q.id, skill: q.skill, also: q.also, kind: q.kind, versions: q.versions.length }));
	const today = dayOf(Date.now());
	const picked = pickNext({ questions, fades, answers, today, skip: new Set(reported.filter((r) => bank.questions.get(r.question)?.rev === r.rev).map((r) => r.question)) });
	const todays = answers.filter((a) => a.day === today);
	const covered = new Set(questions.map((q) => q.skill).filter((s) => s in fades));
	let card: ShortCard | null = null;
	if (picked) {
		const q = bank.questions.get(picked.id)!;
		const page = q.versions[picked.version][lang];
		card = {
			id: q.id, version: picked.version, kind: q.kind, reason: picked.reason,
			askHtml: renderMarkdown(page.ask, page.figures),
			options: page.options?.map((o) => inline(o, page)) ?? null,
			hints: page.hints.map((h) => inline(h, page))
		};
	}
	return {
		card,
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
	sent: { id: string; version: number; answer: number[] | string | null; ms: number; hints: number }
): Promise<ShortResult | { refused: string }> {
	const bank = await listShorts();
	const q = bank.questions.get(sent.id);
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
		insert into short_answers (user_id, question, version, kind, skills, answer, correct, ms, seconds, hints)
		values (${userId}, ${q.id}, ${sent.version}, ${q.kind}, ${skills}, ${kept === null ? null : db().json(kept)}, ${correct}, ${ms}, ${q.seconds}, ${Math.min(Math.max(0, Math.round(sent.hints) || 0), page.hints.length)})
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
		summary: { html: summaryHtml(bank, q.skill, lang), ...(await problemsFor(userId, q.skill)) },
		enough: !correct && stuck(mine)
	};
}

/** How sure the learner was of a right answer, said as they go on to the next question. */
export async function rateShort(userId: number, answerId: number, sure: Sure): Promise<void> {
	await db()`update short_answers set sure = ${sure} where id = ${answerId} and user_id = ${userId} and correct`;
}

/** The problems the user learnt a skill with, easiest first; those it could be learnt with when there is none. */
async function problemsFor(userId: number, skill: string): Promise<{ problems: { slug: string; title: string }[]; solved: boolean }> {
	const [all, solved] = await Promise.all([listProblems(), solvedSlugs(userId)]);
	const ps = all.filter((p) => p.skills?.includes(skill));
	const mine = ps.filter((p) => solved.has(p.slug));
	return { problems: (mine.length ? mine : ps).slice(0, 3).map((p) => ({ slug: p.slug, title: p.title })), solved: mine.length > 0 };
}

/**
 * What the learner says about a question, answered or not. It is set aside until its file changes, and
 * an answer just given to it does not count. A skill they say they never learnt is not asked, and not
 * counted as learnt, until they solve a problem with it again: that problem is returned.
 */
export async function reportShort(
	userId: number,
	sent: { id: string; version: number; reason: ShortReason; note: string }
): Promise<{ skill: string; problem: { slug: string; title: string } | null } | null> {
	const q = (await listShorts()).questions.get(sent.id);
	if (!q || !q.versions[sent.version]) return null;
	const sql = db();
	await sql.begin(async (tx) => {
		await tx`
			insert into short_reports (user_id, question, version, rev, skill, reason, note)
			values (${userId}, ${q.id}, ${sent.version}, ${q.rev}, ${q.skill}, ${sent.reason}, ${sent.note.trim().slice(0, 500) || null})`;
		await tx`
			update short_answers set void = true
			where user_id = ${userId} and question = ${q.id} and version = ${sent.version} and created_at > now() - interval '1 hour'`;
	});
	return { skill: q.skill, problem: sent.reason === 'unlearnt' ? ((await problemsFor(userId, q.skill)).problems[0] ?? null) : null };
}
