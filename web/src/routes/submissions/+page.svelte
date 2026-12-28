<script lang="ts">
	import EntryTable from '$lib/EntryTable.svelte';
	import ViewTabs from '$lib/ViewTabs.svelte';
	import type { PageProps } from './$types';
	import ShortsTable from './ShortsTable.svelte';

	let { data }: PageProps = $props();

	const VIEWS = [
		{ id: 'problems', label: 'Problems', href: '/submissions' },
		{ id: 'shorts', label: 'Shorts', href: '/submissions?view=shorts' }
	];
</script>

<svelte:head>
	<title>Submissions · Lunabitat</title>
</svelte:head>

<div class="head">
	<h1>Submissions</h1>
	<ViewTabs views={VIEWS} current={data.view} />
</div>

{#if data.view === 'shorts'}
	{#key data.lang}<ShortsTable days={data.days} />{/key}
{:else}
	<EntryTable entries={data.entries} titles={data.titles}>
		{#snippet empty()}No submissions yet. Pick a problem and submit.{/snippet}
	</EntryTable>
{/if}

<style>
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
</style>
