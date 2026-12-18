<!--
	A small binary image to try erosion, dilation, opening and closing on (shorts, F-012): click pixels
	on and off, pick an operation, and see what it takes away and what it adds. Pointing at a pixel lays
	the square over it.
	Config (from judge/draw.py Widget "morphology"):
	  mask    rows of "#" (white, 1) and "." (black, 0)
	  op      the operation shown first: start, erosion, dilation, opening or closing (default opening)
	  size    the side of the square, odd (default 3)
	  labels  { start, erosion, dilation, opening, closing, gone, new, hint, square, reset } in the page's language
-->
<script lang="ts">
	type Op = 'start' | 'erosion' | 'dilation' | 'opening' | 'closing';
	type Config = { mask: string[]; op?: Op; size?: number; labels: Record<Op | 'gone' | 'new' | 'hint' | 'square' | 'reset', string> };
	let { config }: { config: Config } = $props();

	const OPS: Op[] = ['start', 'erosion', 'dilation', 'opening', 'closing'];
	const CELL = 24;
	const start = () => config.mask.map((row) => [...row].map((c) => c === '#'));

	let mask = $state(start());
	// svelte-ignore state_referenced_locally
	let op = $state<Op>(config.op ?? 'opening');
	// svelte-ignore state_referenced_locally
	let size = $state(config.size ?? 3);
	let over = $state<[number, number] | null>(null);

	const H = $derived(mask.length);
	const W = $derived(mask[0].length);

	/** Every (or some) pixel of the square is on; places outside the image are ignored. */
	function pass(m: boolean[][], every: boolean, k: number): boolean[][] {
		const r = (k - 1) / 2;
		return m.map((row, i) =>
			row.map((_, j) => {
				for (let a = Math.max(0, i - r); a <= Math.min(m.length - 1, i + r); a++)
					for (let b = Math.max(0, j - r); b <= Math.min(row.length - 1, j + r); b++) if (m[a][b] !== every) return !every;
				return every;
			})
		);
	}
	const erode = (m: boolean[][]) => pass(m, true, size);
	const dilate = (m: boolean[][]) => pass(m, false, size);
	const result = $derived(
		op === 'erosion' ? erode(mask) : op === 'dilation' ? dilate(mask) : op === 'opening' ? dilate(erode(mask)) : op === 'closing' ? erode(dilate(mask)) : mask
	);
	const look = (i: number, j: number) => (mask[i][j] ? (result[i][j] ? 'on' : 'gone') : result[i][j] ? 'new' : 'off');
</script>

<div class="morph">
	<div class="ops" role="group">
		{#each OPS as o (o)}
			<button type="button" class={{ on: op === o }} aria-pressed={op === o} onclick={() => (op = o)}>{config.labels[o]}</button>
		{/each}
	</div>
	<svg viewBox="0 0 {W * CELL} {H * CELL}" width={W * CELL} height={H * CELL} role="group" aria-label={config.labels[op]} onpointerleave={() => (over = null)}>
		{#each mask as row, i (i)}
			{#each row as on, j (j)}
				<rect
					class="cell {look(i, j)}"
					x={j * CELL} y={i * CELL} width={CELL} height={CELL}
					role="checkbox" aria-checked={on} aria-label="{i}, {j}" tabindex="-1"
					onpointerenter={() => (over = [i, j])}
					onclick={() => (mask[i][j] = !mask[i][j])}
					onkeydown={(e) => e.key === ' ' && (e.preventDefault(), (mask[i][j] = !mask[i][j]))}
				/>
			{/each}
		{/each}
		{#if over && op !== 'start'}
			<rect class="square" x={(over[1] - (size - 1) / 2) * CELL} y={(over[0] - (size - 1) / 2) * CELL} width={size * CELL} height={size * CELL} />
		{/if}
	</svg>
	<div class="foot">
		<span><i class="key gone"></i>{config.labels.gone}</span>
		<span><i class="key new"></i>{config.labels.new}</span>
		<span>{config.labels.square}
			{#each [3, 5] as k (k)}<button type="button" class={['small', { on: size === k }]} aria-pressed={size === k} onclick={() => (size = k)}>{k}×{k}</button>{/each}
		</span>
		<button type="button" class="small" title={config.labels.reset} aria-label={config.labels.reset} onclick={() => (mask = start())}>↺</button>
	</div>
	<p class="muted hint">{config.labels.hint}</p>
</div>

<style>
	.morph {
		display: inline-grid;
		gap: 0.5rem;
		justify-items: center;
		max-width: 100%;
	}
	.ops,
	.foot {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		align-items: center;
		gap: 0.35rem 0.5rem;
		font-size: 0.85rem;
	}
	.foot {
		gap: 0.35rem 1rem;
	}
	button {
		background: #fff;
		color: var(--accent);
		border: 1px solid var(--border);
		border-radius: 5px;
		padding: 0.3rem 0.7rem;
		font-size: 0.85rem;
		font-weight: 600;
	}
	button.small {
		padding: 0.1rem 0.45rem;
		font-size: 0.8rem;
	}
	button.on {
		background: var(--accent);
		border-color: var(--accent);
		color: #fff;
	}
	svg {
		max-width: 100%;
		height: auto;
		border: 1px solid #1f2328;
		touch-action: manipulation;
	}
	.cell {
		stroke: #6b7280;
		stroke-width: 0.6;
		cursor: pointer;
		outline: none;
	}
	.cell.on {
		fill: #fff;
	}
	.cell.off {
		fill: #2b3036;
	}
	.cell.gone {
		fill: #f0a39c;
	}
	.cell.new {
		fill: #8fd3a5;
	}
	.square {
		fill: rgb(147 51 234 / 0.14);
		stroke: #9333ea;
		stroke-width: 2.4;
		pointer-events: none;
	}
	.key {
		display: inline-block;
		width: 0.8rem;
		height: 0.8rem;
		margin-right: 0.3rem;
		vertical-align: -0.1rem;
		border: 1px solid #6b7280;
	}
	.key.gone {
		background: #f0a39c;
	}
	.key.new {
		background: #8fd3a5;
	}
	.hint {
		margin: 0;
		font-size: 0.85rem;
	}
</style>
