// Shared by the widgets (D-020): the plane from -range to range on both axes, drawn in a square of
// SIZE pixels, with y up (paper) or down (screen). Colours match judge/draw.py.

import { on } from 'svelte/events';

export const SIZE = 340;
export const COLOURS = {
	blue: '#2563eb',
	orange: '#ea580c',
	green: '#16a34a',
	purple: '#9333ea',
	red: '#dc2626',
	gray: '#6b7280',
	grid: '#e8eaee'
};

export type Vec = [number, number];

export class View {
	readonly range: number;
	readonly yDown: boolean;

	constructor(range: number, yDown: boolean) {
		this.range = range;
		this.yDown = yDown;
	}

	get scale() {
		return SIZE / (2 * this.range);
	}

	/** A point of the plane, in pixels. */
	px(p: Vec): Vec {
		return [SIZE / 2 + p[0] * this.scale, SIZE / 2 + (this.yDown ? p[1] : -p[1]) * this.scale];
	}

	/** Where the pointer is, in the plane, rounded to `snap` and kept inside it. */
	at(e: PointerEvent, svg: SVGSVGElement, snap: number): Vec {
		const r = svg.getBoundingClientRect();
		const X = ((e.clientX - r.left) / r.width) * SIZE;
		const Y = ((e.clientY - r.top) / r.height) * SIZE;
		const x = (X - SIZE / 2) / this.scale;
		const y = ((this.yDown ? 1 : -1) * (Y - SIZE / 2)) / this.scale;
		return this.keep([Math.round(x / snap) * snap, Math.round(y / snap) * snap]);
	}

	/** The point itself, or the nearest one inside the plane. */
	keep(p: Vec): Vec {
		const inside = (v: number) => Math.max(-this.range, Math.min(this.range, v));
		return [inside(p[0]), inside(p[1])];
	}

	/** The grid drawn by the columns c1, c2 of a map: the lines that cross the view, thinned to every
	 * n-th line where they would be closer than `minGap` pixels (a nearly flat map would hatch). */
	carriedLines(c1: Vec, c2: Vec, minGap = 6): [Vec, Vec][] {
		const det = c1[0] * c2[1] - c1[1] * c2[0];
		if (Math.abs(det) < 1e-9) return [];
		const R = this.range;
		// the view's corners in the map's own coordinates: which lines cross it
		const back = (p: Vec): Vec => [(p[0] * c2[1] - p[1] * c2[0]) / det, (c1[0] * p[1] - c1[1] * p[0]) / det];
		const corners = ([[-R, -R], [R, -R], [R, R], [-R, R]] as Vec[]).map(back);
		const span = (i: 0 | 1): [number, number] => [Math.floor(Math.min(...corners.map((c) => c[i]))), Math.ceil(Math.max(...corners.map((c) => c[i])))];
		const step = (len: number) => Math.max(1, Math.ceil(minGap / ((Math.abs(det) / len) * this.scale)));
		const map = (p: Vec): Vec => [c1[0] * p[0] + c2[0] * p[1], c1[1] * p[0] + c2[1] * p[1]];
		const out: [Vec, Vec][] = [];
		const [a0, a1] = span(0);
		const [b0, b1] = span(1);
		const sa = step(Math.hypot(...c2));
		const sb = step(Math.hypot(...c1));
		for (let k = Math.ceil(a0 / sa) * sa; k <= a1; k += sa) out.push([this.px(map([k, b0])), this.px(map([k, b1]))]);
		for (let k = Math.ceil(b0 / sb) * sb; k <= b1; k += sb) out.push([this.px(map([a0, k])), this.px(map([a1, k]))]);
		return out;
	}

	/** The lines x = k and y = k of the grid, carried by `map`, as pixel segments. */
	gridLines(map: (p: Vec) => Vec = (p) => p): [Vec, Vec][] {
		const out: [Vec, Vec][] = [];
		const far = this.range * 6;
		for (let k = -this.range * 3; k <= this.range * 3; k++) {
			out.push([this.px(map([k, -far])), this.px(map([k, far]))]);
			out.push([this.px(map([-far, k])), this.px(map([far, k]))]);
		}
		return out;
	}
}

/** A number as a person would write it: at most two decimals, no trailing zeros, a real minus sign. */
export function fmt(v: number): string {
	const r = Math.round(v * 100) / 100;
	return (Object.is(r, -0) ? 0 : r).toString().replace('-', '−');
}

const SUB = '₀₁₂₃₄₅₆₇₈₉';

/** The name of an arrow as it is shown: `a_1` becomes a₁. */
export const subscript = (name: string) => name.replace(/_(\d)/g, (_, d: string) => SUB[Number(d)]);

/** An arrowhead at `to` for a line from `from`, as SVG polygon points. */
export function head(from: Vec, to: Vec, size = 11): string {
	const dx = to[0] - from[0];
	const dy = to[1] - from[1];
	const len = Math.hypot(dx, dy);
	if (len < 1e-6) return '';
	const s = Math.min(size, len * 0.45);
	const ux = dx / len;
	const uy = dy / len;
	const bx = to[0] - ux * s;
	const by = to[1] - uy * s;
	const w = s * 0.42;
	return `${to[0]},${to[1]} ${bx - uy * w},${by + ux * w} ${bx + uy * w},${by - ux * w}`;
}

/** Where the middle of an arrow's name goes: just past the tip, on the side away from the other arrow,
 * so that it never covers the other tip. From `from`, in pixels, kept inside the picture. */
export function nameAt(from: Vec, tip: Vec, other: Vec): Vec {
	const [dx, dy] = [tip[0] - from[0], tip[1] - from[1]];
	const len = Math.hypot(dx, dy);
	const [ux, uy] = len < 1e-6 ? [0, -1] : [dx / len, dy / len];
	// the side of the arrow, a quarter turn from it, that the other tip is not on
	const side = -uy * (other[0] - from[0]) + ux * (other[1] - from[1]) > 0 ? -1 : 1;
	const at = [tip[0] + 7 * ux - 15 * side * uy, tip[1] + 7 * uy + 15 * side * ux];
	return [Math.min(Math.max(at[0], 16), SIZE - 16), Math.min(Math.max(at[1], 12), SIZE - 12)];
}

/** On the part of an SVG that is dragged: a finger there does not scroll the page. `touch-action` has no
 * effect on parts of an SVG, and on the whole SVG it would stop scrolling everywhere on the picture. */
export const hold = (node: Element) => on(node as HTMLElement, 'touchstart', (e) => e.preventDefault(), { passive: false });

/** The end of a shaft that stops where the arrowhead starts. */
export function shaftEnd(from: Vec, to: Vec, size = 11): Vec {
	const dx = to[0] - from[0];
	const dy = to[1] - from[1];
	const len = Math.hypot(dx, dy);
	if (len < 1e-6) return to;
	const s = Math.min(size, len * 0.45);
	return [to[0] - (dx / len) * s, to[1] - (dy / len) * s];
}
