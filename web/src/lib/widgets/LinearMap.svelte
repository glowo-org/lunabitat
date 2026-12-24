<!--
	A linear map of the plane you can hold (D-020): drag where the two basis vectors land, and the grid,
	the unit square, a shape and some points follow. The matrix and its determinant update as you go.
	Config (from a problem's figures.py, judge/draw.py Widget "linear-map"):
	  matrix   [[a, b], [c, d]] to start from (default the identity)
	  range    the plane shown, -range..range on both axes (default 4)
	  snap     the step a dragged tip moves by (default 0.5)
	  y_down   a screen, y growing downwards (default false)
	  shape    corners of a shape to carry along, e.g. a letter (optional)
	  points   [{ at: [x, y], label: "x" }] points to carry along (optional)
	  fixed    true: show the map without letting it be dragged
	  names    labels of the two arrows (default ["Ae_1", "Ae_2"]; `_1` becomes a subscript)
	  readout  what to show under the plane: any of "matrix", "det" (default both)
	  flip     colour the unit cell red when the map flips the plane (default true; false keeps it
	           blue, for a problem that does not teach orientation)
	  labels   { hint, reset, areas, flipped, flat, plane, matrix } in the page's language (each one
	           English by default, draw.py has the Vietnamese). The readout of the determinant says
	           "areas × 2, flipped", or `flat` when it is 0; `plane` and `matrix` name the picture
	           and the matrix for a screen reader
-->
<script lang="ts">
	import { COLOURS, SIZE, View, fmt, head, hold, nameAt, shaftEnd, subscript, type Vec } from './plane';

	const ENGLISH = {
		hint: 'Drag the tips of the two arrows (or focus one and use the arrow keys).',
		reset: 'Reset',
		areas: 'areas',
		flipped: 'flipped',
		flat: 'everything lands on a line (or a point)',
		plane: 'A linear map of the plane',
		matrix: 'The matrix'
	};

	type Config = {
		matrix?: number[][];
		range?: number;
		snap?: number;
		y_down?: boolean;
		shape?: number[][];
		points?: { at: number[]; label?: string }[];
		fixed?: boolean;
		names?: string[];
		readout?: string[];
		flip?: boolean;
		labels?: Partial<typeof ENGLISH>;
	};
	let { config }: { config: Config } = $props();

	function start(): [Vec, Vec] {
		const m = config.matrix ?? [
			[1, 0],
			[0, 1]
		];
		return [
			[m[0][0], m[1][0]],
			[m[0][1], m[1][1]]
		];
	}

	let cols = $state(start());
	let dragging: 0 | 1 | null = $state(null);
	let svg: SVGSVGElement | undefined = $state();

	const view = $derived(new View(config.range ?? 4, !!config.y_down));
	const snap = $derived(config.snap ?? 0.5);
	const map = $derived((p: Vec): Vec => [cols[0][0] * p[0] + cols[1][0] * p[1], cols[0][1] * p[0] + cols[1][1] * p[1]]);
	const det = $derived(cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]);
	const square = $derived([[0, 0], cols[0], [cols[0][0] + cols[1][0], cols[0][1] + cols[1][1]], cols[1]] as Vec[]);
	const shape = $derived((config.shape ?? []).map((p) => map(p as Vec)));
	const O = $derived(view.px([0, 0]));
	const labels = $derived({ ...ENGLISH, ...config.labels });
	const names = $derived((config.names ?? ['Ae_1', 'Ae_2']).map(subscript));
	const readout = $derived(new Set(config.readout ?? ['matrix', 'det']));

	const poly = (pts: Vec[]) => pts.map((p) => view.px(p).join(',')).join(' ');

	function move(e: PointerEvent) {
		if (dragging === null || !svg) return;
		const p = view.at(e, svg, snap);
		cols[dragging] = p;
	}

	function key(i: 0 | 1, e: KeyboardEvent) {
		const step: Record<string, Vec> = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] };
		const d = step[e.key];
		if (!d) return;
		e.preventDefault();
		const up = view.yDown ? -1 : 1;
		cols[i] = view.keep([cols[i][0] + d[0] * snap, cols[i][1] + d[1] * snap * up]);
	}
</script>

<div class="lm">
	<svg
		bind:this={svg}
		viewBox="0 0 {SIZE} {SIZE}"
		width={SIZE}
		height={SIZE}
		role="group"
		aria-label={labels.plane}
		onpointermove={move}
		onpointerup={() => (dragging = null)}
		onpointercancel={() => (dragging = null)}
	>
		{#each view.gridLines() as [a, b], i (i)}
			<line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={COLOURS.grid} />
		{/each}
		{#each view.carriedLines(cols[0], cols[1]) as [a, b], i (i)}
			<line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={COLOURS.blue} stroke-opacity="0.28" />
		{/each}
		<line x1="0" y1={O[1]} x2={SIZE} y2={O[1]} stroke={COLOURS.gray} />
		<line x1={O[0]} y1="0" x2={O[0]} y2={SIZE} stroke={COLOURS.gray} />

		<polygon points={poly(square)} fill={det < 0 && config.flip !== false ? COLOURS.red : COLOURS.blue} fill-opacity="0.13" stroke="none" />
		{#if shape.length}
			<polygon points={poly(shape)} fill={COLOURS.purple} fill-opacity="0.18" stroke={COLOURS.purple} stroke-width="1.6" />
		{/if}
		{#each config.points ?? [] as pt, i (i)}
			{@const q = view.px(map(pt.at as Vec))}
			<circle cx={q[0]} cy={q[1]} r="4" fill={COLOURS.green} />
			{#if pt.label}<text x={q[0] + 8} y={q[1] - 8} class="lbl" fill={COLOURS.green}>{pt.label}</text>{/if}
		{/each}

		{#each [0, 1] as const as i (i)}
			{@const tip = view.px(cols[i])}
			{@const colour = i === 0 ? COLOURS.blue : COLOURS.orange}
			{@const end = shaftEnd(O, tip)}
			<line x1={O[0]} y1={O[1]} x2={end[0]} y2={end[1]} stroke={colour} stroke-width="2.6" />
			<polygon points={head(O, tip)} fill={colour} />
			{@const name = nameAt(O, tip, view.px(cols[1 - i]))}
			<text x={name[0]} y={name[1]} text-anchor="middle" dominant-baseline="central" class="lbl" fill={colour}>{names[i]}</text>
			{#if !config.fixed}
				<circle
					cx={tip[0]}
					cy={tip[1]}
					r="11"
					fill={colour}
					fill-opacity={dragging === i ? 0.3 : 0.12}
					class="handle"
					role="slider"
					tabindex="0"
					aria-label={names[i]}
					aria-valuemin={-view.range}
					aria-valuemax={view.range}
					aria-valuenow={cols[i][0]}
					aria-valuetext="({fmt(cols[i][0])}, {fmt(cols[i][1])})"
					onpointerdown={(e) => {
						dragging = i;
						(e.currentTarget as Element).setPointerCapture(e.pointerId);
					}}
					onkeydown={(e) => key(i, e)}
					{@attach hold}
				/>
			{/if}
		{/each}
	</svg>

	<div class="readout">
		{#if readout.has('matrix')}<span class="matrix" aria-label={labels.matrix}>
			<span class="col" style:color={COLOURS.blue}><span>{fmt(cols[0][0])}</span><span>{fmt(cols[0][1])}</span></span>
			<span class="col" style:color={COLOURS.orange}><span>{fmt(cols[1][0])}</span><span>{fmt(cols[1][1])}</span></span>
		</span>{/if}
		{#if readout.has('det')}<span class="det">
			det = {fmt(det)}
			<span class="muted">
				{#if det === 0}
					· {labels.flat}
				{:else}
					· {labels.areas} × {fmt(Math.abs(det))}{det < 0 ? `, ${labels.flipped}` : ''}
				{/if}
			</span>
		</span>{/if}
		{#if !config.fixed}
			<button type="button" onclick={() => (cols = start())}>{labels.reset}</button>
		{/if}
	</div>
	{#if !config.fixed}
		<p class="muted hint">{labels.hint}</p>
	{/if}
</div>

<style>
	.lm {
		display: inline-grid;
		gap: 0.4rem;
		justify-items: center;
		max-width: 100%;
	}
	svg {
		max-width: 100%;
		height: auto;
		border: 1px solid var(--border);
		border-radius: 6px;
		background: #fff;
	}
	/* a name or an arrow drawn over the other handle must not take its press */
	svg > :not(.handle) {
		pointer-events: none;
	}
	.handle {
		cursor: grab;
		outline: none;
	}
	.handle:focus-visible {
		stroke: currentColor;
		stroke-width: 2;
	}
	.lbl {
		font: italic 15px KaTeX_Math, 'Times New Roman', serif;
		paint-order: stroke;
		stroke: #fff;
		stroke-width: 3px;
	}
	.readout {
		display: flex;
		align-items: center;
		gap: 1rem;
		flex-wrap: wrap;
		justify-content: center;
		font-size: 0.95em;
	}
	.matrix {
		display: inline-flex;
		gap: 0.6rem;
		padding: 0.1rem 0.45rem;
		border-left: 2px solid var(--text);
		border-right: 2px solid var(--text);
		border-radius: 3px;
		font-variant-numeric: tabular-nums;
	}
	.col {
		display: grid;
		text-align: right;
		min-width: 1.8rem;
	}
	/* on a narrow page its longest words take a line of their own, two on a phone: room for them from the
	   start, so that nothing below moves */
	@container (max-width: 680px) {
		.det {
			order: 1;
			flex-basis: 100%;
			min-height: 3.2em;
			text-align: center;
		}
	}
	.hint {
		margin: 0;
		font-size: 0.85em;
	}
	button {
		font-size: 0.85em;
		padding: 0.15rem 0.6rem;
	}
</style>
