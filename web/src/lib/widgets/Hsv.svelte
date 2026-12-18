<!--
	A colour and its place on the hue circle: the angle is the hue, the distance from the centre the saturation.
	Config (judge/draw.py Widget "hsv"): rgb to start from; labels { h, s, v, shade, white, reset, none, hint }
-->
<script lang="ts">
	import { hsv } from './calc';
	import './controls.css';
	import { fmt } from './plane';

	type Config = { rgb: number[]; labels: Record<'h' | 's' | 'v' | 'shade' | 'white' | 'reset' | 'none' | 'hint', string> };
	let { config }: { config: Config } = $props();
	// svelte-ignore state_referenced_locally
	let rgb = $state([...config.rgb]);

	const R = 92;
	const C = 110;
	const now = $derived(hsv(rgb));
	const at = (h: number, r: number) => [C + r * Math.cos((h * Math.PI) / 180), C - r * Math.sin((h * Math.PI) / 180)];
	const dot = $derived(at(now.h, now.s * R));
	const css = $derived(`rgb(${rgb.map((x) => Math.round(x * 255)).join(' ')})`);
	// not rounded and never cut off at 1: either would move the hue
	const change = (f: (x: number) => number) => (rgb = rgb.map((x) => Math.min(1, f(x))));
	// Off when a step would cut a channel at 1, or leave next to nothing to see. Not `disabled`: that drops
	// the focus, and the next key would go to the page around the widget.
	const dark = $derived(now.v < 0.1);
	const full = $derived(now.v > 0.9 + 1e-9);
	const NAMES = [['R', '#dc2626'], ['G', '#16a34a'], ['B', '#2563eb']];
	const TICKS = [0, 60, 120, 180, 240, 300];
</script>

<div class="wd">
	<svg viewBox="0 0 330 220" width="330" height="220" role="img" aria-label="H {Math.round(now.h)}, S {fmt(now.s)}, V {fmt(now.v)}">
		{#each Array(120) as _, i (i)}
			{@const a = at(i * 3, R)}
			{@const b = at(i * 3 + 3.4, R)}
			<path d="M {a[0]} {a[1]} A {R} {R} 0 0 0 {b[0]} {b[1]}" stroke="hsl({i * 3} 100% 50%)" stroke-width="11" fill="none" />
		{/each}
		{#each TICKS as t (t)}
			{@const p = at(t, R - 19)}
			<text x={p[0]} y={p[1] + 4} text-anchor="middle" class="tick">{t}</text>
		{/each}
		<line x1={C} y1={C} x2={dot[0]} y2={dot[1]} stroke="#1f2328" stroke-width="1.5" />
		<circle cx={C} cy={C} r="2.5" fill="#1f2328" />
		<circle cx={dot[0]} cy={dot[1]} r="7" fill={css} stroke="#1f2328" stroke-width="1.6" />
		<rect x="232" y="22" width="80" height="80" rx="6" fill={css} stroke="#9aa1ab" />
		<text x="232" y="130"><tspan font-weight="700">H</tspan> {now.s ? `${Math.round(now.h)}°` : config.labels.none}</text>
		<text x="232" y="152"><tspan font-weight="700">S</tspan> {fmt(now.s)}</text>
		<text x="232" y="174"><tspan font-weight="700">V</tspan> {fmt(now.v)}</text>
	</svg>
	<div class="sliders">
		{#each NAMES as [n, colour], i (n)}
			<b style:color={colour}>{n}</b>
			<input type="range" min="0" max="1" step="0.05" bind:value={rgb[i]} aria-label={n} />
			<output>{fmt(rgb[i])}</output>
		{/each}
	</div>
	<div class="row">
		<button type="button" aria-disabled={dark} onclick={() => dark || change((x) => x / 2)}>{config.labels.shade}</button>
		<button type="button" aria-disabled={full} onclick={() => full || change((x) => x + 0.1)}>{config.labels.white}</button>
		<button type="button" onclick={() => (rgb = [...config.rgb])}>{config.labels.reset}</button>
	</div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	.tick {
		font-size: 11px;
		fill: #6b7280;
	}
</style>
