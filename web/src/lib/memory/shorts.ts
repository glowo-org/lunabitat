// Short questions in the memory model (F-012, M-009): what a day's answers on a skill amount to, and
// which question to ask next. Pure, like replay.ts.
import type { Work } from './replay.ts';

export type ShortKind = 'choice' | 'multi' | 'number' | 'order' | 'line';

/** One answer, oldest first in every list here. */
export type ShortAnswer = {
	question: string;
	version: number;
	kind: ShortKind;
	/** The skill it reviews, then the others it needs. */
	skills: string[];
	correct: boolean;
	ms: number;
	seconds: number;
	day: number;
	/** Hints opened before the answer. */
	hints?: number;
	/** What the learner said of a right answer; null or missing when they did not say. */
	sure?: Sure | null;
};
export type Sure = 'sure' | 'unsure' | 'guess';

/** Right, and not by luck: the only kind of answer that shows the skill is still there. */
const knew = (a: ShortAnswer) => a.correct && a.sure !== 'guess';

/** How much a right or wrong answer says about the memory: less when it can be guessed. A problem is 1. */
export const WEIGHT: Record<ShortKind, number> = { choice: 0.5, line: 0.5, multi: 0.65, order: 0.65, number: 0.75 };
/** What a right answer is worth after no hint, one, two or three: the more was told, the less was remembered. */
const AFTER_HINTS = [1, 0.6, 0.4, 0.25];
const UNSURE = 0.6;
const weightOf = (a: ShortAnswer) =>
	WEIGHT[a.kind] * (knew(a) ? AFTER_HINTS[Math.min(a.hints ?? 0, AFTER_HINTS.length - 1)] * (a.sure === 'unsure' ? UNSURE : 1) : 1);
/** Right, but with an effort: slowly, with a hint, or without being sure. */
const laboured = (a: ShortAnswer, pace: number) => !!a.hints || a.sure === 'unsure' || slow(a, pace);

/** How the learner's time compares with the author's, on what they got right; 1 until there is enough to tell. */
export function paceOf(answers: ShortAnswer[]): number {
	const ratios = answers.filter(knew).slice(-50).map((a) => a.ms / 1000 / a.seconds).sort((a, b) => a - b);
	return ratios.length < 10 ? 1 : ratios[Math.floor(ratios.length / 2)];
}

/** Twice the learner's usual time. Far longer than that, they were away: it says nothing. */
function slow(a: ShortAnswer, pace: number): boolean {
	const ratio = a.ms / 1000 / a.seconds / pace;
	return ratio > 2 && ratio < 8;
}

/** A right answer reviews every skill it needed; a wrong one is put down to the skill it is about. */
const about = (a: ShortAnswer) => (knew(a) ? a.skills : a.skills.slice(0, 1));

/**
 * One day's answers on one skill as a piece of work, or null when they say nothing yet: a single wrong
 * answer may be a slip, so it only brings a second question. A lucky guess is as good as a wrong one. Forgotten is wrong more often than right,
 * with no right answer to end on.
 */
export function shortsWork(skill: string, day: number, answers: ShortAnswer[], pace: number): Work | null {
	const right = answers.filter(knew);
	const wrong = answers.length - right.length;
	if (!right.length && wrong < 2) return null;
	const recovered = knew(answers.at(-1)!);
	const outcome = !wrong ? (right.filter((a) => laboured(a, pace)).length * 2 > right.length ? 'struggled' : 'ok')
		: recovered || wrong < 2 || wrong <= right.length ? 'struggled' : 'failed';
	const counted = outcome === 'failed' ? answers.filter((a) => !knew(a)) : right;
	const weight = 1 - counted.reduce((left, a) => left * (1 - weightOf(a)), 1);
	return { day, skills: [skill], outcome, learns: false, weight };
}

/** Every answer as work for `replay`: one piece per skill and day. */
export function shortsWorks(answers: ShortAnswer[]): Work[] {
	const pace = paceOf(answers);
	const groups = new Map<string, { skill: string; day: number; answers: ShortAnswer[] }>();
	for (const a of answers)
		for (const skill of about(a)) {
			const key = `${a.day} ${skill}`;
			const g = groups.get(key) ?? { skill, day: a.day, answers: [] };
			g.answers.push(a);
			groups.set(key, g);
		}
	return [...groups.values()].map((g) => shortsWork(g.skill, g.day, g.answers, pace)).filter((x): x is Work => !!x);
}

export type Candidate = { id: string; skill: string; also: string[]; kind: ShortKind; versions: number };
/** Why a question comes up: a second try at a skill just missed, a fading skill, or practice beyond that. */
export type Reason = 'again' | 'faded' | 'soon' | 'extra';
export type Pick = { id: string; version: number; reason: Reason };

/** Questions asked before a missed skill comes back, and before the same question may. */
const GAP = 2;
const REST = 6;
/** A skill missed this often in a day, and more often than not, is left for tomorrow or a whole problem. */
export const ENOUGH = 3;
export function stuck(todaysOnSkill: ShortAnswer[]): boolean {
	const misses = todaysOnSkill.filter((a) => !knew(a)).length;
	return misses >= ENOUGH && misses * 2 > todaysOnSkill.length;
}

/**
 * The next question. Skills that fade come first, the same skill never twice in a row while there is
 * another, and a missed skill returns a little later with another question. `fades` holds the days
 * until each learnt skill fades (below 0: faded); other skills are never asked.
 */
export function pickNext(input: {
	questions: Candidate[];
	fades: Record<string, number>;
	answers: ShortAnswer[];
	today: number;
	/** Questions not to ask: the ones the learner reported. */
	skip?: Set<string>;
	random?: () => number;
}): Pick | null {
	const { questions, fades, answers, today, skip = new Set(), random = Math.random } = input;
	const recent = answers.slice(-REST).map((a) => a.question);
	const lastSkill = answers.at(-1)?.skills[0];
	const todays = answers.filter((a) => a.day === today);
	const done = (skill: string) => stuck(todays.filter((a) => a.skills[0] === skill));

	const open = questions.filter((q) => !skip.has(q.id) && [q.skill, ...q.also].every((s) => s in fades) && !done(q.skill));
	// Never the question just asked; not a recent one, or the last skill, while there is a choice.
	// A skill just missed waits for its second question instead of coming up by chance.
	const waiting = (skill: string) => {
		const i = todays.findLastIndex((a) => a.skills[0] === skill);
		return i >= 0 && !knew(todays[i]) && todays.length - 1 - i < GAP;
	};
	const tiers = [
		(q: Candidate) => !recent.includes(q.id) && q.skill !== lastSkill && !waiting(q.skill),
		(q: Candidate) => q.id !== recent.at(-1) && q.skill !== lastSkill && !waiting(q.skill),
		(q: Candidate) => !recent.includes(q.id) && q.skill !== lastSkill,
		(q: Candidate) => !recent.includes(q.id),
		(q: Candidate) => q.id !== recent.at(-1),
		() => true
	];

	// a skill whose last answer today was wrong, a few questions ago
	const missed = [...new Set(todays.map((a) => a.skills[0]))].filter((skill) => {
		const i = todays.findLastIndex((a) => a.skills[0] === skill);
		return !knew(todays[i]) && todays.length - 1 - i >= GAP && !done(skill);
	});
	for (const skill of missed) {
		const q = fewestAsked(open.filter((x) => x.skill === skill && !recent.slice(-GAP - 1).includes(x.id)));
		if (q) return finish(q, 'again');
	}

	for (const allowed of tiers) {
		const pool = open.filter(allowed);
		if (!pool.length) continue;
		const skills = [...new Set(pool.map((q) => q.skill))];
		const weights = skills.map((s) => need(fades[s]));
		let at = random() * weights.reduce((a, b) => a + b, 0);
		let i = 0;
		while (i < skills.length - 1 && (at -= weights[i]) > 0) i++;
		const skill = skills[i];
		const q = fewestAsked(pool.filter((x) => x.skill === skill))!;
		return finish(q, fades[skill] < 0 ? 'faded' : fades[skill] < 3 ? 'soon' : 'extra');
	}
	return null;

	/** How much a skill calls for a question: all of it once faded, more the longer ago. */
	function need(days: number): number {
		if (days < 0) return 8 + Math.min(8, -days / 3);
		return days < 3 ? 3 : 1 / (1 + days / 7);
	}
	/** The question asked least, at random among equals, another kind than the last when it can. */
	function fewestAsked(pool: Candidate[]): Candidate | undefined {
		const count = (q: Candidate) => answers.filter((a) => a.question === q.id).length;
		const least = Math.min(...pool.map(count));
		const equals = pool.filter((q) => count(q) === least);
		const varied = equals.filter((q) => q.kind !== answers.at(-1)?.kind);
		const from = varied.length ? varied : equals;
		return from[Math.floor(random() * from.length)];
	}
	/** A version never seen, else the one seen longest ago. */
	function finish(q: Candidate, reason: Reason): Pick {
		const all = Array.from({ length: q.versions }, (_, v) => v);
		const last = new Map(answers.map((a, i) => [a.question === q.id ? a.version : -1, i]));
		const fresh = all.filter((v) => !last.has(v));
		const version = fresh.length ? fresh[Math.floor(random() * fresh.length)] : all.sort((a, b) => last.get(a)! - last.get(b)!)[0];
		return { id: q.id, version: version ?? 0, reason };
	}
}
