// How the pages say when a skill fades: relative and round, never a percentage (the owner's call, 2026-12-18).

/** `n` whole days from today. */
export const coming = (n: number) =>
	n <= 0 ? 'today' : n === 1 ? 'tomorrow' : n < 7 ? `in ${n} days` : n < 11 ? 'in about a week'
	: n < 18 ? 'in about 2 weeks' : n < 60 ? `in about ${Math.round(n / 7)} weeks` : 'in months';

/** `x` days from today, below 0. */
export const past = (x: number) => {
	const n = Math.ceil(-x);
	return n <= 1 ? 'yesterday' : n < 7 ? `${n} days ago` : n < 14 ? 'about a week ago' : 'weeks ago';
};
