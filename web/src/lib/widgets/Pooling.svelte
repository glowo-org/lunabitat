<!--
	Max pooling: a window that steps over a small map, the value it keeps and those it drops, beside the
	output with its place in it (shorts/pooling-and-strides). It moves as SlidingWindow.svelte does.
	Config (judge/draw.py Widget "pooling"): map (rows of whole numbers); k, s to start with; at [i, j], the
	window shown first; k_range, s_range [smallest, largest]; labels { k, s, map, output, window, kept,
	dropped, outside, reset, hint }
-->
<script lang="ts">
	import { inWindow, maxPool, windowCount, windowValues } from './calc';
	import { fmt, hold } from './plane';
	import './controls.css';

	type Words = 'k' | 's' | 'map' | 'output' | 'window' | 'kept' | 'dropped' | 'outside' | 'reset' | 'hint';
	type Pair = [number, number];
	type Config = { map: number[][]; k: number; s: number; at: Pair; k_range: Pair; s_range: Pair; labels: Record<Words, string> };
	let { config }: { config: Config } = $props();
	const uid = $props.id();
	const CELL = 27;
	/** A number of the output. */
	const SPOT = 25;
	const LEAD = 18;
	const TOP = 34;
	const GAP = 34;
	const PAD = 8;
	const KEYS: Record<string, Pair> = { ArrowLeft: [0, -1], ArrowRight: [0, 1], ArrowUp: [-1, 0], ArrowDown: [1, 0] };

	// svelte-ignore state_referenced_locally
	let k = $state(config.k);
	// svelte-ignore state_referenced_locally
	let s = $state(config.s);
	/** The window asked for; fewer windows may fit after a slider moves, and it comes back when they fit again. */
	// svelte-ignore state_referenced_locally
	let want = $state.raw<Pair>(config.at);
	/** The pointer that holds the window, and where in the window (in cells of the map). */
	let held = $state.raw<{ pointer: number; y: number; x: number } | null>(null);
	let picking = $state.raw<number | null>(null);
	let svg = $state<SVGSVGElement>();

	const H = $derived(config.map.length);
	const W = $derived(config.map[0].length);
	const labels = $derived(config.labels);
	const out = $derived(maxPool(config.map, k, s));
	const down = $derived(out.length);
	const across = $derived(out[0].length);
	const i = $derived(Math.min(want[0], down - 1));
	const j = $derived(Math.min(want[1], across - 1));
	const values = $derived(windowValues(config.map, k, s, i, j));
	const kept = $derived(out[i][j]);
	const right = $derived(LEAD + W * CELL + GAP);
	const width = $derived(right + windowCount(W, config.k_range[0], config.s_range[0]) * SPOT + PAD);
	const height = $derived(TOP + H * CELL + PAD);
	const x = (v: number) => LEAD + v * CELL;
	const y = (v: number) => TOP + v * CELL;
	/** What the window does with the cell [a, b], or that no window ever sees it. */
	function role(a: number, b: number): string {
		if (a >= i * s && a < i * s + k && b >= j * s && b < j * s + k) return config.map[a][b] === kept ? 'kept' : 'dropped';
		return inWindow(a, H, k, s) && inWindow(b, W, k, s) ? '' : 'outside';
	}

	const inside = (v: number, n: number) => Math.max(0, Math.min(n - 1, v));
	const move = (a: number, b: number) => (want = [inside(a, down), inside(b, across)]);
	/** Where the pointer is in the drawing. */
	function at(e: PointerEvent): { X: number; Y: number } {
		const r = svg!.getBoundingClientRect();
		return { X: ((e.clientX - r.left) * width) / r.width, Y: ((e.clientY - r.top) * height) / r.height };
	}
	function grab(e: PointerEvent) {
		if (held || e.button) return;
		const { X, Y } = at(e);
		held = { pointer: e.pointerId, y: (Y - y(i * s)) / CELL, x: (X - x(j * s)) / CELL };
		(e.currentTarget as Element).setPointerCapture(e.pointerId);
	}
	function drag(e: PointerEvent) {
		if (held?.pointer !== e.pointerId) return;
		const { X, Y } = at(e);
		move(Math.round(((Y - TOP) / CELL - held.y) / s), Math.round(((X - LEAD) / CELL - held.x) / s));
	}
	function drop(e: PointerEvent) {
		if (held?.pointer === e.pointerId) held = null;
	}
	function pick(e: PointerEvent) {
		if (picking !== e.pointerId) return;
		const { X, Y } = at(e);
		move(Math.floor((Y - TOP) / SPOT), Math.floor((X - right) / SPOT));
	}
	function pickStart(e: PointerEvent) {
		if (picking !== null || e.button) return;
		picking = e.pointerId;
		(e.currentTarget as Element).setPointerCapture(e.pointerId);
		pick(e);
	}
	function pickEnd(e: PointerEvent) {
		if (picking === e.pointerId) picking = null;
	}
	function key(e: KeyboardEvent) {
		const d = KEYS[e.key];
		if (!d || e.ctrlKey || e.metaKey || e.altKey) return;
		e.preventDefault();
		move(i + d[0], j + d[1]);
	}
	function reset() {
		k = config.k;
		s = config.s;
		want = config.at;
	}
</script>

<div class="wd">
	<div class="sliders">
		<label for="{uid}-k">{labels.k}</label>
		<input id="{uid}-k" type="range" min={config.k_range[0]} max={config.k_range[1]} step="1" bind:value={k} /><output>{k}</output>
		<label for="{uid}-s">{labels.s}</label>
		<input id="{uid}-s" type="range" min={config.s_range[0]} max={config.s_range[1]} step="1" bind:value={s} /><output>{s}</output>
	</div>
	<svg bind:this={svg} viewBox="0 0 {width} {height}" {width} {height} role="group" aria-label="{labels.map}, {labels.output}">
		<text x={x(W / 2)} y="13" text-anchor="middle">{labels.map}</text>
		<text x={right} y="13">{labels.output}</text>
		{#each { length: W }, b (b)}<text class="tick" x={x(b + 0.5)} y={TOP - 6} text-anchor="middle">{b}</text>{/each}
		{#each { length: H }, a (a)}
			<text class="tick" x={LEAD - 6} y={y(a + 0.5) + 3.5} text-anchor="end">{a}</text>
			{#each { length: W }, b (b)}<rect class={['cell', role(a, b)]} x={x(b)} y={y(a)} width={CELL} height={CELL} />{/each}
		{/each}
		<rect
			class={['window', held && 'held']} x={x(j * s)} y={y(i * s)} width={k * CELL} height={k * CELL}
			role="slider" tabindex="0" aria-label={labels.window} aria-valuemin="0" aria-valuemax={down * across - 1} aria-valuenow={i * across + j} aria-valuetext="[{i}, {j}]: max {fmt(kept)}"
			onpointerdown={grab} onpointermove={drag} onpointerup={drop} onpointercancel={drop} onlostpointercapture={drop} onkeydown={key}
			{@attach hold}
		/>
		{#each config.map as row, a (a)}
			{#each row as v, b (b)}<text class={['value', role(a, b)]} x={x(b + 0.5)} y={y(a + 0.5) + 4.5} text-anchor="middle">{fmt(v)}</text>{/each}
		{/each}
		{#each { length: across }, b (b)}<text class="tick" x={right + (b + 0.5) * SPOT} y={TOP - 6} text-anchor="middle">{b}</text>{/each}
		{#each out as row, a (a)}
			<text class="tick" x={right - 6} y={TOP + (a + 0.5) * SPOT + 3.5} text-anchor="end">{a}</text>
			{#each row as v, b (b)}
				{@const here = a === i && b === j && 'kept'}
				<rect class={['cell', here]} x={right + b * SPOT} y={TOP + a * SPOT} width={SPOT} height={SPOT} />
				<text class={['value', here]} x={right + (b + 0.5) * SPOT} y={TOP + (a + 0.5) * SPOT + 4.5} text-anchor="middle">{fmt(v)}</text>
			{/each}
		{/each}
		<!-- pressing a number shows its window; with the keyboard, the window itself moves -->
		<rect
			class="places" x={right} y={TOP} width={across * SPOT} height={down * SPOT} role="presentation"
			onpointerdown={pickStart} onpointermove={pick} onpointerup={pickEnd} onpointercancel={pickEnd} onlostpointercapture={pickEnd}
			{@attach hold}
		/>
	</svg>
	<div class="sum">
		<b class="name">{labels.window} [{i}, {j}]</b>
		<span>max({values.map(fmt).join(', ')}) = <b class="max">{fmt(kept)}</b></span>
	</div>
	<div class="read">
		<span><i class="key kept"></i>{labels.kept}</span>
		<span><i class="key dropped"></i>{labels.dropped}</span>
		<span><i class="key outside"></i>{labels.outside}</span>
	</div>
	<div class="row"><button type="button" onclick={reset}>{labels.reset}</button></div>
	<p class="hint">{labels.hint}</p>
</div>

<style>
	svg {
		user-select: none;
	}
	/* the numbers and the grid never take the press meant for the window */
	svg > :not(.window, .places) {
		pointer-events: none;
	}
	.cell {
		fill: #fff;
		stroke: #d1d5db;
	}
	.cell.dropped {
		fill: #eee0fb;
	}
	.cell.outside {
		fill: #d1d5db;
		stroke: #fff;
	}
	.cell.kept {
		fill: #15803d;
	}
	.value.dropped,
	.value.outside {
		fill: #4b5563;
	}
	.value.kept {
		fill: #fff;
		font-weight: 700;
	}
	.window {
		fill: transparent;
		stroke: #9333ea;
		stroke-width: 2.4;
		cursor: grab;
		outline: none;
	}
	.window.held {
		cursor: grabbing;
	}
	.window:focus-visible {
		stroke-width: 4.5;
	}
	.places {
		fill: transparent;
		cursor: pointer;
	}
	.tick {
		font-size: 10px;
		fill: #6b7280;
	}
	.sum {
		display: grid;
		justify-items: center;
		font-variant-numeric: tabular-nums;
	}
	.name {
		color: #9333ea;
	}
	.max {
		color: #15803d;
	}
	.key {
		display: inline-block;
		width: 0.8rem;
		height: 0.8rem;
		margin-right: 0.3rem;
		vertical-align: -0.1rem;
	}
	.key.kept {
		background: #15803d;
	}
	.key.dropped {
		background: #eee0fb;
		outline: 1px solid #d1d5db;
	}
	.key.outside {
		background: #d1d5db;
	}
</style>
