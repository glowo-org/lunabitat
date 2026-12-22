// What is open in the panel beside the page (F-014): concepts, each a tab, under the one it was opened from.
import { createContext } from 'svelte';
import type { ConceptView } from '$lib/types';

/** `depth`: how many concepts lie between the page and this one. `view` is null while it loads. */
export type Tab = { id: string; depth: number; view: ConceptView | null; failed: boolean };

const KEPT = 'knowledge';

export class Knowledge {
	tabs = $state.raw<Tab[]>([]);
	active = $state<string | null>(null);
	shown = $derived(this.tabs.find((t) => t.id === this.active) ?? null);
	/** What the page is about: another problem starts with an empty panel. */
	#scope = '';
	#query = '';

	/** The page on screen. `problem` is the one being solved, whose solution must stay shut; `lang` is a
	 * proof sheet's own. Tabs stay while the learner is at the same thing, and come back after a reload. */
	at(scope: string, problem: string | null, lang: string | null, fresh: boolean) {
		this.#query = new URLSearchParams({ ...(problem && { from: problem }), ...(lang && { lang }) }).toString();
		if (scope === this.#scope) return;
		this.#scope = scope;
		this.tabs = [];
		this.active = null;
		if (!fresh) return this.#keep();
		try {
			const kept = JSON.parse(sessionStorage.getItem(KEPT) ?? 'null');
			if (kept?.scope !== scope) return;
			this.tabs = kept.tabs.map(([id, depth]: [string, number]) => ({ id, depth, view: null, failed: false }));
			this.active = kept.active;
			for (const t of this.tabs) this.#load(t.id);
		} catch {
			// nothing kept, or not ours
		}
	}

	/** Open a concept, from another one or from the page: one already open is only shown. */
	open(id: string, from: string | null = null) {
		const tab = this.tabs.find((t) => t.id === id);
		if (!tab) {
			const i = this.tabs.findIndex((t) => t.id === from);
			const depth = i < 0 ? 0 : this.tabs[i].depth + 1;
			let at = i < 0 ? this.tabs.length : i + 1;
			while (at < this.tabs.length && this.tabs[at].depth >= depth) at += 1; // after its siblings
			this.tabs = this.tabs.toSpliced(at, 0, { id, depth, view: null, failed: false });
			this.#load(id);
		} else if (tab.failed || tab.view?.html === null) this.#load(id); // the problem may be solved by now
		this.active = id;
		this.#keep();
	}

	/** Close a tab; the one above it shows, else the next. */
	close(id: string) {
		const i = this.tabs.findIndex((t) => t.id === id);
		if (i < 0) return;
		// what was opened from it moves up a step
		let end = i + 1;
		while (end < this.tabs.length && this.tabs[end].depth > this.tabs[i].depth) end += 1;
		this.tabs = this.tabs.flatMap((t, k) => (k === i ? [] : k > i && k < end ? [{ ...t, depth: t.depth - 1 }] : [t]));
		if (this.active === id) this.active = (this.tabs[i - 1] ?? this.tabs[i])?.id ?? null;
		this.#keep();
	}

	clear() {
		this.tabs = [];
		this.active = null;
		this.#keep();
	}

	async #load(id: string) {
		const put = (change: Partial<Tab>) => (this.tabs = this.tabs.map((t) => (t.id === id ? { ...t, ...change } : t)));
		put({ failed: false });
		try {
			const res = await fetch(`/concepts/${id}?${this.#query}`);
			if (!res.ok || !res.headers.get('content-type')?.includes('json')) throw new Error(String(res.status));
			put({ view: await res.json() });
		} catch {
			put({ failed: true });
		}
	}

	#keep() {
		sessionStorage.setItem(KEPT, JSON.stringify({ scope: this.#scope, active: this.active, tabs: this.tabs.map((t) => [t.id, t.depth]) }));
	}
}

export const [getKnowledge, setKnowledge] = createContext<Knowledge>();
