<script lang="ts">
	import { widgets } from '$lib/widgets';
	import AttemptVerdict from '$lib/AttemptVerdict.svelte';
	import Rating from '$lib/Rating.svelte';
	import { onMap } from '$lib/roadmap/roadmap';
	import SampleTests from '$lib/SampleTests.svelte';
	import { subjectName } from '$lib/subjects';
	import Verdict from '$lib/Verdict.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();

	const when = (iso: string) => new Date(iso).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
	let one = $derived(data.steps[0]);
	// Libraries matter only where the learner's code runs: not in a problem of typed answers or written ones.
	let runsCode = $derived(
		(data.multi ? (data.problem.checkpoints ?? []) : data.steps).some((c) => c.kind === 'code' || c.kind === 'predictions')
	);
</script>

<svelte:head>
	<title>{data.problem.title} · Lunabitat</title>
</svelte:head>

<div class="layout">
	<article class="panel">
		<header>
			<h1>{data.problem.title}</h1>
			<p class="muted">
				{subjectName(data.problem.subject)} · rating <Rating rating={data.problem.rating} />
				{#if runsCode}
					· allowed libraries:
					{#each ['numpy', ...data.problem.libraries] as lib (lib)}
						<code>{lib}</code>
					{/each}
				{/if}
			</p>
			{#if data.problem.composer}
				<p class="muted credits">
					composed by <strong>{data.problem.composer}</strong>{#if data.problem.reviewer}{' · '}reviewed by
						<strong>{data.problem.reviewer}</strong>{/if}
				</p>
			{/if}
		</header>

		<!-- A multi-step problem's checkpoints are found one by one in an attempt; the overview is only its opening (owner, 2026-12-15). -->
		{#if data.multi}
			{#if data.problem.needs.length}
				<p class="muted facts">judged on a machine with {data.problem.needs.join(', ')}</p>
			{/if}
		{:else if one.time_budget || one.needs.length}
			<p class="muted facts">
				Python, implement {one.entry}
				{#if one.time_budget}· {one.time_budget} s per test{/if}
				{#if one.needs.length}· judged on a machine with {one.needs.join(', ')}{/if}
			</p>
		{/if}

		<div class="statement" {@attach widgets(data.html)}>
			<!-- Statements are files in this repository, so their HTML is trusted. -->
			{@html data.html}
		</div>

		{#if data.multi}
			<div class="start">
				{#if data.open}
					<a class="button" href="/problem/{data.problem.slug}/attempt/{data.open.id}">Continue your attempt</a>
					<span class="muted">checkpoint {data.open.current + 1} of {data.open.checkpoints}</span>
				{:else}
					<form method="POST" action="/problem/{data.problem.slug}/attempt?/start">
						<button>Start an attempt</button>
					</form>
					<span class="muted">The checkpoints open one by one, each once the one before is accepted.</span>
				{/if}
			</div>
		{:else}
			<SampleTests samples={data.samples} base="/problem/{data.problem.slug}/sample" entry={one.entry} />
		{/if}
	</article>

	<aside>
		{#if data.warnings.length}
			<section class="panel warnings" aria-label="Warnings">
				<ul>
					{#each data.warnings as w (w)}<li>{w}</li>{/each}
				</ul>
			</section>
		{/if}
		<section class="panel">
			<h3>Tags</h3>
			<div class="tags">
				{#each data.problem.tags as t (t)}<a class="tag" href="/?tag={t}">{t}</a>{/each}
			</div>
		</section>

		{#if data.place.gate}
			{@const g = data.place.gate}
			<section class="panel">
				<h3>On the roadmap</h3>
				<p>The gate of <a href={onMap(g.skill, g.block)}>{g.title}</a> <span class="muted">· {subjectName(g.subject)}</span></p>
			</section>
		{:else if data.place.skills.length || data.place.kept}
			<section class="panel">
				<h3>Skills</h3>
				<ul class="skills">
					{#each data.place.skills as k (k.id)}
						<li>
							<a href={onMap(k.id, k.block)} title="Show it on the roadmap">{k.id}</a>
							<span class="muted">{subjectName(k.subject)} · {k.title}</span>
						</li>
					{/each}
				</ul>
				{#if data.place.kept}
					{@const one = data.place.kept === 1}
					<p class="muted kept">
						{one ? 'One' : data.place.kept}{data.place.skills.length ? ' more' : ''} {one ? 'skill appears' : 'skills appear'} once you solve this
						problem: {one ? 'its name gives' : 'their names give'} the solution away.
					</p>
				{/if}
			</section>
		{/if}

		<section class="panel">
			<h3>{data.multi ? 'Recent attempts' : 'Recent submissions'}</h3>
			{#if data.recent.length}
				<table>
					<tbody>
						{#each data.recent as e (e.kind + (e.kind === 'attempt' ? e.attempt.id : e.submission.id))}
							<tr>
								{#if e.kind === 'attempt'}
									<td><a href="/problem/{data.problem.slug}/attempt/{e.attempt.id}">attempt {e.attempt.id}</a></td>
									<td class="muted">{when(e.at)}</td>
									<td><AttemptVerdict attempt={e.attempt} /></td>
								{:else}
									<td><a href="/submission/{e.submission.id}">#{e.submission.id}</a></td>
									<td class="muted">{when(e.at)}</td>
									<td><Verdict verdict={e.submission.verdict} failedTest={e.submission.failed_test} score={e.submission.score} /></td>
								{/if}
							</tr>
						{/each}
					</tbody>
				</table>
				<a class="more" href="/problem/{data.problem.slug}/submissions">All my submissions →</a>
			{:else if !data.multi}
				<p class="muted">None yet. <a href="/problem/{data.problem.slug}/submit">Submit a solution</a></p>
			{:else}
				<p class="muted">None yet.</p>
			{/if}
		</section>

		{#if data.similar.length}
			<section class="panel">
				<h3>Similar problems</h3>
				<ul>
					{#each data.similar as p (p.slug)}
						<li><a href="/problem/{p.slug}">{p.title}</a> <Rating rating={p.rating} /></li>
					{/each}
				</ul>
			</section>
		{/if}
	</aside>
</div>

<style>
	.layout {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 300px;
		gap: 1.25rem;
		align-items: start;
	}
	@container (max-width: 900px) {
		.layout {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	header {
		text-align: center;
		margin-bottom: 1rem;
	}
	h1 {
		margin: 0;
		font-size: 1.5rem;
	}
	.credits {
		font-size: 0.8em;
	}
	header p {
		margin: 0.3rem 0 0;
		font-size: 0.9em;
	}
	.statement :global {
		h2 {
			font-size: 1.1rem;
			margin: 1.4rem 0 0.4rem;
		}
	}
	.facts {
		font-size: 0.9em;
		margin-top: 0;
	}
	.start {
		display: flex;
		align-items: center;
		gap: 1rem;
		flex-wrap: wrap;
		margin-top: 1.5rem;
		border-top: 1px solid var(--border);
		padding-top: 1rem;
	}
	.start form {
		margin: 0;
	}
	.start button,
	.button {
		font-weight: 600;
		padding: 0.5rem 1.5rem;
	}
	.start .muted {
		font-size: 0.9em;
	}
	.warnings {
		border-left: 3px solid var(--warn);
	}
	.warnings ul {
		margin: 0;
		padding: 0;
		list-style: none;
		display: grid;
		gap: 0.35rem;
		font-size: 0.92em;
	}
	aside {
		display: grid;
		grid-template-columns: minmax(0, 1fr);
		gap: 1rem;
	}
	aside p {
		margin: 0;
		font-size: 0.9em;
	}
	.skills {
		gap: 0.5rem;
		font-size: 0.9em;
	}
	.skills span {
		display: block;
		font-size: 0.87em;
	}
	.skills + .kept {
		margin-top: 0.5rem;
	}
	table {
		width: 100%;
		border-collapse: collapse;
		font-size: 0.85em;
	}
	td {
		padding: 0.2rem 0.4rem 0.2rem 0;
		white-space: nowrap;
	}
	td:last-child {
		white-space: normal;
	}
	.more {
		display: inline-block;
		margin-top: 0.5rem;
		font-size: 0.85em;
	}
	h3 {
		margin: 0 0 0.5rem;
		font-size: 1rem;
	}
	ul {
		list-style: none;
		padding: 0;
		margin: 0;
		display: grid;
		gap: 0.3rem;
	}
</style>
