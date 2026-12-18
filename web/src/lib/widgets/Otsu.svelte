<!--
	A small histogram and the threshold that splits it: the score of every threshold above, the two classes below.
	Config (judge/draw.py Widget "otsu"): counts per gray level; t to start from;
	labels { class0, class1, score, best, jump, hint }
-->
<script lang="ts">
	import { split } from './calc';
	import './controls.css';
	import { fmt } from './plane';

	type Config = { counts: number[]; t: number; labels: Record<'class0' | 'class1' | 'score' | 'best' | 'jump' | 'hint', string> };
	let { config }: { config: Config } = $props();
	// svelte-ignore state_referenced_locally
	let t = $state(config.t);
	const n = $derived(config.counts.length);
	const W = 420;
	const bar = $derived((W - 20) / n);
	const top = $derived(Math.max(...config.counts));
	const scores = $derived(config.counts.map((_, i) => split(config.counts, i).score));
	const best = $derived(Math.max(...scores));
	const now = $derived(split(config.counts, t));
	const X = (v: number) => 10 + v * bar;
	const Y = (s: number) => 84 - (s / best) * 56;
</script>

<div class="wd">
	<svg viewBox="0 0 {W} 226" width={W} height="226" role="img" aria-label="t = {t}">
		<polyline points={scores.map((s, i) => `${X(i + 1)},${Y(s)}`).join(' ')} fill="none" stroke="#16a34a" stroke-width="2" />
		<circle cx={X(t + 1)} cy={Y(now.score)} r="5" fill="#16a34a" />
		<text x="12" y="16" style:fill="#15803d">{config.labels.score}</text>
		{#each config.counts as c, v (v)}
			<text x={X(v + 0.5)} y="218" text-anchor="middle" class="level">{v}</text>
			<rect x={X(v) + 1} y={192 - (c / top) * 92} width={bar - 2} height={(c / top) * 92} fill={v <= t ? '#1f2937' : '#9ca3af'} />
		{/each}
		<line x1="10" y1="192" x2={W - 10} y2="192" stroke="#6b7280" />
		<line x1={X(t + 1)} y1={Y(now.score)} x2={X(t + 1)} y2="198" stroke="#ea580c" stroke-width="2" />
		{#each [now.m0, now.m1] as m, i (i)}
			{#if Number.isFinite(m)}<path d="M {X(m + 0.5)} 194 l -5 9 h 10 z" fill={i ? '#9ca3af' : '#1f2937'} />{/if}
		{/each}
	</svg>
	<div class="sliders">
		<b>t</b>
		<input type="range" min="0" max={n - 1} step="1" bind:value={t} aria-label="t" />
		<output>{t}</output>
	</div>
	<div class="read">
		<span>{config.labels.class0}: ω₀ = {fmt(now.w0)}{#if now.w0}, μ₀ = {fmt(now.m0)}{/if}</span>
		<span>{config.labels.class1}: ω₁ = {fmt(now.w1)}{#if now.w1}, μ₁ = {fmt(now.m1)}{/if}</span>
		<span>ω₀·ω₁·(μ₀ − μ₁)² = <b>{fmt(now.score)}</b>{now.score > best - 1e-9 ? ` ← ${config.labels.best}` : ''}</span>
	</div>
	<div class="row"><button type="button" onclick={() => (t = scores.indexOf(best))}>{config.labels.jump}</button></div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.level {
		font-size: 11px;
		fill: #6b7280;
	}
</style>
