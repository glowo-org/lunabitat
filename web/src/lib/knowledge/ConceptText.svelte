<script lang="ts">
	// One concept: in the panel (F-014), and on the proof sheets.
	import { widgets } from '$lib/widgets';

	/** `title` only where nothing above it says it. */
	let { title, html }: { title?: string; html: string } = $props();
</script>

{#if title}<h2>{title}</h2>{/if}
<div class="text" {@attach widgets(html)}>
	<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from our own concept files -->
	{@html html}
</div>

<style>
	h2 {
		margin: 0 0 0.6rem;
		font-size: 1.15rem;
	}
	.text :global {
		> :first-child {
			margin-top: 0;
		}
		ul,
		ol {
			padding-left: 1.2rem;
		}
		li {
			margin: 0.3rem 0;
		}
		.figure {
			margin: 0.9rem 0;
		}
		table {
			border-collapse: collapse;
		}
		th,
		td {
			border: 1px solid var(--border);
			padding: 0.25rem 0.6rem;
			text-align: left;
		}
		.katex-display {
			margin: calc(0.7rem - 10px) 0;
		}
	}
</style>
