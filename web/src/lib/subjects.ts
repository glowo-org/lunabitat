/** The subjects of the syllabus (problems/syllabus/, D-016); CV problems show their tier instead. */
const NAMES: Record<string, string> = { cv: 'computer vision', linalg: 'linear algebra', signals: 'signals and systems', calculus: 'calculus', probability: 'probability', ml: 'machine learning' };

/** The groups of the sidebar, in this order (F-014); a subject not named here comes last. */
export const GROUPS = [
	{ id: 'linalg', label: 'Linear Algebra' },
	{ id: 'cv', label: 'Computer Vision' }
];

export function subjectName(id: string | null | undefined): string {
	return NAMES[id ?? 'cv'] ?? id ?? 'computer vision';
}

/** Where a problem sits: its tier for CV, otherwise its subject. */
export function placeOf(p: { tier?: number | null; subject?: string | null }, short = false): string {
	if (p.tier != null) return short ? String(p.tier) : `tier ${p.tier}`;
	return subjectName(p.subject);
}
