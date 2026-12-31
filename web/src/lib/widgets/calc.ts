// What the widgets of the skill summaries work out, apart from their drawing, so that it can be tested
// (calc.test.ts). The conventions are those of the problems: rgb-to-hsv, gaussian-blur, otsu-threshold,
// integral-image, nearest-resize, box-iou, max-pool, conv2d-same, blob-moments, find-red-dot, gaussian-pyramid.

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

/** [x1, y1, x2, y2], with x1 <= x2 and y1 <= y2. */
export type Box = [number, number, number, number];
export const area = ([x1, y1, x2, y2]: Box) => (x2 - x1) * (y2 - y1);
/** How two boxes overlap. `w` and `h` are the smaller end minus the larger start, below 0 where there is
 * a gap; the intersection takes 0 for those. An empty union has IoU 0. */
export function overlap(a: Box, b: Box): { w: number; h: number; inter: number; union: number; iou: number } {
	const w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]);
	const h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]);
	const inter = Math.max(0, w) * Math.max(0, h);
	const union = area(a) + area(b) - inter;
	return { w, h, inter, union, iou: union > 0 ? inter / union : 0 };
}
/** The box with its corner at (x, y), or as near to it as it fits into a W by H plane. */
export function place(box: Box, x: number, y: number, W: number, H: number): Box {
	const w = box[2] - box[0];
	const h = box[3] - box[1];
	const x1 = Math.max(0, Math.min(W - w, x));
	const y1 = Math.max(0, Math.min(H - h, y));
	return [x1, y1, x1 + w, y1 + h];
}

/** How many windows of `k` pixels, `s` apart and starting at 0, fit along a side of `n` pixels. */
export const windowCount = (n: number, k: number, s: number) => (n < k ? 0 : Math.floor((n - k) / s) + 1);
/** Whether pixel `p` of that side lies in one of them. The last window that starts at or before p is the one to ask. */
export function inWindow(p: number, n: number, k: number, s: number): boolean {
	const i = Math.min(Math.floor(p / s), windowCount(n, k, s) - 1);
	return i >= 0 && p < i * s + k;
}

/** The values under window [i, j] of `k` by `k` pixels, `s` apart, in reading order. */
export const windowValues = (map: number[][], k: number, s: number, i: number, j: number) => map.slice(i * s, i * s + k).flatMap((row) => row.slice(j * s, j * s + k));
/** Max pooling: the largest value of every window that fits. */
export const maxPool = (map: number[][], k: number, s: number): number[][] =>
	Array.from({ length: windowCount(map.length, k, s) }, (_, i) => Array.from({ length: windowCount(map[0].length, k, s) }, (_, j) => Math.max(...windowValues(map, k, s, i, j))));

/** Along a side of `n` pixels, where out[x] = image[x + d] stays inside: out[out[0]:out[1]] = image[from[0]:from[1]]. */
export function shiftedSlices(n: number, d: number): { out: [number, number]; from: [number, number] } {
	const a = Math.max(0, -d);
	const b = Math.min(n, n - d);
	return { out: [a, b], from: [a + d, b + d] };
}

export type Moments = { n: number; cx: number; cy: number; mu20: number; mu02: number; mu11: number; theta: number; sigma: number };
/** Centroid and central moments of the pixels that are on; x is the column, y the row, counted down. `theta`
 * is the angle of the long axis in radians, in (-pi/2, pi/2] and positive downwards, NaN where the spread is
 * the same in every direction; `sigma` is the standard deviation along that axis. No pixels: NaN. */
export function moments(mask: boolean[][]): Moments {
	let n = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0;
	mask.forEach((row, y) => row.forEach((on, x) => {
		if (on) (n += 1), (sx += x), (sy += y), (sxx += x * x), (syy += y * y), (sxy += x * y);
	}));
	// n times each moment is a whole number, so that a tie is exact
	const a = n * sxx - sx * sx;
	const b = n * syy - sy * sy;
	const c = n * sxy - sx * sy;
	const gap = Math.hypot(2 * c, a - b);
	return { n, cx: sx / n, cy: sy / n, mu20: a / n, mu02: b / n, mu11: c / n, theta: gap ? 0.5 * Math.atan2(2 * c, a - b) : NaN, sigma: Math.sqrt((a + b + gap) / 2) / n };
}

/** How far red stands above both other channels, to 9 decimals: 0.9 - 0.4 is 0.5. */
export const redness = ([r, g, b]: number[]) => Math.round((r - Math.max(g, b)) * 1e9) / 1e9;

/** Stripes `width` pixels wide, black (0), white (1), black, … from pixel 0 on, and as they go on to its left:
 * pixels `from` to `to` - 1. */
export const stripes = (width: number, from: number, to: number): number[] => Array.from({ length: to - from }, (_, k) => Math.abs(Math.floor((from + k) / width) % 2));
/** The row after `times` halvings, each keeping pixels 0, 2, 4, …; with `blur`, each blurs first with
 * (1, 4, 6, 4, 1) / 16 and reflect padding that does not repeat the edge pixel. A one-pixel row stays unchanged. */
export function halve(row: number[], times: number, blur: boolean): number[] {
	for (; times > 0; times--) {
		const n = row.length;
		if (n <= 1) return row;
		const period = 2 * (n - 1);
		const at = (x: number) => {
			const j = Math.abs(x) % period;
			return row[Math.min(j, period - j)];
		};
		const blurred = blur ? row.map((v, x) => (at(x - 2) + 4 * at(x - 1) + 6 * v + 4 * at(x + 1) + at(x + 2)) / 16) : row;
		row = blurred.filter((_, x) => x % 2 === 0);
	}
	return row;
}
