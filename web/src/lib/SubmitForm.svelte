<script lang="ts">
	import type { Snippet } from 'svelte';
	import CodeEditor from '$lib/CodeEditor.svelte';
	import { DEFAULT_GRADER, GRADERS, isGrader } from '$lib/graders';
	import Marks from '$lib/Marks.svelte';
	import Place from '$lib/Place.svelte';
	import type { Edit } from '$lib/edits';
	import type { AnswerField } from '$lib/types';

	type Step = {
		kind: 'code' | 'predictions' | 'text' | 'answer';
		entry: string;
		libraries: string[];
		time_budget: number | null;
		needs: string[];
		fields?: AnswerField[];
		edit?: Edit | null;
	};

	let {
		step,
		draftKey,
		starter,
		failed,
		action,
		checkpoint,
		facts,
		rubric
	}: {
		step: Step;
		/** Where the editor keeps its draft (per problem, or per checkpoint). */
		draftKey: string;
		starter: string;
		/** What a refused submit sent back. */
		failed?: { message?: string; code?: string } | null;
		action?: string;
		/** The checkpoint this form answers, inside an attempt (D-014). */
		checkpoint?: number;
		facts?: Snippet;
		/** A text checkpoint's rubric (D-012): what the grader looks for. */
		rubric?: { html: string; need: number | null } | null;
	} = $props();

	// A written answer keeps a draft in the browser, like the code editor does.
	const draftStore = () => `lunabitat:draft:${draftKey}`;
	let text = $state('');
	$effect.pre(() => {
		if (step.kind !== 'text') return;
		let saved: string | null = null;
		try {
			saved = localStorage.getItem(draftStore());
		} catch {
			// storage unavailable
		}
		text = failed?.code ?? saved ?? '';
	});
	function keep() {
		try {
			localStorage.setItem(draftStore(), text);
		} catch {
			// storage unavailable: the draft lives as long as the page
		}
	}
	const words = $derived(text.trim() ? text.trim().split(/\s+/).length : 0);

	// The model that grades a written answer (D-012): the last one picked, remembered in the browser.
	let grader = $state<string>(DEFAULT_GRADER);
	$effect.pre(() => {
		if (step.kind !== 'text') return;
		try {
			const saved = localStorage.getItem('lunabitat:grader');
			if (isGrader(saved)) grader = saved;
		} catch {
			// storage unavailable: the default
		}
	});
	// An answer form (D-018): the boxes refill from what a refused submit sent back, else from the
	// draft the browser keeps as they are typed (so a wrong answer can be corrected, not retyped).
	const answerStore = () => `lunabitat:answer:${draftKey}`;
	let boxes = $state<Record<string, string>>({});
	$effect.pre(() => {
		if (step.kind !== 'answer') return;
		let sent: Record<string, unknown> | null = null;
		try {
			sent = failed?.code ? JSON.parse(failed.code).fields : null;
		} catch {
			sent = null;
		}
		if (sent) {
			const flat: Record<string, string> = {};
			for (const [name, v] of Object.entries(sent)) {
				if (!Array.isArray(v)) flat[`f:${name}`] = String(v);
				else v.forEach((row, i) => (Array.isArray(row) ? row.forEach((c, j) => (flat[`f:${name}:${i}:${j}`] = String(c))) : (flat[`f:${name}:${i}`] = String(row))));
			}
			boxes = flat;
			return;
		}
		try {
			boxes = JSON.parse(localStorage.getItem(answerStore()) ?? '{}');
		} catch {
			boxes = {};
		}
	});
	function keepBoxes(e: Event) {
		const form = (e.currentTarget as HTMLElement).closest('form');
		if (!form || step.kind !== 'answer') return;
		const all: Record<string, string> = {};
		for (const el of form.querySelectorAll<HTMLInputElement | HTMLTextAreaElement>('[name^="f:"]')) all[el.name] = el.value;
		try {
			localStorage.setItem(answerStore(), JSON.stringify(all));
		} catch {
			// storage unavailable: the boxes live as long as the page
		}
	}
	const prefill = (name: string, i?: number, j?: number) =>
		boxes[[`f:${name}`, ...(i === undefined ? [] : [i]), ...(j === undefined ? [] : [j])].join(':')] ?? '';
	const range = (n: number) => Array.from({ length: n }, (_, i) => i);
	const COMPARED = {
		sign: 'either sign counts',
		scale: 'any nonzero multiple counts',
		order: 'in any order',
		span: 'any basis of the same subspace counts'
	} as const;
	const typed = $derived((step.fields ?? []).filter((f) => !f.handles && !f.listing));
	const listed = $derived((step.fields ?? []).filter((f) => f.listing));
	const shown = $derived((step.fields ?? []).filter((f) => f.handles));
	const accepted = $derived(typed.find((f) => f.accepted)?.accepted);
	const tolerance = $derived(typed[0]?.tolerance);

	function keepGrader() {
		try {
			localStorage.setItem('lunabitat:grader', grader);
		} catch {
			// storage unavailable
		}
	}
</script>

{#if step.kind === 'text' && rubric}
	<section class="rubric">
		<h3>How it is graded</h3>
		<p class="muted">
			An AI model grades your answer against these criteria, quoting the passage that earned each one{#if rubric.need !== null}; you pass with {Math.round(rubric.need * 100)}% of the points{/if}.
			If its grade looks wrong, you can have it graded again.
		</p>
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from the problem's rubric.md -->
		{@html rubric.html}
	</section>
{/if}

<form method="POST" enctype="multipart/form-data" {action}>
	{#if checkpoint !== undefined}<input type="hidden" name="checkpoint" value={checkpoint} />{/if}
	<dl>
		{@render facts?.()}
		{#if step.kind === 'predictions'}
			<dt>Answer</dt>
			<dd>an .npy file of predictions for the test inputs (<code>np.save("predictions.npy", predictions)</code>)</dd>
		{:else if step.kind === 'text'}
			<dt>Answer</dt>
			<dd>written, in your own words (Markdown is fine), at most 20,000 characters</dd>
		{:else if step.kind === 'answer'}
			{#if shown.length}
				<dt>Answer</dt>
				<dd>on the figure{typed.length ? ', and in the boxes' : ''} below; each thing you place is judged by itself, and all of them must be right</dd>
			{/if}
			{#if listed.length}
				<dt>{shown.length ? 'Marks' : 'Answer'}</dt>
				<dd>mark the lines below; they are judged all together, so the result does not say which of them is right</dd>
			{/if}
			{#if typed.length}
				<dt>{shown.length || listed.length ? 'Boxes' : 'Answer'}</dt>
				<dd>
					{#if accepted}
						numbers in the boxes below, or a sum or product such as <code>0.5*180</code>
					{:else}
						numbers in the boxes below: decimals, or exact forms such as <code>2/3</code>, <code>-sqrt(3)/2</code>,
						<code>pi/4</code>, <code>2^-3</code>
					{/if}
				</dd>
				{#if !accepted}
					<dt>Functions</dt>
					<dd>
						<code>sqrt</code>, <code>abs</code>, <code>exp</code>, <code>log</code>; <code>sin</code>, <code>cos</code>,
						<code>tan</code> of radians; <code>asin</code>, <code>acos</code>, <code>atan</code>,
						<code>atan2(y, x)</code> give radians (degrees: <code>acos(1/3)*180/pi</code>)
					</dd>
				{/if}
			{/if}
			{#if accepted}
				<dt>Accepted</dt>
				<dd>{accepted}</dd>
			{:else if tolerance !== undefined}
				<dt>Accepted</dt>
				<dd>within {tolerance} of the exact value; every box must be right</dd>
			{/if}
		{:else}
			<dt>{step.edit ? 'Program' : 'Language'}</dt>
			<dd>
				{#if step.edit}
					the given program, with at most {step.edit.max} {step.edit.max === 1 ? 'line' : 'lines'} changed, added or removed; blank lines
					and comments are free
				{:else}
					Python, implement <code>{step.entry}</code>
				{/if}
			</dd>
			<dt>Libraries</dt>
			<dd>
				{#each ['numpy', ...step.libraries] as lib (lib)}
					<code>{lib}</code>
				{/each}
			</dd>
		{/if}
		{#if step.time_budget}
			<dt>Time</dt>
			<dd>{step.time_budget} s per test</dd>
		{/if}
		{#if step.needs.length && step.kind !== 'text' && step.kind !== 'answer'}
			<dt>Judged on</dt>
			<dd>a machine with {step.needs.join(', ')}</dd>
		{/if}
	</dl>
	{#if step.kind === 'predictions'}
		<label>
			Predictions file
			<input type="file" name="file" accept=".npy" required />
		</label>
	{:else if step.kind === 'text'}
		<label>
			Your answer <span class="muted">· {words} words</span>
			<textarea name="code" rows="14" maxlength="20000" bind:value={text} oninput={keep} required></textarea>
		</label>
		<fieldset class="graders">
			<legend>Graded by</legend>
			{#each GRADERS as g (g.id)}
				<label class="choice"><input type="radio" name="grader" value={g.id} bind:group={grader} onchange={keepGrader} /> {g.label}</label>
			{/each}
		</fieldset>
	{:else if step.kind === 'answer'}
		{#each step.fields ?? [] as f (f.name)}
			<div class="field" oninput={keepBoxes}>
				<div class="label">
					<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from the problem's own files -->
					{@html f.labelHtml ?? f.name}{#if f.up_to}<span class="muted">&nbsp;· {COMPARED[f.up_to]}</span>{/if}
				</div>
				<!-- eslint-disable-next-line svelte/no-at-html-tags -- drawn by the judge from the problem's own files -->
				{#if f.figure}<div class="figure">{@html f.figure}</div>{/if}
				{#if f.handles}
					<Place handles={f.handles} field={f.name} value={(name) => boxes[name]} />
				{:else if f.listing}
					<Marks listing={f.listing} heading={f.heading} field={f.name} value={(name) => boxes[name]} />
				{:else if f.shape === null}
					<textarea
						name="f:{f.name}"
						rows="3"
						class="rows"
						placeholder={f.up_to === 'span' ? 'one vector per line, e.g. 1 0 -2' : 'one row per line, entries separated by spaces'}
						value={prefill(f.name)}
					></textarea>
				{:else if f.shape.length === 0}
					<input class="cell" name="f:{f.name}" value={prefill(f.name)} autocomplete="off" spellcheck="false" />
				{:else}
					{@const cols = f.shape.length === 1 ? 1 : f.shape[1]}
					<div class="matrix" class:named={f.rows || f.columns} style="grid-template-columns: {f.rows ? 'auto ' : ''}repeat({cols}, minmax(3.6rem, 6.5rem))">
						{#if f.columns}
							{#if f.rows}<span></span>{/if}
							{#each f.columns as name, j (j)}<span class="name">{name}</span>{/each}
						{/if}
						{#each range(f.shape[0]) as i (i)}
							{#if f.rows}<span class="name row">{f.rows[i]}</span>{/if}
							{#if f.shape.length === 1}
								<input class="cell" name="f:{f.name}:{i}" aria-label={f.rows?.[i]} value={prefill(f.name, i)} autocomplete="off" spellcheck="false" />
							{:else}
								{#each range(cols) as j (j)}
									<input class="cell" name="f:{f.name}:{i}:{j}" aria-label={[f.rows?.[i], f.columns?.[j]].filter(Boolean).join(', ') || undefined} value={prefill(f.name, i, j)} autocomplete="off" spellcheck="false" />
								{/each}
							{/if}
						{/each}
					</div>
				{/if}
			</div>
		{/each}
	{:else}
		{#key draftKey}
			<CodeEditor slug={draftKey} {starter} initial={failed?.code} edit={step.edit} />
		{/key}
		<label class="muted">
			or upload a .py file (replaces the code above)
			<input type="file" name="file" accept=".py,text/x-python" />
		</label>
	{/if}
	{#if failed?.message}<p class="error">{failed.message}</p>{/if}
	<button>Submit</button>
</form>

<style>
	form {
		display: grid;
		gap: 0.75rem;
	}
	dl {
		display: grid;
		grid-template-columns: max-content 1fr;
		gap: 0.3rem 1rem;
		margin: 0;
	}
	dl :global(dt) {
		color: var(--muted);
	}
	dl :global(dd) {
		margin: 0;
	}
	label {
		display: grid;
		gap: 0.2rem;
		font-size: 0.85em;
	}
	.error {
		color: var(--bad);
		margin: 0;
	}
	textarea {
		width: 100%;
		font: inherit;
		line-height: 1.5;
		padding: 0.6rem;
		resize: vertical;
		box-sizing: border-box;
	}
	.rubric {
		margin-bottom: 1rem;
	}
	.field {
		display: grid;
		gap: 0.35rem;
	}
	.figure :global(svg) {
		max-width: 100%;
		height: auto;
	}
	.field .label {
		line-height: 1.6;
	}
	.matrix {
		display: grid;
		gap: 0.3rem;
		width: fit-content;
		max-width: 100%;
		box-sizing: border-box;
		padding: 0.3rem 0.45rem;
		border-left: 2px solid var(--muted);
		border-right: 2px solid var(--muted);
		border-radius: 6px;
	}
	.matrix .cell {
		width: 100%;
		min-width: 0;
	}
	.matrix.named {
		align-items: center;
		padding-inline: 0;
		border: none;
	}
	.name {
		font-size: 0.9em;
		color: var(--muted);
	}
	.name.row {
		padding-right: 0.6rem;
	}
	.cell {
		width: 6.5rem;
		box-sizing: border-box;
		font-family: var(--mono, monospace);
		padding: 0.3rem 0.4rem;
	}
	textarea.rows {
		font-family: var(--mono, monospace);
		max-width: 32rem;
	}
	.graders {
		display: flex;
		gap: 1.25rem;
		flex-wrap: wrap;
		border: none;
		padding: 0;
		margin: 0;
		font-size: 0.9em;
	}
	.graders legend {
		color: var(--muted);
		padding: 0;
		margin-bottom: 0.2rem;
	}
	.choice {
		display: flex;
		gap: 0.35rem;
		align-items: center;
		font-size: 1em;
	}
	.rubric h3 {
		margin: 0 0 0.3rem;
		font-size: 1rem;
	}
	button {
		justify-self: start;
		font-weight: 600;
		padding: 0.5rem 1.75rem;
	}
</style>
