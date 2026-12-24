import assert from 'node:assert/strict';
import { test } from 'node:test';
import { SIZE, nameAt, type Vec } from './plane.ts';

test('the name of an arrow stands beside its own tip, away from the other arrow, inside the picture', () => {
	const O: Vec = [SIZE / 2, SIZE / 2];
	for (let a = 0; a < 360; a += 5)
		for (let b = 0; b < 360; b += 5) {
			if (a === b) continue;
			const tip = (deg: number, r: number): Vec => [O[0] + r * Math.cos((deg * Math.PI) / 180), O[1] + r * Math.sin((deg * Math.PI) / 180)];
			const [A, B] = [tip(a, 120), tip(b, 120)];
			const at = nameAt(O, A, B);
			const own = Math.hypot(at[0] - A[0], at[1] - A[1]);
			const other = Math.hypot(at[0] - B[0], at[1] - B[1]);
			assert.ok(own < 18, `${a} ${b}: ${own} px from its tip`);
			assert.ok(other >= own - 1e-9, `${a} ${b}: nearer to the other tip`);
		}
	const corner = nameAt(O, [SIZE, 0], O);
	assert.ok(corner.every((c) => c >= 12 && c <= SIZE - 12));
});
