<script lang="ts">
	// The short questions answered lately (F-012), newest first, day by day. A question opens in place,
	// with what was answered, the key and why; that part is fetched when it is asked for.
	import { dayText, plural, spent } from '$lib/stats/format';
	import type { ShortDone, ShortReview, ShortsDay } from '$lib/types';
	import Review from './Review.svelte';

	let { days }: { days: ShortsDay[] } = $props();

	let open = $state<number | null>(null);
	let reviews = $state.raw<Record<number, ShortReview>>({});
	let failed = $state<number | null>(null);

	const OUTCOME = { right: 'Right', wrong: 'Missed', forgotten: 'Forgotten' };
	const time = (iso: string) => new Date(iso).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });
	const name = (d: ShortsDay) => (d.ago === 0 ? 'Today' : d.ago === 1 ? 'Yesterday' : dayText(d.day, { weekday: 'long', day: 'numeric', month: 'long' }));
	/** What made a right answer count for less, or that the answer does not count at all. */
	const aside = (s: ShortDone) =>
		s.void
			? 'reported, does not count'
			: [s.outcome === 'right' && s.sure === 'unsure' && 'not quite sure', s.outcome === 'right' && s.sure === 'guess' && 'lucky guess', s.hints && plural(s.hints, 'hint')].filter(Boolean).join(', ');

	async function toggle(id: number) {
		open = open === id ? null : id;
		failed = null;
		if (open === null || reviews[id]) return;
		try {
			const res = await fetch(`/submissions/shorts/${id}`);
			if (!res.ok || !res.headers.get('content-type')?.includes('json')) throw new Error('not loaded');
			reviews = { ...reviews, [id]: await res.json() };
		} catch {
			failed = id;
		}
	}
</script>

<table class="grid">
	<thead>
		<tr>
			<th>When</th>
			<th>Question</th>
			<th class="skill">Skill</th>
			<th>Result</th>
			<th class="spent">Time</th>
		</tr>
	</thead>
	{#each days as d (d.day)}
		<tbody>
			<tr class="day">
				<td colspan="5">
					<b>{name(d)}</b>
					{#if d.whole}<span class="muted">· {d.answered} answered, {d.right} right</span>{/if}
				</td>
			</tr>
			{#each d.shorts as s (s.id)}
				<tr>
					<td class="nowrap">{time(s.at)}</td>
					<td>
						{#if s.askHtml}
							<button aria-expanded={open === s.id} onclick={() => toggle(s.id)}>
								<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" /></svg>
								<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from our own question files -->
								<span>{@html s.askHtml}</span>
							</button>
						{:else}
							<span class="muted">This question is no longer in the bank.</span>
						{/if}
					</td>
					<td class="skill">{s.skill}</td>
					<td>
						<b class={['nowrap', s.void ? 'muted' : s.outcome === 'right' ? 'ok' : 'bad']}>{OUTCOME[s.outcome]}</b>
						{#if aside(s)}<div class="muted small">{aside(s)}</div>{/if}
					</td>
					<td class="nowrap spent">{spent(Math.max(1, Math.round(s.ms / 1000)))}</td>
				</tr>
				{#if open === s.id}
					<tr>
						<td colspan="5" class="open">
							{#if reviews[s.id]}<Review review={reviews[s.id]} />
							{:else}<p class="muted">{failed === s.id ? 'The question did not load. Close it and open it again.' : 'Loading…'}</p>{/if}
						</td>
					</tr>
				{/if}
			{/each}
		</tbody>
	{:else}
		<tbody>
			<tr><td colspan="5" class="muted">No short questions answered yet. <a href="/shorts">Answer one</a>: they take 10 to 30 seconds.</td></tr>
		</tbody>
	{/each}
</table>

<style>
	.day td {
		background: #f7f8f9;
	}
	.nowrap {
		white-space: nowrap;
	}
	.skill {
		font-size: 0.9em;
	}
	.small {
		font-size: 0.85em;
	}
	.ok {
		color: var(--ok);
	}
	.bad {
		color: var(--bad);
	}
	button {
		display: flex;
		align-items: baseline;
		gap: 0.45rem;
		width: 100%;
		padding: 0;
		background: none;
		color: var(--text);
		font: inherit;
		text-align: left;
	}
	button:hover span {
		color: var(--accent);
	}
	button span {
		min-width: 0;
		display: -webkit-box;
		-webkit-box-orient: vertical;
		-webkit-line-clamp: 2;
		line-clamp: 2;
		overflow: hidden;
	}
	button[aria-expanded='true'] span {
		-webkit-line-clamp: 1;
		line-clamp: 1;
		color: var(--muted);
	}
	svg {
		flex: none;
		width: 0.8rem;
		height: 0.8rem;
		fill: none;
		stroke: var(--muted);
		stroke-width: 2;
		align-self: flex-start;
		margin-top: 0.3rem;
	}
	button[aria-expanded='true'] svg {
		transform: rotate(90deg);
	}
	.open {
		padding: 0.9rem 1.1rem 1.1rem;
	}
	.open p {
		margin: 0;
	}
	@container (max-width: 700px) {
		.skill,
		.spent {
			display: none;
		}
		b.nowrap {
			white-space: normal;
		}
	}
</style>
