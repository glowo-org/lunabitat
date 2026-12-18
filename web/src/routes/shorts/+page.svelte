<script lang="ts">
	// Short questions (F-012): one at a time, no list to choose from. The server picks by what is
	// fading, grades, and keeps the key until the answer is in.
	import { tick, untrack } from 'svelte';
	import { coming } from '$lib/memory/words';
	import type { Reason } from '$lib/memory/shorts';
	import type { ShortCard, ShortResult } from '$lib/types';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();

	// The page's own first question; later ones come from /shorts/next, so going on never reloads.
	let session = $state.raw(untrack(() => data.session));
	let picked = $state<number[]>([]);
	let typed = $state('');
	let result = $state.raw<ShortResult | null>(null);
	let busy = $state(false);
	let trouble = $state('');
	let flagged = $state<'no' | 'asking' | 'sent'>('no');
	let note = $state('');
	let upcoming: Promise<typeof session> | null = null;
	let numberBox = $state<HTMLInputElement>();
	let nextButton = $state<HTMLButtonElement>();

	let card = $derived<ShortCard | null>(session.card);
	// one tap answers; the others gather picks first
	let tapAnswers = $derived(card?.kind === 'choice' || card?.kind === 'line');
	let ready = $derived(
		card?.kind === 'number' ? !!typed.trim() : card?.kind === 'order' ? picked.length === card.options?.length : picked.length > 0
	);

	const REASON: Record<Reason, string> = {
		again: 'Once more, after the miss',
		faded: 'Faded: bring it back',
		soon: 'About to fade',
		extra: 'Nothing urgent: keeping sharp'
	};
	const HOW = { choice: '', line: 'Tap the line.', multi: '', order: 'Tap the steps from first to last.', number: '' };

	// Time with the question in view: a hidden tab does not count.
	let spent = 0;
	let since = performance?.now?.() ?? 0;
	const restart = () => ((spent = 0), (since = performance.now()));
	const elapsed = () => spent + (document.hidden ? 0 : performance.now() - since);
	function visibility() {
		if (document.hidden) spent += performance.now() - since;
		else since = performance.now();
	}

	async function ask(url: string, body?: unknown) {
		const res = await fetch(url, body === undefined ? {} : { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
		if (res.status === 204) return null;
		if (!res.headers.get('content-type')?.includes('json')) throw new Error('signed out');
		const out = await res.json();
		if (!res.ok) throw new Error(out.refused ?? out.message ?? 'failed');
		return out;
	}

	async function send(answer: number[] | string | null) {
		if (!card || busy || result) return;
		busy = true;
		trouble = '';
		try {
			result = await ask('/shorts/answer', { id: card.id, version: card.version, answer, ms: elapsed() });
			upcoming = ask('/shorts/next');
			upcoming.catch(() => {}); // asked for again on Next
			busy = false; // a disabled button takes no focus
			await tick();
			nextButton?.focus(); // and into view, under four pictures
		} catch (e) {
			trouble = e instanceof Error && e.message !== 'signed out' && e.name !== 'TypeError' ? e.message : 'The answer did not get through. Check the connection and try again.';
		} finally {
			busy = false;
		}
	}

	function tap(i: number) {
		if (!card || busy || result) return;
		if (tapAnswers) {
			picked = [i];
			send([i]);
		} else picked = picked.includes(i) ? (card.kind === 'order' ? picked.slice(0, picked.indexOf(i)) : picked.filter((x) => x !== i)) : [...picked, i];
	}
	const check = () => ready && send(card?.kind === 'number' ? typed : $state.snapshot(picked));

	async function next() {
		if (busy || !result) return;
		busy = true;
		trouble = '';
		try {
			session = await (upcoming ?? Promise.reject()).catch(() => ask('/shorts/next'));
			picked = [];
			typed = '';
			result = null;
			flagged = 'no';
			note = '';
			restart();
			await tick();
			numberBox?.focus();
		} catch {
			trouble = 'The next question did not load. Check the connection and try again.';
		} finally {
			busy = false;
		}
	}

	async function flag() {
		if (!result) return;
		try {
			await ask('/shorts/flag', { answerId: result.answerId, note });
			flagged = 'sent';
			upcoming = ask('/shorts/next');
		} catch {
			trouble = 'The note did not get through. Try again.';
		}
	}

	function key(e: KeyboardEvent) {
		if (e.ctrlKey || e.metaKey || e.altKey || !card) return;
		const at = e.target as HTMLElement;
		if (at.matches('input, textarea, a, summary')) return;
		const n = Number(e.key);
		if (!result && card.options && e.key !== ' ' && Number.isInteger(n) && n >= 1 && n <= card.options.length) tap(n - 1);
		else if (e.key === 'Enter' && !at.matches('button')) result ? next() : check();
		else return;
		e.preventDefault();
	}

	/** How an option looks once the answer is in. */
	function mark(i: number): string {
		if (!result?.key) return picked.includes(i) ? 'picked' : '';
		if (card?.kind === 'order') return picked.indexOf(i) === result.key.indexOf(i) ? 'right' : 'wrong';
		return result.key.includes(i) ? 'right' : picked.includes(i) ? 'wrong' : 'other';
	}
	let memory = $derived.by(() => {
		if (!result) return '';
		if (result.fadesIn === null) return 'One slip does not count. A similar question comes back in a moment.';
		if (!result.correct && result.fadesIn <= 0) return `${result.skill} has slipped away: it needs a fresh look.`;
		if (!result.correct) return `${result.skill} still holds: it fades ${coming(Math.floor(result.fadesIn))}.`;
		return result.fadesIn < 0 ? `${result.skill} is coming back: one more will help.` : `${result.skill}: fades ${coming(Math.floor(result.fadesIn))}.`;
	});
</script>

<svelte:head>
	<title>Shorts · Lunabitat</title>
</svelte:head>
<svelte:document onvisibilitychange={visibility} />
<svelte:window onkeydown={key} />

<div class="wrap">
	<div class="top">
		<h1>Shorts</h1>
		<span class="muted">
			{#if session.today.answered || result}
				Today: {session.today.answered + (result ? 1 : 0)} answered, {session.today.correct + (result?.correct ? 1 : 0)} right
			{:else}
				10 to 30 seconds each
			{/if}
		</span>
	</div>

	{#if card}
		{#key `${card.id}#${card.version}#${session.today.answered}`}
			<article class="panel">
				<div class="reason {card.reason}">{REASON[card.reason]}</div>
				<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from our own question files -->
				<div class="ask">{@html card.askHtml}</div>

				{#if card.options}
					{#if HOW[card.kind] && !result}<p class="muted how">{HOW[card.kind]}</p>{/if}
					<div class={['options', card.kind, { pictures: card.options[0].includes('<figure') }]}>
						{#each card.options as html, i (i)}
							<button class={['option', mark(i)]} disabled={busy || !!result} aria-pressed={picked.includes(i)} onclick={() => tap(i)}>
								<span class="n">
									{#if card.kind === 'order'}{result?.key ? result.key.indexOf(i) + 1 : picked.includes(i) ? picked.indexOf(i) + 1 : '·'}
									{:else if card.kind === 'multi'}{picked.includes(i) ? '☑' : '☐'}
									{:else}{i + 1}{/if}
								</span>
								<!-- eslint-disable-next-line svelte/no-at-html-tags -- as above -->
								<span class="text">{@html html}</span>
								{#if result}<span class="sign">{mark(i) === 'right' ? '✓' : mark(i) === 'wrong' ? '✗' : ''}</span>{/if}
							</button>
						{/each}
					</div>
				{:else}
					<form class="number" onsubmit={(e) => (e.preventDefault(), check())}>
						<!-- svelte-ignore a11y_autofocus -->
						<input bind:this={numberBox} bind:value={typed} autofocus autocomplete="off" aria-label="Your answer" placeholder="your answer" readonly={!!result} class={result ? (result.correct ? 'right' : 'wrong') : ''} />
						{#if result && !result.correct}<span class="value">It is <b>{result.value}</b></span>{/if}
					</form>
				{/if}

				{#if !result}
					<div class="actions">
						{#if !tapAnswers}<button onclick={check} disabled={!ready || busy}>Check</button>{/if}
						<button class="secondary" onclick={() => send(null)} disabled={busy}>I don’t remember</button>
					</div>
				{:else}
					<div class={['result', result.correct ? 'good' : 'miss']} role="status">
						<p class="verdict">{result.correct ? 'Right' : picked.length || typed ? 'Not quite' : 'Here it is'}</p>
						<!-- eslint-disable svelte/no-at-html-tags -- as above -->
						{#if result.slipHtml}<p class="slip">{@html result.slipHtml}</p>{/if}
						<div class="why">{@html result.whyHtml}</div>
						<!-- eslint-enable svelte/no-at-html-tags -->
						<p class="muted small">{memory}</p>
						{#if result.review}
							<p class="small">That is enough of it for today. Go over it with <a href="/problem/{result.review.slug}">{result.review.title}</a>.</p>
						{/if}
					</div>
					<div class="actions">
						<button bind:this={nextButton} onclick={next} disabled={busy}>Next</button>
						{#if flagged === 'no'}
							<button class="link" onclick={() => (flagged = 'asking')}>Something wrong with this question?</button>
						{:else if flagged === 'sent'}
							<span class="muted small">Noted. You will not see this one again.</span>
						{/if}
					</div>
					{#if flagged === 'asking'}
						<form class="flag" onsubmit={(e) => (e.preventDefault(), flag())}>
							<input bind:value={note} placeholder="What is wrong? (optional)" aria-label="What is wrong" />
							<button class="secondary">Send</button>
						</form>
					{/if}
				{/if}
				{#if trouble}<p class="error">{trouble}</p>{/if}
			</article>
		{/key}
		{#if !session.skills.faded && !session.today.answered}
			<p class="muted small below">Nothing has faded among the {session.skills.asked} skills that have short questions so far.</p>
		{/if}
	{:else}
		<article class="panel">
			{#if session.skills.asked}
				<p>That is enough for today. What you missed several times comes back tomorrow, or go over it with a whole problem from the <a href="/roadmap?view=memory">roadmap</a>.</p>
			{:else}
				<p>Short questions keep alive the skills you have learnt by solving a problem. You have not learnt one they cover yet.</p>
				<p class="muted small">They cover so far: {data.covered.join(', ')}. The <a href="/roadmap">roadmap</a> has problems for each.</p>
			{/if}
		</article>
	{/if}
</div>

<style>
	.wrap {
		max-width: 680px;
		margin: 0 auto;
	}
	.top {
		display: flex;
		align-items: baseline;
		justify-content: space-between;
		gap: 1rem;
		margin-bottom: 0.7rem;
	}
	h1 {
		margin: 0;
		font-size: 1.5rem;
	}
	article {
		padding: 1.1rem 1.25rem 1.25rem;
	}
	.reason {
		font-size: 0.8rem;
		font-weight: 600;
		color: var(--muted);
	}
	.reason.faded,
	.reason.again,
	.reason.soon {
		color: var(--warn);
	}
	.ask {
		font-size: 1.12rem;
		line-height: 1.6;
	}
	.ask :global(p) {
		margin: 0.5rem 0 0.8rem;
	}
	.ask :global(.figure) {
		margin: 0.6rem 0;
	}
	.how {
		margin: 0 0 0.5rem;
		font-size: 0.88rem;
	}
	.options {
		display: grid;
		gap: 0.55rem;
	}
	.options.choice,
	.options.multi {
		grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
	}
	.options.pictures {
		grid-template-columns: repeat(2, 1fr);
	}
	.option {
		display: flex;
		align-items: center;
		gap: 0.7rem;
		min-height: 3rem;
		padding: 0.5rem 0.8rem;
		text-align: left;
		font-size: 1.02rem;
		background: #fff;
		color: var(--text);
		border: 1px solid #c9ced6;
		border-radius: 6px;
	}
	.option:not(:disabled):hover {
		border-color: var(--accent);
		background: #f7f9fd;
	}
	.option:disabled {
		opacity: 1;
		cursor: default;
	}
	.option[aria-pressed='true'] {
		border-color: var(--accent);
		background: #eef2fb;
	}
	.option.right {
		border-color: #6dbb6d;
		background: #e6f5e6;
	}
	.option.wrong {
		border-color: #e29a94;
		background: #fdeceb;
	}
	.option.other {
		opacity: 0.6;
	}
	.n {
		flex: none;
		width: 1.3rem;
		text-align: center;
		color: var(--muted);
		font-size: 0.9rem;
	}
	.order .n {
		font-weight: 700;
		color: var(--accent);
	}
	.text {
		flex: 1;
		min-width: 0;
		overflow-x: auto;
		overflow-y: hidden;
	}
	.pictures .option {
		flex-direction: column;
		padding: 0.4rem;
		gap: 0;
	}
	.option :global(.figure) {
		margin: 0;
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
	.number {
		display: flex;
		align-items: center;
		gap: 1rem;
	}
	.number input {
		width: 9rem;
		font-size: 1.2rem;
		padding: 0.45rem 0.7rem;
	}
	.number input.right {
		border-color: #6dbb6d;
		background: #e6f5e6;
	}
	.number input.wrong {
		border-color: #e29a94;
		background: #fdeceb;
	}
	.actions {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem 0.9rem;
		margin-top: 1rem;
	}
	.actions button:not(.link) {
		min-height: 2.6rem;
		padding: 0.4rem 1.3rem;
	}
	.link {
		background: none;
		color: var(--muted);
		padding: 0;
		font-size: 0.85rem;
		text-decoration: underline;
	}
	.result {
		margin-top: 1rem;
		padding: 0.7rem 0.95rem;
		border-radius: 6px;
		border-left: 4px solid;
		background: #f7f8f9;
	}
	.result.good {
		border-color: #6dbb6d;
	}
	.result.miss {
		border-color: #e29a94;
	}
	.result p {
		margin: 0 0 0.35rem;
	}
	.verdict {
		font-weight: 700;
	}
	.good .verdict {
		color: var(--ok);
	}
	.why :global(p) {
		margin: 0 0 0.35rem;
	}
	.small {
		font-size: 0.86rem;
	}
	.below {
		text-align: center;
	}
	.flag {
		display: flex;
		gap: 0.5rem;
		margin-top: 0.7rem;
	}
	.flag input {
		flex: 1;
		min-width: 0;
	}
	.error {
		color: var(--bad);
		margin: 0.8rem 0 0;
	}
</style>
