<script lang="ts">
	// The panel beside the page (F-014): the concepts opened so far, each a card that folds and closes on
	// its own, one under another so that several can be read together. Put aside, it leaves a button.
	import ConceptText from './ConceptText.svelte';
	import { getKnowledge } from './state.svelte';

	const MIN = 320;
	const KEPT = 'knowledge-width';

	const knowledge = getKnowledge();
	let width = $state(Number(localStorage.getItem(KEPT)) || 440);

	function resize(to: number) {
		width = Math.round(Math.max(MIN, Math.min(to, window.innerWidth * 0.6)));
		localStorage.setItem(KEPT, String(width));
	}
	function drag(e: PointerEvent) {
		if (e.buttons & 1) resize(document.documentElement.clientWidth - e.clientX); // without the scrollbar
	}

	/** Bring the card that was asked for into view, and mark it for a moment. */
	function show(card: HTMLElement) {
		const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
		card.scrollIntoView({ block: 'nearest', behavior: still ? 'auto' : 'smooth' });
		const ring = getComputedStyle(card).getPropertyValue('--accent');
		card.animate([{ outline: `2px solid ${ring}` }, { outline: '2px solid transparent' }], { duration: 1100, easing: 'ease-in' });
	}
</script>

{#snippet icon()}
	<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 3h12v10H2zM10 3v10" /></svg>
{/snippet}

{#if knowledge.shown}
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
			<span>Knowledge</span>
			<button class="bare" onclick={() => knowledge.hide(true)} aria-label="Hide the knowledge panel" title="Hide">{@render icon()}</button>
		</header>

		<div class="cards">
			{#each knowledge.cards as c (c.id)}
				{@const name = c.view?.title ?? c.id}
				{@const loaded = c.failed || !!c.view}
				{@const id = c.id}
				<section
					data-from={id}
					aria-label={name}
					{@attach (card: HTMLElement) => {
						if (loaded && knowledge.asked?.id === id) show(card);
					}}
				>
					<div class="top">
						<button class="name" aria-expanded={c.open} onclick={() => knowledge.fold(id)}>
							<svg viewBox="0 0 16 16" aria-hidden="true" class={{ open: c.open }}><path d="M6.5 3.5 11 8l-4.5 4.5" /></svg>
							{name}
						</button>
						<button class="bare" onclick={() => knowledge.close(id)} aria-label="Close {name}" title="Close">
							<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 4.5l7 7M11.5 4.5l-7 7" /></svg>
						</button>
					</div>
					{#if c.open}
						<div class="body">
							{#if c.failed}
								<p class="muted">This did not load. <button class="link" onclick={() => knowledge.open(id)}>Try again</button></p>
							{:else if !c.view}
								<p class="muted">Loading…</p>
							{:else if c.view.html === null}
								<p class="shut">
									<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 7.5h8V13H4zM5.5 7.5v-2a2.5 2.5 0 0 1 5 0v2" /></svg>
									This would give the solution away. It opens once your solution to this problem is accepted.
								</p>
							{:else}
								<ConceptText html={c.view.html} />
								{#if c.view.problems.length}
									<p class="muted met">
										{c.view.solved ? 'You learnt it with' : 'Learn it with'}
										{#each c.view.problems as p, i (p.slug)}{i ? ', ' : ''}<a href="/problem/{p.slug}">{p.title}</a>{/each}.
										{#if c.view.solved}Still not clear? Solve it once more.{/if}
									</p>
								{/if}
							{/if}
						</div>
					{/if}
				</section>
			{/each}
		</div>
	</aside>
{:else if knowledge.cards.length}
	<div class="back">
		<button class="bare" onclick={() => knowledge.hide(false)} aria-label="Show the knowledge panel: {knowledge.cards.length} open" title="Knowledge">
			{@render icon()}<span class="count">{knowledge.cards.length}</span>
		</button>
	</div>
{/if}

<style>
	aside {
		position: sticky;
		top: 0;
		flex: none;
		width: var(--width);
		height: 100dvh;
		display: flex;
		flex-direction: column;
		background: #eceef2;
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
	svg {
		width: 1.05rem;
		height: 1.05rem;
		flex: none;
		fill: none;
		stroke: currentColor;
		stroke-width: 1.4;
		stroke-linecap: round;
		stroke-linejoin: round;
	}
	button {
		background: none;
		color: inherit;
	}
	.bare {
		position: relative;
		flex: none;
		color: var(--muted);
		padding: 0.35rem;
		line-height: 0;
		border-radius: 6px;
	}
	.bare:hover {
		background: #e0e3e9;
		color: var(--text);
	}
	header {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0.7rem 0.7rem 0.5rem 1.25rem;
		font-weight: 600;
	}
	.cards {
		flex: 1;
		min-height: 0;
		overflow-y: auto;
		overscroll-behavior: contain;
		scrollbar-width: thin;
		padding: 0.15rem 0.85rem 2rem;
	}
	section {
		background: var(--panel);
		border-radius: 10px;
		box-shadow:
			0 0 0 1px rgb(20 30 50 / 0.07),
			0 1px 2px rgb(20 30 50 / 0.08);
		scroll-margin: 0.45rem;
	}
	section + section {
		margin-top: 0.65rem;
	}
	.top {
		display: flex;
		align-items: flex-start;
		gap: 0.25rem;
		padding: 0.35rem 0.4rem 0.35rem 0.5rem;
	}
	.top .bare {
		margin-top: 0.1rem;
	}
	.name {
		flex: 1;
		min-width: 0;
		display: flex;
		align-items: flex-start;
		gap: 0.45rem;
		padding: 0.3rem 0.1rem;
		text-align: left;
		font-weight: 600;
		line-height: 1.4;
	}
	.name svg {
		width: 0.9rem;
		height: 1.4em;
		color: var(--muted);
		transition: rotate 0.15s;
	}
	.name svg.open {
		rotate: 90deg;
	}
	.body {
		container-type: inline-size; /* widgets ask how wide they may be */
		padding: 0.1rem 1.15rem 1.25rem;
	}
	.body p {
		margin: 0;
	}
	.shut {
		display: grid;
		justify-items: center;
		gap: 0.5rem;
		padding: 1.5rem 1.25rem;
		text-align: center;
		color: var(--muted);
		background: #f6f7f9;
		border-radius: 8px;
	}
	.body .met {
		margin-top: 1rem;
		padding-top: 0.75rem;
		font-size: 0.9em;
		border-top: 1px solid var(--border);
	}
	.link {
		color: var(--accent);
		padding: 0;
	}
	/* put aside: only the button, where the panel had it */
	.back {
		position: sticky;
		top: 0;
		flex: none;
		padding: 0.7rem 0.7rem 0 0;
	}
	.count {
		position: absolute;
		top: -0.15rem;
		right: -0.2rem;
		min-width: 1rem;
		padding: 0 0.25rem;
		border-radius: 0.5rem;
		background: var(--accent);
		color: #fff;
		font-size: 0.7rem;
		font-weight: 600;
		line-height: 1rem;
		text-align: center;
	}
	@media (prefers-reduced-motion: reduce) {
		.name svg {
			transition: none;
		}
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
		.back {
			position: fixed;
			inset: 0 0 auto auto;
			z-index: 25;
			padding: 0.4rem 0.7rem 0 0;
		}
	}
</style>
