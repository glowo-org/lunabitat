<script lang="ts">
	import ConceptText from '$lib/knowledge/ConceptText.svelte';

	let { data } = $props();

	// The height of the laid-out sheet, as on /dev/pages, for a screenshot as tall as it.
	$effect(() => {
		void data.concepts;
		requestAnimationFrame(() => (document.body.dataset.height = String(document.documentElement.scrollHeight)));
	});
</script>

<svelte:head><title>Concepts · proof sheet</title></svelte:head>

<p class="ids">
	<a href="?lang={data.lang}">all</a>
	{#each data.ids as id (id)}{' · '}<a href="?id={id}&lang={data.lang}">{id}</a>{/each}
</p>

<!-- as wide as the panel opens -->
<div class="sheet">
	{#each data.concepts as c (c.id)}
		<article class="panel">
			<div class="muted id">{c.id}</div>
			<ConceptText title={c.title} html={c.html} />
		</article>
	{/each}
</div>

<style>
	.ids {
		font-size: 0.85em;
	}
	.sheet {
		display: grid;
		grid-template-columns: repeat(auto-fill, 26rem);
		gap: 1rem;
		align-items: start;
	}
	.id {
		font: 0.8em var(--mono);
	}
</style>
