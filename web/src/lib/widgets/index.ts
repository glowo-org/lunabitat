import { mount, unmount, type Component } from 'svelte';
import type { Attachment } from 'svelte/attachments';
import BoxIou from './BoxIou.svelte';
import ColorRule from './ColorRule.svelte';
import Gaussian from './Gaussian.svelte';
import Halving from './Halving.svelte';
import Hsv from './Hsv.svelte';
import IntegralImage from './IntegralImage.svelte';
import LinearMap from './LinearMap.svelte';
import Mix from './Mix.svelte';
import Moments from './Moments.svelte';
import Morphology from './Morphology.svelte';
import Otsu from './Otsu.svelte';
import Pooling from './Pooling.svelte';
import Resize from './Resize.svelte';
import ShiftedSlice from './ShiftedSlice.svelte';
import SlidingWindow from './SlidingWindow.svelte';
import Vectors from './Vectors.svelte';

// The interactive widgets of problem pages (D-018 A, D-020). A page holds
// <div class="widget" data-widget="kind" data-config="{json}">fallback SVG</div>, written by the judge
// (judge/draw.py Widget); this starts each one in place of its fallback. Kinds here and in
// draw.Widget.KINDS must match.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const KINDS: Record<string, Component<{ config: any }>> = {
	'box-iou': BoxIou,
	'color-rule': ColorRule,
	gaussian: Gaussian,
	halving: Halving,
	hsv: Hsv,
	'integral-image': IntegralImage,
	'linear-map': LinearMap,
	mix: Mix,
	moments: Moments,
	morphology: Morphology,
	otsu: Otsu,
	pooling: Pooling,
	resize: Resize,
	'shifted-slice': ShiftedSlice,
	'sliding-window': SlidingWindow,
	vectors: Vectors
};

/** Start the widgets in a block of statement HTML; a new `html` (another page) starts them again. */
export function widgets(html: string | null | undefined): Attachment<HTMLElement> {
	return (node) => {
		void html; // the dependency: the attachment runs again when the page changes
		let live: ReturnType<typeof mount>[] = [];
		let stopped = false;
		// after {@html} has put the page in place
		queueMicrotask(() => {
			if (stopped) return;
			for (const el of node.querySelectorAll<HTMLElement>('.widget[data-widget]')) {
				const C = KINDS[el.dataset.widget ?? ''];
				if (!C) continue;
				let config: unknown;
				try {
					config = JSON.parse(el.dataset.config ?? '{}');
				} catch {
					continue; // keep the drawing
				}
				el.replaceChildren();
				live.push(mount(C, { target: el, props: { config } }));
			}
		});
		return () => {
			stopped = true;
			for (const w of live) unmount(w);
			live = [];
		};
	};
}
