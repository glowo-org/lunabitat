<script lang="ts">
	import { ratingColor } from '$lib/rating';
	import { dayText, EFFORT, MISSED, plural, RIGHT } from '$lib/stats/format';
	import type { PageProps } from './$types';
	import Columns from './Columns.svelte';
	import Skills from './Skills.svelte';
	import Today from './Today.svelte';
	import Verdicts from './Verdicts.svelte';
	import Week from './Week.svelte';
	import Year from './Year.svelte';

	let { data }: PageProps = $props();
	let stats = $derived(data.stats);

	let ratings = $derived.by(() => {
		const most = Math.max(1500, ...Object.keys(stats.ratings).map(Number));
		return Array.from({ length: (most - 800) / 100 + 1 }, (_, i) => 800 + 100 * i).map((r) => {
			const n = stats.ratings[r] ?? 0;
			return { label: r, parts: [{ n, colour: ratingColor(r) }], tip: `${r}: ${plural(n, 'problem')}` };
		});
	});
	const HOLDS = ['already faded', 'under a week', '1–2 weeks', '2–4 weeks', '1–3 months', 'longer'];
	let holds = $derived(
		stats.holds.map((n, i) => ({ label: HOLDS[i], parts: [{ n, colour: i ? RIGHT : '#e08d83' }], tip: `${HOLDS[i]}: ${plural(n, 'skill')}` }))
	);
	const GRADES = [
		{ name: 'right', colour: RIGHT },
		{ name: 'right with a hint, or not sure', colour: EFFORT },
		{ name: 'missed', colour: MISSED }
	];
	let days = $derived(
		stats.days.map(({ day, counts }, i) => ({
			label: i === 6 ? 'today' : dayText(day, { weekday: 'short' }),
			parts: GRADES.map((g, k) => ({ n: counts[k], colour: g.colour })).reverse(),
			tip: `${dayText(day, { weekday: 'long' })}: ${GRADES.map((g, k) => `${counts[k]} ${g.name}`).join(', ')}`
		}))
	);
</script>

<svelte:head>
	<title>Statistics · Lunabitat</title>
</svelte:head>

<h1>Statistics</h1>
<Today today={stats.today} />
<Year year={stats.year} totals={stats.totals} />

<div class="cards">
	<section class="panel wide">
		<h3>Solved problems by rating</h3>
		<p>Each problem counts once.</p>
		<Columns columns={ratings} height={170} />
	</section>
	<section class="panel">
		<h3>Verdicts</h3>
		<p>Every submission so far.</p>
		<Verdicts verdicts={stats.verdicts} />
	</section>
</div>

<h2>Skills and recall</h2>
<div class="cards">
	<section class="panel half">
		<h3>Skills over time</h3>
		<p>A skill counts once you solve a problem that trains it.</p>
		{#if stats.skills.subjects.length}<Skills skills={stats.skills} />{:else}<p>None learnt yet.</p>{/if}
	</section>
	<section class="panel half">
		<h3>How long your skills still hold</h3>
		<p>The time until each skill starts to fade, if you do nothing.</p>
		<Columns columns={holds} height={188} />
	</section>
</div>

<h2>This week</h2>
<div class="cards">
	<section class="panel">
		<h3>Short questions</h3>
		<p>The last 7 days.</p>
		<Columns columns={days} height={236} />
		<ul>
			{#each GRADES as g (g.name)}<li><i style:background={g.colour}></i>{g.name}</li>{/each}
		</ul>
	</section>
	<section class="panel wide">
		<h3>This week so far</h3>
		<p>Since Sunday, each next to the same moment last week.</p>
		<Week week={stats.week} />
	</section>
</div>

<style>
	h1 {
		margin: 0 0 0.8rem;
		font-size: 1.5rem;
	}
	h2 {
		margin: 1.6rem 0 0.6rem;
		font-size: 1.25rem;
	}
	h3 {
		margin: 0;
		font-size: 1.05rem;
	}
	p {
		margin: 0 0 0.75rem;
		font-size: 0.87rem;
		color: #4b5563;
	}
	.cards {
		display: flex;
		flex-wrap: wrap;
		gap: 1.25rem;
	}
	:global(.panel) + .cards {
		margin-top: 1.25rem;
	}
	.cards .panel {
		flex: 2 1 20rem;
		min-width: 0;
	}
	.cards .wide {
		flex: 3 1 26rem;
	}
	.cards .half {
		flex: 1 1 27rem;
	}
	ul {
		display: flex;
		flex-wrap: wrap;
		gap: 0.15rem 0.9rem;
		margin: 0.7rem 0 0;
		padding: 0;
		list-style: none;
		font-size: 0.87rem;
	}
	li {
		display: inline-flex;
		align-items: center;
		gap: 0.4rem;
	}
	li i {
		width: 11px;
		height: 11px;
		border-radius: 3px;
	}
</style>
