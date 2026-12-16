<!-- The content language of statements and checkpoint pages (D-021); the interface stays English. -->
<script lang="ts">
	import { page } from '$app/state';
	import { CONTENT_LANGS, type ContentLang } from '$lib/types';

	let { langs, lang }: { langs: ContentLang[]; lang: ContentLang } = $props();
	let next = $derived(page.url.pathname + page.url.search);
</script>

{#if langs.length > 1}
	<span class="langs" aria-label="Language of the problem's text">
		{#each langs as l, i (l)}
			{#if i}<span class="muted">·</span>{/if}
			{#if l === lang}
				<strong>{CONTENT_LANGS[l]}</strong>
			{:else}
				<a href="/lang?to={l}&next={encodeURIComponent(next)}" data-sveltekit-reload>{CONTENT_LANGS[l]}</a>
			{/if}
		{/each}
	</span>
{/if}

<style>
	.langs {
		display: inline-flex;
		gap: 0.35rem;
		align-items: baseline;
		font-size: 0.9em;
	}
</style>
