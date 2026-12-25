<!--
	Two boxes to move on a grid, with their intersection, union and IoU (shorts/intersection-over-union).
	Config (judge/draw.py Widget "box-iou"): size [columns, rows]; a, b [x1, y1, x2, y2] in whole cells,
	y down (b is drawn over a, so b is the smaller one); labels { width, height, intersection, union,
	reset, plane, hint }
-->
<script lang="ts">
	import { area, overlap, place, type Box } from './calc';
	import { COLOURS, fmt, hold } from './plane';
	import './controls.css';

	type Words = 'width' | 'height' | 'intersection' | 'union' | 'reset' | 'plane' | 'hint';
	type Config = { size: [number, number]; a: Box; b: Box; labels: Record<Words, string> };
	let { config }: { config: Config } = $props();
	const CELL = 30;
	const PAD = 10;
	/** Room for the numbers of the grid, above it and to its left. */
	const LEAD = 18;
	const KEYS: Record<string, [number, number]> = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
	const NAMES = ['A', 'B'];
	const INKS = [COLOURS.blue, COLOURS.orange];

	const start = (): [Box, Box] => [[...config.a], [...config.b]];
	let boxes = $state.raw(start());
	/** The box that is held, by which pointer, and where in the box (in cells). */
	let held = $state.raw<{ i: number; pointer: number; x: number; y: number } | null>(null);
	let svg = $state<SVGSVGElement>();

	const [W, H] = $derived(config.size);
	const labels = $derived(config.labels);
	const o = $derived(overlap(boxes[0], boxes[1]));
	const px = (v: number) => LEAD + v * CELL;
	/** A side of the intersection: the difference, and the 0 it becomes where there is a gap. */
	const side = (k: 0 | 1, d: number) => `${Math.min(boxes[0][k + 2], boxes[1][k + 2])} − ${Math.max(boxes[0][k], boxes[1][k])} = ${fmt(d)}${d < 0 ? ' → 0' : ''}`;

	function move(i: number, x: number, y: number) {
		const to = place(boxes[i], x, y, W, H);
		boxes = i === 0 ? [to, boxes[1]] : [boxes[0], to];
	}
	/** Where the pointer is, in cells. */
	function at(e: PointerEvent): [number, number] {
		const r = svg!.getBoundingClientRect();
		const scale = (LEAD + W * CELL + PAD) / r.width;
		return [((e.clientX - r.left) * scale - LEAD) / CELL, ((e.clientY - r.top) * scale - LEAD) / CELL];
	}
	function grab(i: number, e: PointerEvent) {
		if (held || e.button) return;
		const [x, y] = at(e);
		held = { i, pointer: e.pointerId, x: x - boxes[i][0], y: y - boxes[i][1] };
		(e.currentTarget as Element).setPointerCapture(e.pointerId);
	}
	function drag(e: PointerEvent) {
		if (held?.pointer !== e.pointerId) return;
		const [x, y] = at(e);
		move(held.i, Math.round(x - held.x), Math.round(y - held.y));
	}
	function drop(e: PointerEvent) {
		if (held?.pointer === e.pointerId) held = null;
	}
	function key(i: number, e: KeyboardEvent) {
		const d = KEYS[e.key];
		if (!d || e.ctrlKey || e.metaKey || e.altKey) return;
		e.preventDefault();
		move(i, boxes[i][0] + d[0], boxes[i][1] + d[1]);
	}
</script>

<div class="wd">
	<svg bind:this={svg} viewBox="0 0 {LEAD + W * CELL + PAD} {LEAD + H * CELL + PAD}" width={LEAD + W * CELL + PAD} height={LEAD + H * CELL + PAD} role="group" aria-label={labels.plane}>
		{#each { length: W + 1 }, x (x)}<line x1={px(x)} y1={px(0)} x2={px(x)} y2={px(H)} stroke={COLOURS.grid} /><text class="tick" x={px(x)} y={LEAD - 6} text-anchor="middle">{x}</text>{/each}
		{#each { length: H + 1 }, y (y)}<line x1={px(0)} y1={px(y)} x2={px(W)} y2={px(y)} stroke={COLOURS.grid} /><text class="tick" x={LEAD - 6} y={px(y) + 3.5} text-anchor="end">{y}</text>{/each}
		{#each boxes as [x1, y1, x2, y2], i (NAMES[i])}
			<rect
				class={['box', held?.i === i && 'held']} x={px(x1)} y={px(y1)} width={(x2 - x1) * CELL} height={(y2 - y1) * CELL} fill={INKS[i]} stroke={INKS[i]}
				role="slider" tabindex="0" aria-label={NAMES[i]} aria-valuemin="0" aria-valuemax={W - (x2 - x1)} aria-valuenow={x1} aria-valuetext="[{x1}, {y1}, {x2}, {y2}]"
				onpointerdown={(e) => grab(i, e)} onpointermove={drag} onpointerup={drop} onpointercancel={drop} onlostpointercapture={drop} onkeydown={(e) => key(i, e)}
				{@attach hold}
			/>
		{/each}
		{#if o.inter > 0}
			<rect class="both" x={px(Math.max(boxes[0][0], boxes[1][0]))} y={px(Math.max(boxes[0][1], boxes[1][1]))} width={o.w * CELL} height={o.h * CELL} fill={COLOURS.purple} />
		{/if}
		<!-- the names in corners that point away from each other: apart even when one box lies in the other's corner -->
		<text x={px(boxes[0][0]) + 7} y={px(boxes[0][1]) + 17} style:fill={INKS[0]}>A</text>
		<text x={px(boxes[1][2]) - 7} y={px(boxes[1][3]) - 7} text-anchor="end" style:fill={INKS[1]}>B</text>
	</svg>
	<div class="sums">
		<span>{labels.width}</span><span>{side(0, o.w)}</span>
		<span>{labels.height}</span><span>{side(1, o.h)}</span>
		<span style:color={COLOURS.purple}>{labels.intersection}</span><span>{Math.max(0, o.w)} × {Math.max(0, o.h)} = <b style:color={COLOURS.purple}>{o.inter}</b></span>
		<span>{labels.union}</span><span><span style:color={INKS[0]}>{area(boxes[0])}</span> + <span style:color={INKS[1]}>{area(boxes[1])}</span> − <span style:color={COLOURS.purple}>{o.inter}</span> = <b>{o.union}</b></span>
		<span>IoU</span><span><span style:color={COLOURS.purple}>{o.inter}</span> / {o.union} {(100 * o.inter) % o.union === 0 ? '=' : '≈'} <b>{fmt(o.iou)}</b></span>
	</div>
	<div class="row"><button type="button" onclick={() => (boxes = start())}>{labels.reset}</button></div>
	<p class="hint">{labels.hint}</p>
</div>

<style>
	svg {
		user-select: none;
	}
	/* the grid, the shared part and the names never take the press meant for a box */
	svg > :not(.box) {
		pointer-events: none;
	}
	.box {
		fill-opacity: 0.16;
		stroke-width: 2;
		cursor: grab;
		outline: none;
	}
	.box.held {
		cursor: grabbing;
	}
	.box:focus-visible {
		stroke-width: 4;
	}
	.both {
		fill-opacity: 0.45;
	}
	text {
		font-weight: 700;
		paint-order: stroke;
		stroke: #fff;
		stroke-width: 3px;
	}
	.tick {
		font-weight: 400;
		font-size: 10px;
		fill: #6b7280;
	}
	/* as wide as its longest line can get, so that nothing shifts while a box moves */
	.sums {
		display: grid;
		grid-template-columns: auto 9.5rem;
		gap: 0.1rem 0.9rem;
		text-align: left;
		font-variant-numeric: tabular-nums;
	}
</style>
