<!-- This week so far, each number next to the same moment last week: better green, worse yellow. -->
<script lang="ts">
	import { plural, spent } from '$lib/stats/format';
	import type { Stats } from '$lib/stats/stats';

	let { week }: { week: Stats['week'] } = $props();

	type Figure = { label: string; now: string; of?: string; was: string; change?: string; better?: boolean };
	function weigh(label: string, now: number | null, then: number | null, how: { say?: (n: number) => string; gap?: (n: number) => string; more?: 'worse'; of?: string } = {}): Figure {
		const { say = String, gap = say, more, of } = how;
		const shown = now === null ? '–' : say(now);
		if (now === null || then === null) return { label, now: shown, of, was: then === null ? 'nothing to compare' : `was ${say(then)}` };
		if (now === then) return { label, now: shown, of, was: 'same as then' };
		return { label, now: shown, of, was: `was ${then ? say(then) : 0}`, change: `${now > then ? '▲' : '▼'} ${gap(Math.abs(now - then))}`, better: now > then !== (more === 'worse') };
	}
	/** Times are compared as they are written: in minutes, once either has one. */
	const times = $derived.by(() => {
		const both = [week.now.seconds, week.then.seconds];
		return Math.max(...both) < 60 ? both : both.map((s) => 60 * Math.round(s / 60));
	});
	const rows = $derived([
		{
			name: 'Shorts',
			figures: [
				weigh('answered', week.now.answered, week.then.answered),
				weigh('time spent', times[0], times[1], { say: spent }),
				weigh('right', week.now.right, week.then.right, { say: (n) => `${n}%`, gap: (n) => plural(n, 'point') })
			]
		},
		{
			name: 'Skills',
			figures: [
				weigh('faded', week.now.faded, week.then.faded, { more: 'worse' }),
				weigh('reviewed in time', week.now.saved, week.then.saved),
				weigh('learnt in all', week.now.learnt, week.then.learnt, { of: ` / ${week.bank}` })
			]
		}
	]);
</script>

{#each rows as row (row.name)}
	<div class="row">
		<h4>{row.name}</h4>
		<div class="figures">
			{#each row.figures as f (f.label)}
				<div>
					<div class="now">{f.now}{#if f.of}<span>{f.of}</span>{/if}</div>
					<div class="label">{f.label}</div>
					<div class="then">{#if f.change}<b class={{ better: f.better }}>{f.change}</b>{/if}<span>{f.was}</span></div>
				</div>
			{/each}
		</div>
	</div>
{/each}

<style>
	.row {
		padding: 1rem 0 0.9rem;
		border-top: 1px solid #eceef1;
	}
	h4 {
		margin: 0 0 0.5rem;
		font-size: 1rem;
	}
	.figures {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	.now {
		font-size: clamp(1.4rem, calc(0.9rem + 2.4vw), 2rem);
		font-weight: 600;
		line-height: 1.15;
		white-space: nowrap;
	}
	.now span {
		font-size: 0.6em;
		font-weight: 400;
		color: #4b5563;
	}
	.label {
		margin: 2px 0 7px;
		font-size: 0.93rem;
		line-height: 1.35;
		color: #4b5563;
	}
	.then {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 3px 7px;
		font-size: 0.87rem;
		line-height: 1.5;
		color: #4b5563;
	}
	.then b {
		padding: 1px 9px;
		border-radius: 999px;
		white-space: nowrap;
		background: #fde58a;
		color: #5a4300;
	}
	.then b.better {
		background: #d9f1de;
		color: #14572a;
	}
</style>
