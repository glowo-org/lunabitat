// What the widgets of the skill summaries work out, apart from their drawing, so that it can be tested
// (calc.test.ts). The conventions are those of the problems: rgb-to-hsv, gaussian-blur, otsu-threshold,
// integral-image, nearest-resize.

/** Hue in degrees (0 for a gray), saturation and value of channels in 0..1. */
export function hsv([r, g, b]: number[]): { h: number; s: number; v: number } {
	const max = Math.max(r, g, b);
	const d = max - Math.min(r, g, b);
	const h = d < 1e-9 ? 0 : 60 * (max === r ? (((g - b) / d) % 6 + 6) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4);
	return { h, s: d < 1e-9 ? 0 : d / max, v: max };
}

/** The taps from -r to r, r = ceil(3 sigma), summing to 1. */
export function gaussian(sigma: number): { r: number; taps: number[] } {
	const r = Math.ceil(3 * sigma - 1e-9);
	const raw = Array.from({ length: 2 * r + 1 }, (_, i) => Math.exp(-((i - r) ** 2) / (2 * sigma * sigma)));
	const sum = raw.reduce((a, b) => a + b, 0);
	return { r, taps: raw.map((w) => w / sum) };
}

export type Split = { w0: number; w1: number; m0: number; m1: number; score: number };
/** Both classes at threshold `t` (class 0: levels up to and including t) and the between-class variance. */
export function split(counts: number[], t: number): Split {
	const part = (from: number, to: number) => {
		let n = 0, sum = 0;
		for (let v = from; v <= to; v++) (n += counts[v]), (sum += v * counts[v]);
		return { n, mean: n ? sum / n : NaN };
	};
	const a = part(0, t);
	const b = part(t + 1, counts.length - 1);
	const total = a.n + b.n;
	const w0 = a.n / total;
	const w1 = b.n / total;
	return { w0, w1, m0: a.mean, m1: b.mean, score: a.n && b.n ? w0 * w1 * (a.mean - b.mean) ** 2 : 0 };
}

/** The table with a first row and column of zeros: S[y][x] is the sum of image[:y, :x]. */
export function table(image: number[][]): number[][] {
	const S = Array.from({ length: image.length + 1 }, () => Array(image[0].length + 1).fill(0) as number[]);
	for (let y = 0; y < image.length; y++) for (let x = 0; x < image[0].length; x++) S[y + 1][x + 1] = image[y][x] + S[y][x + 1] + S[y + 1][x] - S[y][x];
	return S;
}

export type Align = 'centres' | 'plain' | 'corners';
/** Where output pixel i is read, as an input index (pixel 0 has its centre at 0). */
export function source(i: number, nIn: number, nOut: number, align: Align): number {
	if (align === 'plain') return (i * nIn) / nOut;
	if (align === 'corners') return nOut > 1 ? (i * (nIn - 1)) / (nOut - 1) : 0;
	return ((i + 0.5) * nIn) / nOut - 0.5;
}
/** The input pixel nearest to `x`; a tie goes to the right, as in floor((i + 0.5) n_in / n_out). */
export const nearest = (x: number, nIn: number) => Math.min(nIn - 1, Math.max(0, Math.floor(x + 0.5 + 1e-9)));
