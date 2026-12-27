import type { Score } from './types';

// How a score is said (F-009, D-031): a share of items right, or a value in a unit of its own.

const pct = (x: number) => `${Math.floor(x * 100)}%`;

/** A measured value with as many digits as say something: 14, 2.53, 0.0127. */
export function amount(x: number): string {
	if (Number.isInteger(x)) return x.toLocaleString('en');
	return Number(x.toPrecision(3)).toLocaleString('en', { maximumSignificantDigits: Math.abs(x) >= 100 ? 4 : 3 });
}

/** Beside a verdict: "90%", "14 sweeps". */
export function scoreText(s: Score): string {
	if (!('value' in s)) return pct(s.score);
	// one of a unit that is a single word in the plural: "1 sweep"
	return `${amount(s.value)} ${s.value === 1 && /^\w+s$/.test(s.unit) ? s.unit.slice(0, -1) : s.unit}`;
}

/** What the pass mark asks for: "at least 13 sweeps", "at least 95% of the items of each test right". */
export function markText(s: Score): string {
	if ('value' in s) return `${s.better === 'higher' ? 'at least' : 'at most'} ${amount(s.pass)} ${s.unit}${s.and ? `, and ${s.and}` : ''}`;
	return s.need >= 1 ? 'all items of every test right' : `at least ${pct(s.need)} of the items of each test right`;
}

/** The better of two scores of one problem; a share and a value are never mixed. */
export function betterScore(a: Score, b: Score): Score {
	if ('value' in a && 'value' in b) return (a.better === 'higher') === b.value > a.value && b.value !== a.value ? b : a;
	if ('score' in a && 'score' in b) return b.score > a.score ? b : a;
	return a;
}

/** The best score among submissions of one step, from the accepted ones when there are any. */
export function bestScore(runs: { verdict: string; score?: Score }[]): Score | null {
	const scored = runs.filter((r) => r.score);
	const accepted = scored.filter((r) => r.verdict === 'AC');
	return (accepted.length ? accepted : scored).reduce<Score | null>((best, r) => (best ? betterScore(best, r.score!) : r.score!), null);
}
