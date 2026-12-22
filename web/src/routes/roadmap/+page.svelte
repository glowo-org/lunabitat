<script lang="ts">
	import { goto } from '$app/navigation';
	import { page } from '$app/state';
	import Rating from '$lib/Rating.svelte';
	import { subjectName } from '$lib/subjects';
	import type { SkillState, TopicState } from '$lib/types';
	import type { PageProps } from './$types';
	import Memory from './Memory.svelte';

	let { data }: PageProps = $props();
	let map = $derived(data.roadmap);

	let view = $derived(page.url.searchParams.get('view') === 'memory' ? 'memory' : 'progress');
	const VIEWS = [
		{ id: 'progress', label: 'Progress' },
		{ id: 'memory', label: 'Memory' }
	];
	const address = (v: string, s: string) => `?${v === 'memory' ? 'view=memory&' : ''}subject=${s}`;

	// The subject comes from the address (?subject=cv), so a tab can be linked to; the skill shown is
	// the one the server picked for that subject until the learner picks another (a writable derived).
	let subject = $derived.by(() => {
		const s = page.url.searchParams.get('subject');
		return s && data.roadmap.subjects.includes(s) ? s : (data.roadmap.subjects[0] ?? 'linalg');
	});
	let chosen = $derived(data.roadmap.starts[subject] ?? null);

	const STATE: Record<SkillState, string> = {
		solid: 'Solid: its block’s gate is passed',
		practised: 'Practised: a problem with it is solved',
		tried: 'Tried, not solved yet',
		failed: 'The gate stopped here',
		open: 'Not started',
		gap: 'No problem trains it yet'
	};
	const TOPIC: Record<TopicState, string> = {
		solid: 'Solid',
		progress: 'In progress',
		ready: 'Ready',
		waiting: 'Not started',
		coming: 'No problems yet'
	};

	let topics = $derived(map.topics.filter((t) => t.subject === subject));
	let skill = $derived(chosen ? map.skills[chosen] : undefined);
	let before = $derived(new Set(skill?.after ?? []));
	let after = $derived(new Set(skill?.usedBy ?? []));
	let all = $derived(topics.flatMap((t) => t.skills.map((id) => map.skills[id])));
	let summary = $derived(
		`${all.filter((k) => k.state === 'solid' || k.state === 'practised').length} of ${all.length} skills practised · ` +
			`${all.filter((k) => k.state === 'gap').length} without a problem yet`
	);

	async function pick(id: string) {
		const t = map.skills[id]?.topic;
		const s = map.topics.find((x) => x.id === t)?.subject;
		if (s && s !== subject) await goto(address(view, s), { replaceState: true, noScroll: true, keepFocus: true });
		chosen = id;
	}

	function practised(ids: string[]) {
		return ids.filter((id) => ['solid', 'practised'].includes(map.skills[id].state)).length;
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
	<div class="tabs" role="tablist">
		{#each map.subjects as s (s)}
			<a role="tab" aria-selected={subject === s} class={{ on: subject === s }} href={address(view, s)} data-sveltekit-replacestate data-sveltekit-noscroll>{subjectName(s)}</a>
		{/each}
	</div>
	{#if view === 'progress'}<span class="muted">{summary}</span>{/if}
</div>

{#if view === 'memory'}
	{#key subject}<Memory {map} {subject} fades={data.fades} />{/key}
{:else}
<div class="layout">
	<section class="panel rows">
		{#each topics as t, i (t.id)}
			<div class="row">
				<div class="label">
					<div class="kicker state-{t.state}">
						{t.tier != null ? `Tier ${t.tier}` : `Block ${i + 1}`} · {TOPIC[t.state]}
					</div>
					<div class="title" title={t.goal ?? ''}>{t.title}</div>
					<div class="muted small">{practised(t.skills)} of {t.skills.length} skills practised</div>
					{#if t.gate}
						<div class="small gate">
							{#if t.gateResult?.passed}
								<span class="ok">Gate passed</span>
							{:else if t.gateResult}
								<a href="/problem/{t.gate}">Gate</a> <span class="bad">stopped at {t.gateResult.skill ?? 'a skill'}</span>
							{:else}
								<a href="/problem/{t.gate}">Take the gate</a>
							{/if}
						</div>
					{/if}
					{#if t.waitsOn.length}
						<div class="small muted">Builds on {t.waitsOn.join(', ')}, not solid yet</div>
					{:else if t.uses.length}
						<div class="small muted">Uses: {t.uses.join(', ')}</div>
					{/if}
				</div>
				<div class="tiles">
					{#each t.skills as id (id)}
						{@const k = map.skills[id]}
						<button
							class="tile {k.state}"
							class:chosen={chosen === id}
							class:before={before.has(id)}
							class:after={after.has(id)}
							aria-pressed={chosen === id}
							title={k.text}
							onclick={() => pick(id)}
						>
							<span class="id">{id}</span>
							<span class="sub">
								{k.problems.length ? `${k.problems.filter((p) => map.problems[p].status === 'ac').length}/${k.problems.length} solved` : 'no problem yet'}
							</span>
						</button>
					{/each}
				</div>
			</div>
		{/each}
	</section>

	<aside>
		{#if skill}
			<div class="panel detail">
				<div class="kicker state-{skill.state}">{STATE[skill.state].split(':')[0]}</div>
				<h2>{skill.id}</h2>
				<p>{skill.text}</p>
				<p class="muted small">In: {map.topics.find((t) => t.id === skill.topic)?.title}</p>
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
	.tabs {
		display: flex;
		gap: 0.4rem;
	}
	.tabs a {
		border: 1px solid var(--border);
		background: var(--panel);
		color: var(--accent);
		border-radius: 6px;
		padding: 0.35rem 0.9rem;
		font-weight: 600;
		text-decoration: none;
		text-transform: capitalize;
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
	.rows {
		padding: 0.25rem 0;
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
	.kicker.state-solid {
		color: var(--ok);
	}
	.kicker.state-progress,
	.kicker.state-ready {
		color: var(--accent);
	}
	.kicker.state-failed,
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
	.tile.solid,
	.swatch.solid {
		background: var(--ok);
		border-color: var(--ok);
		color: #fff;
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
	.tile.failed,
	.swatch.failed {
		background: #fdecec;
		border-color: var(--bad);
		color: #9b1c1c;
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
