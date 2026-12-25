<script lang="ts">
	import ConceptText from '$lib/knowledge/ConceptText.svelte';
	import type { PageProps } from './$types';
	let { data }: PageProps = $props();
	const isKey = (key: number | number[], k: number) => Array.isArray(key) && key.includes(k);
</script>

<svelte:head><title>Short questions · proof sheet</title></svelte:head>

<h1>Short questions</h1>
<p>{#each data.skills as s (s)}<a href="?skill={s}&lang={data.lang}&n=3">{s}</a> · {/each}{data.questions.length} shown</p>

<!-- eslint-disable svelte/no-at-html-tags -- rendered server-side from our own question files -->
{#if data.summary}<article class="panel"><div class="muted">See why</div><ConceptText title={data.summary.title} html={data.summary.html} /></article>{/if}
{#each data.questions as q (q.id)}
	{#each q.versions as v (v.index)}
		<article class="panel">
			<div class="muted">{q.id} #{v.index} of {q.of} · {q.kind} · {q.seconds} s · {q.composer}{q.reviewer ? `, reviewed by ${q.reviewer}` : ''}{q.also.length ? ` · also ${q.also.join(', ')}` : ''}</div>
			<div>{@html v.askHtml}</div>
			{#if v.options}
				<ul>
					{#each v.options as o, k (k)}
						<li class={{ key: isKey(v.key, k) }}>{@html o.html}{#if q.kind === 'order' && Array.isArray(v.key)} <b>({v.key.indexOf(k) + 1})</b>{/if}{#if o.slip}<span class="slip">→ {@html o.slip}</span>{/if}</li>
					{/each}
				</ul>
			{:else}
				<p class="key">= {v.key}</p>
				{#each v.slips as s (s.x)}<p class="slip">{s.x} → {@html s.html}</p>{/each}
			{/if}
			{#each v.hints as h, k (k)}<p class="slip">Hint {k + 1}: {@html h}</p>{/each}
			<p>{@html v.whyHtml}</p>
		</article>
	{/each}
{/each}

<style>
	article {
		margin-bottom: 0.8rem;
		max-width: 760px;
	}
	li {
		margin: 0.35rem 0;
	}
	.key {
		font-weight: 700;
		color: var(--ok);
	}
	.slip {
		color: var(--muted);
		font-weight: 400;
		margin-left: 0.8rem;
	}
	li :global(code) {
		white-space: pre-wrap;
	}
	li :global(.figure) {
		display: inline-block;
		margin: 0;
	}
</style>
