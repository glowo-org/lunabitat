<script lang="ts">
	// The bar on the left (F-014): the pages, the problems being solved under their subject, and the
	// account. Folded, it keeps the pages' icons; on a phone it is a bar on top that opens downwards.
	import { afterNavigate } from '$app/navigation';
	import { page } from '$app/state';
	import { GROUPS } from '$lib/subjects';
	import type { ContentLang, OpenProblem } from '$lib/types';

	let { user, lang, open, folded, onremove }: {
		user: { username: string };
		lang: ContentLang;
		open: OpenProblem[];
		folded: boolean;
		onremove: (slug: string) => void;
	} = $props();

	// svelte-ignore state_referenced_locally -- how it was when the page loaded; from then on the button decides
	let small = $state(folded);
	/** On a phone: whether it is open. */
	let drawer = $state(false);
	afterNavigate(() => (drawer = false));

	function toggle() {
		if (window.matchMedia('(max-width: 800px)').matches) drawer = !drawer;
		else {
			small = !small;
			document.cookie = `sidebar=${small ? 'folded' : 'open'}; path=/; max-age=31536000; samesite=lax`;
		}
	}

	const links = [
		{ href: '/', label: 'Problemset', icon: 'M3 4h10M3 8h10M3 12h6' },
		{ href: '/roadmap', label: 'Roadmap', icon: 'M4 3v7a3 3 0 0 0 3 3h5M4 5h5a2 2 0 0 1 2 2v0M12 11l2 2-2 2M9 5l0 0' },
		{ href: '/shorts', label: 'Shorts', icon: 'M9 1.5 3.5 9H8l-1 5.5L12.5 7H8z' },
		{ href: '/submissions', label: 'Submissions', icon: 'M2.5 4l1.2 1.2L6 3M2.5 11l1.2 1.2L6 10M8.5 4.5h5M8.5 11.5h5' },
		{ href: '/stats', label: 'Statistics', icon: 'M3 13V8M8 13V3M13 13V6' }
	];

	let groups = $derived([
		...GROUPS.map((g) => ({ ...g, problems: open.filter((p) => p.subject === g.id) })),
		{ id: 'other', label: 'Other', problems: open.filter((p) => !GROUPS.some((g) => g.id === p.subject)) }
	].filter((g) => g.problems.length));
	let here = $derived(page.params.slug ?? page.data.submission?.slug ?? null);

	// The content language (D-021): one switch for every problem that has a translation.
	let next = $derived(page.url.pathname + page.url.search);
	let other = $derived(lang === 'vi' ? 'en' : 'vi');
</script>

<aside class={['sidebar', { small, drawer }]} aria-label="Sidebar">
	<div class="head">
		<button class="fold" onclick={toggle} aria-label={small ? 'Unfold the sidebar' : 'Fold the sidebar'} aria-expanded={!small} title={small ? 'Unfold the sidebar' : 'Fold the sidebar'}>
			<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 3h12v10H2zM6 3v10" /></svg>
		</button>
		<a class="brand" href="/">Lunabitat</a>
	</div>

	<div class="body">
		<nav aria-label="Pages">
			{#each links as l (l.href)}
				<a href={l.href} aria-current={page.url.pathname === l.href ? 'page' : undefined} title={small ? l.label : undefined}>
					<svg viewBox="0 0 16 16" aria-hidden="true"><path d={l.icon} /></svg>
					<span class="label">{l.label}</span>
				</a>
			{/each}
		</nav>

		<div class="problems">
			{#each groups as g (g.id)}
				<section aria-label={g.label}>
					<h2>{g.label}</h2>
					<ul>
						{#each g.problems as p (p.slug)}
							<li class={{ on: p.slug === here }}>
								<a
									href={p.attempt ? `/problem/${p.slug}/attempt/${p.attempt.id}` : `/problem/${p.slug}`}
									aria-current={p.slug === here ? 'true' : undefined}
									title={p.title}
								>
									{p.title}
								</a>
								{#if p.solved && !p.attempt}
									<span class="state ok" title="Solved">✓</span>
								{:else if p.attempt}
									<span class="state" title="Checkpoints passed in this attempt">{p.attempt.passed}/{p.attempt.checkpoints}</span>
								{/if}
								<button onclick={() => onremove(p.slug)} aria-label="Take {p.title} out of the list" title="Take out of the list">×</button>
							</li>
						{/each}
					</ul>
				</section>
			{:else}
				<p class="muted hint">The problems you open and have not solved yet are kept here.</p>
			{/each}
		</div>

		<div class="foot">
			<a
				class="lang"
				href="/lang?to={other}&next={encodeURIComponent(next)}"
				data-sveltekit-reload
				title={lang === 'vi' ? 'Problems in Vietnamese where translated. Switch to English' : 'Problems in English. Switch to Vietnamese where translated'}
				aria-label={lang === 'vi' ? 'Content language: Vietnamese. Switch to English' : 'Content language: English. Switch to Vietnamese'}
			>
				<span class={{ on: lang !== 'vi' }}>EN</span><span class={{ on: lang === 'vi' }}>VI</span>
			</a>
			<form method="POST" action="/logout">
				<span class="user" title={user.username}>{user.username}</span>
				<button aria-label="Log out" title="Log out">
					<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 2.5H3v11h3M10 5l3 3-3 3M13 8H6.5" /></svg>
				</button>
			</form>
		</div>
	</div>
</aside>

<style>
	aside {
		position: sticky;
		top: 0;
		width: 15.5rem;
		height: 100dvh;
		display: flex;
		flex-direction: column;
		background: #fbfbfc;
		border-right: 1px solid var(--border);
	}
	svg {
		width: 1.05rem;
		height: 1.05rem;
		flex: none;
		fill: none;
		stroke: currentColor;
		stroke-width: 1.4;
		stroke-linecap: round;
		stroke-linejoin: round;
	}
	button {
		background: none;
		color: var(--muted);
		padding: 0.35rem;
		line-height: 0;
		border-radius: 6px;
	}
	button:hover {
		background: #eceef2;
		color: var(--text);
	}
	.head {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		padding: 0.7rem 0.7rem 0.5rem;
	}
	.brand {
		font-weight: 700;
		font-size: 1.1rem;
		color: var(--text);
		text-decoration: none;
	}
	.body {
		flex: 1;
		min-height: 0;
		display: flex;
		flex-direction: column;
	}
	nav {
		display: grid;
		padding: 0 0.5rem 0.75rem;
	}
	nav a {
		display: flex;
		align-items: center;
		gap: 0.65rem;
		padding: 0.35rem 0.55rem;
		border-radius: 6px;
		color: var(--text);
		text-decoration: none;
	}
	nav a svg {
		color: var(--muted);
	}
	nav a:hover,
	li:hover {
		background: #f0f1f4;
	}
	nav a[aria-current],
	li.on {
		background: #e6eaf3;
	}
	nav a[aria-current],
	nav a[aria-current] svg {
		color: var(--accent);
	}
	.problems {
		flex: 1;
		min-height: 0;
		overflow-y: auto;
		padding: 0 0.5rem;
	}
	h2 {
		margin: 0.5rem 0.55rem 0.2rem;
		font-size: 0.8rem;
		font-weight: 500;
		color: var(--muted);
	}
	ul {
		list-style: none;
		margin: 0 0 0.75rem;
		padding: 0;
	}
	li {
		display: flex;
		align-items: center;
		border-radius: 6px;
		padding-right: 0.3rem;
	}
	li a {
		flex: 1;
		min-width: 0;
		padding: 0.28rem 0.55rem;
		font-size: 0.93em;
		color: var(--text);
		text-decoration: none;
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
	}
	.state {
		font-size: 0.8em;
		color: var(--muted);
		padding: 0 0.3rem;
	}
	.ok {
		color: var(--ok);
	}
	/* the cross takes the place of the state under the pointer or the focus */
	li button {
		display: none;
		padding: 0.1rem 0.35rem;
		line-height: 1.2;
	}
	li:hover button,
	li:focus-within button {
		display: block;
	}
	li:hover .state,
	li:focus-within .state {
		display: none;
	}
	.hint {
		margin: 0.5rem 0.55rem;
		font-size: 0.85em;
	}
	.foot {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 0.5rem;
		padding: 0.6rem 0.7rem;
		border-top: 1px solid var(--border);
	}
	form {
		display: flex;
		align-items: center;
		gap: 0.25rem;
		min-width: 0;
		margin: 0;
	}
	.user {
		font-weight: 600;
		font-size: 0.93em;
		overflow: hidden;
		text-overflow: ellipsis;
		white-space: nowrap;
	}
	.lang {
		display: inline-flex;
		flex: none;
		border: 1px solid var(--border);
		border-radius: 999px;
		padding: 2px;
		font-size: 0.75rem;
		font-weight: 600;
		letter-spacing: 0.02em;
		text-decoration: none;
		background: var(--panel);
	}
	.lang span {
		padding: 0.1rem 0.5rem;
		border-radius: 999px;
		color: var(--muted);
	}
	.lang span.on {
		background: var(--accent);
		color: #fff;
	}

	@media (min-width: 801px) {
		.small {
			width: 3.3rem;
		}
		.small :is(.brand, .label, .user, .problems) {
			display: none;
		}
		.small .foot {
			margin-top: auto;
			flex-direction: column;
			border-top: 0;
			padding: 0.6rem 0;
		}
		.small .lang {
			flex-direction: column;
			border-radius: 10px;
		}
	}
	@media (max-width: 800px) {
		aside {
			width: auto;
			height: auto;
			z-index: 20;
			border-right: 0;
			border-bottom: 1px solid var(--border);
		}
		.head {
			padding: 0.4rem 0.7rem;
		}
		.body {
			display: none;
		}
		.drawer .body {
			display: flex;
			position: absolute;
			inset: 100% 0 auto;
			max-height: calc(100dvh - 3rem);
			background: inherit;
			border-bottom: 1px solid var(--border);
			box-shadow: 0 8px 20px rgb(0 0 0 / 0.1);
		}
		li button {
			display: block;
		}
	}
</style>
