import assert from 'node:assert/strict';
import { test } from 'node:test';
import { amount, bestScore, betterScore, markText, scoreText } from './score.ts';
import type { Score } from './types.ts';

const sweeps = (value: number): Score => ({ value, unit: 'sweeps', better: 'higher', pass: 13 });
const regret = (value: number): Score => ({ value, unit: 'thumbs lost', better: 'lower', pass: 75 });
const share = (correct: number): Score => ({ score: correct / 10, correct, total: 10, need: 0.9 });

test('a score is said in its own unit, a share in percent', () => {
	assert.equal(scoreText(sweeps(14)), '14 sweeps');
	assert.equal(scoreText(regret(63.4567)), '63.5 thumbs lost');
	assert.equal(scoreText(sweeps(1)), '1 sweep');
	assert.equal(scoreText(share(9)), '90%');
	assert.equal(amount(0.012749), '0.0127');
	assert.equal(amount(1234.5), '1,230');
	assert.equal(amount(12000), '12,000');
});

test('the pass mark says which way is better', () => {
	assert.equal(markText(sweeps(1)), 'at least 13 sweeps');
	assert.equal(markText(regret(1)), 'at most 75 thumbs lost');
	assert.equal(markText({ ...regret(1), and: 'no game lost' }), 'at most 75 thumbs lost, and no game lost');
	assert.match(markText(share(1)), /^at least 90%/);
	assert.equal(markText({ score: 1, correct: 200, total: 200, need: 1 }), 'all items of every test right');
});

test('the better score follows its direction', () => {
	assert.deepEqual(betterScore(sweeps(14), sweeps(40)), sweeps(40));
	assert.deepEqual(betterScore(sweeps(40), sweeps(14)), sweeps(40));
	assert.deepEqual(betterScore(regret(60), regret(40)), regret(40));
	assert.deepEqual(betterScore(regret(40), regret(60)), regret(40));
	assert.deepEqual(betterScore(regret(40), regret(40)), regret(40));
	assert.deepEqual(betterScore(share(7), share(9)), share(9));
});

test('the best score comes from the accepted runs when there are any', () => {
	assert.equal(bestScore([]), null);
	assert.deepEqual(bestScore([{ verdict: 'WA', score: sweeps(9) }, { verdict: 'WA', score: sweeps(11) }]), sweeps(11));
	assert.deepEqual(bestScore([{ verdict: 'AC', score: sweeps(14) }, { verdict: 'WA', score: sweeps(90) }, { verdict: 'AC', score: sweeps(20) }]), sweeps(20));
});
