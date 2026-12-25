<script lang="ts">
	// The blocks of one subject under their stages (D-030): the core first, then the branches, each stage
	// folded but the ones worth looking at. Bits & Bobs has groups only, in one panel. Both views of the
	// roadmap draw their own rows and say in a few words how a stage stands.
	import type { Snippet } from 'svelte';
	import { inOrder } from '$lib/roadmap/roadmap';
	import { subjectName } from '$lib/subjects';
	import type { Roadmap, RoadmapBlock, RoadmapStage } from '$lib/types';

	let { map, subject, isOpen, ontoggle, kicker, note, about = false, row }: {
		map: Roadmap;
		subject: string;
		isOpen: (stage: string) => boolean;
		ontoggle: (stage: string, open: boolean) => void;
		/** What stands above a stage's title, after its number: words and a colour. */
		kicker: (stage: RoadmapStage) => { text: string; tone?: 'ok' | 'accent' | 'warn' };
		note: (stage: RoadmapStage) => string;
		/** Whether an open stage tells its goal, what it needs and what to read. */
		about?: boolean;
		/** `n` counts the blocks of a stage from 1; 0 for a group of Bits & Bobs. */
		row: Snippet<[block: RoadmapBlock, n: number]>;
	} = $props();

	const BRANCH = { core: '', deep: 'Deeper', niche: 'Research niche', crossing: 'Crossing' };

	let stages = $derived(inOrder(Object.values(map.stages).filter((s) => s.subject === subject)));
	let firstBranch = $derived(stages.find((s) => s.kind !== 'core')?.id);
	let groups = $derived(Object.values(map.blocks).filter((b) => b.subject === subject && !b.stage));
</script>

<div class="stages">
	{#each stages as s (s.id)}
		{@const k = kicker(s)}
		{#if s.id === firstBranch}
			<h2>Branches <span class="muted">after the core, for whoever wants to go further. Nobody has to.</span></h2>
		{/if}
		<details class="panel" open={isOpen(s.id)} ontoggle={(e) => ontoggle(s.id, e.currentTarget.open)}>
			<summary>
				<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" /></svg>
				<span class="name">
					<span class={['kicker', k.tone]}>{[`Stage ${s.n}`, BRANCH[s.kind ?? 'core'], k.text].filter(Boolean).join(' · ')}</span>
					<span class="title">{s.title}</span>
				</span>
				<span class="note muted">{note(s)}</span>
			</summary>
			{#if about}
				<div class="about">
					{#if s.goal}<p><b>Goal:</b> {s.goal}</p>{/if}
					{#if s.needs.length}
						<p>
							<b>Needs:</b>
							{#each s.needs as id, i (id)}
								{@const n = map.stages[id]}
								{#if n}{i ? ', ' : ''}<span title={n.title}>{subjectName(n.subject)} {n.n}{#if n.state === 'done'}<span class="ok" title="Done">&nbsp;✓</span>{/if}</span>{/if}
							{/each}
						</p>
					{/if}
					{#if s.read}<p><b>Read:</b> {s.read}</p>{/if}
				</div>
			{/if}
			{#each s.blocks as id, i (id)}{@render row(map.blocks[id], i + 1)}{/each}
		</details>
	{/each}
	{#if groups.length}
		<section class="panel">
			{#each groups as b (b.id)}{@render row(b, 0)}{/each}
		</section>
	{/if}
</div>

<style>
	.stages {
		display: grid;
		gap: 0.75rem;
		min-width: 0;
	}
	.panel {
		padding: 0;
		min-width: 0;
	}
	h2 {
		margin: 0.75rem 0 0;
		font-size: 1.05rem;
	}
	h2 span {
		font-size: 0.85rem;
		font-weight: 400;
	}
	summary {
		display: flex;
		align-items: center;
		gap: 0.7rem;
		padding: 0.6rem 0.9rem;
		border-radius: 6px;
		cursor: pointer;
		list-style: none;
	}
	summary::-webkit-details-marker {
		display: none;
	}
	summary:hover {
		background: #f7f8fa;
	}
	svg {
		flex: none;
		width: 1rem;
		height: 1rem;
		fill: none;
		stroke: var(--muted);
		stroke-width: 1.6;
		stroke-linecap: round;
		stroke-linejoin: round;
	}
	[open] > summary svg {
		transform: rotate(90deg);
	}
	.name {
		flex: 1;
		min-width: 0;
		display: grid;
	}
	.kicker {
		font-size: 0.78rem;
		font-weight: 600;
		color: var(--muted);
	}
	.kicker.ok {
		color: var(--ok);
	}
	.kicker.accent {
		color: var(--accent);
	}
	.kicker.warn {
		color: var(--warn);
	}
	.title {
		font-weight: 600;
		font-size: 1.02rem;
		line-height: 1.3;
	}
	.note {
		font-size: 0.8rem;
		text-align: right;
	}
	.about {
		padding: 0 0.9rem 0.6rem 2.6rem;
		border-bottom: 1px solid #eceef1;
		font-size: 0.87rem;
		line-height: 1.45;
	}
	.about p {
		margin: 0 0 0.25rem;
		max-width: 52rem;
	}
	.about b {
		font-weight: 600;
	}
	.ok {
		color: var(--ok);
	}
	@container (max-width: 600px) {
		summary {
			flex-wrap: wrap;
		}
		.note {
			flex-basis: 100%;
			padding-left: 1.7rem;
			text-align: left;
		}
		.about {
			padding-left: 0.9rem;
		}
	}
</style>
