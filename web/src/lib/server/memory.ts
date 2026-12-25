// Each learnt skill's memory (D-017), replayed from the user's graded submissions (lib/memory).
import { dayOf, outcomeOf, replay, type SkillMemory, type Work } from '$lib/memory/replay';
import { shortsWorks, type ShortAnswer, type ShortKind, type Sure } from '$lib/memory/shorts';
import type { Problem, Verdict } from '$lib/types';
import { db } from './db';
import { listProblems } from './problems';
import { gateSlugs, getSyllabus } from './syllabus';

export type Row = { slug: string; checkpoint: number; attempt_id: number | null; checkpoints: number | null; verdict: Verdict; created_at: Date };

/** Skills the learner said they never learnt (short_reports), and when: what came before does not count. */
async function unlearntSince(userId: number): Promise<Map<string, Date>> {
	const rows = await db()<{ skill: string; at: Date }[]>`
		select skill, max(created_at) as at from short_reports where user_id = ${userId} and reason = 'unlearnt' group by skill`;
	return new Map(rows.map((r) => [r.skill, r.at]));
}

export type History = { rows: Row[]; problems: Map<string, Problem>; unlearnt: Map<string, Date>; gates: Set<string> };

/** Every submission of the user, oldest first, and what it takes to read them as work. */
export async function historyOf(userId: number): Promise<History> {
	const [unlearnt, problems, gates, rows] = await Promise.all([
		unlearntSince(userId),
		listProblems(),
		gateSlugs(),
		db()<Row[]>`
			select s.slug, s.checkpoint, s.attempt_id, a.checkpoints, s.verdict, s.created_at
			from submissions s left join attempts a on a.id = s.attempt_id
			where s.user_id = ${userId} order by s.id`
	]);
	return { rows, unlearnt, gates, problems: new Map(problems.map((p) => [p.slug, p])) };
}

/** The user's practice as pieces of work: one per day and problem, or checkpoint of an attempt. A block's gate is none. */
export function worksOf({ rows, problems, unlearnt, gates }: History): Work[] {
	const passed = new Map<number, Set<number>>();
	const works: Work[] = [];
	for (const runs of Map.groupBy(rows, (r) => `${dayOf(r.created_at)} ${r.slug} ${r.checkpoint} ${r.attempt_id}`).values()) {
		const { slug, checkpoint, attempt_id: attempt, checkpoints, created_at } = runs[0];
		const problem = problems.get(slug);
		const outcome = outcomeOf(runs.map((r) => r.verdict));
		if (!problem || !outcome || gates.has(slug)) continue;
		const own = problem.checkpoints?.[checkpoint]?.skills ?? [];
		const until = runs.at(-1)!.created_at;
		const skills = (own.length ? own : (problem.skills ?? [])).filter((s) => !(unlearnt.get(s)! >= until));
		if (!skills.length) continue;
		// A step of an attempt teaches its own skill; without one, the attempt does, with its last step.
		let learns = true;
		if (attempt !== null) {
			const steps = passed.get(attempt) ?? new Set<number>();
			passed.set(attempt, steps);
			if (outcome !== 'failed') steps.add(checkpoint);
			learns = own.length > 0 || steps.size >= (checkpoints ?? 1);
		}
		// which of its skills a failure is about is not known
		works.push({ day: dayOf(created_at), skills, outcome, learns, weight: outcome === 'failed' ? 1 / skills.length : 1 });
	}
	return works;
}

type AnswerRow = { hints: number; sure: Sure | null; question: string; version: number; kind: ShortKind; skills: string[]; correct: boolean; ms: number; seconds: number; created_at: Date };

/** Every short question the user answered (F-012), oldest first. */
export async function shortAnswers(userId: number): Promise<(ShortAnswer & { at: number })[]> {
	const rows = await db()<AnswerRow[]>`
		select question, version, kind, skills, correct, ms, seconds, hints, sure, created_at from short_answers a
		where user_id = ${userId} and not void and not exists (select 1 from short_reports r
			where r.user_id = a.user_id and r.reason = 'unlearnt' and r.skill = a.skills[1] and r.created_at >= a.created_at)
		order by id`;
	return rows.map(({ created_at, ...r }) => ({ ...r, at: created_at.getTime(), day: dayOf(created_at) }));
}

/** What each skill of the syllabus builds on. */
export async function buildsOn(): Promise<Record<string, string[]>> {
	return Object.fromEntries((await getSyllabus()).blocks.flatMap((b) => Object.entries(b.skills).map(([id, k]) => [id, k.after])));
}

export async function memoryOf(userId: number, answers?: ShortAnswer[]): Promise<Map<string, SkillMemory>> {
	const [history, shorts, after] = await Promise.all([historyOf(userId), answers ?? shortAnswers(userId), buildsOn()]);
	return replay([...worksOf(history), ...shortsWorks(shorts)], after);
}

/** Days from today until each learnt skill fades; below 0 it has faded. */
export async function fadesIn(userId: number, answers?: ShortAnswer[]): Promise<Record<string, number>> {
	const today = dayOf(Date.now());
	return Object.fromEntries([...(await memoryOf(userId, answers))].map(([id, m]) => [id, m.fadesOn - today]));
}
