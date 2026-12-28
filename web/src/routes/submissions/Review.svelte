<script lang="ts">
	// A short question answered before, as it stood then: the options with the key and what was picked,
	// the mistake it shows, and why. Nothing here can be answered.
	import { getKnowledge } from '$lib/knowledge/state.svelte';
	import type { ShortReview } from '$lib/types';

	let { review: r }: { review: ShortReview } = $props();

	const knowledge = getKnowledge(); // See why opens the skill there
	let picked = $derived(Array.isArray(r.answer) ? r.answer : []);
	/** The options from top to bottom: steps to put in order stand as they were put. */
	let shown = $derived(!r.options ? [] : r.kind === 'order' ? (r.answer === null || r.changed ? (r.key ?? []) : picked) : r.options.map((_, i) => i));

	function mark(i: number, place: number): 'right' | 'wrong' | '' {
		if (r.kind === 'order') return r.changed || r.answer === null ? '' : r.key?.[place] === i ? 'right' : 'wrong';
		return r.key?.includes(i) ? 'right' : !r.changed && picked.includes(i) ? 'wrong' : '';
	}
</script>

<!-- eslint-disable svelte/no-at-html-tags -- rendered server-side from our own question files -->
<div class="review">
	<div class="ask">{@html r.askHtml}</div>
	{#if r.options}
		<ul class={{ pictures: r.options[0].includes('<figure') }}>
			{#each shown as i, place (i)}
				{@const m = mark(i, place)}
				<li class={m}>
					{#if r.kind === 'order'}<span class="n">{place + 1}</span>{/if}
					<span class="text">{@html r.options[i]}</span>
					{#if r.kind === 'order'}
						{#if m}<span class="sign">{m === 'right' ? '✓' : `belongs at ${(r.key?.indexOf(i) ?? 0) + 1}`}</span>{/if}
					{:else}
						<span class="sign">{#if !r.changed && picked.includes(i)}<span class="yours">your answer</span>{/if}{m === 'right' ? ' ✓' : m === 'wrong' ? ' ✗' : ''}</span>
					{/if}
				</li>
			{/each}
		</ul>
	{:else}
		{@const right = r.answer === r.value}
		<p>
			{#if r.answer !== null && !r.changed}<span class={right ? 'ok' : 'bad'}>Your answer: <b>{r.answer}</b> {right ? '✓' : '✗'}</span>{/if}
			{#if !right || r.changed}<span>It is <b>{r.value}</b></span>{/if}
		</p>
	{/if}
	{#if r.changed}<p class="muted">This question was rewritten after you answered it, so your answer is not shown.</p>{/if}
	{#if r.slipHtml}<p>{@html r.slipHtml}</p>{/if}
	<div class="why">{@html r.whyHtml}</div>
	<p class="foot"><button onclick={() => knowledge.open(r.skill)}>See why</button>{#if r.composer}<span class="muted">composed by {r.composer}</span>{/if}</p>
</div>

<style>
	.review {
		max-width: 680px;
	}
	.ask :global(p) {
		margin: 0 0 0.7rem;
	}
	.ask :global(.figure) {
		margin: 0.6rem 0;
	}
	ul {
		list-style: none;
		margin: 0 0 0.8rem;
		padding: 0;
		display: grid;
		gap: 0.4rem;
	}
	ul.pictures {
		grid-template-columns: repeat(2, 1fr);
	}
	li {
		display: flex;
		align-items: center;
		gap: 0.7rem;
		padding: 0.4rem 0.75rem;
		border: 1px solid #c9ced6;
		border-radius: 6px;
		background: #fff;
	}
	li.right {
		border-color: #6dbb6d;
		background: #e6f5e6;
	}
	li.wrong {
		border-color: #e29a94;
		background: #fdeceb;
	}
	.pictures li {
		flex-direction: column;
	}
	li :global(.figure) {
		margin: 0;
	}
	li :global(code) {
		white-space: pre-wrap;
	}
	.n {
		font-weight: 700;
		color: var(--accent);
	}
	.text {
		flex: 1;
		min-width: 0;
		overflow-x: auto;
		overflow-y: hidden;
	}
	.sign {
		flex: none;
		font-weight: 700;
	}
	.right .sign {
		color: var(--ok);
	}
	.wrong .sign {
		color: var(--bad);
	}
	.yours {
		font-weight: 400;
		font-size: 0.85em;
	}
	p {
		margin: 0 0 0.6rem;
	}
	p span + span {
		margin-left: 1rem;
	}
	.ok {
		color: var(--ok);
	}
	.bad {
		color: var(--bad);
	}
	.why :global(p) {
		margin: 0 0 0.6rem;
	}
	.foot {
		display: flex;
		align-items: center;
		gap: 1rem;
		margin: 0.8rem 0 0;
		font-size: 0.85rem;
	}
	.foot button {
		padding: 0.3rem 0.9rem;
		background: #fff;
		color: var(--accent);
		border: 1px solid var(--border);
	}
</style>
