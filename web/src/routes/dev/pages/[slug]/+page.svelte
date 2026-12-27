<script lang="ts">
	import Marks from '$lib/Marks.svelte';
	import Place from '$lib/Place.svelte';
	import { widgets } from '$lib/widgets';

	let { data } = $props();

	// The height of the laid-out sheet, for web/scripts/proof-sheet.mjs to size its screenshot.
	$effect(() => {
		void data.pages;
		requestAnimationFrame(() => {
			document.body.dataset.height = String(document.documentElement.scrollHeight);
		});
	});
</script>

<svelte:head><title>{data.title} · proof sheet</title></svelte:head>

<header class="panel" data-count={data.count}>
	<h1>{data.title} <span class="muted">· proof sheet</span></h1>
	{#if data.variants}
		<p>
			Variant {data.variant} of {data.variants}:
			{#if data.variant}<a href="?v={data.variant - 1}&lang={data.lang}">previous</a>{/if}
			{#if data.variant !== null && data.variant < data.variants - 1}<a href="?v={data.variant + 1}&lang={data.lang}">next</a>{/if}
		</p>
	{/if}
</header>

{#each data.pages as page (page.title)}
	<article class="panel">
		<h2 class="muted">{page.title}</h2>
		<div class="statement" {@attach widgets(page.html)}>
			{@html page.html}
		</div>
		{#each page.fields ?? [] as f (f.name)}
			<p class="muted form">On the submit page: {@html f.labelHtml}</p>
			{#if f.handles}<Place handles={f.handles} field={f.name} value={() => undefined} />{:else if f.listing}<Marks listing={f.listing} heading={f.heading} field={f.name} value={() => undefined} />{/if}
		{/each}
	</article>
{/each}

<style>
	article {
		margin-top: 1rem;
	}
	h2 {
		font-size: 0.95rem;
		margin: 0 0 0.5rem;
	}
	.form {
		margin: 1rem 0 0.3rem;
		border-top: 1px solid var(--border);
		padding-top: 0.6rem;
	}
	header p a {
		margin-left: 0.6rem;
	}
</style>
