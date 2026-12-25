/** The subjects of the learning maps (D-025), in the order every list shows them; `SUBJECTS` in
 * judge/catalog.py is the same list. `ink` is a subject's colour in charts: it keeps it whatever
 * stands beside it, and neighbours in this order stay apart for colour-blind eyes too. */
export type SubjectKind = 'destination' | 'foundation' | 'extra';
export const SUBJECTS: { id: string; name: string; kind: SubjectKind; ink: string }[] = [
	{ id: 'cv', name: 'Computer vision', kind: 'destination', ink: '#8fa5d3' },
	{ id: 'rl', name: 'RL for large models', kind: 'destination', ink: '#c2700f' },
	{ id: 'generative', name: 'Generative modeling', kind: 'destination', ink: '#0e8f86' },
	{ id: 'linalg', name: 'Linear algebra', kind: 'foundation', ink: '#6250b0' },
	{ id: 'calculus', name: 'Calculus', kind: 'foundation', ink: '#e07fa8' },
	{ id: 'probability', name: 'Probability', kind: 'foundation', ink: '#4f8a10' },
	{ id: 'signals', name: 'Signals and systems', kind: 'foundation', ink: '#2f7fd1' },
	{ id: 'ml', name: 'Machine learning', kind: 'foundation', ink: '#c9386b' },
	{ id: 'deep-learning', name: 'Deep learning', kind: 'foundation', ink: '#d79b00' },
	{ id: 'language-models', name: 'Language models', kind: 'foundation', ink: '#8a4a24' },
	{ id: 'bits-and-bobs', name: 'Bits & Bobs', kind: 'extra', ink: '#8b929c' }
];
const BY_ID = new Map(SUBJECTS.map((s) => [s.id, s]));

const KINDS: { kind: SubjectKind; label: string }[] = [
	{ kind: 'destination', label: 'Destinations' },
	{ kind: 'foundation', label: 'Foundations' },
	{ kind: 'extra', label: 'For the taking' }
];

export function subjectName(id: string | null | undefined): string {
	return BY_ID.get(id ?? '')?.name ?? id ?? 'Other';
}

export function subjectInk(id: string): string {
	return BY_ID.get(id)?.ink ?? '#4b5563';
}

/** Sorts subject ids as `SUBJECTS` has them; one it does not name comes last. */
export function bySubject(a: string, b: string): number {
	const at = (id: string) => (BY_ID.has(id) ? SUBJECTS.findIndex((s) => s.id === id) : SUBJECTS.length);
	return at(a) - at(b) || a.localeCompare(b);
}

/** These subjects under what they are for: destinations, foundations, Bits & Bobs. Groups without any are left out. */
export function grouped(ids: Iterable<string>): { label: string; ids: string[] }[] {
	const sorted = [...new Set(ids)].sort(bySubject);
	const other = sorted.filter((id) => !BY_ID.has(id));
	return [
		...KINDS.map(({ kind, label }) => ({ label, ids: sorted.filter((id) => BY_ID.get(id)?.kind === kind) })),
		{ label: 'Other', ids: other }
	].filter((g) => g.ids.length);
}
