<script lang="ts">
	import 'katex/dist/katex.min.css';
	import '../app.css';
	import { afterNavigate } from '$app/navigation';
	import { page } from '$app/state';
	import type { LayoutProps } from './$types';

	let { data, children }: LayoutProps = $props();

	let menuOpen = $state(false);

	afterNavigate(() => {
		menuOpen = false;
	});

	function closeOnOutsideClick(event: MouseEvent) {
		if (menuOpen && !(event.target as Element).closest('.account')) menuOpen = false;
	}

	// The content language (D-021): one toggle in the top bar, for every problem that has a translation.
	let next = $derived(page.url.pathname + page.url.search);
	let other = $derived(data.lang === 'vi' ? 'en' : 'vi');

	const links = [
		{ href: '/', label: 'Problemset' },
		{ href: '/roadmap', label: 'Roadmap' },
		{ href: '/shorts', label: 'Shorts' },
		{ href: '/submissions', label: 'Submissions' },
		{ href: '/stats', label: 'Statistics' }
	];
</script>

<svelte:head>
	<title>Lunabitat</title>
</svelte:head>

<svelte:window
	onclick={closeOnOutsideClick}
	onkeydown={(event) => {
		if (event.key === 'Escape') menuOpen = false;
	}}
/>

<header>
	<div class="inner">
		<a class="brand" href="/">Lunabitat</a>
		<nav>
			{#each data.user ? links : [] as link (link.href)}
				<a href={link.href} class={{ active: page.url.pathname === link.href }}>{link.label}</a>
			{/each}
		</nav>
		{#if data.user}
			<div class="account">
				<a
					class="lang"
					href="/lang?to={other}&next={encodeURIComponent(next)}"
					data-sveltekit-reload
					title={data.lang === 'vi' ? 'Problems in Vietnamese where translated. Switch to English' : 'Problems in English. Switch to Vietnamese where translated'}
					aria-label={data.lang === 'vi' ? 'Content language: Vietnamese. Switch to English' : 'Content language: English. Switch to Vietnamese'}
				>
					<span class={{ on: data.lang !== 'vi' }}>EN</span><span class={{ on: data.lang === 'vi' }}>VI</span>
				</a>
				<button
					class="user"
					aria-haspopup="menu"
					aria-expanded={menuOpen}
					onclick={() => (menuOpen = !menuOpen)}
				>
					{data.user.username} <span class="caret">▾</span>
				</button>
				{#if menuOpen}
					<div class="menu" role="menu">
						<form method="POST" action="/logout">
							<button role="menuitem">Log out</button>
						</form>
					</div>
				{/if}
			</div>
		{/if}
	</div>
</header>

<main>
	{@render children()}
</main>

<style>
	header {
		background: var(--panel);
		border-bottom: 1px solid var(--border);
	}
	.inner,
	main {
		max-width: 1200px;
		margin: 0 auto;
		padding: 0 1rem;
	}
	.inner {
		display: flex;
		align-items: center;
		gap: 2rem;
		height: 3.25rem;
	}
	.brand {
		font-weight: 700;
		font-size: 1.2rem;
		color: var(--text);
	}
	nav {
		display: flex;
		gap: 1.25rem;
	}
	nav a {
		color: var(--muted);
		font-weight: 500;
	}
	nav a.active {
		color: var(--accent);
	}
	.account {
		margin-left: auto;
		position: relative;
		display: flex;
		align-items: center;
		gap: 0.75rem;
	}
	.lang {
		display: inline-flex;
		border: 1px solid var(--border);
		border-radius: 999px;
		padding: 2px;
		font-size: 0.78rem;
		font-weight: 600;
		letter-spacing: 0.02em;
		text-decoration: none;
	}
	.lang span {
		padding: 0.1rem 0.55rem;
		border-radius: 999px;
		color: var(--muted);
	}
	.lang span.on {
		background: var(--accent);
		color: #fff;
	}
	.lang:hover span:not(.on) {
		color: var(--text);
	}
	.user {
		background: none;
		color: var(--text);
		font-weight: 600;
		padding: 0.3rem 0.5rem;
	}
	.user:hover,
	.user[aria-expanded='true'] {
		background: #eef0f3;
	}
	.caret {
		font-size: 0.75em;
		color: var(--muted);
	}
	.menu {
		position: absolute;
		right: 0;
		top: calc(100% + 0.3rem);
		min-width: 9rem;
		background: var(--panel);
		border: 1px solid var(--border);
		border-radius: 6px;
		box-shadow: 0 6px 18px rgb(0 0 0 / 0.08);
		padding: 0.3rem;
		z-index: 10;
	}
	.menu button {
		width: 100%;
		text-align: left;
		background: none;
		color: var(--text);
		padding: 0.4rem 0.6rem;
	}
	.menu button:hover {
		background: #eef0f3;
	}
	main {
		padding-top: 1.25rem;
		padding-bottom: 3rem;
	}
	/* a phone: the pages' links get a row of their own */
	@media (max-width: 640px) {
		.inner {
			flex-wrap: wrap;
			height: auto;
			gap: 0 1rem;
			justify-content: space-between;
			padding-top: 0.5rem;
		}
		nav {
			order: 1;
			flex: 1 0 100%;
			justify-content: space-between;
			gap: 0.4rem;
			font-size: 0.87rem;
		}
	}
</style>
