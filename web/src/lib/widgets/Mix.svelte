<!--
	A combination of two arrows as a walk: drag the arrows, move the weights, and see where it ends.
	Config (judge/draw.py Widget "mix"):
	  a, b    the arrows to start from; c  their two weights
	  names   ["a₁", "a₂"]; weights ["c₁", "c₂"]; end  the name of the end point
	  matrix  true: read the arrows as the columns of a matrix, the weights as x
	  labels  { hint }
-->
<script lang="ts">
	import './controls.css';
	import { COLOURS, SIZE, View, fmt, head, shaftEnd, type Vec } from './plane';

	type Config = { a: number[]; b: number[]; c: number[]; names: string[]; weights: string[]; end: string; matrix?: boolean; labels: { hint: string } };
	let { config }: { config: Config } = $props();

	const start = () => [config.a, config.b] as [Vec, Vec];
	let arrows = $state(start());
	// svelte-ignore state_referenced_locally
	let c = $state([...config.c]);
	let held = $state<0 | 1 | null>(null);
	let svg = $state<SVGSVGElement>();

	const view = new View(6, false);
	const O = view.px([0, 0]);
	const first = $derived<Vec>([c[0] * arrows[0][0], c[0] * arrows[0][1]]);
	const end = $derived<Vec>([first[0] + c[1] * arrows[1][0], first[1] + c[1] * arrows[1][1]]);
	const inside = $derived(Math.abs(end[0]) <= 6 && Math.abs(end[1]) <= 6);
	const COLOUR = [COLOURS.blue, COLOURS.orange];
	const signed = (v: number) => (v < 0 ? `− ${fmt(-v)}` : `+ ${fmt(v)}`);
</script>

{#snippet arrow(from: Vec, to: Vec, colour: string, faint: boolean)}
	{@const F = view.px(from)}
	{@const T = view.px(to)}
	{@const E = shaftEnd(F, T)}
	<line x1={F[0]} y1={F[1]} x2={E[0]} y2={E[1]} stroke={colour} stroke-width={faint ? 2 : 3} stroke-opacity={faint ? 0.45 : 1} />
	<polygon points={head(F, T)} fill={colour} fill-opacity={faint ? 0.45 : 1} />
{/snippet}

<div class="wd">
	<svg
		bind:this={svg} viewBox="0 0 {SIZE} {SIZE}" width={SIZE} height={SIZE} role="group" aria-label={config.end}
		onpointermove={(e) => held !== null && svg && (arrows[held] = view.at(e, svg, 1))}
		onpointerup={() => (held = null)} onpointercancel={() => (held = null)}
	>
		{#each view.gridLines() as [p, q], i (i)}<line x1={p[0]} y1={p[1]} x2={q[0]} y2={q[1]} stroke={COLOURS.grid} />{/each}
		<line x1="0" y1={O[1]} x2={SIZE} y2={O[1]} stroke={COLOURS.gray} stroke-opacity="0.6" />
		<line x1={O[0]} y1="0" x2={O[0]} y2={SIZE} stroke={COLOURS.gray} stroke-opacity="0.6" />
		{@render arrow([0, 0], first, COLOUR[0], true)}
		{@render arrow(first, end, COLOUR[1], true)}
		{@render arrow([0, 0], arrows[0], COLOUR[0], false)}
		{@render arrow([0, 0], arrows[1], COLOUR[1], false)}
		{#if inside}
			{@const E = view.px(end)}
			<circle cx={E[0]} cy={E[1]} r="6" fill={COLOURS.green} />
			{@const left = E[0] > SIZE * 0.6}
			<text x={E[0] + (left ? -9 : 9)} y={E[1] - 10} text-anchor={left ? 'end' : 'start'} style:fill={COLOURS.green} class="name">{config.end}</text>
		{/if}
		{#each [0, 1] as const as i (i)}
			{@const T = view.px(arrows[i])}
			<text x={T[0] + 9} y={T[1] + 17} style:fill={COLOUR[i]} class="name">{config.names[i]}</text>
			<circle
				cx={T[0]} cy={T[1]} r="12" fill={COLOUR[i]} fill-opacity={held === i ? 0.3 : 0.13} class="grip" role="button" tabindex="-1" aria-label={config.names[i]}
				onpointerdown={(e) => { held = i; (e.currentTarget as Element).setPointerCapture(e.pointerId); }}
			/>
		{/each}
	</svg>
	<div class="sliders">
		{#each [0, 1] as i (i)}
			<span style:color={COLOUR[i]}><b>{config.weights[i]}</b></span>
			<input type="range" min="-3" max="3" step="0.5" bind:value={c[i]} aria-label={config.weights[i]} />
			<output>{fmt(c[i])}</output>
		{/each}
	</div>
	<div class="read">
		{#if config.matrix}
			<span>A = [{fmt(arrows[0][0])} {fmt(arrows[1][0])}; {fmt(arrows[0][1])} {fmt(arrows[1][1])}], x = ({fmt(c[0])}, {fmt(c[1])})</span>
		{/if}
		<span>{fmt(c[0])}·({fmt(arrows[0][0])}, {fmt(arrows[0][1])}) {signed(c[1])}·({fmt(arrows[1][0])}, {fmt(arrows[1][1])}) = <b style:color={COLOURS.green}>({fmt(end[0])}, {fmt(end[1])})</b></span>
	</div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.grip {
		cursor: grab;
		touch-action: none;
		outline: none;
	}
	.name {
		font-weight: 600;
		paint-order: stroke;
		stroke: #fff;
		stroke-width: 3px;
	}
</style>
