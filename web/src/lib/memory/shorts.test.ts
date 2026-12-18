import assert from 'node:assert/strict';
import { test } from 'node:test';
import { replay } from './replay.ts';
import { ENOUGH, pickNext, shortsWorks, type Candidate, type ShortAnswer } from './shorts.ts';

const answer = (skill: string, correct: boolean, more: Partial<ShortAnswer> = {}): ShortAnswer => ({
	question: `${skill}/q`, version: 0, kind: 'choice', skills: [skill], correct, ms: 10_000, seconds: 15, day: 10, ...more
});
const only = (answers: ShortAnswer[]) => {
	const works = shortsWorks(answers);
	assert.ok(works.length <= 1);
	return works[0] ?? null;
};

test('one wrong answer alone says nothing; a second one means forgotten', () => {
	assert.equal(only([answer('a', false)]), null);
	assert.equal(only([answer('a', false), answer('a', false)])!.outcome, 'failed');
	assert.equal(only([answer('a', false), answer('a', true)])!.outcome, 'struggled');
	assert.equal(only([answer('a', true), answer('a', false)])!.outcome, 'struggled');
	assert.equal(only([answer('a', true), answer('a', true)])!.outcome, 'ok');
	const run = (marks: string) => only([...marks].map((m) => answer('a', m === '+')))!.outcome;
	assert.equal(run('-+-'), 'failed');
	assert.equal(run('--+'), 'struggled');
	assert.equal(run('++-++-'), 'struggled'); // missed twice, but right far more often
});

test('a kind that can be guessed weighs less, and answers add up without reaching a problem', () => {
	const choice = only([answer('a', true)])!.weight;
	const number = only([answer('a', true, { kind: 'number' })])!.weight;
	const both = only([answer('a', true), answer('a', true, { kind: 'number' })])!.weight;
	assert.ok(choice < number && number < both && both < 1);
});

test('slow is measured against the learner, and being away is not slow', () => {
	const usual = Array.from({ length: 20 }, () => answer('b', true, { day: 9, ms: 30_000 }));
	const day10 = (ms: number) => shortsWorks([...usual, answer('a', true, { ms })]).find((w) => w.skills[0] === 'a')!.outcome;
	assert.equal(day10(35_000), 'ok'); // over the author's 15 s, usual for this learner
	assert.equal(day10(90_000), 'struggled');
	assert.equal(day10(600_000), 'ok');
});

test('hints and doubt make a right answer count for less, and a lucky guess is a miss', () => {
	const w = (more: Partial<ShortAnswer>) => only([answer('a', true, more)])!;
	assert.equal(w({ sure: 'sure' }).outcome, 'ok');
	assert.equal(w({ hints: 1 }).outcome, 'struggled');
	assert.equal(w({ sure: 'unsure' }).outcome, 'struggled');
	const weights = [w({}), w({ hints: 1 }), w({ hints: 2 }), w({ hints: 3 }), w({ hints: 3, sure: 'unsure' })].map((x) => x.weight);
	assert.deepEqual(weights, weights.toSorted((a, b) => b - a));
	assert.equal(only([answer('a', true, { sure: 'guess' })]), null);
	assert.equal(only([answer('a', false), answer('a', true, { sure: 'guess' })])!.outcome, 'failed');
});

test('a reported question is not asked', () => {
	const questions = [1, 2].map((n) => ({ id: `a/${n}`, skill: 'a', also: [], kind: 'choice' as const, versions: 3 }));
	const ask = (skip: string[]) => pickNext({ questions, fades: { a: -1 }, answers: [], today: 10, skip: new Set(skip) });
	assert.equal(ask(['a/1'])!.id, 'a/2');
	assert.equal(ask(['a/1', 'a/2']), null);
});

test('a question on two skills reviews both when right, and blames its own when wrong', () => {
	const two = (correct: boolean) => answer('a', correct, { skills: ['a', 'b'] });
	assert.deepEqual(shortsWorks([two(true)]).map((w) => w.skills[0]).sort(), ['a', 'b']);
	assert.deepEqual(shortsWorks([two(false), two(false)]).map((w) => w.skills[0]), ['a']);
});

test('short answers hold a skill longer, and never teach one', () => {
	const learnt = [{ day: 0, skills: ['a'], outcome: 'ok' as const, learns: true, weight: 1 }];
	const before = replay(learnt, {}).get('a')!.fadesOn;
	assert.ok(replay([...learnt, ...shortsWorks([answer('a', true)])], {}).get('a')!.fadesOn > before);
	assert.equal(replay(shortsWorks([answer('z', true)]), {}).size, 0);
});

const bank: Candidate[] = ['a', 'b', 'c'].flatMap((skill) =>
	[1, 2, 3, 4].map((n) => ({ id: `${skill}/${n}`, skill, also: n === 4 ? ['c'] : [], kind: n % 2 ? ('choice' as const) : ('number' as const), versions: 3 }))
);
/** Answer `n` questions in a row, `right` deciding each, and list the skills asked. */
function session(n: number, fades: Record<string, number>, right: (skill: string, i: number) => boolean) {
	let seed = 7;
	const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
	const answers: ShortAnswer[] = [];
	const asked: { id: string; version: number; skill: string; reason: string }[] = [];
	for (let i = 0; i < n; i++) {
		const p = pickNext({ questions: bank, fades, answers, today: 10, random });
		if (!p) break;
		const q = bank.find((x) => x.id === p.id)!;
		asked.push({ ...p, skill: q.skill });
		answers.push(answer(q.skill, right(q.skill, i), { question: q.id, version: p.version, kind: q.kind }));
	}
	return asked;
}

test('only learnt skills are asked, with every skill the question needs', () => {
	const asked = session(30, { a: -1, b: 5 }, () => true);
	assert.ok(asked.every((q) => q.skill !== 'c' && !q.id.endsWith('4')));
	assert.equal(pickNext({ questions: bank, fades: {}, answers: [], today: 10 }), null);
});

test('the faded skill comes up most, and not twice in a row', () => {
	const asked = session(40, { a: -5, b: 20, c: 20 }, () => true).map((q) => q.skill);
	assert.ok(asked.filter((s) => s === 'a').length >= 12);
	assert.ok(asked.every((s, i) => s !== asked[i - 1]));
});

test('a missed skill comes back a little later with another question', () => {
	const asked = session(5, { a: 30, b: 30, c: 30 }, (_, i) => i !== 0);
	const back = asked.findIndex((q, i) => i > 0 && q.reason === 'again');
	assert.equal(back, 3);
	assert.equal(asked[back].skill, asked[0].skill);
	assert.notEqual(asked[back].id, asked[0].id);
});

test('a skill that keeps failing is left alone for the day', () => {
	const asked = session(40, { a: -5, b: 5, c: 5 }, (s) => s !== 'a');
	assert.equal(asked.filter((q) => q.skill === 'a').length, ENOUGH);
});

test('every version is seen before one repeats', () => {
	const asked = session(27, { a: -1, b: -1, c: -1 }, () => true);
	const seen = new Set(asked.map((q) => `${q.id}#${q.version}`));
	assert.equal(seen.size, asked.length);
});
