<!-- Every submission by verdict, as a pie. -->
<script lang="ts">
	let { verdicts }: { verdicts: Record<string, number> } = $props();

	const KINDS = [
		['AC', 'Accepted', '#2f9e44'],
		['WA', 'Wrong answer', '#c0161b'],
		['RTE', 'Runtime error', '#c97a10'],
		['TLE', 'Time limit', '#6250b0'],
		['MLE', 'Memory limit', '#8b93a0']
	];
	const R = 98;
	const point = (share: number) => `${100 + R * Math.sin(2 * Math.PI * share)} ${100 - R * Math.cos(2 * Math.PI * share)}`;
	const slices = $derived.by(() => {
		const found = KINDS.map(([id, name, colour]) => ({ name, colour, n: verdicts[id] ?? 0 })).filter((k) => k.n);
		const all = found.reduce((sum, k) => sum + k.n, 0);
		let from = 0;
		return found.map((k) => {
			const to = from + k.n / all;
			const d = `M100 100 L${point(from)} A${R} ${R} 0 ${to - from > 0.5 ? 1 : 0} 1 ${point(to)} Z`;
			from = to;
			return { ...k, d, tip: `${k.name}: ${k.n} of ${all}` };
		});
	});
</script>

<div class="pie">
	<svg viewBox="0 0 200 200" width="200" height="200" role="img" aria-label={slices.map((s) => `${s.name} ${s.n}`).join(', ')}>
		{#if slices.length === 1}
			<circle cx="100" cy="100" r={R} fill={slices[0].colour} />
		{:else}
			{#each slices as s (s.name)}<path d={s.d} fill={s.colour} stroke="#fff" stroke-width="2"><title>{s.tip}</title></path>{/each}
		{/if}
	</svg>
	<ul>
		{#each slices as s (s.name)}<li><i style:background={s.colour}></i><span>{s.name}</span><b>{s.n}</b></li>{/each}
	</ul>
</div>

<style>
	.pie {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 1rem 1.75rem;
	}
	ul {
		display: grid;
		gap: 0.45rem;
		margin: 0;
		padding: 0;
		list-style: none;
		font-size: 0.93rem;
	}
	li {
		display: flex;
		align-items: center;
		gap: 0.5rem;
	}
	li span {
		width: 7rem;
	}
	i {
		width: 12px;
		height: 12px;
		border-radius: 3px;
	}
</style>
