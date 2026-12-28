<script lang="ts">
	import { tick } from 'svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import Rating from '$lib/Rating.svelte';
	import { grouped, subjectName } from '$lib/subjects';
	import type { BlockState, RoadmapStage, SkillState, StageState } from '$lib/types';
	import type { PageProps } from './$types';
	import Memory from './Memory.svelte';
	import Stages from './Stages.svelte';

	let { data }: PageProps = $props();
	let map = $derived(data.roadmap);

	let view = $derived(page.url.searchParams.get('view') === 'memory' ? 'memory' : 'progress');
	const VIEWS = [
		{ id: 'progress', label: 'Progress' },
		{ id: 'memory', label: 'Memory' }
	];
	const address = (v: string, s: string) => `?${v === 'memory' ? 'view=memory&' : ''}subject=${s}`;

	// The subject comes from the address (?subject=cv), so a tab can be linked to; without one, it is the
	// subject to go on with. The skill shown is the one the address names (?skill=nms, from a problem's
	// page), else the one the server picked for that subject, until the learner picks another (a writable
	// derived).
	let next = $derived(map.next ? map.blocks[map.next.block] : null);
	let asked = $derived(map.skills[page.url.searchParams.get('skill') ?? '']);
	let here = $derived(
		map.subjects.find((s) => s.id === (asked ? map.blocks[asked.block].subject : page.url.searchParams.get('subject'))) ?? map.subjects.find((s) => s.id === next?.subject) ?? map.subjects[0]
	);
	let subject = $derived(here?.id ?? '');
	let chosen = $derived(asked?.id ?? here?.start ?? null);
	/** The stages the learner has opened or folded; the others are folded but for the one to work on. */
	let opened = $state<Record<string, boolean>>({});

	const STATE: Record<SkillState, string> = {
		practised: 'Practised: a problem with it is solved',
		tried: 'Tried, not solved yet',
		open: 'Not started',
		gap: 'No problem trains it yet'
	};
	const BLOCK: Record<BlockState, string> = {
		learnt: 'Learnt',
		progress: 'In progress',
		ready: 'Ready',
		waiting: 'Not started',
		coming: 'No problems yet'
	};
	const STAGE: Record<StageState, { text: string; tone?: 'ok' | 'accent' }> = {
		done: { text: 'Done', tone: 'ok' },
		progress: { text: 'In progress', tone: 'accent' },
		ready: { text: 'Not started' },
		coming: { text: 'No problems yet' }
	};

	let skill = $derived(chosen ? map.skills[chosen] : undefined);
	let before = $derived(new Set(skill?.after ?? []));
	let after = $derived(new Set(skill?.usedBy ?? []));
	let summary = $derived.by(() => {
		if (here?.kind === 'extra') return 'Good things that lie on no way: take what you like. They do not count as progress.';
		const core = Object.values(map.stages).filter((s) => s.subject === subject && s.kind === 'core');
		const all = Object.values(map.blocks).filter((b) => b.subject === subject).flatMap((b) => b.skills);
		return [
			`${core.filter((s) => s.state === 'done').length} of ${core.length} core stages done`,
			`${practised(all)} of ${all.length} skills practised`,
			`${all.filter((id) => map.skills[id].state === 'gap').length} without a problem yet`
		].join(' · ');
	});
	/** How many skills of a subject have faded: where the memory view is worth opening. */
	let faded = $derived.by(() => {
		const gone = Object.keys(data.fades).filter((id) => data.fades[id] < 0 && map.skills[id]);
		return Object.fromEntries(map.subjects.map((s) => [s.id, gone.filter((id) => map.blocks[map.skills[id].block].subject === s.id).length]));
	});

	/** Shows a skill, wherever it stands: its subject, its stage unfolded, its block in sight. */
	async function pick(id: string) {
		const block = map.blocks[map.skills[id]?.block];
		if (!block) return;
		if (block.subject !== subject) await goto(address(view, block.subject), { replaceState: true, noScroll: true, keepFocus: true });
		if (block.stage) opened[block.stage] = true;
		chosen = id;
		await tick();
		document.getElementById(`block-${block.id}`)?.scrollIntoView({ block: 'nearest' });
	}

	function practised(ids: string[]) {
		return ids.filter((id) => map.skills[id].state === 'practised').length;
	}
	function note(s: RoadmapStage) {
		const ids = s.blocks.flatMap((b) => map.blocks[b].skills);
		if (s.state === 'coming') return `${s.blocks.length} blocks, ${ids.length} skills`;
		const without = s.blocks.length - s.gates;
		return [
			s.gates ? `${s.passed} of ${s.gates} ${s.gates === 1 ? 'gate' : 'gates'} passed` : '',
			without ? `${without} ${without === 1 ? 'block' : 'blocks'} without a gate yet` : '',
			`${practised(ids)} of ${ids.length} skills practised`
		].filter(Boolean).join(' · ');
	}
</script>

<svelte:head>
	<title>Roadmap · Lunabitat</title>
</svelte:head>

<div class="head">
	<h1>Roadmap</h1>
	<nav class="views" aria-label="View">
		{#each VIEWS as v (v.id)}
			<a href={address(v.id, subject)} aria-current={view === v.id ? 'page' : undefined} data-sveltekit-replacestate data-sveltekit-noscroll>{v.label}</a>
		{/each}
	</nav>
</div>

{#if next && map.next && view === 'progress'}
	{@const p = map.problems[map.next.problem]}
	<section class="panel next" aria-label="Go on with">
		<div>
			<div class="kicker state-progress">Go on with</div>
			<h2>{next.title}</h2>
			<div class="muted small">
				{subjectName(next.subject)}{#if next.stage}, stage {map.stages[next.stage].n}: {map.stages[next.stage].title}{/if}
			</div>
		</div>
		<div class="do">
			<a class="button" href="/problem/{map.next.problem}">{map.next.problem === next.gate ? 'Take the gate' : (p?.title ?? map.next.problem)}</a>
			<button class="link" onclick={() => pick(map.subjects.find((s) => s.id === next.subject)?.start ?? next.skills[0])}>Show it on the map</button>
		</div>
	</section>
{/if}

<nav class="subjects" aria-label="Subjects">
	{#each grouped(map.subjects.map((s) => s.id)) as g (g.label)}
		<div class="group">
			<span class="muted">{g.label}</span>
			<div class="tabs">
				{#each g.ids as s (s)}
					<a class={{ on: subject === s }} aria-current={subject === s ? 'true' : undefined} href={address(view, s)} data-sveltekit-replacestate data-sveltekit-noscroll>
						{subjectName(s)}{#if view === 'memory' && faded[s]}<span class="badge" title="{faded[s]} faded">{faded[s]}</span>{/if}
					</a>
				{/each}
			</div>
		</div>
	{/each}
</nav>

{#if view === 'memory'}
	<Memory {map} {subject} fades={data.fades} />
{:else}
<div class="intro">
	<p><b>{subjectName(subject)}</b> <span class="muted">{summary}</span></p>
	{#if here?.aim}<p class="muted small">Where the core leads: {here.aim}</p>{/if}
</div>
<div class="layout">
	<Stages {map} {subject} kicker={(s) => STAGE[s.state]} {note} about isOpen={(id) => opened[id] ?? (id === here?.stage || id === (asked && map.blocks[asked.block].stage))} ontoggle={(id, open) => (opened[id] = open)}>
		{#snippet row(b, n)}
			<div class="row" id="block-{b.id}">
				<div class="label">
					<div class={['kicker', n && `state-${b.state}`]}>{n ? `Block ${n}` : 'Group'}{n || b.state === 'coming' ? ` · ${BLOCK[b.state]}` : ''}</div>
					<div class="title">{b.title}</div>
					<div class="muted small">{practised(b.skills)} of {b.skills.length} skills practised</div>
					{#if b.gate}
						<div class="small gate">
							{#if b.gateResult?.passed}
								<span class="ok">Gate passed</span>
							{:else if b.gateResult}
								<a href="/problem/{b.gate}">Gate</a> <span class="bad">stopped at {b.gateResult.skill ?? 'a skill'}</span>
							{:else}
								<a href="/problem/{b.gate}">Take the gate</a>
							{/if}
						</div>
					{/if}
				</div>
				<div class="body">
					{#if b.goal}<p class="goal">{b.goal}</p>{/if}
					<div class="tiles">
						{#each b.skills as id (id)}
							{@const k = map.skills[id]}
							<button
								class={['tile', k.state, { chosen: chosen === id, before: before.has(id), after: after.has(id) }]}
								aria-pressed={chosen === id}
								title={k.text}
								onclick={() => (chosen = id)}
							>
								<span class="id">{id}</span>
								<span class="sub">
									{k.problems.length ? `${k.problems.filter((p) => map.problems[p].status === 'ac').length}/${k.problems.length} solved` : 'no problem yet'}
								</span>
							</button>
						{/each}
					</div>
					{#if b.waitsOn.length}<div class="small muted">Builds on {b.waitsOn.join(', ')}, not learnt yet</div>{/if}
					{#if b.uses.length}<div class="small muted">Uses: {b.uses.join(', ')}</div>{/if}
				</div>
			</div>
		{/snippet}
	</Stages>

	<aside>
		{#if skill}
			<div class="panel detail">
				<div class="kicker state-{skill.state}">{STATE[skill.state].split(':')[0]}</div>
				<h2>{skill.id}</h2>
				<p>{skill.text}</p>
				<p class="muted small">In: {map.blocks[skill.block].title}</p>
				{#if skill.after.length}
					<h3>Learn first</h3>
					<div class="chips">
						{#each skill.after as a (a)}<button class="chip first" onclick={() => pick(a)}>{a}</button>{/each}
					</div>
				{/if}
				{#if skill.usedBy.length}
					<h3>Opens the way to</h3>
					<div class="chips">
						{#each skill.usedBy as u (u)}<button class="chip next" onclick={() => pick(u)}>{u}</button>{/each}
					</div>
				{/if}
				<h3>Problems that train it</h3>
				{#if !skill.problems.length}
					<p class="muted small">None yet: a gap in the bank.</p>
				{/if}
				<ul class="problems">
					{#each skill.problems as slug (slug)}
						{@const p = map.problems[slug]}
						<li>
							<span class="mark {p.status}">{p.status === 'ac' ? '✓' : p.status === 'tried' ? '✗' : ''}</span>
							<a href="/problem/{slug}">{p.title}</a>
							<Rating rating={p.rating} />
						</li>
					{/each}
				</ul>
			</div>
		{/if}
		<div class="panel legend small">
			{#each Object.entries(STATE) as [k, label] (k)}
				<div><span class="swatch {k}"></span>{label}</div>
			{/each}
			<p class="muted">Blue ring: learn first. Dotted ring: opens the way to.</p>
		</div>
	</aside>
</div>
{/if}

<style>
	.views {
		display: inline-flex;
		border: 1px solid var(--border);
		border-radius: 6px;
		overflow: hidden;
		background: var(--panel);
	}
	.views a {
		padding: 0.35rem 0.9rem;
		color: var(--muted);
		font-weight: 600;
		text-decoration: none;
	}
	.views a[aria-current] {
		background: var(--text);
		color: #fff;
	}
	.head {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem 1rem;
		margin-bottom: 0.9rem;
	}
	h1 {
		margin: 0;
		font-size: 1.5rem;
	}
	.next {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 0.6rem 1.5rem;
		padding: 0.75rem 1rem;
		margin-bottom: 1rem;
		border-left: 4px solid var(--accent);
	}
	.next h2 {
		margin: 0;
		font-size: 1.15rem;
	}
	.do {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.5rem 1rem;
	}
	.link {
		padding: 0;
		background: none;
		color: var(--accent);
		font: inherit;
	}
	.link:hover {
		text-decoration: underline;
	}
	.subjects {
		display: flex;
		flex-wrap: wrap;
		gap: 0.5rem 1.4rem;
		margin-bottom: 0.9rem;
	}
	.group {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.3rem 0.7rem;
	}
	.group > span {
		font-size: 0.8rem;
	}
	.tabs {
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem;
	}
	.badge {
		margin-left: 0.4rem;
		padding: 0 0.4rem;
		border-radius: 999px;
		background: #fde2e0;
		color: #7f1d1d;
		font-size: 0.78rem;
	}
	.intro {
		margin-bottom: 0.9rem;
	}
	.intro p {
		margin: 0 0 0.2rem;
		max-width: 62rem;
	}
	.tabs a {
		border: 1px solid var(--border);
		background: var(--panel);
		color: var(--accent);
		border-radius: 6px;
		padding: 0.22rem 0.6rem;
		font-weight: 600;
		font-size: 0.87rem;
		text-decoration: none;
	}
	.tabs a.on {
		background: var(--accent);
		border-color: var(--accent);
		color: #fff;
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
		scroll-margin: 1rem;
	}
	.row:last-child {
		border-bottom: 0;
	}
	.label {
		flex: 0 0 210px;
		min-width: 0;
	}
	.title {
		font-weight: 600;
		font-size: 0.93rem;
		line-height: 1.3;
	}
	.kicker {
		font-size: 0.78rem;
		font-weight: 600;
		color: var(--muted);
	}
	.kicker.state-learnt {
		color: var(--ok);
	}
	.kicker.state-progress,
	.kicker.state-ready {
		color: var(--accent);
	}
	.kicker.state-tried {
		color: var(--warn);
	}
	.kicker.state-practised {
		color: var(--ok);
	}
	.small {
		font-size: 0.8rem;
	}
	.gate {
		margin-top: 0.15rem;
	}
	.ok {
		color: var(--ok);
		font-weight: 600;
	}
	.bad {
		color: var(--bad);
	}
	.body {
		flex: 1 1 300px;
		min-width: 0;
		display: grid;
		gap: 0.4rem;
		align-content: start;
	}
	.goal {
		margin: 0;
		font-size: 0.87rem;
		line-height: 1.4;
	}
	.tiles {
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem;
		align-content: flex-start;
	}
	.tile {
		width: 150px;
		min-height: 48px;
		text-align: left;
		padding: 0.3rem 0.5rem;
		border-radius: 5px;
		cursor: pointer;
		font: inherit;
		display: flex;
		flex-direction: column;
		background: #fff;
		color: var(--text);
		border: 1px solid #c9ced6;
	}
	.tile .id {
		font-size: 0.78rem;
		font-weight: 600;
		line-height: 1.25;
		overflow-wrap: anywhere;
	}
	.tile .sub {
		font-size: 0.7rem;
		opacity: 0.85;
	}
	.tile.practised,
	.swatch.practised {
		background: #dcf1dc;
		border-color: #9fd49f;
		color: #14532d;
	}
	.tile.tried,
	.swatch.tried {
		background: #fdf0dc;
		border-color: #f0c27a;
		color: #7a4300;
	}
	.tile.gap,
	.swatch.gap {
		background: #f7f8f9;
		border-style: dashed;
		color: #9aa1ab;
	}
	.tile.chosen {
		outline: 2px solid var(--text);
		outline-offset: 1px;
	}
	.tile.before {
		box-shadow: 0 0 0 3px var(--accent);
	}
	.tile.after {
		box-shadow:
			0 0 0 2px #fff,
			0 0 0 4px #9aa8c4;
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
		margin: 0.15rem 0 0.25rem;
		font-family: var(--mono);
		font-size: 1.1rem;
	}
	.detail p {
		margin: 0 0 0.35rem;
	}
	.detail h3 {
		font-size: 0.85rem;
		margin: 0.8rem 0 0.3rem;
	}
	.chips {
		display: flex;
		flex-wrap: wrap;
		gap: 0.35rem;
	}
	.chip {
		font: inherit;
		font-size: 0.78rem;
		background: #fff;
		border-radius: 4px;
		padding: 0.15rem 0.5rem;
		cursor: pointer;
	}
	.chip.first {
		border: 1px solid var(--accent);
		color: var(--accent);
	}
	.chip.next {
		border: 1px dashed var(--muted);
		color: var(--text);
	}
	.problems {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.problems li {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		padding: 0.2rem 0;
		font-size: 0.9rem;
	}
	.problems a {
		flex: 1;
		min-width: 0;
	}
	.mark {
		width: 1rem;
		font-weight: 700;
	}
	.mark.ac {
		color: var(--ok);
	}
	.mark.tried {
		color: var(--bad);
	}
	.legend div {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		margin: 0.2rem 0;
	}
	.swatch {
		width: 22px;
		height: 14px;
		border-radius: 3px;
		border: 1px solid #c9ced6;
		background: #fff;
		flex: none;
	}
	.legend p {
		margin: 0.5rem 0 0;
	}
</style>
