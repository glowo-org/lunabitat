<script lang="ts">
	// Boxes to drag into order (F-012): with the mouse or a finger, or with the arrow keys on a box.
	// `order` holds the options from top to bottom; `right`, once the answer is in, the right order.
	import { tick } from 'svelte';
	import { flip } from 'svelte/animate';

	let { options, order = $bindable(), right = null, disabled = false }: { options: string[]; order: number[]; right?: number[] | null; disabled?: boolean } = $props();

	let list = $state<HTMLElement>();
	let held = $state<number | null>(null);
	/** How far the held box is drawn from its place in the list, so that it follows the pointer. */
	let shift = $state(0);
	let grab = 0;

	function moveTo(id: number, to: number) {
		const rest = order.filter((x) => x !== id);
		order = [...rest.slice(0, to), id, ...rest.slice(to)];
	}

	function down(e: PointerEvent, id: number) {
		if (disabled || e.button) return;
		e.preventDefault(); // no text selection while dragging
		const box = e.currentTarget as HTMLElement;
		box.focus();
		grab = e.clientY - box.getBoundingClientRect().top;
		shift = 0;
		held = id;
	}

	async function move(e: PointerEvent) {
		if (held === null || !list) return;
		const at = order.indexOf(held);
		const boxes = [...list.children] as HTMLElement[];
		const top = e.clientY - list.getBoundingClientRect().top - grab;
		const middle = top + boxes[at].offsetHeight / 2;
		// offsetTop leaves out the transform, so it is the place in the list
		const to = boxes.filter((b, i) => i !== at && b.offsetTop + b.offsetHeight / 2 < middle).length;
		if (to !== at) {
			moveTo(held, to);
			await tick();
		}
		if (held !== null) shift = top - (list.children[order.indexOf(held)] as HTMLElement).offsetTop;
	}

	const drop = () => ((held = null), (shift = 0));

	async function key(e: KeyboardEvent, id: number) {
		const step = e.key === 'ArrowUp' ? -1 : e.key === 'ArrowDown' ? 1 : 0;
		const to = order.indexOf(id) + step;
		if (!step || disabled || to < 0 || to >= order.length) return;
		e.preventDefault();
		moveTo(id, to);
		await tick();
		(list?.children[to] as HTMLElement | undefined)?.focus();
	}
</script>

<svelte:window onpointermove={move} onpointerup={drop} onpointercancel={drop} />

<div class="boxes" role="listbox" aria-label="Steps, first to last" bind:this={list}>
	{#each order as id, i (id)}
		{@const place = right ? right.indexOf(id) : i}
		<div
			class={['box', { held: held === id, still: disabled, right: right && place === i, wrong: right && place !== i }]}
			style:transform={held === id ? `translateY(${shift}px)` : undefined}
			animate:flip={{ duration: held === id ? 0 : 160 }}
			role="option"
			aria-selected={held === id}
			tabindex={disabled ? -1 : 0}
			onpointerdown={(e) => down(e, id)}
			onkeydown={(e) => key(e, id)}
		>
			<span class="n">{i + 1}</span>
			<!-- eslint-disable-next-line svelte/no-at-html-tags -- rendered server-side from our own question files -->
			<span class="text">{@html options[id]}</span>
			<span class="end">{#if right}{place === i ? '✓' : `belongs at ${place + 1}`}{:else}⠿{/if}</span>
		</div>
	{/each}
</div>

<style>
	.boxes {
		position: relative;
		display: grid;
		gap: 0.5rem;
	}
	.box {
		display: flex;
		align-items: center;
		gap: 0.7rem;
		min-height: 3rem;
		padding: 0.5rem 0.8rem;
		font-size: 1.02rem;
		background: #fff;
		border: 1px solid #c9ced6;
		border-radius: 6px;
		cursor: grab;
		user-select: none;
		touch-action: none;
	}
	.box.held {
		position: relative;
		z-index: 2;
		cursor: grabbing;
		border-color: var(--accent);
		box-shadow: 0 6px 16px rgb(0 0 0 / 0.16);
	}
	.box.still {
		cursor: default;
		touch-action: auto;
	}
	.box.right {
		border-color: #6dbb6d;
		background: #e6f5e6;
	}
	.box.wrong {
		border-color: #e29a94;
		background: #fdeceb;
	}
	.n {
		flex: none;
		width: 1.3rem;
		text-align: center;
		font-weight: 700;
		color: var(--accent);
	}
	.text {
		flex: 1;
		min-width: 0;
	}
	.end {
		flex: none;
		color: var(--muted);
		font-size: 0.9rem;
	}
	.right .end {
		color: var(--ok);
		font-weight: 700;
	}
	.wrong .end {
		color: var(--bad);
	}
</style>
