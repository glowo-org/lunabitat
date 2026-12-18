<!--
	A normalised 1D Gaussian kernel for the sigma one sets: bars for the taps, cut at r = ceil(3 sigma).
	Config (judge/draw.py Widget "gaussian"): sigma to start from; labels { radius, taps, centre, hint }
-->
<script lang="ts">
	import { gaussian } from './calc';
	import './controls.css';
	import { fmt } from './plane';

	type Config = { sigma: number; labels: Record<'radius' | 'taps' | 'centre' | 'hint', string> };
	let { config }: { config: Config } = $props();
	// svelte-ignore state_referenced_locally
	let sigma = $state(config.sigma);
	const W = 420;
	const H = 190;
	const BASE = 162;
	const STEP = 15;
	const X = (d: number) => W / 2 + d * STEP;
	const k = $derived(gaussian(sigma));
	const high = (w: number) => w * 260;
	const marks = $derived([1, 2, 3].flatMap((n) => [-n * sigma, n * sigma].map((d) => ({ n, d }))));
</script>

<div class="wd">
	<svg viewBox="0 0 {W} {H}" width={W} height={H} role="img" aria-label="sigma {fmt(sigma)}">
		{#each marks as m (m.d)}
			<line x1={X(m.d)} y1="24" x2={X(m.d)} y2={BASE} stroke="#ea580c" stroke-opacity="0.5" stroke-dasharray="3 3" />
			<text x={X(m.d)} y="17" text-anchor="middle" class="mark">{#if m.n === 3 || sigma >= 1.5}{m.d < 0 ? '−' : ''}{m.n > 1 ? m.n : ''}σ{/if}</text>
		{/each}
		{#each k.taps as w, i (i - k.r)}
			{@const d = i - k.r}
			<rect x={X(d) - 5.5} y={BASE - Math.max(high(w), 0.8)} width="11" height={Math.max(high(w), 0.8)} fill={d === 0 ? '#1d4ed8' : '#93b4f5'} />
		{/each}
		<line x1="10" y1={BASE} x2={W - 10} y2={BASE} stroke="#6b7280" />
		{#each [-k.r, 0, k.r] as d (d)}<text x={X(d)} y={BASE + 18} text-anchor="middle">{fmt(d)}</text>{/each}
	</svg>
	<div class="sliders">
		<b>σ</b>
		<input type="range" min="0.8" max="4" step="0.1" bind:value={sigma} aria-label="σ" />
		<output>{fmt(sigma)}</output>
	</div>
	<div class="read">
		<span>{config.labels.radius} r = ⌈3σ⌉ = <b>{k.r}</b></span>
		<span>{config.labels.taps}: 2r + 1 = <b>{2 * k.r + 1}</b></span>
		<span>{config.labels.centre}: <b>{fmt(k.taps[k.r])}</b></span>
	</div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.mark {
		font-size: 11px;
		fill: #b45309;
	}
</style>
