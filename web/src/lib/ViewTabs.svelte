<script lang="ts">
	// The views of one page, side by side: each has an address of its own, and going between them
	// leaves no trail behind the back button.
	let { views, current }: { views: { id: string; label: string; href: string }[]; current: string } = $props();
</script>

<nav aria-label="View">
	{#each views as v (v.id)}
		<a href={v.href} aria-current={v.id === current ? 'page' : undefined} data-sveltekit-replacestate data-sveltekit-noscroll>{v.label}</a>
	{/each}
</nav>

<style>
	nav {
		display: inline-flex;
		border: 1px solid var(--border);
		border-radius: 6px;
		overflow: hidden;
		background: var(--panel);
	}
	a {
		padding: 0.35rem 0.9rem;
		color: var(--muted);
		font-weight: 600;
		text-decoration: none;
	}
	a[aria-current] {
		background: var(--text);
		color: #fff;
	}
</style>
