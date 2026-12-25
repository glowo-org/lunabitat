<!--
	A small mask with its centroid, its long axis and the central moments behind them: press pixels on and off.
	Config (judge/draw.py Widget "moments"): mask (rows of "#", white, and "."); labels { centroid, none, reset, hint }
-->
<script lang="ts">
	import { moments } from './calc';
	import './controls.css';
	import { COLOURS, fmt } from './plane';

	type Config = { mask: string[]; labels: Record<'centroid' | 'none' | 'reset' | 'hint', string> };
	let { config }: { config: Config } = $props();
	const uid = $props.id();
	const CELL = 30;
	const PAD = 22; // the column and row numbers, above and to the left
	const start = () => config.mask.map((row) => [...row].map((c) => c === '#'));

	let mask = $state(start());
	// the pixel that Tab leads to; the arrow keys go on from there
	let at = $state([0, 0]);
	let cells = $state<SVGGElement>();
	const H = $derived(mask.length);
	const W = $derived(mask[0].length);
	const m = $derived(moments(mask));
	const axis = $derived(Number.isFinite(m.theta));
	// the middle of a pixel is where its column and row number say
	const X = (x: number) => PAD + (x + 0.5) * CELL;
	const Y = (y: number) => PAD + (y + 0.5) * CELL;
	/** The point `r` pixels of the drawing from the centroid, at angle `t` from the x axis, downwards. */
	const from = (r: number, t: number) => [X(m.cx) + r * Math.cos(t), Y(m.cy) + r * Math.sin(t)];
	// two standard deviations: a little longer than a bar
	const ends = $derived([from(-2 * m.sigma * CELL, m.theta), from(2 * m.sigma * CELL, m.theta)]);
	const RADIUS = 34;
	const arc = $derived(from(RADIUS, m.theta));

	const STEP: Record<string, [number, number]> = { ArrowLeft: [0, -1], ArrowRight: [0, 1], ArrowUp: [-1, 0], ArrowDown: [1, 0] };
	function toggle(i: number, j: number) {
		mask[i][j] = !mask[i][j];
		at = [i, j];
	}
	function key(e: KeyboardEvent, i: number, j: number) {
		if (e.ctrlKey || e.metaKey || e.altKey) return;
		if (e.key === ' ' || e.key === 'Enter') {
			e.preventDefault();
			if (!e.repeat) toggle(i, j);
		} else if (STEP[e.key]) {
			e.preventDefault();
			at = [Math.min(H - 1, Math.max(0, i + STEP[e.key][0])), Math.min(W - 1, Math.max(0, j + STEP[e.key][1]))];
			(cells?.children[at[0] * W + at[1]] as SVGElement | undefined)?.focus();
		}
	}
</script>

<div class="wd">
	<svg viewBox="0 0 {PAD + W * CELL + 1} {PAD + H * CELL + 1}" width={PAD + W * CELL + 1} height={PAD + H * CELL + 1} role="group" aria-label={config.labels.hint}>
		{#each mask[0] as _, j (j)}<text x={X(j)} y="15" text-anchor="middle" class="index">{j}</text>{/each}
		{#each mask as _, i (i)}<text x="11" y={Y(i) + 4} text-anchor="middle" class="index">{i}</text>{/each}
		<g bind:this={cells}>
			{#each mask as row, i (i)}
				{#each row as on, j (j)}
					<rect
						class={['cell', { on }]} x={PAD + j * CELL} y={PAD + i * CELL} width={CELL} height={CELL}
						role="checkbox" aria-checked={on} aria-label="x = {j}, y = {i}" tabindex={at[0] === i && at[1] === j ? 0 : -1}
						onclick={() => toggle(i, j)} onkeydown={(e) => key(e, i, j)}
					/>
				{/each}
			{/each}
		</g>
		<rect class="ring" x={PAD + at[1] * CELL + 2} y={PAD + at[0] * CELL + 2} width={CELL - 4} height={CELL - 4} />
		<clipPath id="{uid}-grid"><rect x={PAD} y={PAD} width={W * CELL} height={H * CELL} /></clipPath>
		<g class="over" clip-path="url(#{uid}-grid)">
			{#if axis}
				{#each ['halo', 'line'] as k (k)}
					<line class={k} x1={ends[0][0]} y1={ends[0][1]} x2={ends[1][0]} y2={ends[1][1]} stroke={COLOURS.blue} />
					<line class={[k, 'thin']} x1={X(m.cx)} y1={Y(m.cy)} x2={X(m.cx) + RADIUS + 10} y2={Y(m.cy)} stroke={COLOURS.purple} />
					<path class={[k, 'thin']} d="M {X(m.cx) + RADIUS} {Y(m.cy)} A {RADIUS} {RADIUS} 0 0 {m.theta > 0 ? 1 : 0} {arc[0]} {arc[1]}" fill="none" stroke={COLOURS.purple} />
				{/each}
			{/if}
			{#if m.n}<circle cx={X(m.cx)} cy={Y(m.cy)} r="6.5" fill={COLOURS.orange} stroke="#fff" stroke-width="2" />{/if}
		</g>
	</svg>
	<div class="numbers">
		<span class="two" style:color="#c2410c">{config.labels.centroid} = {m.n ? `(${fmt(m.cx)}, ${fmt(m.cy)})` : '–'}</span>
		<span>N = {m.n}</span>
		<span>μ<sub>20</sub> = {m.n ? fmt(m.mu20) : '–'}</span>
		<span>μ<sub>02</sub> = {m.n ? fmt(m.mu02) : '–'}</span>
		<span>μ<sub>11</sub> = {m.n ? fmt(m.mu11) : '–'}</span>
		<span class="two" style:color={COLOURS.purple}>θ = {axis ? `${fmt((m.theta * 180) / Math.PI)}°` : `– (${config.labels.none})`}</span>
		<button type="button" onclick={() => (mask = start())}>{config.labels.reset}</button>
	</div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	svg {
		touch-action: manipulation;
		user-select: none;
	}
	.index {
		font-size: 11px;
		fill: #6b7280;
	}
	.cell {
		fill: #2b3036;
		stroke: #6b7280;
		stroke-width: 0.6;
		cursor: pointer;
		outline: none;
	}
	.cell.on {
		fill: #fff;
	}
	/* drawn apart: the pixels after a pixel cover its own edge */
	.ring {
		display: none;
		fill: none;
		stroke: #f59e0b;
		stroke-width: 3;
		pointer-events: none;
	}
	g:has(:focus-visible) + .ring {
		display: inline;
	}
	.over {
		pointer-events: none;
	}
	.line {
		stroke-width: 3;
	}
	.line.thin {
		stroke-width: 1.8;
	}
	.halo {
		stroke: #fff;
		stroke-width: 6;
	}
	.halo.thin {
		stroke-width: 4;
	}
	.numbers {
		display: grid;
		grid-template-columns: repeat(3, 1fr);
		align-items: center;
		gap: 0.25rem 0.8rem;
		width: 100%;
		font-variant-numeric: tabular-nums;
		white-space: nowrap;
	}
	.two {
		grid-column: span 2;
	}
	button {
		justify-self: start;
	}
	sub {
		line-height: 0;
	}
</style>
