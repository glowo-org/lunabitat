// What is open in the panel beside the page (F-014): concepts, each a card of its own.
import { createContext } from 'svelte';
import type { ConceptView } from '$lib/types';

/** `open`: unfolded. `view` is null while it loads. */
export type Card = { id: string; open: boolean; view: ConceptView | null; failed: boolean };

const KEPT = 'knowledge-cards';

export class Knowledge {
	cards = $state.raw<Card[]>([]);
	/** Put aside with its cards; a button brings it back. */
	hidden = $state(false);
	shown = $derived(this.cards.length > 0 && !this.hidden);
	/** The card last asked for: the panel moves to it. A new object each time, so asking again counts. */
	asked = $state.raw<{ id: string } | null>(null);
	/** What the page is about: another problem starts with an empty panel. */
	#scope = '';
	#query = '';

	/** The page on screen. `problem` is the one being solved, whose solution must stay shut; `lang` is a
	 * proof sheet's own. Cards stay while the learner is at the same thing, and come back after a reload. */
	at(scope: string, problem: string | null, lang: string | null, fresh: boolean) {
		this.#query = new URLSearchParams({ ...(problem && { from: problem }), ...(lang && { lang }) }).toString();
		if (scope === this.#scope) return;
		this.#scope = scope;
		this.cards = [];
		this.asked = null;
		this.hidden = false;
		if (!fresh) return this.#keep();
		try {
			const kept = JSON.parse(sessionStorage.getItem(KEPT) ?? 'null');
			if (kept?.scope !== scope) return;
			this.cards = kept.cards.map(([id, open]: [string, boolean]) => ({ id, open, view: null, failed: false }));
			this.hidden = kept.hidden;
			for (const c of this.cards) this.#load(c.id);
		} catch {
			// nothing kept, or not ours
		}
	}

	/** Open a concept: a new card, right under the one it was pressed in, else at the end. One already
	 * there is unfolded and moved to. */
	open(id: string, from: string | null = null) {
		const card = this.cards.find((c) => c.id === id);
		if (!card) {
			const i = this.cards.findIndex((c) => c.id === from);
			this.cards = this.cards.toSpliced(i < 0 ? this.cards.length : i + 1, 0, { id, open: true, view: null, failed: false });
			this.#load(id);
		} else {
			if (!card.open) this.#put(id, { open: true });
			if (card.failed || card.view?.html === null) this.#load(id); // the problem may be solved by now
		}
		this.hidden = false;
		this.asked = { id };
		this.#keep();
	}

	fold(id: string) {
		this.#put(id, { open: !this.cards.find((c) => c.id === id)?.open });
		this.#keep();
	}

	/** The panel goes with its last card. */
	close(id: string) {
		this.cards = this.cards.filter((c) => c.id !== id);
		this.#keep();
	}

	hide(hidden: boolean) {
		this.hidden = hidden;
		this.asked = null;
		this.#keep();
	}

	clear() {
		this.cards = [];
		this.#keep();
	}

	#put(id: string, change: Partial<Card>) {
		this.cards = this.cards.map((c) => (c.id === id ? { ...c, ...change } : c));
	}

	async #load(id: string) {
		this.#put(id, { failed: false });
		try {
			const res = await fetch(`/concepts/${id}?${this.#query}`);
			if (!res.ok || !res.headers.get('content-type')?.includes('json')) throw new Error(String(res.status));
			this.#put(id, { view: await res.json() });
		} catch {
			this.#put(id, { failed: true });
		}
	}

	#keep() {
		sessionStorage.setItem(KEPT, JSON.stringify({ scope: this.#scope, hidden: this.hidden, cards: this.cards.map((c) => [c.id, c.open]) }));
	}
}

export const [getKnowledge, setKnowledge] = createContext<Knowledge>();
