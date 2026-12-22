<!-- Columns on one baseline. A column is a stack of parts, given from the top down. -->
<script lang="ts">
	type Column = { label: string | number; parts: { n: number; colour: string }[]; tip: string };
	let { columns, height = 180 }: { columns: Column[]; height?: number } = $props();

	const total = (c: Column) => c.parts.reduce((sum, p) => sum + p.n, 0);
	const most = $derived(Math.max(1, ...columns.map(total)));
</script>

<div class="columns" style:height="{height + 22}px">
	{#each columns as c (c.label)}
		<div title={c.tip}>
			<span class="count">{total(c) || ''}</span>
			{#each c.parts.filter((p) => p.n) as p (p.colour)}<i style:height="{Math.max(2, (height * p.n) / most - 2)}px" style:background={p.colour}></i>{/each}
		</div>
	{/each}
</div>
<div class={['labels', { many: columns.length > 8 }]}>
	{#each columns as c (c.label)}<span>{c.label}</span>{/each}
</div>

<style>
	.columns,
	.labels {
		display: flex;
		gap: 2px;
	}
	.columns {
		align-items: flex-end;
		border-bottom: 1px solid #c9ced6;
	}
	.columns div {
		flex: 1 1 0;
		min-width: 0;
		height: 100%;
		display: flex;
		flex-direction: column;
		justify-content: flex-end;
		align-items: center;
		gap: 2px;
	}
	.count {
		font-size: 0.8rem;
		line-height: 1.2;
		color: #374151;
	}
	i {
		width: 100%;
		max-width: 64px;
	}
	.count + i {
		border-radius: 4px 4px 0 0;
	}
	.labels {
		margin-top: 4px;
	}
	.labels span {
		flex: 1 1 0;
		min-width: 0;
		text-align: center;
		font-size: 0.8rem;
		line-height: 1.25;
		color: #4b5563;
	}
	/* a phone has no room for every label: every other one */
	@container (max-width: 640px) {
		.many span:nth-child(even) {
			visibility: hidden;
		}
	}
</style>
