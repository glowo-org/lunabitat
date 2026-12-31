<!--
	A row of pixels resized by nearest neighbour: where each output centre is read on the input row.
	Config (judge/draw.py Widget "resize"): n_in, n_out to start from; align centres | plain | corners;
	choose  the conventions to offer (default all three); edge true: write the places measured from the
	        edge of the row, where pixel i covers i to i + 1 (default: as indices, pixel 0 at 0); labels { in, out, centres, plain, corners, hint }
-->
<script lang="ts">
	import { nearest, source, type Align } from './calc';
	import './controls.css';
	import { fmt } from './plane';

	type Config = { n_in: number; n_out: number; min?: number; align?: Align; choose?: Align[]; edge?: boolean; labels: Record<'in' | 'out' | Align | 'hint', string> };
	let { config }: { config: Config } = $props();
	// svelte-ignore state_referenced_locally
	let nIn = $state(config.n_in);
	// svelte-ignore state_referenced_locally
	let nOut = $state(config.n_out);
	// svelte-ignore state_referenced_locally
	let align = $state<Align>(config.align ?? 'centres');
	const choose = $derived<Align[]>(config.choose ?? ['centres', 'plain', 'corners']);
	const W = 420;
	const L = 12;
	const span = W - 2 * L;
	const tint = (j: number) => `hsl(${Math.round((j * 360) / nIn)} 62% 74%)`;
	const reads = $derived(Array.from({ length: nOut }, (_, i) => source(i, nIn, nOut, align)));
	const positions = $derived(reads.map((x) => config.edge ? x + 0.5 : x));
	const rounded = $derived(positions.some((x) => Math.abs(x * 100 - Math.round(x * 100)) > 1e-9));
	// i · n_in / n_out can read past the end of the row: both rows shrink until the last dot is in the picture
	const a = $derived(Math.min(span / nIn, (W - L - 6) / (Math.max(...reads) + 0.5)));
	const b = $derived((a * nIn) / nOut);
	/** An input index as a place on the row: pixel 0 has its centre half a pixel from the edge. */
	const X = (x: number) => L + (x + 0.5) * a;
</script>

<div class="wd">
	<svg viewBox="0 0 {W} 172" width={W} height="172" role="img" aria-label="{nIn} → {nOut}">
		<text x={L} y="15">{config.labels.in}</text>
		{#each Array(nIn) as _, j (j)}
			<rect x={L + j * a} y="22" width={a} height="40" fill={tint(j)} stroke="#6b7280" />
			<text x={L + (j + 0.5) * a} y="36" text-anchor="middle" class="num">{j}</text>
		{/each}
		{#each reads as x, i (i)}
			<line x1={L + (i + 0.5) * b} y1="112" x2={X(x)} y2="51" stroke="#1f2328" stroke-opacity="0.55" />
			<circle cx={X(x)} cy="51" r="4" fill="#1f2328" />
			<rect x={L + i * b} y="112" width={b} height="36" fill={tint(nearest(x, nIn))} stroke="#6b7280" />
			<text x={L + (i + 0.5) * b} y="135" text-anchor="middle" class="num">{i}</text>
		{/each}
		<text x={L} y="165">{config.labels.out}</text>
	</svg>
	<div class="sliders">
		<span>{config.labels.in}</span>
		<input type="range" min={config.min ?? 2} max="12" step="1" bind:value={nIn} aria-label={config.labels.in} />
		<output>{nIn}</output>
		<span>{config.labels.out}</span>
		<input type="range" min={config.min ?? 2} max="12" step="1" bind:value={nOut} aria-label={config.labels.out} />
		<output>{nOut}</output>
	</div>
	{#if choose.length > 1}
		<div class="row">
			{#each choose as c (c)}<button type="button" class={{ on: align === c }} aria-pressed={align === c} onclick={() => (align = c)}>{config.labels[c]}</button>{/each}
		</div>
	{/if}
	<div class="read"><span>{#if config.edge}(i + 0.5) · n<sub>in</sub> / n<sub>out</sub>{:else}x<sub>in</sub>{/if} {rounded ? '≈' : '='} {positions.map(fmt).join(', ')}</span></div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.num {
		font-size: 11px;
	}
	.read {
		text-align: center;
	}
	sub {
		line-height: 0;
	}
</style>
