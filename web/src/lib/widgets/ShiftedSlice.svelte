<!--
	One entry of a 3 × 3 kernel, and the slice of the padded image that it reads for every output pixel at
	once (concepts/shifted-slices.py).
	Config (judge/draw.py Widget "shifted-slice"): image (rows of whole numbers); at [dy, dx], the entry
	shown first, each -1, 0 or 1; labels { entry, pad, part, image, zero, hint }
-->
<script lang="ts">
	import { shiftedSlices } from './calc';
	import { fmt } from './plane';
	import './controls.css';

	type Pair = [number, number];
	type Config = { image: number[][]; at: Pair; labels: Record<'entry' | 'pad' | 'part' | 'image' | 'zero' | 'hint', string> };
	let { config }: { config: Config } = $props();
	const uid = $props.id();
	/** How far the kernel reaches from its centre, and so the width of the padding. */
	const R = 1;
	const CELL = 25;
	const EDGE = 5;
	const GAP = 26;
	const TOP = 20;
	const STEPS = [-1, 0, 1];
	const KEYS: Record<string, Pair> = { ArrowLeft: [0, -1], ArrowRight: [0, 1], ArrowUp: [-1, 0], ArrowDown: [1, 0] };

	// svelte-ignore state_referenced_locally
	let entry = $state.raw<Pair>(config.at);
	let kernel = $state<HTMLDivElement>();

	const [dy, dx] = $derived(entry);
	const H = $derived(config.image.length);
	const W = $derived(config.image[0].length);
	const labels = $derived(config.labels);
	const rows = $derived(shiftedSlices(H, dy));
	const cols = $derived(shiftedSlices(W, dx));
	const right = $derived(EDGE + (W + 2 * R) * CELL + GAP);
	/** The pixel at [i, j] of the image, null in the padding. */
	const pixel = (i: number, j: number) => config.image[i]?.[j] ?? null;

	function key(e: KeyboardEvent) {
		const d = KEYS[e.key];
		if (!d || e.ctrlKey || e.metaKey || e.altKey) return;
		e.preventDefault();
		const to = (v: number) => Math.max(-R, Math.min(R, v));
		entry = [to(dy + d[0]), to(dx + d[1])];
		kernel?.querySelector<HTMLElement>(`[data-entry="${entry.join()}"]`)?.focus();
	}
</script>

{#snippet cell(x: number, y: number, v: number | null)}
	<rect class={v === null ? 'zero' : 'pixel'} {x} {y} width={CELL} height={CELL} />
	<text x={x + CELL / 2} y={y + CELL / 2 + 4.5} text-anchor="middle">{v ?? 0}</text>
{/snippet}

<div class="wd">
	<div class="pick">
		<span id="{uid}-entry">{labels.entry}</span>
		<div class="kernel" bind:this={kernel} role="radiogroup" aria-labelledby="{uid}-entry">
			{#each STEPS as a (a)}
				{#each STEPS as b (b)}
					{@const on = a === dy && b === dx}
					<button type="button" role="radio" aria-checked={on} tabindex={on ? 0 : -1} class={{ on }} data-entry="{a},{b}" onclick={() => (entry = [a, b])} onkeydown={key}>{fmt(a)}, {fmt(b)}</button>
				{/each}
			{/each}
		</div>
	</div>
	<svg viewBox="0 0 {right + W * CELL + EDGE} {TOP + (H + 2 * R) * CELL + EDGE}" width={right + W * CELL + EDGE} height={TOP + (H + 2 * R) * CELL + EDGE} role="img" aria-label="{labels.pad}, {labels.part}">
		<text x={EDGE + (W / 2 + R) * CELL} y="14" text-anchor="middle" class="code">{labels.pad}</text>
		{#each { length: H + 2 * R }, i (i)}
			{#each { length: W + 2 * R }, j (j)}
				{@render cell(EDGE + j * CELL, TOP + i * CELL, pixel(i - R, j - R))}
			{/each}
		{/each}
		<rect class="slice" x={EDGE + (R + dx) * CELL} y={TOP + (R + dy) * CELL} width={W * CELL} height={H * CELL} />
		<text x={right + (W / 2) * CELL} y={TOP + R * CELL - 6} text-anchor="middle" class="code">{labels.part}</text>
		{#each { length: H }, i (i)}
			{#each { length: W }, j (j)}
				{@render cell(right + j * CELL, TOP + (R + i) * CELL, pixel(i + dy, j + dx))}
			{/each}
		{/each}
		<rect class="slice" x={right} y={TOP + R * CELL} width={W * CELL} height={H * CELL} />
	</svg>
	<div class="lines">
		<code>part = pad[{R + dy}:{R + dy + H}, {R + dx}:{R + dx + W}]</code>
		<code>part[{rows.out.join(':')}, {cols.out.join(':')}] = image[{rows.from.join(':')}, {cols.from.join(':')}]</code>
	</div>
	<div class="read">
		<span><i class="key pixel"></i>{labels.image}</span>
		<span><i class="key zero"></i>{labels.zero}</span>
	</div>
	<p class="hint">{labels.hint}</p>
</div>

<style>
	.pick {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 0.4rem 0.9rem;
	}
	.kernel {
		display: grid;
		grid-template-columns: repeat(3, 3.4rem);
		gap: 2px;
	}
	.kernel button {
		padding: 0.2rem 0;
		font-weight: 500;
		font-variant-numeric: tabular-nums;
	}
	.pixel {
		fill: #dbe7fd;
		background: #dbe7fd;
		stroke: #fff;
	}
	.zero {
		fill: #fde0cc;
		background: #fde0cc;
		stroke: #fff;
	}
	.slice {
		fill: none;
		stroke: #9333ea;
		stroke-width: 2.6;
	}
	.lines {
		display: grid;
		gap: 0.2rem;
		justify-items: center;
	}
	.lines code {
		font-size: 0.8rem;
		white-space: nowrap;
	}
	.key {
		display: inline-block;
		width: 0.8rem;
		height: 0.8rem;
		margin-right: 0.3rem;
		vertical-align: -0.1rem;
	}
</style>
