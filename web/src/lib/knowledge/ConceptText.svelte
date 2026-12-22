<script lang="ts">
	// One concept: in the panel (F-014), and on the proof sheets.
	import { widgets } from '$lib/widgets';

	let { title, html }: { title: string; html: string } = $props();
</script>

<h2>{title}</h2>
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
		.katex-display {
			margin: 0.7rem 0;
			overflow-x: auto;
			overflow-y: hidden;
		}
	}
</style>
