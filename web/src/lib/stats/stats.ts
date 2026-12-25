// The numbers of the statistics page (F-013), from what the learner did. Pure: server/stats.ts reads
// the history, the page draws it. Days are learner days (`dayOf`: they turn at 4 a.m. in Vietnam).
import { dayOf, replayDays, type SkillMemory, type Work } from '../memory/replay.ts';
import type { ShortAnswer } from '../memory/shorts.ts';
import { bySubject } from '../subjects.ts';

export type Run = { slug: string; checkpoint: number; attempt_id: number | null; checkpoints: number | null; verdict: string; created_at: Date };
export type Answer = ShortAnswer & { at: number };
export type Solve = { slug: string; at: number; day: number };

/** A screen left open is not time spent: one answer counts for three minutes at most. */
const AWAY_MS = 180_000;
/** Short questions further apart than this are two sittings. */
const SITTING_MS = 20 * 60_000;
const WEEK_MS = 7 * 24 * 3_600_000;

/** The Sunday that begins a day's week. Day 3 was one. */
export const weekStart = (day: number) => day - ((((day + 4) % 7) + 7) % 7);

/** The hour of a moment in its learner day, from 4 to 28: an hour past midnight is 25. */
export const hourOf = (at: number) => ((at / 3_600_000 + 7 - 4) % 24) + 4;

/** Right, and not by luck, as the memory model counts it. */
const right = (a: ShortAnswer) => a.correct && a.sure !== 'guess';
/** 0 right, 1 right with a hint or not sure, 2 missed. */
export const gradeOf = (a: ShortAnswer) => (!right(a) ? 2 : a.hints || a.sure === 'unsure' ? 1 : 0);
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0);
const seconds = (as: Answer[]) => Math.round(sum(as.map((a) => Math.min(a.ms, AWAY_MS))) / 1000);

/**
 * Every time a problem was solved: an AC of a one-step problem, or the AC that completes an attempt
 * at one with steps (`multi`).
 */
export function solvesOf(runs: Run[], multi: Set<string>): Solve[] {
	const steps = new Map<number, Set<number>>();
	const solves: Solve[] = [];
	for (const r of runs) {
		if (r.verdict !== 'AC') continue;
		const at = r.created_at.getTime();
		if (r.attempt_id !== null) {
			const done = steps.get(r.attempt_id) ?? new Set<number>();
			steps.set(r.attempt_id, done);
			const before = done.size;
			done.add(r.checkpoint);
			if (done.size === before || done.size !== (r.checkpoints ?? 1)) continue;
		} else if (multi.has(r.slug)) continue;
		solves.push({ slug: r.slug, at, day: dayOf(at) });
	}
	return solves;
}

type Memories = Map<string, SkillMemory>;
/** What was remembered at the end of a day, for any day. */
function memoryAt(works: Work[], after: Record<string, string[]>): (day: number) => Memories {
	const days = [...replayDays(works, after)];
	return (day) => days.findLast(([d]) => d <= day)?.[1] ?? new Map();
}

export type WeekNumbers = {
	answered: number;
	seconds: number;
	/** Right answers out of 100; null without any. */
	right: number | null;
	/** Skills that became overdue this week. One missed in a review is not overdue. */
	faded: number;
	/** Skills that would have faded before the week is out, and were reviewed first. */
	saved: number;
	learnt: number;
};

/** The week of the moment `until`, up to that moment; `works` and `answers` end there too. */
export function weekNumbers(until: number, works: Work[], answers: Answer[], after: Record<string, string[]>): WeekNumbers {
	const today = dayOf(until);
	const from = weekStart(today);
	const at = memoryAt(works, after);
	const faded = new Set<string>();
	const saved = new Set<string>();
	for (let day = from; day <= today; day++) {
		const before = at(day - 1);
		for (const [id, m] of at(day)) {
			const was = before.get(id);
			if (!was) continue;
			if (!m.lapsed && m.fadesOn < day && was.fadesOn >= day - 1) faded.add(id);
			// reviewed itself, or held in mind by a harder skill for long enough
			const moved = m.reviewed === day ? m.fadesOn > was.fadesOn : m.fadesOn >= from + 7;
			if (moved && was.fadesOn >= day && was.fadesOn < from + 7) saved.add(id);
		}
	}
	for (const id of faded) saved.delete(id);
	const mine = answers.filter((a) => a.day >= from);
	return {
		answered: mine.length,
		seconds: seconds(mine),
		right: mine.length ? Math.round((100 * mine.filter(right).length) / mine.length) : null,
		faded: faded.size,
		saved: saved.size,
		learnt: at(today).size
	};
}

/** Days until a skill fades, as the page groups them: faded, then up to each of these. */
export const HOLDS = [0, 7, 14, 30, 90, Infinity];

export type Input = {
	now: number;
	runs: Run[];
	answers: Answer[];
	/** The learner's work up to a moment, short questions included. */
	worksUntil: (until: number) => Work[];
	after: Record<string, string[]>;
	/** Each skill's subject, and each problem's title and rating. */
	subjects: Record<string, string>;
	problems: Map<string, { title: string; rating: number }>;
	multi: Set<string>;
	/** How many skills the bank has a problem for. */
	bank: number;
};
export type Stats = ReturnType<typeof statistics>;

export function statistics({ now, runs, answers, worksUntil, after, subjects, problems, multi, bank }: Input) {
	const today = dayOf(now);
	const solves = solvesOf(runs, multi).filter((s) => problems.has(s.slug));
	const works = worksUntil(now);

	// days with anything in them, and how many came in a row
	const busy = new Set([...runs.map((r) => dayOf(r.created_at)), ...answers.map((a) => a.day)]);
	const start = busy.size ? Math.min(...busy) : today;
	let run = 0;
	let longest = 0;
	for (let d = start; d <= today; d++) longest = Math.max(longest, (run = busy.has(d) ? run + 1 : 0));
	let streak = 0;
	for (let d = busy.has(today) ? today : today - 1; busy.has(d); d--) streak++;

	// today: what was done and when
	const firstToday = new Map<string, Solve>();
	for (const s of solves) if (s.day === today && !firstToday.has(s.slug)) firstToday.set(s.slug, s);
	const todays = answers.filter((a) => a.day === today);
	const sittings: { from: number; to: number; n: number }[] = [];
	for (const a of todays) {
		const last = sittings.at(-1);
		if (last && a.at - last.to < SITTING_MS) Object.assign(last, { to: a.at, n: last.n + 1 });
		else sittings.push({ from: a.at, to: a.at, n: 1 });
	}

	// the year: whole weeks from a Sunday, so that a column of the map is a week
	const from = weekStart(today) - 52 * 7;
	const perDay = Map.groupBy(solves, (s) => s.day);
	const shortsPerDay = Map.groupBy(answers, (a) => a.day);
	const year = Array.from({ length: today - from + 1 }, (_, i) => i + from);

	const solved = new Set(solves.map((s) => s.slug));
	const ratings: Record<number, number> = {};
	for (const slug of solved) {
		const { rating } = problems.get(slug)!;
		ratings[rating] = (ratings[rating] ?? 0) + 1;
	}
	const verdicts: Record<string, number> = {};
	for (const r of runs) verdicts[r.verdict] = (verdicts[r.verdict] ?? 0) + 1;

	// skills: learnt by subject, and how many of them had not faded, each day since the first
	const at = memoryAt(works, after);
	const of = (id: string) => subjects[id] ?? 'other';
	const names = [...new Set([...at(today).keys()].map(of))].sort(bySubject);
	const counts = names.map(() => [] as number[]);
	const fresh: number[] = [];
	for (let d = start; d <= today; d++) {
		const m = [...at(d)];
		names.forEach((name, i) => counts[i].push(m.filter(([id]) => of(id) === name).length));
		fresh.push(m.filter(([, s]) => s.fadesOn >= d).length);
	}
	const left = [...at(today).values()].map((m) => m.fadesOn - today);
	const holds = HOLDS.map((to, i) => left.filter((x) => x < to && x >= (i ? HOLDS[i - 1] : -Infinity)).length);

	const then = now - WEEK_MS;
	return {
		today: {
			day: today,
			now: hourOf(now),
			problems: [...firstToday.values()].map((s) => ({ slug: s.slug, title: problems.get(s.slug)!.title, hour: hourOf(s.at) })),
			shorts: sittings.map((s) => ({ hour: hourOf((s.from + s.to) / 2), n: s.n })),
			seconds: seconds(todays),
			skills: new Set(works.filter((w) => w.day === today && w.outcome !== 'failed').flatMap((w) => w.skills)).size,
			streak,
			before: [6, 5, 4, 3, 2, 1].map((n) => ({ day: today - n, on: busy.has(today - n) })),
			on: busy.has(today)
		},
		year: {
			from,
			problems: year.map((d) => new Set(perDay.get(d)?.map((s) => s.slug)).size),
			shorts: year.map((d) => shortsPerDay.get(d)?.length ?? 0)
		},
		totals: {
			solved: solved.size,
			month: new Set(solves.filter((s) => s.day > today - 30).map((s) => s.slug)).size,
			days: busy.size,
			longest,
			answered: answers.length,
			answeredMonth: answers.filter((a) => a.day > today - 30).length,
			shortsDays: shortsPerDay.size
		},
		ratings,
		verdicts,
		skills: { from: start, subjects: names.map((id, i) => ({ id, counts: counts[i] })), fresh },
		holds,
		days: Array.from({ length: 7 }, (_, i) => today - 6 + i).map((day) => {
			const grades = (shortsPerDay.get(day) ?? []).map(gradeOf);
			return { day, counts: [0, 1, 2].map((g) => grades.filter((x) => x === g).length) };
		}),
		week: {
			now: weekNumbers(now, works, answers, after),
			then: weekNumbers(then, worksUntil(then), answers.filter((a) => a.at <= then), after),
			bank
		}
	};
}
