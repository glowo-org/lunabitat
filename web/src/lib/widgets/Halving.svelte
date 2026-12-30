<!--
	A row of fine stripes, and what is left of it after one, two or three halvings, without a blur and with
	one, all drawn equally wide so that the stripes can be compared.
	Config (judge/draw.py Widget "halving"): columns; reflect to blur the displayed row with reflect padding; width, the stripes to start with, and
	widths [smallest, largest]; times, the halvings to start with (1 to 3); labels { image, bare, blurred, columns,
	width, times, pixel, stripe, hint }: {n} in `columns` is their number, in `pixel` how many columns a small
	pixel spans; {n} in `stripe` is how many small pixels a stripe is wide
-->
<script lang="ts">
	import { halve, stripes } from './calc';
	import './controls.css';
	import { COLOURS, fmt } from './plane';

	type Words = 'image' | 'bare' | 'blurred' | 'columns' | 'width' | 'times' | 'pixel' | 'stripe' | 'hint';
	type Config = { columns: number; reflect?: boolean; width: number; widths: [number, number]; times: number; labels: Record<Exclude<Words, 'stripe'>, string> & { stripe?: string } };
	let { config }: { config: Config } = $props();
	const uid = $props.id();
	const CELL = 4; // a column of the image, a whole number of pixels: the drawing must not alias itself
	const PAD = 5;
	const HIGH = 38;
	const ASIDE = 32; // columns worked out beyond both ends, so that no border shows in the blurred row

	// svelte-ignore state_referenced_locally
	let width = $state(config.width);
	// svelte-ignore state_referenced_locally
	let times = $state(config.times);

	const labels = $derived(config.labels);
	const W = $derived(config.columns * CELL);
	const step = $derived(2 ** times);
	const image = $derived(stripes(width, 0, config.columns));
	const extended = $derived(config.reflect ? image : stripes(width, -ASIDE, config.columns + ASIDE));
	const small = (blur: boolean) => {
		const reduced = halve(extended, times, blur);
		return config.reflect ? reduced : reduced.slice(ASIDE / step, (ASIDE + config.columns) / step);
	};
	const strips = $derived([
		{ name: labels.image, y: 20, row: image },
		{ name: labels.bare, y: 94, row: small(false) },
		{ name: labels.blurred, y: 156, row: small(true) }
	]);
	const gray = (v: number) => `rgb(${Array(3).fill(Math.round(v * 255)).join(' ')})`;
	const say = (text: string, n: number) => text.replace('{n}', fmt(n));
</script>

<div class="wd">
	<svg viewBox="0 0 {W + 2 * PAD} 199" width={W + 2 * PAD} height="199" role="img" aria-label="{labels.image}, {labels.bare}, {labels.blurred}">
		{#each strips as { name, y, row } (name)}
			{@const cell = W / row.length}
			<text x={PAD} y={y - 6}>{name}</text>
			<text x={PAD + W} y={y - 6} text-anchor="end" class="count">{say(labels.columns, row.length)}</text>
			<!-- each pixel reaches to the end, under those after it: no seams -->
			{#each row as v, x (x)}<rect x={PAD + x * cell} {y} width={W - x * cell} height={HIGH} fill={gray(v)} />{/each}
			<rect x={PAD} {y} width={W} height={HIGH} fill="none" stroke="#6b7280" />
		{/each}
		{#each { length: Math.ceil(config.columns / step) }, x (x)}<circle cx={PAD + (x * step + 0.5) * CELL} cy="64" r="2" fill={COLOURS.orange} />{/each}
	</svg>
	<div class="sliders">
		<label for="{uid}-width">{labels.width}</label>
		<input id="{uid}-width" type="range" min={config.widths[0]} max={config.widths[1]} step="1" bind:value={width} />
		<output>{width}</output>
	</div>
	<div class="row" role="group" aria-labelledby="{uid}-times">
		<span id="{uid}-times">{labels.times}</span>
		{#each [1, 2, 3] as t (t)}<button type="button" class={{ on: times === t }} aria-pressed={times === t} onclick={() => (times = t)}>{t}</button>{/each}
	</div>
	<div class="read">
		<span>{say(labels.pixel, step)}</span>
		{#if labels.stripe}<span>{say(labels.stripe, width / step)}</span>{/if}
	</div>
	<p class="hint">{labels.hint}</p>
</div>

<style>
	.count {
		fill: #6b7280;
	}
	.sliders {
		grid-template-columns: auto minmax(6rem, 16rem) 1.5rem;
	}
	.row {
		align-items: center;
	}
</style>
