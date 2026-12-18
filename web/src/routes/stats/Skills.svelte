<!-- Skills learnt over time, one subject on top of the other, and how many of them had not faded. -->
<script lang="ts">
	import { dayText } from '$lib/stats/format';
	import type { Stats } from '$lib/stats/stats';
	import { subjectName } from '$lib/subjects';

	let { skills }: { skills: Stats['skills'] } = $props();

	/** Computer vision is the wash the other subjects stand on. */
	const INKS = [
		{ fill: '#cfd9ee', line: '#3b5998', key: '#8fa5d3' },
		{ fill: '#c2700f', line: 'none', key: '#c2700f' },
		{ fill: '#6250b0', line: 'none', key: '#6250b0' },
		{ fill: '#0e8f86', line: 'none', key: '#0e8f86' }
	];
	const ink = (i: number) => INKS[Math.min(i, INKS.length - 1)];
	const days = $derived(skills.fresh.length);
	const all = $derived(skills.subjects.reduce((sum, s) => sum + s.counts.at(-1)!, 0));
	const gap = $derived(all > 60 ? 25 : all > 15 ? 10 : 5);
	const top = $derived(Math.ceil((all + 1) / gap) * gap);
	const marks = $derived(Array.from({ length: top / gap + 1 }, (_, i) => i * gap));

	/** A line of steps, a day wide each. */
	const steps = (ys: number[]) => ys.map((y, d) => `V${top - y} H${d + 1}`).join(' ');
	const areas = $derived.by(() => {
		let below = skills.fresh.map(() => 0);
		return skills.subjects.map((s, i) => {
			const above = below.map((y, d) => y + s.counts[d]);
			const back = below.map((y, d) => `H${d + 1} V${top - y} H${d}`).reverse().join(' ');
			const d = `M0 ${top} ${steps(above)} ${back} Z`;
			below = above;
			return { id: s.id, d, n: s.counts.at(-1)!, ...ink(i) };
		});
	});
</script>

<div class="chart">
	<div class="plot">
		{#each marks as n (n)}<span class="grid" style:top="{(100 * (top - n)) / top}%"><b>{n}</b></span>{/each}
		<svg viewBox="0 0 {days} {top}" preserveAspectRatio="none" role="img" aria-label="{all} skills learnt, {skills.fresh.at(-1)} of them not faded">
			{#each areas as a (a.id)}<path d={a.d} fill={a.fill} stroke={a.line} stroke-width="2" vector-effect="non-scaling-stroke" />{/each}
			<path d="M0 {top} {steps(skills.fresh)}" fill="none" stroke="#1f2328" stroke-width="2" vector-effect="non-scaling-stroke" />
		</svg>
		<span class="from">{dayText(skills.from, { month: 'long', year: 'numeric' })}</span>
		<span class="to">today</span>
	</div>
	<ul>
		{#each [...areas].reverse() as a (a.id)}<li><i style:background={a.key}></i><span><b>{a.n}</b> {subjectName(a.id)}</span></li>{/each}
		<li><i class="rule"></i><span><b>{skills.fresh.at(-1)}</b> not faded</span></li>
	</ul>
</div>

<style>
	.chart {
		display: flex;
		gap: 0.7rem;
	}
	.plot {
		flex: 1;
		min-width: 0;
		position: relative;
		height: 210px;
		margin: 0 0 1.4rem 2rem;
		font-size: 0.8rem;
		line-height: 1;
		color: #4b5563;
	}
	.grid {
		position: absolute;
		left: 0;
		right: 0;
		border-top: 1px solid #eceef1;
	}
	.grid b {
		position: absolute;
		right: calc(100% + 10px);
		top: 0;
		transform: translateY(-50%);
		font-weight: 400;
	}
	svg {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
	}
	.from,
	.to {
		position: absolute;
		top: calc(100% + 8px);
	}
	.from {
		left: 0;
	}
	.to {
		right: 0;
	}
	ul {
		flex: none;
		width: 7.6rem;
		display: grid;
		gap: 0.75rem;
		align-content: start;
		margin: 0;
		padding: 0;
		list-style: none;
		font-size: 0.87rem;
		line-height: 1.3;
	}
	li {
		display: flex;
		gap: 0.45rem;
	}
	i {
		flex: none;
		width: 11px;
		height: 11px;
		margin-top: 4px;
		border-radius: 3px;
	}
	.rule {
		height: 2px;
		margin-top: 8px;
		border-radius: 0;
		background: var(--text);
	}
</style>
