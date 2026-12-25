<!--
	A few colours, two conditions on their channels, and the mask they give: what passes when one condition is
	off, or its threshold moves.
	Config (judge/draw.py Widget "color-rule"): pixels [{ rgb, name }]; bright and red, the two thresholds to
	start from; labels { mask, empty, reset, hint }
-->
<script lang="ts">
	import { redness } from './calc';
	import './controls.css';
	import { fmt } from './plane';

	type Config = { pixels: { rgb: number[]; name: string }[]; bright: number; red: number; labels: Record<'mask' | 'empty' | 'reset' | 'hint', string> };
	let { config }: { config: Config } = $props();
	const start = () => [
		{ name: 'R', on: true, t: config.bright },
		{ name: 'R − max(G, B)', on: true, t: config.red }
	];
	let rules = $state(start());

	const LEFT = 98;
	const COL = 42;
	const ROW = 21;
	const TOP = 42; // under the colours
	const W = $derived(LEFT + config.pixels.length * COL + 4);
	const pixels = $derived(
		config.pixels.map(({ rgb, name }) => {
			const values = [rgb[0], redness(rgb)];
			const passes = rules.map((r, k) => values[k] > r.t);
			return { rgb, name, values, passes, kept: rules.every((r, k) => !r.on || passes[k]) };
		})
	);
	const kept = $derived(pixels.filter((p) => p.kept).map((p) => p.name).join(', ') || config.labels.empty);
	const css = (rgb: number[]) => `rgb(${rgb.map((v) => Math.round(v * 255)).join(' ')})`;
	/** How a number that rule `k` tests is written: it passes, it fails, or the rule is off. */
	const look = (k: number, passes: boolean) => (rules[k].on ? (passes ? 'pass' : 'fail') : '');
</script>

<div class="wd">
	<svg viewBox="0 0 {W} 184" width={W} height="184" role="img" aria-label="{config.labels.mask}: {kept}">
		{#each ['R', 'G', 'B', rules[1].name] as name, k (name)}
			<text x={LEFT - 8} y={TOP + (k + 0.5) * ROW + 5 + (k === 3 ? 4 : 0)} text-anchor="end">{name}</text>
		{/each}
		<line x1="6" y1={TOP + 3 * ROW + 3} x2={W - 6} y2={TOP + 3 * ROW + 3} stroke="#d1d5db" />
		<text x={LEFT - 8} y="162" text-anchor="end">{config.labels.mask}</text>
		{#each pixels as p, i (p.name)}
			{@const x = LEFT + i * COL}
			<rect {x} y="6" width={COL - 4} height="32" fill={css(p.rgb)} stroke="#9aa1ab" />
			{#each p.rgb as v, k (k)}
				<text x={x + (COL - 4) / 2} y={TOP + (k + 0.5) * ROW + 5} text-anchor="middle" class={k === 0 ? look(0, p.passes[0]) : ''}>{fmt(v)}</text>
			{/each}
			<text x={x + (COL - 4) / 2} y={TOP + 3.5 * ROW + 9} text-anchor="middle" class={look(1, p.passes[1])}>{fmt(p.values[1])}</text>
			<rect {x} y="142" width={COL - 4} height="32" fill={p.kept ? '#fff' : '#2b3036'} stroke="#6b7280" />
		{/each}
	</svg>
	<div class="sliders">
		{#each rules as r (r.name)}
			<label class={{ off: !r.on }}><input type="checkbox" bind:checked={r.on} /> {r.name} &gt;</label>
			<!-- moving the threshold of a condition that is off switches it on -->
			<input type="range" class={{ off: !r.on }} min="0" max="1" step="0.05" bind:value={r.t} oninput={() => (r.on = true)} aria-label="{r.name} >" />
			<output class={{ off: !r.on }}>{fmt(r.t)}</output>
		{/each}
	</div>
	<div class="row"><button type="button" onclick={() => (rules = start())}>{config.labels.reset}</button></div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.pass {
		font-weight: 700;
		fill: #15803d;
	}
	.fail {
		fill: #c2410c;
	}
	.sliders {
		grid-template-columns: auto minmax(4rem, 16rem) 2.2rem;
	}
	label {
		justify-self: start;
		white-space: nowrap;
	}
	.sliders input[type='checkbox'] {
		width: auto;
		margin: 0 0.2rem 0 0;
		vertical-align: -0.1rem;
	}
	.off {
		opacity: 0.45;
	}
</style>
