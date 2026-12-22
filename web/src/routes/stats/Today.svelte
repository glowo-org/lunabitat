<!--
	Today: the days before it as a chain that leads into the line of the day, with each problem solved
	(named above the line) and each sitting of short questions (below it) at its hour. A phone shows the
	chain alone, with today as its last day.
-->
<script lang="ts">
	import { dayText, plural, spent } from '$lib/stats/format';
	import type { Stats } from '$lib/stats/stats';

	let { today }: { today: Stats['today'] } = $props();

	const days = $derived([...today.before, { day: today.day, on: today.on }]);
	const hours = $derived([today.now, ...today.problems.map((p) => p.hour), ...today.shorts.map((s) => s.hour)]);
	// a learner day runs from 4 to 28 (4 a.m.); the line shows 6 to 24 unless something happened outside
	const from = $derived(Math.min(...hours) < 6 ? 4 : 6);
	const to = $derived(Math.max(...hours) > 24 ? 28 : 24);
	/** An hour's place on the line, out of 100. */
	const at = (hour: number) => (100 * (Math.min(to, Math.max(from, hour)) - from)) / (to - from);
	const ticks = $derived([6, 9, 12, 15, 18, 21, 24, 27].filter((h) => h >= from && h <= to));
	const clock = (h: number) => `${String(h === 24 && to === 24 ? 24 : h % 24).padStart(2, '0')}:00`;

	let width = $state(860);
	/** About how wide a name is, in pixels. */
	const wide = (text: string) => text.length * 7.2;

	type Mark = { x: number; n: number; name: string; href?: string; tip: string };
	/** Marks whose names would touch become one. */
	function join<T>(items: T[], hour: (x: T) => number, mark: (xs: T[]) => Omit<Mark, 'x'>): Mark[] {
		const groups: T[][] = [];
		const middle = (g: T[]) => (at(hour(g[0])) + at(hour(g.at(-1)!))) / 2;
		for (const x of items) {
			const last = groups.at(-1);
			if (last && ((at(hour(x)) - middle(last)) / 100) * width < (wide(mark(last).name) + wide(mark([x]).name)) / 2 + 14) last.push(x);
			else groups.push([x]);
		}
		return groups.map((g) => ({ x: middle(g), ...mark(g) }));
	}
	/** On a short line a title would cover half the day. */
	const titled = $derived(width > 560);
	const problems = $derived(
		join(today.problems, (p) => p.hour, (ps) => ({
			n: ps.length,
			name: ps.length === 1 && titled ? ps[0].title : plural(ps.length, 'problem'),
			href: ps.length === 1 ? `/problem/${ps[0].slug}` : undefined,
			tip: ps.map((p) => p.title).join(', ')
		}))
	);
	const shorts = $derived(
		join(today.shorts, (s) => s.hour, (ss) => {
			const n = ss.reduce((sum, s) => sum + s.n, 0);
			return { n, name: plural(n, 'Short'), tip: `${plural(n, 'short question')} answered` };
		})
	);
	const near = (m: Mark, others: Mark[]) => others.some((o) => (Math.abs(o.x - m.x) / 100) * width < 30);
	/** Where a name starts, so that it stays on the line. */
	function side(m: Mark): string {
		const half = wide(m.name) / 2;
		const x = (m.x / 100) * width;
		return x < half ? '-14px' : x + half > width ? 'calc(-100% + 14px)' : '-50%';
	}
	const answered = $derived(today.shorts.reduce((sum, s) => sum + s.n, 0));
</script>

<section class="panel today">
	<header>
		<h2>Today</h2>
		<span class="date">{dayText(today.day, { weekday: 'long', day: 'numeric', month: 'long' })}</span>
		<span class="sum"><b>{today.problems.length}</b> {today.problems.length === 1 ? 'problem' : 'problems'}</span>
		<span class="sum"><b>{answered}</b> {answered === 1 ? 'Short' : 'Shorts'}{answered ? ` in ${spent(today.seconds)}` : ''}</span>
		<span class="sum"><b>{today.skills}</b> {today.skills === 1 ? 'skill' : 'skills'} refreshed</span>
	</header>
	<div class="line">
		<div class="chain">
			<div class="streak">
				<svg viewBox="4 1 15.500 20.500" width="29" height="38" aria-hidden="true" class={{ out: !today.streak }}>
					<path class="flame" d="M12.6 1.8c.5 3.700 5.900 5.900 5.900 12a6.700 6.700 0 0 1-13.400 0c0-2.600 1.400-4.300 2.600-5.600.5 1.500 1.200 2.200 2 2.500-.3-3.300.6-6.600 2.900-8.900z" />
					<path class="heart" d="M12.100 11.600c.3 1.800 2.700 2.500 2.700 4.900a2.900 2.900 0 0 1-5.800 0c0-1.500.9-2.200 1.500-2.900.3.700.6 1 1 1.100-.1-1.200.1-2.300.6-3.100z" />
				</svg>
				{today.streak ? `${plural(today.streak, 'day')} in a row` : 'No streak yet'}
			</div>
			{#each days as d, i (d.day)}
				{#if d.on && (days[i + 1]?.on ?? false)}<span class="link" style:--i={i}></span>{/if}
				<span class={['bead', { on: d.on, now: d.day === today.day }]} style:--i={i} title="{dayText(d.day, { weekday: 'long' })}: {d.on ? 'practised' : 'a day off'}">{d.on ? '✓' : ''}</span>
				<span class={['weekday', { now: d.day === today.day }]} style:--i={i}>{dayText(d.day, { weekday: 'short' })}</span>
			{/each}
		</div>
		<div class="day">
			<div class="track" bind:clientWidth={width}>
				<span class="rail"></span>
				<span class={['rail', 'past', { on: today.on }]} style:width="{at(today.now)}%"></span>
				{#each ticks as h (h)}
					<span class="tick" style:left="{at(h)}%" style:transform="translateX({h === from ? '0' : h === to ? '-100%' : '-50%'})">{clock(h)}</span>
				{/each}
				{#each problems as m (m.x)}
					<div class={['mark', 'problem', { near: near(m, shorts) }]} style:left="{m.x}%" title={m.tip}>
						<span class="dot">{m.n}</span>
						<span class="name" style:transform="translateX({side(m)})">{#if m.href}<a href={m.href}>{m.name}</a>{:else}{m.name}{/if}</span>
					</div>
				{/each}
				{#each shorts as m (m.x)}
					<div class={['mark', 'short', { near: near(m, problems) }]} style:left="{m.x}%" title={m.tip}>
						<span class="dot">{m.n}</span>
						<span class="name" style:transform="translateX({side(m)})">{m.name}</span>
					</div>
				{/each}
			</div>
		</div>
	</div>
</section>

<style>
	.today {
		padding: 1.1rem 1.6rem 1rem;
		margin-bottom: 1.25rem;
	}
	header {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.2rem 1.6rem;
	}
	h2 {
		margin: 0;
		font-size: 1.4rem;
	}
	.date {
		flex: 1 1 11rem;
		margin-left: -0.75rem;
		color: #4b5563;
		font-size: 0.93rem;
	}
	.sum {
		color: #4b5563;
		font-size: 0.93rem;
		white-space: nowrap;
	}
	.sum b {
		font-size: 1.45rem;
		color: var(--text);
	}
	.line {
		--y: 78px;
		display: flex;
		flex-wrap: wrap;
		row-gap: 0.9rem;
		margin-top: 0.6rem;
	}
	.chain {
		--beads: 6;
		flex: 0 1 318px;
		min-width: 290px;
		position: relative;
		z-index: 1; /* its last link runs onto the day's ground */
		height: 148px;
	}
	.streak {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		height: 44px;
		font-size: 1.07rem;
		font-weight: 600;
	}
	.flame {
		fill: #f97316;
	}
	.heart {
		fill: #fde68a;
	}
	.out path {
		fill: #cfd5dc;
	}
	.link,
	.rail {
		position: absolute;
		top: calc(var(--y) - 2px);
		height: 4px;
		background: #9ed3aa;
	}
	.link,
	.bead,
	.weekday {
		left: calc(var(--i) * 100% / var(--beads));
	}
	.link {
		width: calc(100% / var(--beads));
	}
	.chain .now {
		display: none;
	}
	.bead,
	.dot {
		width: 28px;
		height: 28px;
		border-radius: 50%;
		display: grid;
		place-items: center;
		font-weight: 700;
		font-size: 0.87rem;
		line-height: 1;
		color: #fff;
	}
	.bead {
		position: absolute;
		top: calc(var(--y) - 14px);
		border: 2px solid #c5ccd4;
		background: #fff;
	}
	.bead.on {
		border-color: #2f9e44;
		background: #2f9e44;
	}
	.weekday,
	.tick {
		position: absolute;
		top: calc(var(--y) + 47px);
		font-size: 0.8rem;
		line-height: 1;
		color: var(--muted);
	}
	.weekday {
		width: 28px;
		text-align: center;
	}
	.day {
		flex: 1 1 300px;
		min-width: 0;
		position: relative;
		height: 148px;
	}
	.day::before {
		content: '';
		position: absolute;
		inset: 14px -14px 0 -12px;
		border-radius: 8px;
		background: #f5f7fa;
	}
	.track {
		position: relative;
	}
	.rail {
		left: 0;
		width: 100%;
		border-radius: 0 2px 2px 0;
		background: #e1e5ea;
	}
	.past {
		background: #c6cdd6;
	}
	.past.on {
		background: #9ed3aa;
	}
	.mark {
		position: absolute;
		top: var(--y);
	}
	.dot {
		position: absolute;
		transform: translate(-50%, -50%);
		border: 2px solid #fff;
		background: #7a67c4;
	}
	.problem .dot {
		background: #2f9e44;
	}
	/* a problem and a sitting at nearly the same hour step aside for each other */
	.problem.near .dot {
		margin-top: -10px;
	}
	.short.near .dot {
		margin-top: 10px;
	}
	.name {
		position: absolute;
		top: 19px;
		font-size: 0.87rem;
		line-height: 1.2;
		white-space: nowrap;
		color: #4b5563;
	}
	.problem .name {
		top: -38px;
		font-weight: 600;
		color: var(--text);
	}
	.problem.near .name {
		top: -44px;
	}
	.short.near .name {
		top: 25px;
	}
	.name a {
		color: inherit;
	}
	@container (max-width: 640px) {
		.day {
			display: none;
		}
		.chain {
			--beads: 7;
		}
		.chain .now {
			display: grid;
		}
	}
</style>
