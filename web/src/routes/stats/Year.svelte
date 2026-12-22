<!-- The last 12 months, a square a day and a column a week, from Sunday down to Saturday. -->
<script lang="ts">
	import { dayText, plural } from '$lib/stats/format';
	import type { Stats } from '$lib/stats/stats';

	let { year, totals }: { year: Stats['year']; totals: Stats['totals'] } = $props();

	let mode = $state<'problems' | 'shorts'>('problems');
	let pointed = $state<number | null>(null);

	const RAMP = ['#e9ecf0', '#b4e0bd', '#74c385', '#2f9e44', '#17652a'];
	const STEPS = { problems: [1, 2, 3, 4], shorts: [1, 5, 10, 20] };
	const values = $derived(year[mode]);
	const colour = (n: number) => RAMP[STEPS[mode].filter((step) => n >= step).length];
	const weeks = $derived(Math.ceil(values.length / 7));
	/** A month is named over the week that holds its first day. */
	const months = $derived(
		Array.from({ length: weeks - 1 }, (_, w) => ({ w, saturday: year.from + 7 * w + 6 }))
			.filter(({ saturday }) => dayText(saturday, { month: 'numeric' }) !== dayText(saturday - 7, { month: 'numeric' }))
			.map(({ w, saturday }) => ({ w, name: dayText(saturday, { month: 'short' }).slice(0, 3) }))
	);
	const say = (i: number) =>
		`${dayText(year.from + i, { weekday: 'long', day: 'numeric', month: 'long' })}: ` +
		(mode === 'problems'
			? values[i] ? `${plural(values[i], 'problem')} solved` : 'nothing solved'
			: values[i] ? plural(values[i], 'short question') : 'no short questions');
	const figures = $derived(
		mode === 'problems'
			? [
					[totals.solved, 'problems solved in all'],
					[totals.month, 'in the last 30 days'],
					[totals.days, 'days of practice'],
					[totals.longest, 'days in a row at most']
				]
			: [
					[totals.answered, 'answered in all'],
					[totals.answeredMonth, 'in the last 30 days'],
					[totals.shortsDays, 'days with Shorts']
				]
	);
	function point(e: PointerEvent) {
		const i = (e.target as HTMLElement).dataset.day;
		pointed = i === undefined ? null : +i;
	}
</script>

<section class="panel">
	<header>
		<h2>The last 12 months</h2>
		<div class="modes" role="group" aria-label="What to count">
			<button aria-pressed={mode === 'problems'} onclick={() => (mode = 'problems')}>Problems</button>
			<button aria-pressed={mode === 'shorts'} onclick={() => (mode = 'shorts')}>Shorts</button>
		</div>
	</header>
	<div class="scroll">
		<div class="map">
			<div class="weekdays" aria-hidden="true"><span></span><span></span><span>Mon</span><span></span><span>Wed</span><span></span><span>Fri</span><span></span></div>
			<div class="weeks" style:--weeks={weeks}>
				<div class="months" aria-hidden="true">
					{#each months as m (m.w)}<span style:grid-column={m.w + 1}>{m.name}</span>{/each}
				</div>
				<div class="days" role="img" aria-label="{figures[0][0]} {figures[0][1]}" onpointerover={point} onpointerleave={() => (pointed = null)}>
					{#each values as n, i (i)}<span data-day={i} style:background={colour(n)}></span>{/each}
				</div>
			</div>
		</div>
	</div>
	<div class="under">
		<span class="said">{pointed === null ? 'Point at a day to see it.' : say(pointed)}</span>
		<span class="ramp">less {#each RAMP as c (c)}<i style:background={c}></i>{/each} more</span>
	</div>
	<dl>
		{#each figures as [n, label] (label)}<div><dd>{n}</dd><dt>{label}</dt></div>{/each}
	</dl>
</section>

<style>
	header {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.4rem 1rem;
		margin-bottom: 0.6rem;
	}
	h2 {
		margin: 0;
		font-size: 1.13rem;
		flex: 1 1 12rem;
	}
	.modes {
		display: inline-flex;
		border: 1px solid var(--border);
		border-radius: 6px;
		overflow: hidden;
	}
	.modes button {
		border-radius: 0;
		background: #fff;
		color: #4b5563;
		font-weight: 600;
	}
	.modes button[aria-pressed='true'] {
		background: var(--text);
		color: #fff;
	}
	/* on a phone the map is wider than the page: it opens at its end, at today */
	.scroll {
		overflow-x: auto;
		direction: rtl;
	}
	.map {
		direction: ltr;
		min-width: 760px;
		display: flex;
		gap: 6px;
		font-size: 11px;
		line-height: 1;
		color: #4b5563;
	}
	.weekdays {
		flex: none;
		width: 28px;
		display: grid;
		grid-template-rows: 16px repeat(7, minmax(0, 1fr));
		gap: 3px;
		align-items: center;
	}
	.weeks {
		flex: 1;
		min-width: 0;
	}
	.months,
	.days {
		display: grid;
		grid-template-columns: repeat(var(--weeks), minmax(0, 1fr));
		gap: 3px;
	}
	.months {
		height: 16px;
		margin-bottom: 3px;
	}
	.months span {
		grid-row: 1;
		white-space: nowrap;
	}
	.days {
		grid-template-rows: repeat(7, auto);
		grid-auto-flow: column;
	}
	.days span {
		aspect-ratio: 1;
		border-radius: 3px;
	}
	.days span:hover {
		outline: 1.5px solid var(--text);
	}
	.under {
		display: flex;
		flex-wrap: wrap;
		gap: 0.2rem 1rem;
		margin: 0.5rem 0 0 34px;
		font-size: 0.83rem;
		color: #4b5563;
	}
	.said {
		flex: 1 1 14rem;
	}
	.ramp {
		display: inline-flex;
		align-items: center;
		gap: 3px;
	}
	.ramp i {
		width: 13px;
		height: 13px;
		border-radius: 3px;
	}
	dl {
		display: flex;
		flex-wrap: wrap;
		gap: 0.5rem 2.75rem;
		margin: 0.75rem 0 0;
		padding-top: 0.75rem;
		border-top: 1px solid #eceef1;
	}
	dl div {
		display: flex;
		flex-direction: column;
	}
	dd {
		margin: 0;
		font-size: 1.45rem;
		font-weight: 600;
		line-height: 1.2;
	}
	dt {
		font-size: 0.87rem;
		color: #4b5563;
	}
	@container (max-width: 640px) {
		.under {
			margin-left: 0;
		}
	}
</style>
