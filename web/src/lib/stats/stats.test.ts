import assert from 'node:assert/strict';
import { test } from 'node:test';
import { dayOf, type Work } from '../memory/replay.ts';
import { hourOf, solvesOf, statistics, weekNumbers, weekStart, type Answer, type Run } from './stats.ts';

const at = (s: string) => Date.parse(s + '+07:00');
let ids = 0;
const run = (slug: string, verdict: string, when: string, attempt?: [id: number, checkpoint: number, of: number]): Run => ({
	slug, verdict, created_at: new Date(at(when)), checkpoint: attempt?.[1] ?? 0, attempt_id: attempt?.[0] ?? null, checkpoints: attempt?.[2] ?? null
});
const answer = (skill: string, correct: boolean, when: string, more: Partial<Answer> = {}): Answer => ({
	question: `q${ids++}`, version: 0, kind: 'choice', skills: [skill], correct, ms: 10_000, seconds: 15, at: at(when), day: dayOf(at(when)), ...more
});
const work = (day: number, skill: string, outcome: Work['outcome'] = 'ok', learns = true): Work => ({ day, skills: [skill], outcome, learns, weight: 1 });

test('a week starts on a Sunday, and a day at 4 a.m.', () => {
	const friday = dayOf(at('2026-12-18T12:00'));
	assert.equal(weekStart(friday), dayOf(at('2026-12-13T12:00')));
	assert.equal(weekStart(weekStart(friday)), weekStart(friday));
	assert.equal(weekStart(dayOf(at('2026-12-19T23:00'))), weekStart(friday)); // Saturday ends it
	assert.equal(weekStart(dayOf(at('2026-12-20T03:00'))), weekStart(friday)); // and so does its night
	assert.equal(weekStart(dayOf(at('2026-12-20T05:00'))), weekStart(friday) + 7);
	assert.equal(hourOf(at('2026-12-18T22:30')), 22.5);
	assert.equal(hourOf(at('2026-12-19T01:00')), 25);
	assert.equal(hourOf(at('2026-12-19T04:00')), 4);
});

test('a problem with steps is solved when its attempt is complete', () => {
	const runs = [
		run('one', 'WA', '2026-12-18T09:00'),
		run('one', 'AC', '2026-12-18T09:15'),
		run('two', 'AC', '2026-12-18T10:00', [1, 0, 2]),
		run('two', 'AC', '2026-12-18T10:01', [1, 0, 2]),
		run('two', 'AC', '2026-12-18T10:30', [1, 1, 2]),
		run('two', 'AC', '2026-12-18T10:40', [1, 1, 2]),
		run('two', 'AC', '2026-12-18T11:00') // from before attempts: not the whole problem
	];
	assert.deepEqual(solvesOf(runs, new Set(['two'])).map((s) => [s.slug, hourOf(s.at)]), [['one', 9.25], ['two', 10.5]]);
});

test('the week counts what faded and what was reviewed in time', () => {
	const friday = at('2026-12-18T20:00');
	const sunday = weekStart(dayOf(friday));
	// learnt with effort, a skill holds about two days: learnt on Saturday, it is due early in the week
	const works = [work(sunday - 1, 'late', 'struggled'), work(sunday - 1, 'kept', 'struggled'), work(sunday - 1, 'missed', 'struggled')];
	works.push(work(sunday, 'kept'), work(sunday, 'missed', 'failed'));
	const w = weekNumbers(friday, works, [], {});
	assert.equal(w.learnt, 3);
	assert.equal(w.faded, 1); // `late`; `missed` was forgotten in a review, not overdue
	assert.equal(w.saved, 1); // `kept`
	assert.equal(w.right, null);
});

test('a lucky guess is not right, and a screen left open is not time spent', () => {
	const answers = [
		answer('a', true, '2026-12-12T20:00'), // last week
		answer('a', true, '2026-12-14T20:00', { sure: 'sure' }),
		answer('a', true, '2026-12-14T20:01', { sure: 'guess' }),
		answer('a', false, '2026-12-14T20:02', { ms: 3_600_000 })
	];
	const w = weekNumbers(at('2026-12-18T20:00'), [], answers, {});
	assert.deepEqual([w.answered, w.right, w.seconds], [3, 33, 200]);
});

const input = (now: string, runs: Run[], answers: Answer[] = [], works: Work[] = []) => ({
	now: at(now), runs, answers, after: {}, multi: new Set<string>(), bank: 10, subjects: { a: 'cv', b: 'linalg' },
	worksUntil: (t: number) => works.filter((w) => w.day <= dayOf(t)),
	problems: new Map([['one', { title: 'One', rating: 800 }], ['two', { title: 'Two', rating: 1200 }]])
});

test('a page without any history', () => {
	const s = statistics(input('2026-12-18T20:00', []));
	assert.deepEqual([s.totals.solved, s.totals.days, s.today.streak, s.skills.subjects.length, s.week.now.answered], [0, 0, 0, 0, 0]);
	assert.equal(s.year.problems.length, 52 * 7 + 6); // a Friday
	assert.deepEqual(s.holds, [0, 0, 0, 0, 0, 0]);
});

test('the streak waits for today, the year counts a problem once a day, the week is cut at the same moment', () => {
	const runs = [
		run('one', 'AC', '2026-12-11T21:00'), // last Friday, after the moment compared with
		run('one', 'WA', '2026-12-16T09:00'),
		run('one', 'AC', '2026-12-17T09:00'),
		run('one', 'AC', '2026-12-17T09:30'),
		run('two', 'AC', '2026-12-18T01:00') // Thursday's night
	];
	const answers = [answer('a', true, '2026-12-11T19:00'), answer('a', true, '2026-12-11T21:00')];
	const s = statistics(input('2026-12-18T20:00', runs, answers));
	assert.equal(s.today.streak, 2);
	assert.equal(s.today.on, false);
	assert.deepEqual(s.today.before.map((d) => d.on), [false, false, false, false, true, true]);
	assert.deepEqual(s.year.problems.slice(-2), [2, 0]);
	assert.deepEqual([s.totals.solved, s.totals.longest, s.totals.days], [2, 2, 3]);
	assert.deepEqual(s.ratings, { 800: 1, 1200: 1 });
	assert.equal(s.week.then.answered, 1);
});

test('today shows sittings of short questions and each problem once', () => {
	const runs = [run('one', 'AC', '2026-12-18T09:00'), run('one', 'AC', '2026-12-18T10:00')];
	const answers = ['09:00', '09:05', '21:00'].map((t) => answer('a', true, `2026-12-18T${t}`));
	const day = dayOf(at('2026-12-18T09:00'));
	const s = statistics(input('2026-12-18T22:00', runs, answers, [work(day - 3, 'a'), work(day, 'a'), work(day, 'b')]));
	assert.deepEqual(s.today.problems, [{ slug: 'one', title: 'One', hour: 9 }]);
	assert.deepEqual(s.today.shorts.map((x) => x.n), [2, 1]);
	assert.deepEqual([s.today.skills, s.today.seconds, s.today.streak], [2, 30, 1]);
	assert.deepEqual(s.days.at(-1)!.counts, [3, 0, 0]);
	assert.deepEqual(s.skills.subjects.map((x) => [x.id, x.counts.at(-1)]), [['cv', 1], ['linalg', 1]]);
});

test('skills over time follow the order of the maps, whichever was learnt first', () => {
	const day = dayOf(at('2026-12-18T09:00'));
	const works = [work(day - 2, 'c'), work(day - 1, 'b'), work(day, 'a'), work(day, 'gone')];
	const s = statistics({ ...input('2026-12-18T22:00', [run('one', 'AC', '2026-12-16T09:00')], [], works), subjects: { a: 'cv', b: 'linalg', c: 'bits-and-bobs' } });
	assert.deepEqual(s.skills.subjects, [
		{ id: 'cv', counts: [0, 0, 1] },
		{ id: 'linalg', counts: [0, 1, 1] },
		{ id: 'bits-and-bobs', counts: [1, 1, 1] },
		{ id: 'other', counts: [0, 0, 1] } // a skill the maps no longer have
	]);
});
