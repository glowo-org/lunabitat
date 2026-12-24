<!--
	Two vectors you can drag (D-020), with what the vector problems compute from them.
	Config (from a problem's figures.py, judge/draw.py Widget "vectors"):
	  a, b     the vectors to start from
	  range    the plane shown, -range..range on both axes (default 5)
	  snap     the step a dragged tip moves by (default 0.5)
	  y_down   a screen, y growing downwards (default false)
	  show     which of "sum", "projection", "angle", "dot" to draw and read out (default all)
	  names    labels of the two vectors (default ["a", "b"]; `_1` becomes a subscript)
	  labels   { hint, reset, angle, shadow, plane } in the page's language (each one English by default,
	           draw.py has the Vietnamese). In `shadow`, {a} and {b} are the two names and {n} the length;
	           `plane` names the picture for a screen reader
-->
<script lang="ts">
	import { COLOURS, SIZE, View, fmt, head, hold, nameAt, shaftEnd, subscript, type Vec } from './plane';

	const ENGLISH = {
		hint: 'Drag the tips of the two arrows (or focus one and use the arrow keys).',
		reset: 'Reset',
		angle: 'angle',
		shadow: 'shadow of {b} on {a}: {n} long',
		plane: 'Two vectors'
	};

	type Config = {
		a?: number[];
		b?: number[];
		range?: number;
		snap?: number;
		y_down?: boolean;
		show?: string[];
		names?: string[];
		labels?: Partial<typeof ENGLISH>;
	};
	let { config }: { config: Config } = $props();

	function start(): [Vec, Vec] {
		return [(config.a ?? [3, 1]) as Vec, (config.b ?? [1, 2]) as Vec];
	}

	let vs = $state(start());
	let dragging: 0 | 1 | null = $state(null);
	let svg: SVGSVGElement | undefined = $state();

	const view = $derived(new View(config.range ?? 5, !!config.y_down));
	const snap = $derived(config.snap ?? 0.5);
	const show = $derived(new Set(config.show ?? ['sum', 'projection', 'angle', 'dot']));
	const labels = $derived({ ...ENGLISH, ...config.labels });
	const names = $derived((config.names ?? ['a', 'b']).map(subscript));
	const [a, b] = $derived(vs);
	const dot = $derived(a[0] * b[0] + a[1] * b[1]);
	const la = $derived(Math.hypot(a[0], a[1]));
	const lb = $derived(Math.hypot(b[0], b[1]));
	const angle = $derived(la && lb ? (Math.acos(Math.max(-1, Math.min(1, dot / (la * lb)))) * 180) / Math.PI : NaN);
	const foot = $derived(la ? ([(dot / (la * la)) * a[0], (dot / (la * la)) * a[1]] as Vec) : ([0, 0] as Vec));
	const shadow = $derived.by(() => {
		const words: Record<string, string> = { a: names[0], b: names[1], n: la ? fmt(dot / la) : '0' };
		return labels.shadow.replace(/\{([abn])\}/g, (_, k: string) => words[k]);
	});
	const O = $derived(view.px([0, 0]));

	/** The arc of the angle between a and b at the origin, in pixels. */
	const arc = $derived.by(() => {
		if (!la || !lb) return '';
		const r = 26;
		const A = view.px(a);
		const B = view.px(b);
		const t1 = Math.atan2(A[1] - O[1], A[0] - O[0]);
		let d = Math.atan2(B[1] - O[1], B[0] - O[0]) - t1;
		d = ((d + 3 * Math.PI) % (2 * Math.PI)) - Math.PI;
		const p1 = [O[0] + r * Math.cos(t1), O[1] + r * Math.sin(t1)];
		const p2 = [O[0] + r * Math.cos(t1 + d), O[1] + r * Math.sin(t1 + d)];
		return `M ${p1[0]} ${p1[1]} A ${r} ${r} 0 0 ${d > 0 ? 1 : 0} ${p2[0]} ${p2[1]}`;
	});

	function move(e: PointerEvent) {
		if (dragging === null || !svg) return;
		vs[dragging] = view.at(e, svg, snap);
	}

	function key(i: 0 | 1, e: KeyboardEvent) {
		const step: Record<string, Vec> = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] };
		const d = step[e.key];
		if (!d) return;
		e.preventDefault();
		const up = view.yDown ? -1 : 1;
		vs[i] = view.keep([vs[i][0] + d[0] * snap, vs[i][1] + d[1] * snap * up]);
	}
</script>

{#snippet arrow(from: Vec, to: Vec, colour: string, width = 2.6, dashed = false)}
	{@const F = view.px(from)}
	{@const T = view.px(to)}
	{@const E = shaftEnd(F, T)}
	<line x1={F[0]} y1={F[1]} x2={E[0]} y2={E[1]} stroke={colour} stroke-width={width} stroke-dasharray={dashed ? '5 4' : undefined} />
	<polygon points={head(F, T)} fill={colour} />
{/snippet}

<div class="vw">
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
		{#each view.gridLines() as [p, q], i (i)}
			<line x1={p[0]} y1={p[1]} x2={q[0]} y2={q[1]} stroke={COLOURS.grid} />
		{/each}
		<line x1="0" y1={O[1]} x2={SIZE} y2={O[1]} stroke={COLOURS.gray} />
		<line x1={O[0]} y1="0" x2={O[0]} y2={SIZE} stroke={COLOURS.gray} />

		{#if show.has('sum')}
			{@render arrow(a, [a[0] + b[0], a[1] + b[1]], COLOURS.orange, 1.6, true)}
			{@render arrow(b, [a[0] + b[0], a[1] + b[1]], COLOURS.blue, 1.6, true)}
			{@render arrow([0, 0], [a[0] + b[0], a[1] + b[1]], COLOURS.green, 2.2)}
			{@const S = view.px([a[0] + b[0], a[1] + b[1]])}
			{#if S[0] >= 0 && S[0] <= SIZE && S[1] >= 0 && S[1] <= SIZE}
				<text x={Math.min(S[0] + 9, SIZE - 56)} y={Math.max(S[1] - 9, 14)} class="lbl" fill={COLOURS.green}>{names[0]} + {names[1]}</text>
			{/if}
		{/if}
		{#if show.has('projection') && la}
			{@const B = view.px(b)}
			{@const F = view.px(foot)}
			<line x1={B[0]} y1={B[1]} x2={F[0]} y2={F[1]} stroke={COLOURS.gray} stroke-dasharray="4 4" />
			{@render arrow([0, 0], foot, COLOURS.purple, 4)}
		{/if}
		{#if show.has('angle') && arc}
			<path d={arc} fill="none" stroke={COLOURS.gray} stroke-width="1.4" />
		{/if}

		{#each [0, 1] as const as i (i)}
			{@const colour = i === 0 ? COLOURS.blue : COLOURS.orange}
			{@const T = view.px(vs[i])}
			{@render arrow([0, 0], vs[i], colour)}
			{@const name = nameAt(view.px([0, 0]), T, view.px(vs[1 - i]))}
			<text x={name[0]} y={name[1]} text-anchor="middle" dominant-baseline="central" class="lbl" fill={colour}>{names[i]}</text>
			<circle
				cx={T[0]}
				cy={T[1]}
				r="11"
				fill={colour}
				fill-opacity={dragging === i ? 0.3 : 0.12}
				class="handle"
				role="slider"
				tabindex="0"
				aria-label={names[i]}
				aria-valuemin={-view.range}
				aria-valuemax={view.range}
				aria-valuenow={vs[i][0]}
				aria-valuetext="({fmt(vs[i][0])}, {fmt(vs[i][1])})"
				onpointerdown={(e) => {
					dragging = i;
					(e.currentTarget as Element).setPointerCapture(e.pointerId);
				}}
				onkeydown={(e) => key(i, e)}
				{@attach hold}
			/>
		{/each}
	</svg>

	<div class="readout">
		<span>{names[0]} = ({fmt(a[0])}, {fmt(a[1])})</span>
		<span>{names[1]} = ({fmt(b[0])}, {fmt(b[1])})</span>
		{#if show.has('dot')}<span>{names[0]} · {names[1]} = {fmt(dot)}</span>{/if}
		<!-- no angle or shadow with an arrow of length 0: hidden, its place kept, so that nothing moves -->
		{#if show.has('angle')}<span style:visibility={Number.isNaN(angle) ? 'hidden' : null}>{labels.angle} = {Number.isNaN(angle) ? 0 : fmt(angle)}°</span>{/if}
		{#if show.has('projection')}<span style:color={COLOURS.purple} style:visibility={la ? null : 'hidden'}>{shadow}</span>{/if}
		<button type="button" onclick={() => (vs = start())}>{labels.reset}</button>
	</div>
	<p class="muted hint">{labels.hint}</p>
</div>

<style>
	.vw {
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
		gap: 0.4rem 1rem;
		flex-wrap: wrap;
		justify-content: center;
		font-size: 0.92em;
		font-variant-numeric: tabular-nums;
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
