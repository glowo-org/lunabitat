<script lang="ts">
	// Short questions (F-012): one at a time, no list to choose from. The server picks by what is
	// fading, grades, and keeps the key until the answer is in.
	import { tick, untrack } from 'svelte';
	import { coming } from '$lib/memory/words';
	import type { Reason, Sure } from '$lib/memory/shorts';
	import type { ShortCard, ShortReason, ShortResult } from '$lib/types';
	import { widgets } from '$lib/widgets';
	import type { PageProps } from './$types';
	import OrderBoxes from './OrderBoxes.svelte';

	let { data }: PageProps = $props();

	// The page's own first question; later ones come from /shorts/next, so going on never reloads.
	let session = $state.raw(untrack(() => data.session));
	const unsorted = (c: ShortCard | null) => (c?.kind === 'order' ? c.options!.map((_, i) => i) : []);
	let picked = $state<number[]>(untrack(() => unsorted(data.session.card)));
	let typed = $state('');
	let result = $state.raw<ShortResult | null>(null);
	let busy = $state(false);
	let trouble = $state('');
	/** How many hints are open; each makes a right answer count for less. */
	let hints = $state(0);
	let why = $state(false);
	let reporting = $state(false);
	let note = $state('');
	let notice = $state.raw<{ text: string; problem: { slug: string; title: string } | null } | null>(null);
	let upcoming: Promise<typeof session> | null = null;
	/** Something was answered, not "I don't remember". */
	let answered = $state(false);
	let numberBox = $state<HTMLInputElement>();
	let nextButton = $state<HTMLButtonElement>();

	let card = $derived<ShortCard | null>(session.card);
	// one tap answers; the others gather picks first
	let tapAnswers = $derived(card?.kind === 'choice' || card?.kind === 'line');
	let ready = $derived(card?.kind === 'number' ? !!typed.trim() : picked.length > 0);

	const REASON: Record<Reason, string> = {
		again: 'Once more, after the miss',
		faded: 'Faded: bring it back',
		soon: 'About to fade',
		extra: 'Nothing urgent: keeping sharp'
	};
	const HOW = { choice: '', line: 'Tap the line.', multi: '', order: 'Drag the boxes into order, first on top.', number: '' };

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
		answered = answer !== null;
		try {
			result = await ask('/shorts/answer', { id: card.id, version: card.version, answer, ms: elapsed(), hints });
			// a right answer is rated first, which can change what comes next
			upcoming = result?.correct ? null : ask('/shorts/next');
			upcoming?.catch(() => {}); // asked for again on Next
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
		} else picked = picked.includes(i) ? picked.filter((x) => x !== i) : [...picked, i];
	}
	const check = () => ready && send(card?.kind === 'number' ? typed : $state.snapshot(picked));

	/** On to the next question, after a right answer with how sure one was. */
	async function next(sure?: Sure) {
		if (busy || !result) return;
		notice = null;
		await go(sure ? ask('/shorts/next', { answerId: result.answerId, sure }) : upcoming);
	}

	/** Show the question that `ready` brings, or the server's next one. */
	async function go(ready: typeof upcoming) {
		busy = true;
		trouble = '';
		try {
			session = await (ready ?? Promise.reject()).catch(() => ask('/shorts/next'));
			upcoming = null;
			picked = unsorted(session.card);
			typed = '';
			result = null;
			why = reporting = false;
			hints = 0;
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

	async function report(reason: ShortReason) {
		if (!card || busy) return;
		busy = true;
		try {
			const { skill, problem } = await ask('/shorts/report', { id: card.id, version: card.version, reason, note });
			notice = reason === 'unlearnt'
				? { text: `${skill} is set aside and counts as not learnt. It comes back once you solve a problem with it${problem ? ':' : '.'}`, problem }
				: { text: 'Thank you. That question is set aside until it is rewritten, and does not count.', problem: null };
			await go(null);
		} catch {
			trouble = 'The report did not get through. Try again.';
			busy = false;
		}
	}

	const SURE: { id: Sure; label: string }[] = [
		{ id: 'sure', label: 'I knew it' },
		{ id: 'unsure', label: 'Not quite sure' },
		{ id: 'guess', label: 'Lucky guess' }
	];

	function key(e: KeyboardEvent) {
		if (e.ctrlKey || e.metaKey || e.altKey || !card) return;
		const at = e.target as HTMLElement;
		if (at.matches('input, textarea, a') || at.closest('.summary')) return;
		const n = /^[1-9]$/.test(e.key) ? Number(e.key) : 0;
		if (result) {
			if (result.correct && n && n <= SURE.length) next(SURE[n - 1].id);
			else if (e.key === 'Enter' && !at.matches('button')) next(result.correct ? 'sure' : undefined);
			else return;
		} else if (n && card.options && card.kind !== 'order' && n <= card.options.length) tap(n - 1);
		else if (e.key === 'Enter' && !at.matches('button')) check();
		else return;
		e.preventDefault();
	}

	/** How an option looks once the answer is in. */
	function mark(i: number): string {
		if (!result?.key) return picked.includes(i) ? 'picked' : '';
		return result.key.includes(i) ? 'right' : picked.includes(i) ? 'wrong' : 'other';
	}
	/** What a miss does to the memory; a right answer is rated by the learner instead. */
	let memory = $derived.by(() => {
		if (!result || result.correct) return '';
		if (result.fadesIn === null) return 'One slip does not count. A similar question comes back in a moment.';
		return result.fadesIn <= 0 ? `${result.skill} has slipped away: it needs a fresh look.` : `${result.skill} still holds: it fades ${coming(Math.floor(result.fadesIn))}.`;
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

	{#if notice}
		<p class="notice" role="status">{notice.text}{#if notice.problem}{' '}<a href="/problem/{notice.problem.slug}">{notice.problem.title}</a>.{/if}</p>
	{/if}

	{#if card}
		{#key `${card.id}#${card.version}#${session.today.answered}`}
			<article class="panel">
				<div class="reason {card.reason}">{REASON[card.reason]}</div>
				<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from our own question files -->
				<div class="ask">{@html card.askHtml}</div>

				{#if card.options}
					{#if HOW[card.kind] && !result}<p class="muted how">{HOW[card.kind]}</p>{/if}
					{#if card.kind === 'order'}
						<OrderBoxes options={card.options} bind:order={picked} right={result?.key} disabled={busy || !!result} />
					{:else}
						<div class={['options', card.kind, { pictures: card.options[0].includes('<figure') }]}>
							{#each card.options as html, i (i)}
								<button class={['option', mark(i)]} disabled={busy || !!result} aria-pressed={picked.includes(i)} onclick={() => tap(i)}>
									<span class="n">{card.kind === 'multi' ? (picked.includes(i) ? '☑' : '☐') : i + 1}</span>
									<!-- eslint-disable-next-line svelte/no-at-html-tags -- as above -->
									<span class="text">{@html html}</span>
									{#if result}<span class="sign">{mark(i) === 'right' ? '✓' : mark(i) === 'wrong' ? '✗' : ''}</span>{/if}
								</button>
							{/each}
						</div>
					{/if}
				{:else}
					<form class="number" onsubmit={(e) => (e.preventDefault(), check())}>
						<!-- svelte-ignore a11y_autofocus -->
						<input bind:this={numberBox} bind:value={typed} autofocus autocomplete="off" aria-label="Your answer" placeholder="your answer" readonly={!!result} class={result ? (result.correct ? 'right' : 'wrong') : ''} />
						{#if result && !result.correct}<span class="value">It is <b>{result.value}</b></span>{/if}
					</form>
				{/if}

				{#if hints}
					<ol class="hints">
						{#each card.hints.slice(0, hints) as html, k (k)}
							<!-- eslint-disable-next-line svelte/no-at-html-tags -- as above -->
							<li>{@html html}</li>
						{/each}
					</ol>
				{/if}

				{#if !result}
					<div class="actions">
						{#if !tapAnswers}<button onclick={check} disabled={!ready || busy}>Check</button>{/if}
						{#if hints < card.hints.length}
							<button class="plain" onclick={() => hints++} disabled={busy}>{hints ? 'Another hint' : 'Hint'}{card.hints.length > 1 ? ` (${hints + 1}/${card.hints.length})` : ''}</button>
						{/if}
						<button class="secondary" onclick={() => send(null)} disabled={busy}>I don’t remember</button>
					</div>
				{:else}
					<div class={['result', result.correct ? 'good' : 'miss']} role="status">
						<p class="verdict">{result.correct ? 'Right' : answered ? 'Not quite' : 'Here it is'}</p>
						<!-- eslint-disable svelte/no-at-html-tags -- as above -->
						{#if result.slipHtml}<p class="slip">{@html result.slipHtml}</p>{/if}
						<div class="why">{@html result.whyHtml}</div>
						<!-- eslint-enable svelte/no-at-html-tags -->
						{#if memory}<p class="muted small">{memory}</p>{/if}
						{#if result.enough}<p class="small">That is enough of it for today.</p>{/if}
					</div>
					{#if result.correct}<p class="rate">How sure were you?</p>{/if}
					<div class="actions">
						{#if result.correct}
							{#each SURE as s, k (s.id)}
								{#if k === 0}
									<button bind:this={nextButton} onclick={() => next(s.id)} disabled={busy}>{s.label}</button>
								{:else}
									<button class="secondary" onclick={() => next(s.id)} disabled={busy}>{s.label}</button>
								{/if}
							{/each}
						{:else}
							<button bind:this={nextButton} onclick={() => next()} disabled={busy}>Next</button>
						{/if}
						<button class="plain" aria-expanded={why} onclick={() => (why = !why)}>{why ? 'Hide' : 'See why'}</button>
					</div>
					{#if why}
						<!-- takes the focus of a press on a picture inside it, so that keys typed there stay there -->
						<section class="summary" aria-label="What you learnt" tabindex="-1">
							<!-- eslint-disable-next-line svelte/no-at-html-tags -- as above -->
							{#if result.summary.html}<div {@attach widgets(result.summary.html)}>{@html result.summary.html}</div>{/if}
							{#if result.summary.problems.length}
								<p class="muted small met">
									{result.summary.solved ? 'You learnt it with' : 'Learn it with'}
									{#each result.summary.problems as p, i (p.slug)}{i ? ', ' : ''}<a href="/problem/{p.slug}">{p.title}</a>{/each}.
									{#if result.summary.solved}Still not clear? Solve it once more.{/if}
								</p>
							{/if}
						</section>
					{/if}
				{/if}

				<div class="report">
					{#if !reporting}
						<button class="link" onclick={() => (reporting = true)}>Not clear, or something wrong?</button>
					{:else}
						<p>What is the matter with this question?</p>
						<input bind:value={note} maxlength="500" placeholder="Anything to add? (optional)" aria-label="Anything to add" />
						<div class="reasons">
							<button class="secondary" onclick={() => report('unclear')} disabled={busy}>I don’t understand it</button>
							<button class="secondary" onclick={() => report('unlearnt')} disabled={busy}>I never learnt this</button>
							<button class="secondary" onclick={() => report('wrong')} disabled={busy}>It is wrong</button>
							<button class="link" onclick={() => (reporting = false)}>Cancel</button>
						</div>
					{/if}
				</div>
				{#if trouble}<p class="error">{trouble}</p>{/if}
			</article>
		{/key}
		{#if !session.skills.faded && !session.today.answered}
			<p class="muted small below">Nothing has faded among the skills with short questions that you have learnt ({session.skills.asked}).</p>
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
	.actions .plain {
		background: #fff;
		color: var(--accent);
		border: 1px solid var(--border);
	}
	.hints {
		margin: 1rem 0 0;
		padding: 0.55rem 0.95rem 0.55rem 2.2rem;
		border-left: 4px solid #cdd8ef;
		border-radius: 6px;
		background: #f7f9fd;
	}
	.hints li {
		margin: 0.2rem 0;
	}
	.rate {
		margin: 1rem 0 -0.5rem;
		font-size: 0.9rem;
		color: var(--muted);
	}
	.summary {
		outline: none;
		margin-top: 1rem;
		padding: 0.3rem 0.95rem 0.6rem;
		border: 1px solid #cdd8ef;
		border-radius: 6px;
		background: #f7f9fd;
	}
	.summary :global(.figure) {
		margin: 0.8rem 0 0.4rem;
	}
	.summary :global(.katex-display) {
		overflow-x: auto;
		overflow-y: hidden;
	}
	.summary :global(ul) {
		padding-left: 1.2rem;
	}
	.summary :global(li) {
		margin: 0.25rem 0;
	}
	.met {
		margin: 0.4rem 0 0;
	}
	.notice {
		padding: 0.6rem 0.95rem;
		border: 1px solid #cdd8ef;
		border-radius: 6px;
		background: #f7f9fd;
	}
	.report {
		margin-top: 1.1rem;
		padding-top: 0.7rem;
		border-top: 1px solid #eceef1;
		font-size: 0.9rem;
	}
	.report p {
		margin: 0 0 0.5rem;
	}
	.report input {
		width: 100%;
	}
	.reasons {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.5rem;
		margin-top: 0.6rem;
	}
	.error {
		color: var(--bad);
		margin: 0.8rem 0 0;
	}
</style>
