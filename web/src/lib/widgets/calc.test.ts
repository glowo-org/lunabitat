import assert from 'node:assert/strict';
import { test } from 'node:test';
import { type Box, gaussian, halve, hsv, inWindow, maxPool, moments, nearest, overlap, place, redness, shiftedSlices, source, split, stripes, table, windowCount, windowValues } from './calc.ts';

const near = (a: number, b: number, eps = 1e-9) => assert.ok(Math.abs(a - b) < eps, `${a} is not ${b}`);

test('hue, saturation and value', () => {
	// colorsys.rgb_to_hsv
	for (const [rgb, h, s, v] of [[[1, 0, 0], 0, 1, 1], [[1, 0.5, 0], 30, 1, 1], [[0, 1, 0.5], 150, 1, 1], [[0, 0.5, 1], 210, 1, 1], [[1, 0, 0.5], 330, 1, 1], [[0.3, 0.3, 0.5], 240, 0.4, 0.5], [[0.4, 0.4, 0.4], 0, 0, 0.4], [[0, 0, 0], 0, 0, 0]] as [number[], number, number, number][]) {
		const c = hsv(rgb);
		near(c.h, h);
		near(c.s, s);
		near(c.v, v);
	}
});

test('a shadow changes only the value, added white leaves the hue', () => {
	const c = hsv([0.8, 0.4, 0.2]);
	const shade = hsv([0.4, 0.2, 0.1]);
	near(c.h, shade.h);
	near(c.s, shade.s);
	assert.equal(hsv([0.2 + 0.1, 0.3, 0.3]).s, 0); // gray, whatever the last bit says
	const pale = hsv([0.9, 0.5, 0.3]);
	near(c.h, pale.h);
	assert.ok(pale.s < c.s);
});

test('the Gaussian: radius, length, sum, symmetry', () => {
	for (const [sigma, r] of [[0.5, 2], [0.8, 3], [1, 3], [1.2, 4], [2, 6]]) {
		const k = gaussian(sigma);
		assert.equal(k.r, r);
		assert.equal(k.taps.length, 2 * r + 1);
		near(k.taps.reduce((a, b) => a + b, 0), 1);
		near(k.taps[0], k.taps[2 * r]);
	}
	near(gaussian(2).taps[6 + 2] / gaussian(2).taps[6], Math.exp(-0.5));
});

test('Otsu: the worked example of its problem, and a tie between two levels', () => {
	const counts = Array(8).fill(0);
	counts[1] = 2;
	counts[5] = 2;
	const s = split(counts, 1);
	assert.deepEqual([s.w0, s.w1, s.m0, s.m1], [0.5, 0.5, 1, 5]);
	near(s.score, 4);
	near(split(counts, 4).score, 4);
	assert.equal(split(counts, 0).score, 0);
	assert.equal(split(counts, 7).score, 0);
});

test('four corners give the sum of any window', () => {
	const image = [[5, 1, 2, 0], [2, 2, 4, 1], [5, 5, 4, 3]];
	const S = table(image);
	assert.equal(S[2][2], 10);
	for (let y0 = 0; y0 < 3; y0++) for (let y1 = y0; y1 <= 3; y1++) for (let x0 = 0; x0 < 4; x0++) for (let x1 = x0; x1 <= 4; x1++) {
		const want = image.slice(y0, y1).flatMap((r) => r.slice(x0, x1)).reduce((a, b) => a + b, 0);
		assert.equal(S[y1][x1] - S[y0][x1] - S[y1][x0] + S[y0][x0], want);
	}
});

test('resizing reads the same pixel as nearest-resize, and each convention starts where it says', () => {
	for (let a = 1; a <= 14; a++) for (let b = 1; b <= 14; b++) for (let i = 0; i < b; i++)
		assert.equal(nearest(source(i, a, b, 'centres'), a), Math.floor(((2 * i + 1) * a) / (2 * b)), `${a} to ${b}, pixel ${i}`);
	near(source(0, 8, 2, 'centres'), 1.5);
	near(source(1, 8, 2, 'plain'), 4);
	near(source(4, 3, 5, 'corners'), 2);
});

test('the overlap of two boxes, at every place on a grid, counted cell by cell', () => {
	const cells = ([x1, y1, x2, y2]: Box) => {
		const out = new Set<string>();
		for (let y = y1; y < y2; y++) for (let x = x1; x < x2; x++) out.add(`${x},${y}`);
		return out;
	};
	const a: Box = [2, 2, 6, 5];
	for (const size of [[2, 2], [4, 3], [5, 1]]) for (let x = 0; x <= 8; x++) for (let y = 0; y <= 8; y++) {
		const b: Box = [x, y, x + size[0], y + size[1]];
		const A = cells(a), B = cells(b);
		const inter = [...A].filter((c) => B.has(c)).length;
		const o = overlap(a, b);
		assert.equal(o.inter, inter);
		assert.equal(o.union, new Set([...A, ...B]).size);
		near(o.iou, inter / o.union);
		assert.deepEqual(overlap(b, a), o);
	}
});

test('boxes that touch, are apart, lie inside or on each other, or have no area', () => {
	const a: Box = [0, 0, 4, 4];
	assert.deepEqual(overlap(a, [4, 1, 6, 3]), { w: 0, h: 2, inter: 0, union: 20, iou: 0 });
	assert.deepEqual(overlap(a, [6, 7, 8, 9]), { w: -2, h: -3, inter: 0, union: 20, iou: 0 }); // two gaps: not 6
	assert.equal(overlap(a, [1, 1, 3, 3]).iou, 0.25);
	assert.equal(overlap(a, a).iou, 1);
	assert.equal(overlap([1, 1, 1, 1], [1, 1, 1, 1]).iou, 0);
	near(overlap([0, 0, 2, 2], [1, 1, 3, 3]).iou, 1 / 7); // the example of box-iou
});

test('a moved box keeps its size and stays inside', () => {
	const b: Box = [4, 3, 7, 6];
	assert.deepEqual(place(b, 2, 1, 11, 7), [2, 1, 5, 4]);
	assert.deepEqual(place(b, -5, -1, 11, 7), [0, 0, 3, 3]);
	assert.deepEqual(place(b, 99, 99, 11, 7), [8, 4, 11, 7]);
});

test('the windows of a side, and the pixels in them, are those a walk along it finds', () => {
	for (let n = 1; n <= 9; n++) for (let k = 1; k <= 5; k++) for (let s = 1; s <= 5; s++) {
		const starts = Array.from({ length: n }, (_, p) => p).filter((p) => p % s === 0 && p + k <= n);
		assert.equal(windowCount(n, k, s), starts.length, `n ${n}, k ${k}, s ${s}`);
		for (let p = 0; p < n; p++) assert.equal(inWindow(p, n, k, s), starts.some((a) => a <= p && p < a + k), `n ${n}, k ${k}, s ${s}, pixel ${p}`);
	}
	assert.deepEqual([windowCount(3, 2, 2), windowCount(4, 2, 2)], [1, 2]); // the examples of max-pool
});

test('max pooling keeps a value of the window that no other value there exceeds', () => {
	const map = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 2, 3]]; // the example of max-pool
	assert.deepEqual(maxPool(map, 2, 2), [[6, 8]]);
	assert.deepEqual(maxPool(map, 2, 1), [[6, 7, 8], [9, 7, 8]]);
	assert.deepEqual(maxPool([[-3, -5], [-2, -6]], 2, 2), [[-2]]); // not 0
	assert.deepEqual(maxPool(map, 4, 1), []);
	const mixed = [[1, -4, 2, 0, -3], [3, 2, 6, -1, -2], [8, 1, -5, 3, 0], [2, 8, 4, 7, 1]];
	for (let k = 1; k <= 4; k++) for (let s = 1; s <= 3; s++) maxPool(mixed, k, s).forEach((row, i) => row.forEach((v, j) => {
		const inside = mixed.flatMap((r, y) => r.filter((_, x) => y >= i * s && y < i * s + k && x >= j * s && x < j * s + k));
		assert.deepEqual(windowValues(mixed, k, s, i, j), inside);
		assert.equal(inside.length, k * k);
		assert.ok(inside.includes(v) && inside.every((w) => w <= v), `k ${k}, s ${s}, window ${i} ${j}`);
	}));
});

test('shifted slices copy exactly the pixels whose source is inside', () => {
	for (let n = 3; n <= 7; n++) for (let d = -2; d <= 2; d++) {
		const { out, from } = shiftedSlices(n, d);
		assert.equal(out[1] - out[0], from[1] - from[0]);
		for (let x = 0; x < n; x++) {
			const inside = x + d >= 0 && x + d < n;
			assert.equal(x >= out[0] && x < out[1], inside, `n ${n}, d ${d}, x ${x}`);
			if (inside) assert.equal(from[0] + (x - out[0]), x + d);
		}
	}
});

const mask = (...rows: string[]) => rows.map((row) => [...row].map((c) => c === '#'));

test('moments: the example of blob-moments, and bars at every lean', () => {
	const flat = moments(mask('.....', '.....', '#####', '.....', '.....'));
	assert.deepEqual(flat, { n: 5, cx: 2, cy: 2, mu20: 10, mu02: 0, mu11: 0, theta: 0, sigma: Math.SQRT2 });
	near(moments(mask('.#.', '.#.', '.#.')).theta, Math.PI / 2);
	const down = moments(mask('#..', '.#.', '..#'));
	near(down.theta, Math.PI / 4); // down to the right: positive
	assert.equal(down.mu11, 2);
	const up = moments(mask('..#', '.#.', '#..'));
	near(up.theta, -Math.PI / 4);
	assert.equal(up.mu11, -2);
	near(moments(mask('#.', '..', '.#')).theta, Math.atan(2)); // steeper than 45 degrees: arctan of the quotient fails
});

test('moments against their definition, and the axis against a search over all angles', () => {
	let seed = 7;
	const next = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
	for (let round = 0; round < 60; round++) {
		const m = Array.from({ length: 6 }, () => Array.from({ length: 8 }, () => next() < 0.3));
		const at = m.flatMap((row, y) => row.flatMap((on, x) => (on ? [[x, y]] : [])));
		if (!at.length) continue;
		const mean = (f: (x: number, y: number) => number) => at.reduce((s, [x, y]) => s + f(x, y), 0) / at.length;
		const cx = mean((x) => x), cy = mean((_, y) => y);
		const got = moments(m);
		near(got.cx, cx);
		near(got.cy, cy);
		near(got.mu20, at.length * mean((x) => (x - cx) ** 2));
		near(got.mu02, at.length * mean((_, y) => (y - cy) ** 2));
		near(got.mu11, at.length * mean((x, y) => (x - cx) * (y - cy)));
		if (Number.isNaN(got.theta)) continue;
		const along = (t: number) => mean((x, y) => ((x - cx) * Math.cos(t) + (y - cy) * Math.sin(t)) ** 2);
		near(got.sigma ** 2, along(got.theta));
		for (let d = -90; d < 90; d++) assert.ok(along((d * Math.PI) / 180) <= along(got.theta) + 1e-9);
		const moved = moments([Array(9).fill(false), ...m.map((row) => [false, ...row])]);
		near(moved.cx, cx + 1);
		near(moved.cy, cy + 1);
		assert.deepEqual([moved.mu20, moved.mu02, moved.mu11, moved.theta], [got.mu20, got.mu02, got.mu11, got.theta]);
	}
});

test('no long axis: nothing, one pixel, a square, a plus', () => {
	const none = moments(mask('...', '...'));
	assert.equal(none.n, 0);
	assert.ok(Number.isNaN(none.cx) && Number.isNaN(none.theta));
	for (const m of [mask('...', '.#.'), mask('.##', '.##'), mask('.#.', '###', '.#.')]) assert.ok(Number.isNaN(moments(m).theta));
	assert.deepEqual([moments(mask('...', '.#.')).cx, moments(mask('...', '.#.')).cy], [1, 1]);
});

test('redness: above the larger of the other two, and no trailing digits', () => {
	assert.deepEqual([[1, 0.1, 0.1], [0.5, 0.1, 0.1], [1, 1, 1], [1, 0.9, 0.1], [0.9, 0.2, 0.4], [0.3, 0.4, 0.5]].map(redness), [0.9, 0.4, 0, 0.1, 0.5, -0.2]);
});

test('halving: the middle row of the example of gaussian-pyramid, the border folded in, odd lengths rounded up', () => {
	// 256 in the middle of 5 x 5: the pass down the middle column leaves 256 * 6 / 16 in this row
	assert.deepEqual(halve([0, 0, 96, 0, 0], 1, true), [12, 36, 12]);
	assert.deepEqual(halve([0, 16, 0, 0, 0, 0], 1, true), [8, 4, 0]);
	assert.deepEqual(halve([5, 1, 7, 2, 9], 1, false), [5, 7, 9]);
	assert.deepEqual([1, 2, 3].map((t) => halve(Array(43).fill(3), t, true)), [22, 11, 6].map((n) => Array(n).fill(3)));
	const row = stripes(5, 0, 80);
	assert.deepEqual(halve(row, 0, true), row);
	assert.deepEqual(row.slice(0, 11), [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0]);
	assert.deepEqual(stripes(3, -7, 4), [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1]);
	assert.deepEqual(halve(row, 3, false), row.filter((_, x) => x % 8 === 0));
});

test('repeated reflected reductions work after reaching two pixels and then one', () => {
	assert.deepEqual(halve([12], 3, true), [12]);
	assert.deepEqual(halve([0, 16], 3, true), [8]);
	assert.deepEqual(halve([0, 0, 8], 3, true), [2]);
});

test('Gaussian pyramid summary reflects at both ends of the visible 81-column row', () => {
	const row = stripes(3, 0, 81);
	assert.deepEqual([1, 2, 3].map((n) => halve(row, n, true).length), [41, 21, 11]);
	const twice = halve(row, 2, true);
	// The second pass reflects the first level’s first three samples (0, 5/16, 14/16).
	assert.equal(twice[0], (8 * 5 + 2 * 14) / 256);
	assert.equal(twice.at(-1), twice[0]);
});

test('stripes narrower than a small pixel: false or plain without the blur, gray with it', () => {
	assert.ok(halve(stripes(1, 0, 80), 1, false).every((v) => v === 0));
	assert.ok(halve(stripes(1, 0, 80), 1, true).every((v) => v === 0.5));
	// true stripes repeat every 6 columns; without the blur they seem to repeat every 3 * 4 = 12
	assert.deepEqual(halve(stripes(3, 0, 80), 2, false).slice(0, 6), [0, 1, 0, 0, 1, 0]);
	for (let times = 1; times <= 3; times++)
		for (let width = 1; width < 2 ** times; width++) {
			const inner = halve(stripes(width, 0, 80), times, true).slice(1, -1);
			assert.ok(Math.max(...inner) - Math.min(...inner) < 0.3, `${width} wide, ${times} times: ${inner}`);
		}
});
