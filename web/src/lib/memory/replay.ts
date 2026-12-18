// What the learner still remembers (D-017), replayed from what they did: nothing is stored, so a
// change of rule or weight changes the past with it. Days are whole learner days (`dayOf`), and all
// the work on a skill in one day is one review of it.
import { firstReview, nextReview, type Grade, type Memory } from './fsrs.ts';

/**
 * One day's work on one thing that trains skills: a problem, or a checkpoint of one.
 * `ok` did it at the first try, `struggled` did it after wrong answers, `failed` left it undone.
 */
export type Work = {
	day: number;
	skills: string[];
	outcome: 'ok' | 'struggled' | 'failed';
	/** It finishes a problem: what turns an unknown skill into a learnt one. Reviews need not. */
	learns: boolean;
	/** How much it says about the memory, in (0, 1]: a whole problem 1, a question one can guess less. */
	weight: number;
};

export type SkillMemory = Memory & {
	/** The day the skill fades: its chance of being remembered falls below 90%. May have a fraction. */
	fadesOn: number;
	/** The day it was learnt, and the last day it was reviewed itself (not through a harder skill). */
	learnt: number;
	reviewed: number;
	/** Missed in its last review: it waits at once, whatever day it would have faded on. */
	lapsed: boolean;
};

/** Skills held in mind by harder ones: a success also reviews what it builds on, half as much per step. */
const THROUGH = 0.5;
const STEPS = 2;

type State = Memory & { learnt: number; reviewed: number; from: number; lapsed: boolean };

const memories = (state: Map<string, State>): Map<string, SkillMemory> =>
	new Map([...state].map(([id, { from, ...s }]) => [id, { ...s, fadesOn: s.lapsed ? s.reviewed : from + s.stability }]));

/** Vietnam time, and a night's work until 4 a.m. still belongs to the day before. */
const SHIFT_H = 7 - 4;
export function dayOf(at: Date | string | number): number {
	return Math.floor((new Date(at).getTime() / 3_600_000 + SHIFT_H) / 24);
}

/** The day's grade and weight for a skill, from everything done on it that day. */
function dayReview(works: Work[]): { grade: Grade; weight: number } {
	const done = works.filter((x) => x.outcome !== 'failed');
	const failed = works.filter((x) => x.outcome === 'failed');
	const all = (xs: Work[]) => 1 - xs.reduce((left, x) => left * (1 - x.weight), 1);
	if (!done.length) return { grade: 1, weight: all(failed) };
	const clean = done.filter((x) => x.outcome === 'ok').length;
	return { grade: !failed.length && clean / done.length >= 0.75 ? 3 : 2, weight: all(done) };
}

/** Move a memory part of the way (`weight`) to where a full review would take it. */
function blend(s: State, full: Memory, weight: number, day: number): State {
	return {
		...s,
		stability: s.stability + weight * (full.stability - s.stability),
		difficulty: s.difficulty + weight * (full.difficulty - s.difficulty),
		from: s.from + weight * (day - s.from)
	};
}

/** Every learnt skill's memory after `works`. `after` lists what each skill builds on. */
export function replay(works: Work[], after: Record<string, string[]>): Map<string, SkillMemory> {
	let last = new Map<string, SkillMemory>();
	for (const [, m] of replayDays(works, after)) last = m;
	return last;
}

/** The same, day by day: what was remembered at the end of each day with work in it, oldest first. */
export function* replayDays(works: Work[], after: Record<string, string[]>): Generator<[day: number, memories: Map<string, SkillMemory>]> {
	const state = new Map<string, State>();
	const days = Map.groupBy(works, (x) => x.day);
	for (const day of [...days.keys()].sort((a, b) => a - b)) {
		const today = days.get(day)!;
		const bySkill = new Map<string, Work[]>();
		for (const x of today) for (const id of new Set(x.skills)) bySkill.set(id, [...(bySkill.get(id) ?? []), x]);

		for (const [id, mine] of bySkill) {
			const s = state.get(id);
			const { grade, weight } = dayReview(mine);
			if (!s) {
				if (!mine.some((x) => x.learns && x.outcome !== 'failed')) continue; // still learning it
				// Solving a whole problem at the first try means the skill was there already (FSRS's Easy);
				// getting there after wrong answers is learning it well (Good).
				state.set(id, { ...firstReview(grade === 3 ? 4 : 3), learnt: day, reviewed: day, from: day, lapsed: false });
				continue;
			}
			const next = blend(s, nextReview(s, day - s.from, grade), weight, day);
			// forgotten: it waits for a review at once, whatever is left of its stability
			const lapsed = grade === 1 ? s.lapsed || weight >= 0.5 : weight >= 0.5 ? false : s.lapsed;
			state.set(id, { ...next, reviewed: day, lapsed });
		}

		// what the day's successes held in mind without naming it
		const held = new Map<string, number>();
		for (const x of today) {
			if (x.outcome === 'failed') continue;
			let layer = x.skills;
			for (let step = 1, part = x.weight * THROUGH; step <= STEPS; step++, part *= THROUGH) {
				layer = [...new Set(layer.flatMap((id) => after[id] ?? []))];
				for (const id of layer) if (!bySkill.has(id)) held.set(id, Math.max(held.get(id) ?? 0, part));
			}
		}
		for (const [id, part] of held) {
			const s = state.get(id);
			if (s && !s.lapsed) state.set(id, blend(s, nextReview(s, day - s.from, 3), part, day));
		}
		yield [day, memories(state)];
	}
}

/** Verdicts that say nothing about the skill: not judged, or a crash, often a slip of the keyboard. */
const SILENT = new Set(['QUEUED', 'RUNNING', 'JUDGE_ERROR', 'RTE']);

/**
 * One day's submissions to one problem or checkpoint, oldest first, as an outcome; null when they say
 * nothing. What comes after the first AC does not count: the learner is trying things out. A single
 * wrong answer with no AC is not giving up either.
 */
export function outcomeOf(verdicts: string[]): Work['outcome'] | null {
	const ac = verdicts.indexOf('AC');
	const wrong = (ac < 0 ? verdicts : verdicts.slice(0, ac)).filter((v) => !SILENT.has(v)).length;
	if (ac >= 0) return wrong ? 'struggled' : 'ok';
	return wrong >= 2 ? 'failed' : null;
}
