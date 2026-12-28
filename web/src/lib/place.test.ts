import assert from 'node:assert/strict';
import { test } from 'node:test';
import { ARROW, dragged, grip, inputs, leg, nudged, origin, reach, readout, readPlaces, rule, said, spot, toPixels } from './place.ts';
import type { Handles } from './types.ts';

// x from 0 to 10 over 300 pixels from 20, y from 0 (bottom, 220) to 4 (top, 20)
const base = { svg: '', width: 340, height: 240, map: [20, 30, 220, -50], frame: [20, 20, 320, 220], read: false, join: false } as const;
const make = (kind: Handles['kind'], items: Handles['items']): Handles => ({ ...base, map: [...base.map], frame: [...base.frame], kind, items });
const two = make('point', [{ at: [1, 1], name: '1', color: '#000', from: [0, 0] }, { at: [2, 1], name: '2', color: '#000', from: 0 }]);

test('a point goes where it is dragged, and stays in the frame', () => {
	assert.deepEqual(toPixels(two, [5, 2]), [170, 120]);
	assert.deepEqual(dragged(two, 0, [170, 120], null), [5, 2]);
	assert.deepEqual(spot(two, 0, [5, 2]), [170, 120]);
	assert.deepEqual(spot(two, 0, null), [50, 170]);
	assert.deepEqual(dragged(two, 0, [-40, 900], null), [0, 0]);
	assert.deepEqual(dragged(two, 0, [900, -40], null), [10, 4]);
});

test('what is sent has no more digits than the figure can show', () => {
	assert.deepEqual(dragged(two, 0, [133.33, 77.77], null), [3.778, 2.845]);
});

test('a slider keeps to its axis', () => {
	const x = make('x', [{ at: [2, 3], name: '', color: '#000' }]);
	assert.deepEqual(dragged(x, 0, [170, 200], null), [5]);
	assert.deepEqual(spot(x, 0, [5]), [170, 70]);
	assert.equal(nudged(x, 0, 'ArrowUp', false, [5]), null);
	const y = make('y', [{ at: [2, 0], name: '', color: '#000' }]);
	assert.deepEqual(dragged(y, 0, [300, 120], null), [2]);
	assert.deepEqual(spot(y, 0, [2]), [80, 120]);
	assert.deepEqual(nudged(y, 0, 'ArrowUp', true, [2]), [2.2]);
});

test('a rule runs across the frame through a placed slider', () => {
	const x = { ...make('x', [{ at: [2, 3], name: '', color: '#000' }]), rule: true };
	assert.deepEqual(rule(x, 0, [5]), [170, 20, 170, 220]);
	assert.equal(rule(x, 0, null), null);
	assert.deepEqual(rule({ ...x, kind: 'y' }, 0, [2]), [20, 120, 320, 120]);
	assert.equal(rule({ ...x, rule: false }, 0, [5]), null);
	assert.equal(grip(x), 'a line by its point to the left or right');
	assert.equal(grip({ ...x, rule: false }), 'a point to the left or right');
});

test('an arrow turns, counterclockwise as seen', () => {
	const a = make('arrow', [{ at: [5, 2], name: '', color: '#000', to: 90 }]);
	assert.deepEqual(dragged(a, 0, [270, 120], null), [0]);
	assert.deepEqual(dragged(a, 0, [170, 20], null), [90]);
	assert.deepEqual(dragged(a, 0, [70, 120], null), [180]);
	assert.deepEqual(dragged(a, 0, [170, 220], null), [270]);
	assert.deepEqual(dragged(a, 0, [171, 121], [33]), [33], 'on its own start it has no direction');
	assert.ok(dragged(a, 0, [470, 120.05], null)![0] < 360);
	const [X, Y] = spot(a, 0, null);
	assert.ok(Math.abs(X - 170) < 1e-9 && Math.abs(Y - (120 - ARROW)) < 1e-9);
	assert.deepEqual(nudged(a, 0, 'ArrowLeft', false, [359]), [1]);
	assert.deepEqual(nudged(a, 0, 'ArrowRight', true, null), [80]);
	assert.equal(nudged(a, 0, 'a', false, [1]), null);
});

test('a line starts at a point of the figure or at another handle', () => {
	assert.deepEqual(origin(two, 0, [null, null]), [20, 220]);
	assert.deepEqual(origin(two, 1, [[5, 2], null]), [170, 120]);
});

test('a line is there, and has a length, once both its ends are placed', () => {
	assert.deepEqual([leg(two, 0, [null, null]), leg(two, 1, [null, [5, 2]]), leg(two, 1, [[5, 2], [8, 6]])], [false, false, true]);
	assert.equal(reach(two, 1, [[5, 2], [8, 6]]), 5);
	assert.equal(reach(two, 1, [null, [8, 6]]), null);
	const h = { ...two, measure: true };
	assert.equal(readout({ ...h, read: false }, 1, [[5, 2], [8, 6]]), '5 long');
	assert.equal(readout({ ...h, read: true }, 1, [[5, 2], [8, 6]]), '(8, 6), 5 long');
	assert.equal(readout({ ...h, read: false }, 1, [[5, 2], null]), 'not placed');
	assert.equal(readout({ ...h, measure: false, read: true }, 1, [[5, 2], [8, 6]]), '(8, 6)');
});

test('the form: names of the inputs, and back', () => {
	assert.deepEqual(inputs(two, 'land', 1), ['f:land:1:0', 'f:land:1:1']);
	const form: Record<string, string> = { 'f:land:0:0': '1.5', 'f:land:0:1': '-2', 'f:land:1:0': '3' };
	assert.deepEqual(readPlaces(two, 'land', (n) => form[n]), [[1.5, -2], null]);
	assert.equal(said(two, [1.5, -2]), '(1.5, −2)');
	assert.equal(said(two, null), 'not placed');
});
