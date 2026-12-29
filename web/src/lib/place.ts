import type { Handles } from './types';

// The geometry of a figure to answer on (D-031): where a handle stands in pixels, and what the form
// sends for it. A place is what the field holds for one handle: (x, y) for a point, one number for
// a slider or an arrow (degrees, counterclockwise as seen, 0 to the right); null until it is moved.

export type Spot = [number, number];
export type Place = number[] | null;

/** How long an arrow is on the page. */
export const ARROW = 52;

const clamp = (v: number, a: number, b: number) => Math.max(Math.min(a, b), Math.min(Math.max(a, b), v));

export function toPixels({ map: [ox, sx, oy, sy] }: Handles, [x, y]: Spot): Spot {
	return [ox + sx * x, oy + sy * y];
}

function toFigure({ map: [ox, sx, oy, sy] }: Handles, [X, Y]: Spot): Spot {
	return [(X - ox) / sx, (Y - oy) / sy];
}

/** A tenth of a pixel, in the units of the figure: more digits than that say nothing. */
function tidy(v: number, perUnit: number): number {
	const digits = Math.max(0, Math.ceil(Math.log10(Math.abs(perUnit) * 10)));
	return Number(v.toFixed(Math.min(digits, 12))) + 0;
}

/** Where the handle stands now, in pixels: the tip of an arrow, else the point itself. */
export function spot(h: Handles, k: number, place: Place): Spot {
	const { at, to = 0 } = h.items[k];
	if (h.kind === 'arrow') {
		const a = ((place?.[0] ?? to) * Math.PI) / 180;
		const [X, Y] = toPixels(h, at);
		return [X + ARROW * Math.cos(a), Y - ARROW * Math.sin(a)];
	}
	if (!place) return toPixels(h, at);
	if (h.kind === 'x') return toPixels(h, [place[0], at[1]]);
	if (h.kind === 'y') return toPixels(h, [at[0], place[0]]);
	return toPixels(h, [place[0], place[1]]);
}

/** The place of handle k when it is dragged to a pixel, kept inside the frame. */
export function dragged(h: Handles, k: number, to: Spot, before: Place): Place {
	if (h.kind === 'arrow') {
		const [X, Y] = toPixels(h, h.items[k].at);
		if (Math.hypot(to[0] - X, to[1] - Y) < 4) return before; // no direction so near to its start
		const a = (Math.atan2(Y - to[1], to[0] - X) * 180) / Math.PI;
		return [Math.round(((a + 360) % 360) * 10) / 10 % 360];
	}
	const [left, top, right, bottom] = h.frame;
	const [x, y] = toFigure(h, [clamp(to[0], left, right), clamp(to[1], top, bottom)]);
	const X = tidy(x, h.map[1]);
	const Y = tidy(y, h.map[3]);
	return h.kind === 'x' ? [X] : h.kind === 'y' ? [Y] : [X, Y];
}

const KEYS: Record<string, Spot> = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };

/** The place after an arrow key: two pixels (ten with Shift) or, for an arrow, two degrees (ten); null when the key moves nothing. */
export function nudged(h: Handles, k: number, key: string, far: boolean, before: Place): Place {
	const d = KEYS[key];
	if (!d) return null;
	const step = far ? 10 : 2;
	if (h.kind === 'arrow') {
		const turn = d[0] ? -d[0] : -d[1]; // left and up turn it counterclockwise
		return [((before?.[0] ?? h.items[k].to ?? 0) + turn * step + 360) % 360];
	}
	if ((h.kind === 'x' && !d[0]) || (h.kind === 'y' && !d[1])) return null;
	const [X, Y] = spot(h, k, before);
	return dragged(h, k, [X + d[0] * step, Y + d[1] * step], before);
}

/** The pixel a handle's line starts from, if it has one: a point of the figure, or where another handle stands. */
export function origin(h: Handles, k: number, places: Place[]): Spot | null {
	const from = h.items[k].from;
	if (from === undefined) return null;
	return typeof from === 'number' ? spot(h, from, places[from]) : toPixels(h, from);
}

/** Whether a handle's line is there: once both its ends are placed. One that still waits is not a step anybody took. */
export function leg(h: Handles, k: number, places: Place[]): boolean {
	const from = h.items[k].from;
	return from !== undefined && Boolean(places[k]) && (typeof from !== 'number' || Boolean(places[from]));
}

/** How long that line is, in the units of the figure; null where there is none. */
export function reach(h: Handles, k: number, places: Place[]): number | null {
	if (!leg(h, k, places)) return null;
	const from = h.items[k].from!;
	const [x, y] = typeof from === 'number' ? places[from]! : from;
	return Math.hypot(places[k]![0] - x, places[k]![1] - y);
}

/** The line across the frame through a placed slider, in pixels (x1, y1, x2, y2); null where there is none. */
export function rule(h: Handles, k: number, place: Place): [number, number, number, number] | null {
	if (!h.rule || !place) return null;
	const [X, Y] = spot(h, k, place);
	const [left, top, right, bottom] = h.frame;
	return h.kind === 'x' ? [X, top, X, bottom] : [left, Y, right, Y];
}

/** What the learner is told to take hold of. */
export function grip(h: Handles): string {
	return {
		arrow: 'the tip of an arrow to turn it',
		point: 'a point to its place',
		x: `a ${h.rule ? 'line by its' : ''} point to the left or right`.replace('  ', ' '),
		y: `a ${h.rule ? 'line by its' : ''} point up or down`.replace('  ', ' ')
	}[h.kind];
}

/** The names of the form's inputs for handle k of a field, as answer.ts reads them. */
export function inputs(h: Handles, field: string, k: number): string[] {
	return h.kind === 'point' ? [`f:${field}:${k}:0`, `f:${field}:${k}:1`] : [`f:${field}:${k}`];
}

/** The places behind what a form holds (or held), one per handle; null where something is missing. */
export function readPlaces(h: Handles, field: string, value: (input: string) => string | undefined): Place[] {
	return h.items.map((_, k) => {
		const typed = inputs(h, field, k).map((name) => value(name)?.trim() ?? '');
		const numbers = typed.map(Number);
		return typed.every(Boolean) && numbers.every(Number.isFinite) ? numbers : null;
	});
}

const n = (v: number) => String(Number(v.toPrecision(3))).replace('-', '−');

/** What stands below the figure for handle k: its place, the length of its line, or both. */
export function readout(h: Handles, k: number, places: Place[]): string {
	const long = h.measure ? reach(h, k, places) : null;
	const place = h.read || long === null ? said(h, places[k]) : '';
	return [place, long === null ? '' : `${n(long)} long`].filter(Boolean).join(', ');
}

/** A place in words: "(1.5, −2)", "40°". */
export function said(h: Handles, place: Place): string {
	if (!place) return 'not placed';
	if (h.kind === 'arrow') return `${n(place[0])}°`;
	return h.kind === 'point' ? `(${n(place[0])}, ${n(place[1])})` : n(place[0]);
}
