<script lang="ts">
	// An answer given on a figure (D-031): the problem's own drawing with things to put in their place, by mouse,
	// finger or arrow keys. In a form it keeps the values in hidden inputs, empty until a handle has been moved;
	// with `right` it only shows what was sent and which of it was right.
	import { tick } from 'svelte';
	import { dragged, grip, inputs, nudged, origin, readPlaces, rule, said, spot, type Place, type Spot } from '$lib/place';
	import type { Handles } from '$lib/types';
	import { head, hold, shaftEnd } from '$lib/widgets/plane';

	let {
		handles: h,
		field,
		value,
		right
	}: {
		handles: Handles;
		/** The name of the field, for the form's inputs. */
		field: string;
		/** What an input of the form holds: the draft, or what was sent. */
		value: (input: string) => string | undefined;
		/** Which handles were right, once judged; null shows the answer without a verdict. Left out in a form. */
		right?: boolean[] | null;
	} = $props();

	const fixed = $derived(right !== undefined);
	// Starts from what the form holds, and is changed here from then on.
	let places = $derived<Place[]>(readPlaces(h, field, value));
	let dragging = $state<number | null>(null);
	let root: HTMLElement | undefined = $state();
	let over: SVGSVGElement | undefined = $state();

	const placed = $derived(places.filter(Boolean).length);
	const path = $derived(h.join ? h.items.map((_, k) => spot(h, k, places[k]).join(',')).join(' ') : '');

	async function put(k: number, to: Place) {
		if (!to) return;
		places = places.map((p, i) => (i === k ? to : p));
		await tick(); // the inputs hold it now: the form keeps its draft on `input`
		root?.dispatchEvent(new Event('input', { bubbles: true }));
	}

	function at(e: PointerEvent): Spot {
		const r = over!.getBoundingClientRect();
		return [((e.clientX - r.left) / r.width) * h.width, ((e.clientY - r.top) / r.height) * h.height];
	}

	function move(e: PointerEvent) {
		if (dragging !== null) put(dragging, dragged(h, dragging, at(e), places[dragging]));
	}

	function key(k: number, e: KeyboardEvent) {
		const to = nudged(h, k, e.key, e.shiftKey, places[k]);
		if (!to) return;
		e.preventDefault();
		put(k, to);
	}

	async function again() {
		places = h.items.map(() => null);
		await tick();
		root?.dispatchEvent(new Event('input', { bubbles: true }));
	}

	const nameOf = (k: number) => h.items[k].name || String(k + 1);
	/** A name stands beyond the handle, on the side its line does not come from; beside an upright rule. */
	function beside(k: number): Spot {
		const [X, Y] = spot(h, k, places[k]);
		const far = right && h.items[k].name ? 29 : 19; // a name with its mark is wider, and there is a ring around the point
		if (h.rule && h.kind === 'x' && places[k]) return [X + (X > h.width - 2 * far ? -far : far), Y];
		const from = h.kind === 'arrow' ? spotOf(h.items[k].at) : origin(h, k, places);
		const d = from ? [X - from[0], Y - from[1]] : [0, -1];
		const len = Math.hypot(d[0], d[1]);
		const [ux, uy] = len < 6 ? [0, -1] : [d[0] / len, d[1] / len];
		const out = 19 + (far - 19) * Math.abs(ux); // further out to the side, where the words are wide
		return [Math.min(Math.max(X + ux * out, 8), h.width - 8), Math.min(Math.max(Y + uy * out, 9), h.height - 9)];
	}
	/** The line to a handle is there once both its ends are: one that still waits is not a step anybody took. */
	const leg = (k: number) => {
		const from = h.items[k].from;
		return Boolean(places[k] && (typeof from !== 'number' || places[from]));
	};
	const spotOf = ([x, y]: Spot): Spot => [h.map[0] + h.map[1] * x, h.map[2] + h.map[3] * y];
	const verdict = (k: number) => (right ? (right[k] ? 'right' : 'wrong') : null);
</script>

<div class="place" bind:this={root}>
	<div class="figure" style:max-width="{h.width}px" style:aspect-ratio="{h.width} / {h.height}">
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- drawn by the judge from the problem's own files -->
		{@html h.svg}
		<svg
			bind:this={over}
			viewBox="0 0 {h.width} {h.height}"
			role="group"
			aria-label="Things to place on the figure"
			onpointermove={move}
			onpointerup={() => (dragging = null)}
			onpointercancel={() => (dragging = null)}
		>
			{#if h.join}<polyline points={path} class="joined" class:waiting={!fixed && placed < h.items.length} />{/if}
			{#each h.items as item, k (k)}
				{@const S = spot(h, k, places[k])}
				{@const from = origin(h, k, places)}
				{@const across = rule(h, k, places[k])}
				{#if across}<line x1={across[0]} y1={across[1]} x2={across[2]} y2={across[3]} stroke={item.color} stroke-width="2.2" />{/if}
				{#if from && leg(k)}<line x1={from[0]} y1={from[1]} x2={S[0]} y2={S[1]} stroke={item.color} class="line" />{/if}
				{#if h.kind === 'arrow'}
					{@const O = spotOf(item.at)}
					{@const E = shaftEnd(O, S)}
					<g class:waiting={!places[k]}>
						<line x1={O[0]} y1={O[1]} x2={E[0]} y2={E[1]} stroke={item.color} stroke-width="2.6" />
						<polygon points={head(O, S)} fill={item.color} />
					</g>
				{:else}
					<circle cx={S[0]} cy={S[1]} r="5" stroke={item.color} stroke-width="2.2" fill={places[k] ? item.color : '#fff'} />
				{/if}
			{/each}
			<!-- names and marks over every line, and the parts to take hold of on top of all -->
			{#each h.items as item, k (k)}
				{@const S = spot(h, k, places[k])}
				{@const N = beside(k)}
				{#if verdict(k)}<circle cx={S[0]} cy={S[1]} r="10" fill="none" stroke-width="2.4" class={verdict(k)} />{/if}
				{#if item.name || verdict(k)}
					<text x={N[0]} y={N[1]} fill={item.color}>
						{item.name}{#if verdict(k)}<tspan class="mark {verdict(k)}" dx={item.name ? 3 : 0}>{right![k] ? '✓' : '✗'}</tspan>{/if}
					</text>
				{/if}
			{/each}
			{#if !fixed}
				{#each h.items as item, k (k)}
					{@const S = spot(h, k, places[k])}
					<circle
						cx={S[0]}
						cy={S[1]}
						r="15"
						fill={item.color}
						fill-opacity={dragging === k ? 0.3 : 0.12}
						class="handle"
						role="slider"
						tabindex="0"
						aria-label={nameOf(k)}
						aria-valuenow={places[k]?.[0] ?? 0}
						aria-valuetext={said(h, places[k])}
						onpointerdown={(e) => {
							dragging = k;
							(e.currentTarget as Element).setPointerCapture(e.pointerId);
						}}
						onkeydown={(e) => key(k, e)}
						{@attach hold}
					/>
				{/each}
			{/if}
		</svg>
	</div>

	{#if h.read}
		<p class="readout">
			{#each h.items as item, k (k)}<span style:color={item.color}>{nameOf(k)}: {said(h, places[k])}</span>{/each}
		</p>
	{/if}
	{#if !fixed}
		{#each h.items as _, k (k)}
			{#each inputs(h, field, k) as name, i (name)}<input type="hidden" {name} value={places[k]?.[i] ?? ''} />{/each}
		{/each}
		<p class="muted hint">
			{placed} of {h.items.length} placed. Drag {grip(h)}, or focus one and use the arrow keys (Shift for larger steps).
			{#if placed}<button type="button" class="secondary" onclick={again}>Start over</button>{/if}
		</p>
	{/if}
</div>

<style>
	.place {
		display: grid;
		gap: 0.4rem;
	}
	.figure {
		position: relative;
		width: 100%;
		background: #fff;
		border: 1px solid var(--border);
		border-radius: 6px;
		overflow: hidden;
	}
	.figure :global(svg) {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
	}
	/* only the parts to take hold of are pressed: a page still scrolls under a finger anywhere else */
	svg > :not(.handle) {
		pointer-events: none;
	}
	.handle {
		cursor: grab;
		outline: none;
	}
	.handle:active {
		cursor: grabbing;
	}
	.handle:focus-visible {
		stroke: #111827;
		stroke-width: 2;
	}
	.line {
		stroke-width: 1.8;
		stroke-dasharray: 5 4;
	}
	.joined {
		fill: none;
		stroke: #6b7280;
		stroke-width: 1.8;
	}
	.waiting {
		opacity: 0.45;
	}
	text {
		font: 600 14px system-ui, sans-serif;
		text-anchor: middle;
		dominant-baseline: central;
		paint-order: stroke;
		stroke: #fff;
		stroke-width: 3px;
	}
	circle.right {
		stroke: #16a34a;
	}
	circle.wrong {
		stroke: #dc2626;
	}
	.mark.right {
		fill: #15803d;
	}
	.mark.wrong {
		fill: #b91c1c;
	}
	.readout {
		display: flex;
		flex-wrap: wrap;
		gap: 0.2rem 1rem;
		margin: 0;
		font-size: 0.9em;
		font-variant-numeric: tabular-nums;
	}
	.hint {
		margin: 0;
		font-size: 0.85em;
	}
	.hint button {
		margin-left: 0.4rem;
		padding: 0.15rem 0.6rem;
		font-size: inherit;
	}
</style>
