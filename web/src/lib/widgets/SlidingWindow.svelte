<!--
	A window that steps over a small image, beside the array of windows with its place in it
	(shorts/sliding-window-views).
	Config (judge/draw.py Widget "sliding-window"): size [rows, columns] of the image; k, s to start with;
	at [i, j], the window shown first; k_range, s_range [smallest, largest]; labels { k, s, image, windows,
	window, rows, columns, down, across, to, start, outside, reset, hint }
-->
<script lang="ts">
	import { inWindow, windowCount } from './calc';
	import { hold } from './plane';
	import './controls.css';

	type Words = 'k' | 's' | 'image' | 'windows' | 'window' | 'rows' | 'columns' | 'down' | 'across' | 'to' | 'start' | 'outside' | 'reset' | 'hint';
	type Pair = [number, number];
	type Config = { size: Pair; k: number; s: number; at: Pair; k_range: Pair; s_range: Pair; labels: Record<Words, string> };
	let { config }: { config: Config } = $props();
	const uid = $props.id();
	const CELL = 27;
	/** A place in the array of windows. */
	const SPOT = 18;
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
	/** The pointer that holds the window, and where in the window (in pixels of the image). */
	let held = $state.raw<{ pointer: number; y: number; x: number } | null>(null);
	let picking = $state.raw<number | null>(null);
	let svg = $state<SVGSVGElement>();

	const [H, W] = $derived(config.size);
	const labels = $derived(config.labels);
	const down = $derived(windowCount(H, k, s));
	const across = $derived(windowCount(W, k, s));
	const i = $derived(Math.min(want[0], down - 1));
	const j = $derived(Math.min(want[1], across - 1));
	const right = $derived(LEAD + W * CELL + GAP);
	const width = $derived(right + windowCount(W, config.k_range[0], config.s_range[0]) * SPOT + PAD);
	const height = $derived(TOP + H * CELL + PAD);
	const x = (v: number) => LEAD + v * CELL;
	const y = (v: number) => TOP + v * CELL;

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
	<svg bind:this={svg} viewBox="0 0 {width} {height}" {width} {height} role="group" aria-label={labels.image}>
		<text x={x(W / 2)} y="13" text-anchor="middle">{labels.image}</text>
		<text x={right} y="13">{labels.windows}</text>
		{#each { length: W }, b (b)}<text class="tick" x={x(b + 0.5)} y={TOP - 6} text-anchor="middle">{b}</text>{/each}
		{#each { length: H }, a (a)}
			<text class="tick" x={LEAD - 6} y={y(a + 0.5) + 3.5} text-anchor="end">{a}</text>
			{#each { length: W }, b (b)}
				<rect class={['cell', !(inWindow(a, H, k, s) && inWindow(b, W, k, s)) && 'outside']} x={x(b)} y={y(a)} width={CELL} height={CELL} />
			{/each}
		{/each}
		<rect
			class={['window', held && 'held']} x={x(j * s)} y={y(i * s)} width={k * CELL} height={k * CELL}
			role="slider" tabindex="0" aria-label={labels.window} aria-valuemin="0" aria-valuemax={down * across - 1} aria-valuenow={i * across + j} aria-valuetext="[{i}, {j}]"
			onpointerdown={grab} onpointermove={drag} onpointerup={drop} onpointercancel={drop} onlostpointercapture={drop} onkeydown={key}
			{@attach hold}
		/>
		{#each { length: across }, b (b)}<text class="tick" x={right + (b + 0.5) * SPOT} y={TOP - 6} text-anchor="middle">{b}</text>{/each}
		{#each { length: down }, a (a)}
			<text class="tick" x={right - 6} y={TOP + (a + 0.5) * SPOT + 3.5} text-anchor="end">{a}</text>
			{#each { length: across }, b (b)}
				<circle class="start" cx={x(b * s + 0.5)} cy={y(a * s + 0.5)} r="3.4" />
				<rect class={['cell', a === i && b === j && 'here']} x={right + b * SPOT} y={TOP + a * SPOT} width={SPOT} height={SPOT} />
			{/each}
		{/each}
		<!-- pressing a place shows its window; with the keyboard, the window itself moves -->
		<rect
			class="places" x={right} y={TOP} width={across * SPOT} height={down * SPOT} role="presentation"
			onpointerdown={pickStart} onpointermove={pick} onpointerup={pickEnd} onpointercancel={pickEnd} onlostpointercapture={pickEnd}
			{@attach hold}
		/>
	</svg>
	<div class="sums">
		<b class="name">{labels.window} [{i}, {j}]</b>
		<span>{labels.rows}</span><span>{i} · {s} = <b>{i * s}</b> {labels.to} <b>{i * s + k - 1}</b></span>
		<span>{labels.columns}</span><span>{j} · {s} = <b>{j * s}</b> {labels.to} <b>{j * s + k - 1}</b></span>
		<span>{labels.down}</span><span>⌊({H} − {k}) / {s}⌋ + 1 = <b>{down}</b></span>
		<span>{labels.across}</span><span>⌊({W} − {k}) / {s}⌋ + 1 = <b>{across}</b></span>
	</div>
	<div class="read">
		<span><i class="dot"></i>{labels.start}</span>
		<span><i class="key"></i>{labels.outside}</span>
	</div>
	<div class="row"><button type="button" onclick={reset}>{labels.reset}</button></div>
	<p class="hint">{labels.hint}</p>
</div>

<style>
	svg {
		user-select: none;
	}
	/* the dots and the grid never take the press meant for the window */
	svg > :not(.window, .places) {
		pointer-events: none;
	}
	.cell {
		fill: #fff;
		stroke: #d1d5db;
	}
	.cell.outside {
		fill: #d1d5db;
		stroke: #fff;
	}
	.cell.here {
		fill: #16a34a;
	}
	.window {
		fill: #9333ea;
		fill-opacity: 0.16;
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
	.start {
		fill: #9333ea;
	}
	.places {
		fill: transparent;
		cursor: pointer;
	}
	.tick {
		font-size: 10px;
		fill: #6b7280;
	}
	.sums {
		display: grid;
		grid-template-columns: auto 9.5rem;
		gap: 0.1rem 0.9rem;
		text-align: left;
		font-variant-numeric: tabular-nums;
	}
	.name {
		grid-column: 1 / -1;
		color: #9333ea;
	}
	.dot,
	.key {
		display: inline-block;
		margin-right: 0.3rem;
	}
	.dot {
		width: 0.5rem;
		height: 0.5rem;
		border-radius: 50%;
		background: #9333ea;
	}
	.key {
		width: 0.8rem;
		height: 0.8rem;
		vertical-align: -0.1rem;
		background: #d1d5db;
	}
</style>
