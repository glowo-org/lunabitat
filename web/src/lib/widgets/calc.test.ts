import assert from 'node:assert/strict';
import { test } from 'node:test';
import { gaussian, hsv, nearest, source, split, table } from './calc.ts';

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
