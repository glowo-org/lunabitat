import assert from 'node:assert/strict';
import { test } from 'node:test';
import { bySubject, grouped } from '../subjects.ts';
import type { Block, GateResult, Stage, Syllabus } from '../types.ts';
import { drawRoadmap, placeOf } from './roadmap.ts';

const stage = (id: string, kind: Stage['kind'] = 'core', needs: string[] = []): Stage => ({
	id, subject: id.split('/')[0], n: Number(id.split('/')[1]), title: id, kind, needs, goal: null, read: null
});
/** `skills`: 'a b<a' is a skill a, and b after a. */
const block = (id: string, place: string, skills: string, gate: string | null = null): Block => ({
	id, subject: place.split('/')[0], stage: place.includes('/') ? place : null, title: id, goal: null, train: null, gate,
	skills: Object.fromEntries(skills.split(' ').map((s) => s.split('<')).map(([k, after]) => [k, { text: k, after: after ? after.split(',') : [] }]))
});
const syllabus: Syllabus = {
	subjects: [
		{ id: 'cv', title: 'cv', kind: 'destination', serves: null, aim: null },
		{ id: 'linalg', title: 'linalg', kind: 'foundation', serves: null, aim: null },
		{ id: 'bits-and-bobs', title: 'bits', kind: 'extra', serves: null, aim: null }
	],
	// the branch stands before the last core stage in the file
	stages: [stage('cv/1', 'core', ['linalg/1']), stage('cv/2', 'niche'), stage('cv/3'), stage('linalg/1'), stage('linalg/2')],
	blocks: [
		block('see', 'cv/1', 'pixel edge<dot', 'see-gate'),
		block('branch', 'cv/2', 'niche'),
		block('late', 'cv/3', 'late<edge'),
		block('vectors', 'linalg/1', 'mix dot<mix', 'vectors-gate'),
		block('maps', 'linalg/1', 'map<dot turn<map'),
		block('systems', 'linalg/2', 'solve<map,dot', 'systems-gate'),
		block('craft', 'bits-and-bobs', 'loops<pixel'),
		block('shape', 'bits-and-bobs', 'hull<loops')
	],
	way: [['linalg/1', 'cv/1'], ['linalg/2'], ['cv/3']]
};
const problem = (slug: string, rating: number, ...skills: string[]) => ({ slug, title: slug, rating, skills });
const problems = [
	problem('easy-mix', 800, 'mix'), problem('p-map', 900, 'map'), problem('p-dot', 1000, 'dot'), problem('hard-mix', 1100, 'mix', 'dot'),
	problem('vectors-gate', 1200, 'mix', 'dot'), problem('p-turn', 1200, 'turn'), problem('p-pixel', 1200, 'pixel'), problem('p-loops', 1200, 'loops'),
	problem('p-solve', 1300, 'solve'), problem('systems-gate', 1300, 'solve'), problem('see-gate', 1300, 'pixel', 'edge')
];
const draw = (solved: string[] = [], results: [string, GateResult][] = [], attempted: string[] = []) =>
	drawRoadmap({ syllabus, problems, solved: new Set(solved), attempted: new Set([...solved, ...attempted]), results: new Map(results) });

test('nothing done: the way says where to begin, and blocks say what they wait for', () => {
	const m = draw();
	assert.deepEqual(m.next, { block: 'vectors', problem: 'easy-mix' });
	assert.deepEqual(['vectors', 'maps', 'systems', 'late', 'craft'].map((b) => m.blocks[b].state), ['ready', 'waiting', 'waiting', 'coming', 'ready']);
	assert.deepEqual(m.blocks.systems.waitsOn, ['maps']); // vectors is under maps already
	assert.deepEqual([m.blocks.see.waitsOn, m.blocks.see.uses], [[], ['vectors']]);
	assert.deepEqual([m.blocks.shape.waitsOn, m.blocks.shape.uses], [[], ['craft']]); // groups have no order
	assert.deepEqual(m.subjects.map((s) => [s.id, s.stage, s.start]), [['cv', 'cv/1', 'pixel'], ['linalg', 'linalg/1', 'mix'], ['bits-and-bobs', null, 'loops']]);
	assert.deepEqual(['cv/1', 'cv/2', 'linalg/1'].map((s) => m.stages[s].state), ['ready', 'coming', 'ready']);
});

test('a gate is no practice, and its skills keep the colour of their own problems', () => {
	const m = draw(['vectors-gate'], [['vectors-gate', { passed: true }]]);
	assert.equal(m.blocks.vectors.state, 'learnt');
	assert.deepEqual([m.skills.mix.state, m.skills.mix.problems], ['open', ['easy-mix', 'hard-mix']]);
	assert.deepEqual(m.next, { block: 'maps', problem: 'p-map' });
});

test('once the skills of a block are practised, its gate is what is left', () => {
	assert.deepEqual(draw(['easy-mix', 'p-dot']).next, { block: 'vectors', problem: 'vectors-gate' });
	const stopped = draw(['easy-mix', 'p-dot'], [['vectors-gate', { passed: false, skill: 'dot' }]]);
	assert.deepEqual([stopped.next?.problem, stopped.subjects[1].start], ['vectors-gate', 'dot']);
});

test('a block without a gate is over when nothing in it is left to practise', () => {
	const m = draw(['p-map', 'p-turn'], [['vectors-gate', { passed: true }]]);
	assert.equal(m.blocks.maps.state, 'progress');
	assert.deepEqual(m.blocks.systems.waitsOn, []);
	assert.deepEqual(m.next, { block: 'see', problem: 'p-pixel' }); // the way goes on in another subject
});

test('a stage is done when every block in it has its gate passed, and never while one has none', () => {
	const m = draw([], [['vectors-gate', { passed: true }], ['systems-gate', { passed: true }]]);
	assert.deepEqual([m.stages['linalg/1'].state, m.stages['linalg/1'].gates, m.stages['linalg/1'].passed], ['progress', 1, 1]);
	assert.equal(m.stages['linalg/2'].state, 'done');
	assert.deepEqual([m.stages['cv/3'].state, m.stages['cv/2'].state], ['coming', 'coming']);
	assert.equal(draw([], [], ['easy-mix']).stages['linalg/1'].state, 'progress');
});

test('a subject begins where the way does, also when the way leaves the order of its stages', () => {
	const later = { ...syllabus, way: [['linalg/2'], ['linalg/1', 'cv/1'], ['cv/3']] };
	const m = drawRoadmap({ syllabus: later, problems, solved: new Set(), attempted: new Set(), results: new Map() });
	assert.deepEqual([m.next?.block, m.subjects[1].stage, m.subjects[1].start], ['systems', 'linalg/2', 'solve']);
});

test('with all done there is nowhere to go on, and Bits & Bobs is never the next thing', () => {
	const all = problems.map((p) => p.slug).filter((s) => s !== 'p-loops');
	const m = draw(all, ['vectors-gate', 'systems-gate', 'see-gate'].map((g) => [g, { passed: true }]));
	assert.equal(m.next, null);
	assert.equal(m.subjects[0].stage, 'cv/1');
});

test('an empty syllabus draws an empty map', () => {
	const m = drawRoadmap({ syllabus: { subjects: [], stages: [], blocks: [], way: [] }, problems, solved: new Set(), attempted: new Set(), results: new Map() });
	assert.deepEqual([m.subjects, m.next], [[], null]);
});

test('subjects stand in the order of the maps, under what they are for', () => {
	assert.deepEqual(['zoology', 'bits-and-bobs', 'ml', 'linalg', 'rl', 'cv'].sort(bySubject), ['cv', 'rl', 'linalg', 'ml', 'bits-and-bobs', 'zoology']);
	assert.deepEqual(grouped(['ml', 'bits-and-bobs', 'cv', 'ml']).map((g) => g.ids), [['cv'], ['ml'], ['bits-and-bobs']]);
});

test('where a problem stands: under its skills once it is solved; a gate at its block from the start', () => {
	const at = (p: Parameters<typeof placeOf>[0], solved = false) => placeOf(p, syllabus.blocks, solved);
	const two = { slug: 'two', skills: ['edge', 'mix'] };
	assert.deepEqual(at(two), { skills: null, gate: null });
	assert.deepEqual(at(two, true), { skills: [{ id: 'edge', block: 'see', title: 'see', subject: 'cv' }, { id: 'mix', block: 'vectors', title: 'vectors', subject: 'linalg' }], gate: null });
	assert.deepEqual(at({ slug: 'vectors-gate', skills: ['mix', 'dot'] }), { skills: [], gate: { skill: 'mix', block: 'vectors', title: 'vectors', subject: 'linalg' } });
	assert.deepEqual([at({ slug: 'none' }), at({ slug: 'none' }, true)], [{ skills: [], gate: null }, { skills: [], gate: null }]);
});
