<!--
	A window on a small image, summed from four corners of the integral image: drag over the pixels.
	Config (judge/draw.py Widget "integral-image"): image (rows of whole numbers); window [y0, x0, y1, x1];
	labels { window, once, twice, hint }
-->
<script lang="ts">
	import { table } from './calc';
	import './controls.css';

	type Config = { image: number[][]; window: number[]; labels: Record<'window' | 'once' | 'twice' | 'hint', string> };
	let { config }: { config: Config } = $props();
	const CELL = 32;
	const PAD = 16;
	const H = $derived(config.image.length);
	const W = $derived(config.image[0].length);
	const S = $derived(table(config.image));
	// svelte-ignore state_referenced_locally
	let box = $state([...config.window]);
	let from = $state<[number, number] | null>(null);
	let svg = $state<SVGSVGElement>();

	const [y0, x0, y1, x1] = $derived(box);
	const corners = $derived([
		{ y: y1, x: x1, sign: '+', value: S[y1][x1] },
		{ y: y0, x: x1, sign: '−', value: S[y0][x1] },
		{ y: y1, x: x0, sign: '−', value: S[y1][x0] },
		{ y: y0, x: x0, sign: '+', value: S[y0][x0] }
	]);
	const sum = $derived(S[y1][x1] - S[y0][x1] - S[y1][x0] + S[y0][x0]);
	const kind = (i: number, j: number) => (i < y1 && j < x1 ? (i < y0 ? (j < x0 ? 'twice' : 'once') : j < x0 ? 'once' : 'in') : 'out');

	function cell(e: PointerEvent): [number, number] {
		const r = svg!.getBoundingClientRect();
		const scale = (W * CELL + 2 * PAD) / r.width;
		const at = (v: number, n: number) => Math.min(n - 1, Math.max(0, Math.floor((v * scale - PAD) / CELL)));
		return [at(e.clientY - r.top, H), at(e.clientX - r.left, W)];
	}
	function select(e: PointerEvent) {
		if (!from) return;
		const [i, j] = cell(e);
		box = [Math.min(i, from[0]), Math.min(j, from[1]), Math.max(i, from[0]) + 1, Math.max(j, from[1]) + 1];
	}
</script>

<div class="wd">
	<svg
		bind:this={svg} viewBox="0 0 {W * CELL + 2 * PAD} {H * CELL + 2 * PAD}" width={W * CELL + 2 * PAD} height={H * CELL + 2 * PAD}
		role="application" aria-label={config.labels.hint}
		onpointerdown={(e) => { from = cell(e); svg?.setPointerCapture(e.pointerId); select(e); }}
		onpointermove={select} onpointerup={() => (from = null)} onpointercancel={() => (from = null)}
	>
		{#each config.image as row, i (i)}
			{#each row as v, j (j)}
				<rect x={PAD + j * CELL} y={PAD + i * CELL} width={CELL} height={CELL} class={kind(i, j)} stroke="#d1d5db" />
				<text x={PAD + (j + 0.5) * CELL} y={PAD + (i + 0.5) * CELL + 4.5} text-anchor="middle">{v}</text>
			{/each}
		{/each}
		<rect x={PAD + x0 * CELL} y={PAD + y0 * CELL} width={(x1 - x0) * CELL} height={(y1 - y0) * CELL} fill="none" stroke="#15803d" stroke-width="2.6" />
		{#each corners as c, k (k)}
			<circle cx={PAD + c.x * CELL} cy={PAD + c.y * CELL} r="9" fill={c.sign === '+' ? '#15803d' : '#c2410c'} />
			<text x={PAD + c.x * CELL} y={PAD + c.y * CELL + 5} text-anchor="middle" class="sign">{c.sign}</text>
		{/each}
	</svg>
	<div class="read">
		<span>
			{#each corners as c, k (k)}{k || c.sign === '−' ? ` ${c.sign} ` : ''}S[{c.y}, {c.x}]{/each}
		</span>
		<span>= {corners[0].value} − {corners[1].value} − {corners[2].value} + {corners[3].value} = <b style:color="#15803d">{sum}</b></span>
	</div>
	<div class="read">
		<span><i class="key in"></i>{config.labels.window}</span>
		<span><i class="key once"></i>{config.labels.once}</span>
		<span><i class="key twice"></i>{config.labels.twice}</span>
	</div>
	<p class="hint">{config.labels.hint}</p>
</div>

<style>
	svg {
		touch-action: none;
		cursor: crosshair;
		user-select: none;
	}
	.out {
		fill: #fff;
	}
	.in {
		fill: #d3f0dc;
	}
	.once {
		fill: #fde4c8;
	}
	.twice {
		fill: #f7b98a;
	}
	.sign {
		font-weight: 700;
		fill: #fff;
		pointer-events: none;
	}
	.key {
		display: inline-block;
		width: 0.8rem;
		height: 0.8rem;
		margin-right: 0.3rem;
		vertical-align: -0.1rem;
		border: 1px solid #9ca3af;
	}
	.key.in {
		background: #d3f0dc;
	}
	.key.once {
		background: #fde4c8;
	}
	.key.twice {
		background: #f7b98a;
	}
</style>
