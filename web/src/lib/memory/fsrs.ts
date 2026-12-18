// FSRS-6, the memory model behind D-017: how stable a memory is, how hard it is to keep, and how both
// move with each review. Formulas and default weights from the open-spaced-repetition project
// (https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm#fsrs-6). Reviews are
// counted once a day (replay.ts), so the same-day formula is left out.

/** Again, Hard, Good, Easy. */
export type Grade = 1 | 2 | 3 | 4;

/** `stability`: days until the chance of remembering falls to 90%. `difficulty`: 1 (easy) to 10. */
export type Memory = { stability: number; difficulty: number };

export const WEIGHTS = [
	0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796, 1.4835, 0.0614, 0.2629,
	1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542
] as const;

const w = WEIGHTS;
const DECAY = -w[20];
const FACTOR = Math.pow(0.9, 1 / DECAY) - 1;
const S_MIN = 0.001;
const S_MAX = 36500;
const clamp = (x: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, x));

/** The chance of remembering `days` after the last review. */
export function recall(m: Memory, days: number): number {
	return Math.pow(1 + (FACTOR * Math.max(0, days)) / m.stability, DECAY);
}

const firstDifficulty = (g: Grade) => w[4] - Math.exp((g - 1) * w[5]) + 1;

export function firstReview(g: Grade): Memory {
	return { stability: w[g - 1], difficulty: clamp(firstDifficulty(g), 1, 10) };
}

/** The memory after a review graded `g`, `days` after the last one. */
export function nextReview(m: Memory, days: number, g: Grade): Memory {
	const { stability: s, difficulty: d } = m;
	const r = recall(m, days);
	const damped = d - (w[6] * (g - 3) * (10 - d)) / 9;
	const difficulty = clamp(w[7] * firstDifficulty(4) + (1 - w[7]) * damped, 1, 10);
	if (g === 1) {
		const forgotten = w[11] * Math.pow(d, -w[12]) * (Math.pow(s + 1, w[13]) - 1) * Math.exp((1 - r) * w[14]);
		return { stability: clamp(Math.min(forgotten, s), S_MIN, S_MAX), difficulty };
	}
	const grow = Math.exp(w[8]) * (11 - d) * Math.pow(s, -w[9]) * (Math.exp((1 - r) * w[10]) - 1);
	const stability = s * (1 + grow * (g === 2 ? w[15] : 1) * (g === 4 ? w[16] : 1));
	return { stability: clamp(stability, S_MIN, S_MAX), difficulty };
}
