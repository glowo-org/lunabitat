<script lang="ts">
	// Lines of a listing to mark (D-031): a program, a log, a derivation. In a form the marked numbers go
	// into one hidden input; with `fixed` it only shows what was marked.
	import { tick } from 'svelte';

	let {
		listing,
		heading,
		field,
		value,
		fixed = false,
		right = null
	}: {
		listing: string;
		/** Names the columns of a table; no line to mark. What stands before a tab names the column of the line numbers. */
		heading?: string;
		field: string;
		/** What an input of the form holds: the draft, or what was sent. */
		value: (input: string) => string | undefined;
		fixed?: boolean;
		/** The verdict on all marks together, once judged. */
		right?: boolean | null;
	} = $props();

	const lines = $derived(listing.split('\n'));
	const heads = $derived(heading?.includes('\t') ? heading.split('\t', 2) : ['', heading ?? '']);
	// Starts from what the form holds, and is changed here from then on.
	let marked = $derived((value(`f:${field}`) ?? '').split(/[\s,]+/).filter(Boolean).map(Number));
	let root: HTMLElement | undefined = $state();

	async function toggle(n: number) {
		marked = marked.includes(n) ? marked.filter((m) => m !== n) : [...marked, n].sort((a, b) => a - b);
		await tick(); // the input holds it now: the form keeps its draft on `input`
		root?.dispatchEvent(new Event('input', { bubbles: true }));
	}
</script>

{#snippet row(text: string, n: number)}
	<span class="n" aria-hidden="true">{n}</span><code>{text || ' '}</code>
{/snippet}

<div class="marks" bind:this={root}>
	<ol class:right={right === true} class:wrong={right === false}>
		{#if heading}<li class="heading"><span class="line"><span class="n">{heads[0]}</span><code>{heads[1]}</code></span></li>{/if}
		{#each lines as text, i (i)}
			{@const on = marked.includes(i + 1)}
			<li class:on>
				{#if fixed || !text.trim()}
					<span class="line">{@render row(text, i + 1)}</span>
				{:else}
					<button type="button" class="line" aria-pressed={on} aria-label="Line {i + 1}: {text.trim()}" onclick={() => toggle(i + 1)}>{@render row(text, i + 1)}</button>
				{/if}
			</li>
		{/each}
	</ol>
	{#if !fixed}
		<input type="hidden" name="f:{field}" value={marked.join(' ')} />
		<p class="muted hint">
			{marked.length ? `Marked: ${marked.length === 1 ? 'line' : 'lines'} ${marked.join(', ')}.` : 'No line marked yet.'} Press a line to mark it, and again to take the mark away.
		</p>
	{/if}
</div>

<style>
	.marks {
		display: grid;
		gap: 0.4rem;
	}
	ol {
		list-style: none;
		margin: 0;
		padding: 0.35rem 0;
		border: 1px solid var(--border);
		border-radius: 6px;
		background: var(--code-bg, #f6f8fa);
		overflow-x: auto;
	}
	li {
		min-width: max-content;
	}
	.line {
		display: flex;
		width: 100%;
		box-sizing: border-box;
		padding: 0.05rem 0.75rem 0.05rem 0;
		border: none;
		border-left: 4px solid transparent;
		border-radius: 0;
		background: none;
		color: inherit;
		font: inherit;
		text-align: left;
	}
	.heading {
		border-bottom: 1px solid var(--border);
		color: var(--muted);
	}
	button.line {
		cursor: pointer;
	}
	@media (hover: hover) {
		li:not(.on) button.line:hover {
			background: rgb(37 99 235 / 8%);
		}
	}
	/* a finger needs more room than a mouse */
	@media (pointer: coarse) {
		button.line {
			padding-block: 0.3rem;
		}
	}
	button.line:focus-visible {
		outline: 2px solid #2563eb;
		outline-offset: -2px;
	}
	.on .line {
		border-left-color: #ea580c;
		background: rgb(234 88 12 / 14%);
	}
	ol.right {
		border-color: #16a34a;
		box-shadow: 0 0 0 1px #16a34a;
	}
	.n {
		flex: none;
		width: 2.2rem;
		margin-right: 0.8rem;
		text-align: right;
		color: var(--muted);
		user-select: none;
		font-family: var(--mono, monospace);
		font-size: 0.85em;
		line-height: 1.7;
	}
	code {
		padding: 0;
		border: none;
		background: none;
		white-space: pre;
		font-size: 0.85em;
		line-height: 1.7;
	}
	.hint {
		margin: 0;
		font-size: 0.85em;
	}
</style>
