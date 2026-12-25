<script lang="ts">
	// The roadmap's memory view (F-005, D-017): which skills fade over the next two weeks. One rule
	// everywhere: a learnt skill fades on day floor(fades) from today; below 0 it has faded already.
	// Times are relative and the chances stay out of sight (the owner's call, 2026-12-18).
	import { coming, past } from '$lib/memory/words';
	import Rating from '$lib/Rating.svelte';
	import type { Roadmap, RoadmapStage } from '$lib/types';
	import Stages from './Stages.svelte';

	let { map, subject, fades }: { map: Roadmap; subject: string; fades: Record<string, number> } = $props();

	type Kind = 'gone' | 'fading' | 'fine' | 'none';
	const LEGEND: [Kind, string][] = [
		['gone', 'Already faded'],
		['fading', 'Fades by the day you picked'],
		['fine', 'Still holding then'],
		['none', 'Not learnt yet']
	];
	const DAYS = 14;

	let ids = $derived(Object.values(map.blocks).filter((b) => b.subject === subject).flatMap((b) => b.skills));
	let learnt = $derived(ids.filter((id) => id in fades).sort((a, b) => fades[a] - fades[b]));
	let chosen = $derived<string | null>(learnt[0] ?? ids[0] ?? null);
	/** The day picked: -1 shows only what has faded, n what fades from today until n days from now. */
	let horizon = $state(6);

	const day = (id: string) => Math.max(-1, Math.floor(fades[id]));
	let counts = $derived(Array.from({ length: DAYS + 1 }, (_, i) => learnt.filter((id) => day(id) === i - 1).length));
	let top = $derived(Math.max(1, ...counts));

	function kind(id: string): Kind {
		if (!(id in fades)) return 'none';
		const n = day(id);
		return n < 0 ? 'gone' : n <= horizon ? 'fading' : 'fine';
	}
	const skills = (n: number) => (n === 1 ? '1 skill' : `${n} skills`);
	const when = (id: string) => (!(id in fades) ? 'not learnt' : fades[id] < 0 ? `faded ${past(fades[id])}` : `fades ${coming(day(id))}`);

	let headline = $derived.by(() => {
		const gone = counts[0];
		const soon = counts.slice(1, horizon + 2).reduce((a, b) => a + b, 0);
		const have = gone === 1 ? 'has' : 'have';
		if (!learnt.length) return 'Nothing learnt here yet: solve a problem and its skills show up.';
		if (horizon < 0) return gone ? `${skills(gone)} ${have} already faded.` : 'Nothing has faded.';
		const lead = horizon > 0 ? `If you take a ${horizon + 1}-day break, ` : 'Today ';
		if (!soon) return `${lead}nothing ${gone ? 'more ' : ''}fades${gone ? `; ${skills(gone)} already ${have}` : ''}.`;
		return `${lead}${skills(soon)} ${soon === 1 ? 'fades' : 'fade'}${gone ? `, on top of the ${gone} that already ${have}` : ''}.`;
	});
	function review(list: string[]) {
		const due = list.filter((id) => ['gone', 'fading'].includes(kind(id))).length;
		if (due) return `${skills(due)} to review in that time`;
		return list.some((id) => id in fades) ? 'all holding' : 'not started';
	}
	/** The stages the learner has opened or folded; the others are open when something in them is learnt. */
	let opened = $state<Record<string, boolean>>({});
	const skillsOf = (s: RoadmapStage) => s.blocks.flatMap((b) => map.blocks[b].skills);
	function kicker(s: RoadmapStage) {
		const words = review(skillsOf(s));
		const text = words[0].toUpperCase() + words.slice(1);
		return text.includes('review') ? { text, tone: 'warn' as const } : { text };
	}
	function note(s: RoadmapStage) {
		const all = skillsOf(s);
		return `${all.filter((id) => id in fades).length} of ${all.length} skills learnt`;
	}
	let skill = $derived(chosen ? map.skills[chosen] : undefined);
</script>

<section class="panel forecast">
	<div class="line">
		<h2>The next two weeks</h2>
		<span>{headline}</span>
	</div>
	<p class="muted small">Each bar counts the skills that start to fade on that day. Pick a day: the grid shows everything that fades from today until then.</p>
	<div class="bars" role="group" aria-label="Pick a day">
		{#each counts as c, i (i)}
			{@const n = i - 1}
			<button
				class={['bar', n < 0 ? 'gone' : n <= horizon ? 'fading' : 'fine']}
				aria-pressed={horizon === n}
				aria-label={n < 0 ? `${skills(c)} faded` : `${skills(c)}, ${coming(n)}`}
				onclick={() => (horizon = n)}
			>
				<span class="count">{c || ''}</span>
				<span class="fill" style:height="{c ? 4 + Math.round((76 * c) / top) : 0}px"></span>
				<span class="day">{n < 0 ? 'faded' : n === 0 ? 'today' : `+${n}`}</span>
			</button>
		{/each}
	</div>
	<div class="under">
		<a href="/shorts">Refresh with short questions →</a>
		<span class="muted axis">days from now →</span>
	</div>
</section>

<div class="layout">
	<Stages {map} {subject} {kicker} {note} isOpen={(id) => opened[id] ?? skillsOf(map.stages[id]).some((k) => k in fades)} ontoggle={(id, open) => (opened[id] = open)}>
		{#snippet row(b, n)}
			{@const state = review(b.skills)}
			<div class="row">
				<div class="label">
					<div class={['kicker', { due: state.includes('review') }]}>{n ? `Block ${n}` : 'Group'}</div>
					<div class="title">{b.title}</div>
					<div class="muted small">{state}</div>
				</div>
				<div class="tiles">
					{#each b.skills as id (id)}
						<button class={['tile', kind(id), { chosen: chosen === id }]} aria-pressed={chosen === id} title={map.skills[id].text} onclick={() => (chosen = id)}>
							<span class="id">{id}</span>
							<span class="sub">{when(id)}</span>
						</button>
					{/each}
				</div>
			</div>
		{/snippet}
	</Stages>

	<aside>
		{#if skill}
			<div class="panel detail">
				<h2>{skill.id}</h2>
				<p>{skill.text}</p>
				<p class={['state', kind(skill.id)]}>
					{#if !(skill.id in fades)}
						Not learnt yet: solve a problem that trains it.
					{:else if fades[skill.id] < 0}
						Faded {past(fades[skill.id])}. A quick review brings it back.
					{:else}
						Holding for now: fades {coming(day(skill.id))}.
					{/if}
				</p>
				{#if skill.problems.length}
					<h3>{skill.id in fades ? 'Review with' : 'Learn it with'}</h3>
					<ul>
						{#each skill.problems.slice(0, 4) as slug (slug)}
							<li><a href="/problem/{slug}">{map.problems[slug].title}</a> <Rating rating={map.problems[slug].rating} /></li>
						{/each}
					</ul>
				{:else}
					<p class="muted small">No problem trains it yet.</p>
				{/if}
			</div>
		{/if}
		<div class="panel legend small">
			{#each LEGEND as [k, label] (k)}
				<div><span class="swatch {k}"></span>{label}</div>
			{/each}
			<p class="muted">A skill fades when the chance that you still remember it drops below 90%.</p>
		</div>
	</aside>
</div>

<style>
	.forecast {
		margin-bottom: 1rem;
	}
	.line {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.25rem 0.6rem;
	}
	.line h2 {
		margin: 0;
		font-size: 1.05rem;
	}
	.small {
		font-size: 0.8rem;
	}
	.forecast p {
		margin: 0.15rem 0 0.6rem;
	}
	.bars {
		display: flex;
		gap: 6px;
		overflow-x: auto;
	}
	.bar {
		flex: 1 0 40px;
		height: 132px;
		display: flex;
		flex-direction: column;
		justify-content: flex-end;
		align-items: center;
		gap: 3px;
		padding: 4px 2px;
		font: inherit;
		color: var(--muted);
		background: #fff;
		border: 1px solid #eceef1;
		border-radius: 5px;
		cursor: pointer;
	}
	.bar[aria-pressed='true'] {
		background: #f2f5fb;
		border-color: var(--accent);
	}
	.count {
		font-size: 0.8rem;
		font-weight: 600;
		color: var(--text);
	}
	.fill {
		width: 70%;
		border-radius: 3px 3px 0 0;
	}
	.bar.gone .fill {
		background: #e8a29a;
	}
	.bar.fading .fill {
		background: #f0c27a;
	}
	.bar.fine .fill {
		background: #b9dfd6;
	}
	.day {
		font-size: 0.72rem;
		white-space: nowrap;
	}
	.under {
		display: flex;
		justify-content: space-between;
		gap: 1rem;
		margin-top: 0.4rem;
		font-size: 0.9rem;
	}
	.axis {
		font-size: 0.78rem;
	}
	.layout {
		display: grid;
		grid-template-columns: 1fr 300px;
		gap: 1.25rem;
		align-items: start;
	}
	@container (max-width: 860px) {
		.layout {
			grid-template-columns: 1fr;
		}
	}
	.row {
		display: flex;
		flex-wrap: wrap;
		gap: 0.6rem;
		padding: 0.65rem 0.9rem;
		border-bottom: 1px solid #eceef1;
	}
	.row:last-child {
		border-bottom: 0;
	}
	.label {
		flex: 0 0 210px;
		min-width: 0;
	}
	.kicker {
		font-size: 0.78rem;
		font-weight: 600;
		color: var(--muted);
	}
	.kicker.due {
		color: var(--warn);
	}
	.title {
		font-weight: 600;
		font-size: 0.93rem;
		line-height: 1.3;
	}
	.tiles {
		flex: 1 1 300px;
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem;
		align-content: flex-start;
	}
	.tile {
		width: 150px;
		min-height: 48px;
		display: flex;
		flex-direction: column;
		padding: 0.3rem 0.5rem;
		text-align: left;
		font: inherit;
		border: 1px solid;
		border-radius: 5px;
		cursor: pointer;
	}
	.tile.chosen {
		outline: 2px solid var(--text);
		outline-offset: 1px;
	}
	.id {
		font-size: 0.78rem;
		font-weight: 600;
		line-height: 1.25;
		overflow-wrap: anywhere;
	}
	.sub {
		font-size: 0.7rem;
		opacity: 0.9;
	}
	.tile.gone,
	.swatch.gone {
		background: #fde2e0;
		border-color: #e8a29a;
		color: #7f1d1d;
	}
	.tile.fading,
	.swatch.fading {
		background: #fde9c8;
		border-color: #f0c27a;
		color: #6b3a00;
	}
	.tile.fine,
	.swatch.fine {
		background: #e3f2ee;
		border-color: #b9dfd6;
		color: #0f5c55;
	}
	.tile.none,
	.swatch.none {
		background: #f7f8f9;
		border: 1px dashed #c9ced6;
		color: #7c838d;
	}
	aside {
		display: flex;
		flex-direction: column;
		gap: 1rem;
		position: sticky;
		top: 1rem;
	}
	@container (max-width: 860px) {
		aside {
			position: static;
		}
	}
	.detail h2 {
		margin: 0 0 0.25rem;
		font-family: var(--mono);
		font-size: 1.1rem;
	}
	.detail h3 {
		font-size: 0.85rem;
		margin: 0.8rem 0 0.3rem;
	}
	.detail p {
		margin: 0 0 0.35rem;
	}
	.state {
		font-weight: 600;
		font-size: 0.9rem;
	}
	.state.gone {
		color: #7f1d1d;
	}
	.state.fading {
		color: #6b3a00;
	}
	.state.fine {
		color: #0f5c55;
	}
	.detail ul {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.detail li {
		display: flex;
		gap: 0.5rem;
		padding: 0.2rem 0;
		font-size: 0.9rem;
	}
	.detail li a {
		flex: 1;
		min-width: 0;
	}
	.legend div {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		margin: 0.2rem 0;
	}
	.legend p {
		margin: 0.5rem 0 0;
	}
	.swatch {
		width: 22px;
		height: 14px;
		flex: none;
		border: 1px solid;
		border-radius: 3px;
	}
</style>
