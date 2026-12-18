// node --test (pnpm test): the memory model and the rules that turn practice into reviews (D-017).
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { firstReview, nextReview, recall, type Grade } from './fsrs.ts';
import { dayOf, outcomeOf, replay, type Work } from './replay.ts';

const near = (a: number, b: number, eps = 1e-4) => assert.ok(Math.abs(a - b) < eps, `${a} is not ${b}`);
const work = (day: number, skills: string[], outcome: Work['outcome'] = 'ok', more: Partial<Work> = {}): Work => ({
	day, skills, outcome, learns: true, weight: 1, ...more
});

test('FSRS-6 gives the numbers of the reference package (ts-fsrs 6.0.1)', () => {
	// first grade, then (days later, grade) …, and the stability and difficulty ts-fsrs ends with
	const cases: [Grade, [number, Grade][], number, number][] = [
		[3, [], 2.3065, 2.11810397],
		[4, [[10, 3]], 44.09694232, 1],
		[3, [[3, 3], [9, 2], [30, 3]], 90.31171217, 4.73876485],
		[2, [[2, 3], [8, 1], [3, 3]], 4.04426942, 8.36223638],
		[1, [[1, 3], [60, 4]], 39.03822854, 5.18509795]
	];
	for (const [first, reviews, s, d] of cases) {
		let m = firstReview(first);
		for (const [days, g] of reviews) m = nextReview(m, days, g);
		near(m.stability / s, 1);
		near(m.difficulty, d);
	}
	near(recall({ stability: 7, difficulty: 5 }, 7), 0.9);
});

test('a skill is learnt by finishing a problem, not by trying one', () => {
	assert.equal(replay([work(0, ['a'], 'failed'), work(1, ['a'], 'ok', { learns: false })], {}).size, 0);
	const m = replay([work(0, ['a'], 'failed'), work(3, ['a'], 'struggled')], {}).get('a')!;
	assert.equal(m.learnt, 3);
	assert.ok(m.fadesOn > 3);
});

test('solving at the first try holds longer than after wrong answers', () => {
	const at = (o: Work['outcome']) => replay([work(0, ['a'], o)], {}).get('a')!.fadesOn;
	assert.ok(at('ok') > at('struggled'));
});

test('a day is one review: doing more the same day does not stack', () => {
	const once = replay([work(0, ['a']), work(5, ['a'])], {}).get('a')!;
	const thrice = replay([work(0, ['a']), work(5, ['a']), work(5, ['a']), work(5, ['a'])], {}).get('a')!;
	near(once.fadesOn, thrice.fadesOn);
});

test('a lighter question moves the memory part of the way, and several add up', () => {
	const after = (...weights: number[]) =>
		replay([work(0, ['a']), ...weights.map((weight) => work(8, ['a'], 'ok', { weight }))], {}).get('a')!.fadesOn;
	assert.ok(after(0.5) > after() && after(0.5, 0.5) > after(0.5) && after(1) > after(0.5, 0.5));
});

test('a forgotten skill waits for a review at once, and a success brings it back', () => {
	const failed = [work(0, ['a']), work(4, ['a'], 'failed')];
	assert.equal(replay(failed, {}).get('a')!.fadesOn, 4);
	assert.ok(replay([...failed, work(5, ['a'])], {}).get('a')!.fadesOn > 5);
});

test('a failure spread over many skills is weak evidence against each', () => {
	const m = replay([work(0, ['a']), work(4, ['a', 'b', 'c'], 'failed', { weight: 1 / 3 })], {}).get('a')!;
	assert.ok(m.fadesOn > 4);
});

test('a harder skill reviews what it builds on, less the further down, and never teaches it', () => {
	const after = { c: ['b'], b: ['a'] };
	const base = [work(0, ['a']), work(0, ['b'])];
	const before = replay(base, after);
	const later = replay([...base, work(6, ['c'])], after);
	const gain = (id: string) => later.get(id)!.fadesOn - before.get(id)!.fadesOn;
	assert.ok(gain('b') > gain('a') && gain('a') > 0);
	assert.equal(replay([work(0, ['c'])], after).has('b'), false);
	assert.equal(later.get('b')!.reviewed, 0);
});

test('verdicts of a day: slips and tinkering do not count', () => {
	assert.equal(outcomeOf(['AC', 'WA', 'TLE']), 'ok');
	assert.equal(outcomeOf(['RTE', 'RTE', 'AC']), 'ok');
	assert.equal(outcomeOf(['WA', 'AC']), 'struggled');
	assert.equal(outcomeOf(['WA', 'TLE']), 'failed');
	assert.equal(outcomeOf(['WA']), null);
	assert.equal(outcomeOf(['RTE', 'JUDGE_ERROR', 'RUNNING']), null);
});

test('a learner day turns at 4 a.m. in Vietnam', () => {
	assert.equal(dayOf('2026-12-18T03:59:00+07:00'), dayOf('2026-12-17T20:00:00+07:00'));
	assert.equal(dayOf('2026-12-18T04:00:00+07:00'), dayOf('2026-12-18T23:00:00+07:00'));
});
