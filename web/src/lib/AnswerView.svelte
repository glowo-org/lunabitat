<script lang="ts">
	// What was typed into an answer form (D-018), read-only: each field's entries as rows, or on the figure they
	// were placed on (D-031), with what the judge said of each.
	import Marks from '$lib/Marks.svelte';
	import Place from '$lib/Place.svelte';
	import type { AnswerField, Feedback } from '$lib/types';

	let { code, fields = [], judged = [] }: { code: string; fields?: AnswerField[]; judged?: Feedback['fields'] } = $props();

	const rows = $derived.by(() => {
		let sent: Record<string, unknown> = {};
		try {
			sent = JSON.parse(code).fields ?? {};
		} catch {
			return null;
		}
		return Object.entries(sent).map(([name, v]) => {
			const field = fields.find((f) => f.name === name);
			const lines = typeof v === 'string' ? v.split('\n') : Array.isArray(v) ? v.map((r) => (Array.isArray(r) ? r.join('   ') : String(r))) : [String(v)];
			// the form's inputs, as they were sent
			const sentAs = (input: string) => input.split(':').slice(2).reduce<unknown>((x, i) => (x as unknown[] | undefined)?.[Number(i)], v) as string | undefined;
			const table = field?.rows || field?.columns ? (v as unknown[]).map((r) => (Array.isArray(r) ? r.map(String) : [String(r)])) : null;
			return { name, labelHtml: field?.labelHtml, lines, table, rows: field?.rows, columns: field?.columns, handles: field?.handles, listing: field?.listing, heading: field?.heading, ok: judged.find((j) => j.name === name)?.ok ?? null, sentAs, right: judged.find((j) => j.name === name)?.entries ?? null };
		});
	});
</script>

{#if rows}
	<dl class="answers">
		{#each rows as r (r.name)}
			<dt>
				<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from the problem's own files -->
				{#if r.labelHtml}{@html r.labelHtml}{:else}<code>{r.name}</code>{/if}
			</dt>
			<dd>
				{#if r.handles}<Place handles={r.handles} field={r.name} value={r.sentAs} right={r.right} />{:else if r.listing}<Marks listing={r.listing} heading={r.heading} field={r.name} value={() => r.lines[0]} fixed right={r.ok} />{:else if r.table}
					<table>
						{#if r.columns}<thead><tr>{#if r.rows}<td></td>{/if}{#each r.columns as name, j (j)}<th scope="col">{name}</th>{/each}</tr></thead>{/if}
						<tbody>{#each r.table as line, i (i)}<tr>{#if r.rows}<th scope="row">{r.rows[i]}</th>{/if}{#each line as c, j (j)}<td><code>{c}</code></td>{/each}</tr>{/each}</tbody>
					</table>
				{:else}<pre>{r.lines.join('\n')}</pre>{/if}
			</dd>
		{/each}
	</dl>
{:else}
	<pre class="code">{code}</pre>
{/if}

<style>
	.answers {
		display: grid;
		gap: 0.3rem;
		margin: 0;
	}
	.answers dd {
		margin: 0 0 0.5rem;
	}
	.answers pre {
		margin: 0;
	}
	table {
		border-collapse: collapse;
	}
	th {
		font-size: 0.9em;
		font-weight: 400;
		text-align: left;
		color: var(--muted);
	}
	th,
	td {
		padding: 0.1rem 0.9rem 0.1rem 0;
	}
</style>
