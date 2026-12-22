<script lang="ts">
	import 'katex/dist/katex.min.css';
	import '../app.css';
	import { afterNavigate } from '$app/navigation';
	import { page } from '$app/state';
	import KnowledgePanel from '$lib/knowledge/KnowledgePanel.svelte';
	import { Knowledge, setKnowledge } from '$lib/knowledge/state.svelte';
	import Sidebar from '$lib/Sidebar.svelte';
	import type { OpenProblem } from '$lib/types';
	import type { LayoutProps } from './$types';

	let { data, children }: LayoutProps = $props();

	// Three parts side by side (F-014): the sidebar, the page, and what the page assumes one knows.
	const knowledge = setKnowledge(new Knowledge());
	let open = $derived<OpenProblem[]>(data.open); // the server's list, or a newer one from /open

	let marked = $derived(
		`:is(${knowledge.cards.filter((c) => c.open).map((c) => `.concept[data-concept="${c.id}"]`).join()}){background:#e0e8f7;border-bottom-style:solid}`
	);

	let told = '';
	afterNavigate(({ type }) => {
		const slug = page.params.slug ?? null;
		const sheet = page.url.pathname.startsWith('/dev/');
		knowledge.at(slug ?? page.route.id ?? '', slug, sheet ? (page.url.searchParams.get('lang') ?? 'en') : null, type === 'enter' && !!slug);
		// the problem on screen joins the sidebar, and again once an attempt at it starts
		const at = slug && data.user && !sheet ? `${slug}${page.params.id ? '/attempt' : ''}` : '';
		if (at && at !== told) tell('POST', slug!);
		told = at;
	});

	async function tell(method: 'POST' | 'DELETE', slug: string) {
		const res = await fetch('/open', { method, headers: { 'content-type': 'application/json' }, body: JSON.stringify({ slug }) }).catch(() => null);
		if (res?.ok && res.headers.get('content-type')?.includes('json')) open = await res.json();
	}

	/** Links to concepts are written by the server as buttons (server/markdown.ts), on any page and in the panel. */
	function onclick(e: Event) {
		const link = (e.target as Element).closest<HTMLElement>('[data-concept]');
		if (link) knowledge.open(link.dataset.concept!, link.closest<HTMLElement>('[data-from]')?.dataset.from);
		return !!link;
	}
	function onkeydown(e: KeyboardEvent) {
		if ((e.key === 'Enter' || e.key === ' ') && onclick(e)) e.preventDefault();
	}
</script>

<svelte:head>
	<title>Lunabitat</title>
	<!-- the words on the page whose card is open; the pages themselves are plain HTML from the server -->
	{#if knowledge.shown}
		<svelte:element this={'style'}>{marked}</svelte:element>
	{/if}
</svelte:head>

<svelte:document {onclick} {onkeydown} />

<div class="shell">
	{#if data.user}
		<Sidebar user={data.user} lang={data.lang} {open} folded={data.folded} onremove={(slug) => tell('DELETE', slug)} />
	{/if}
	<main>
		<div class="inner">
			{@render children()}
		</div>
	</main>
	{#if knowledge.cards.length}<KnowledgePanel />{/if}
</div>

<style>
	.shell {
		display: flex;
		align-items: flex-start;
		min-height: 100dvh;
	}
	/* pages ask how wide this column is (@container), which the sidebar and the panel change, not the window */
	main {
		flex: 1;
		min-width: 0;
		container-type: inline-size;
	}
	.inner {
		max-width: 1200px;
		margin: 0 auto;
		padding: 1.25rem 1rem 3rem;
	}
	@media (max-width: 800px) {
		.shell {
			display: block;
		}
	}
</style>
