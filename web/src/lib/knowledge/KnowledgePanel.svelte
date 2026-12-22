<script lang="ts">
	// The panel beside the page (F-014): the concepts opened so far as tabs one under another, then the
	// text of the one picked.
	import ConceptText from './ConceptText.svelte';
	import { getKnowledge } from './state.svelte';

	const MIN = 320;
	const KEPT = 'knowledge-width';

	const knowledge = getKnowledge();
	let width = $state(Number(localStorage.getItem(KEPT)) || 430);
	let shown = $derived(knowledge.shown);
	const name = (t: { id: string; view: { title: string } | null }) => t.view?.title ?? t.id;

	function resize(to: number) {
		width = Math.round(Math.max(MIN, Math.min(to, window.innerWidth * 0.6)));
		localStorage.setItem(KEPT, String(width));
	}
	function drag(e: PointerEvent) {
		if (e.buttons & 1) resize(window.innerWidth - e.clientX);
	}
</script>

<aside aria-label="Knowledge" class="knowledge" style:--width="{width}px">
	<!-- svelte-ignore a11y_no_noninteractive_tabindex, a11y_no_noninteractive_element_interactions -- a separator that moves is a control -->
	<div
		class="edge"
		role="separator"
		aria-orientation="vertical"
		aria-label="Width of the panel"
		aria-valuenow={width}
		aria-valuemin={MIN}
		tabindex="0"
		onpointerdown={(e) => (e.preventDefault(), e.currentTarget.setPointerCapture(e.pointerId))}
		onpointermove={drag}
		onkeydown={(e) => {
			if (e.key === 'ArrowLeft') resize(width + 20);
			if (e.key === 'ArrowRight') resize(width - 20);
		}}
	></div>

	<header>
		<span class="muted">Knowledge</span>
		<button class="bare" onclick={() => knowledge.clear()} aria-label="Close the panel" title="Close the panel">×</button>
	</header>
	<ul>
		{#each knowledge.tabs as t (t.id)}
			<li class={{ on: t.id === knowledge.active }} style:--depth={t.depth}>
				<button class="tab" aria-current={t.id === knowledge.active ? 'true' : undefined} onclick={() => (knowledge.open(t.id))}>
					{#if t.depth}<span class="from" aria-hidden="true">└</span>{/if}{name(t)}
				</button>
				<button class="bare" onclick={() => knowledge.close(t.id)} aria-label="Close {name(t)}">×</button>
			</li>
		{/each}
	</ul>

	{#if shown}
		<article data-from={shown.id}>
			{#if shown.failed}
				<p class="muted">This did not load. <button class="link" onclick={() => knowledge.open(shown.id)}>Try again</button></p>
			{:else if !shown.view}
				<p class="muted">Loading…</p>
			{:else if shown.view.html === null}
				<h2>{shown.view.title}</h2>
				<p class="shut">This would give the solution away. It opens once your solution to this problem is accepted.</p>
			{:else}
				<ConceptText title={shown.view.title} html={shown.view.html} />
				{#if shown.view.problems.length}
					<p class="muted met">
						{shown.view.solved ? 'You learnt it with' : 'Learn it with'}
						{#each shown.view.problems as p, i (p.slug)}{i ? ', ' : ''}<a href="/problem/{p.slug}">{p.title}</a>{/each}.
						{#if shown.view.solved}Still not clear? Solve it once more.{/if}
					</p>
				{/if}
			{/if}
		</article>
	{/if}
</aside>

<style>
	aside {
		position: sticky;
		top: 0;
		width: var(--width);
		height: 100dvh;
		display: flex;
		flex-direction: column;
		background: var(--panel);
		border-left: 1px solid var(--border);
	}
	.edge {
		position: absolute;
		inset: 0 auto 0 0;
		width: 6px;
		cursor: col-resize;
		touch-action: none;
	}
	.edge:hover,
	.edge:focus-visible {
		background: color-mix(in srgb, var(--accent) 35%, transparent);
		outline: none;
	}
	header {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0.6rem 0.75rem 0.3rem 1.25rem;
		font-size: 0.85em;
		font-weight: 600;
	}
	ul {
		list-style: none;
		margin: 0;
		max-height: 40%;
		overflow-y: auto;
		flex-shrink: 0;
		padding: 0 0.75rem 0.6rem;
		border-bottom: 1px solid var(--border);
	}
	li {
		display: flex;
		align-items: center;
		border-radius: 6px;
		padding-left: calc(var(--depth) * 1rem);
	}
	li:hover {
		background: #f3f4f6;
	}
	li.on {
		background: #e8ecf5;
	}
	.tab {
		flex: 1;
		min-width: 0;
		text-align: left;
		background: none;
		color: var(--text);
		padding: 0.3rem 0.5rem;
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
	}
	.on .tab {
		font-weight: 600;
	}
	.from {
		color: var(--muted);
		margin-right: 0.35rem;
	}
	.bare {
		background: none;
		color: var(--muted);
		padding: 0.1rem 0.55rem;
		font-size: 1.1rem;
		line-height: 1.3;
	}
	.bare:hover {
		color: var(--text);
	}
	article {
		flex: 1;
		overflow-y: auto;
		overscroll-behavior: contain;
		container-type: inline-size; /* widgets ask how wide they may be */
		padding: 1rem 1.25rem 2rem;
	}
	h2 {
		margin: 0 0 0.6rem;
		font-size: 1.15rem;
	}
	.shut {
		border-left: 3px solid var(--warn);
		padding-left: 0.75rem;
	}
	.met {
		font-size: 0.9em;
		border-top: 1px solid var(--border);
		padding-top: 0.75rem;
	}
	.link {
		background: none;
		color: var(--accent);
		padding: 0;
	}
	/* a phone: over the page */
	@media (max-width: 800px) {
		aside {
			position: fixed;
			inset: 0;
			width: auto;
			z-index: 30;
		}
		.edge {
			display: none;
		}
	}
</style>
