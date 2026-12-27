// A step that hands out a program and lets a few of its lines change (D-031): the same count as
// judge/edits.py, which has the last word; judge/edits_cases.json holds cases for both.

export type Edit = { base: string; max: number };

/** The longest a changed line may be. */
export const MAX_LINE = 100;

/** The lines that count, with their numbers from 1: no blank ones, none that hold only a comment. */
function lines(text: string): [number, string][] {
	return text
		.replaceAll('\r\n', '\n')
		.split('\n')
		.map((r, i): [number, string] => [i + 1, r.trimEnd()])
		.filter(([, r]) => r.trim() && !r.trimStart().startsWith('#'));
}

/** How many lines differ (replaced, added or removed), and which lines of `text` are new or replaced. */
export function changes(base: string, text: string): { n: number; lines: number[] } {
	const a = lines(base).map(([, r]) => r);
	const b = lines(text);
	const d = Array.from({ length: a.length + 1 }, (_, i) => Array.from({ length: b.length + 1 }, (_, j) => (i && j ? 0 : i + j)));
	const step = (i: number, j: number) => d[i - 1][j - 1] + (a[i - 1] === b[j - 1][1] ? 0 : 1);
	for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(step(i, j), d[i - 1][j] + 1, d[i][j - 1] + 1);
	const fresh: number[] = [];
	let i = a.length;
	let j = b.length;
	while (i || j) {
		if (i && j && d[i][j] === step(i, j)) {
			i--;
			j--;
			if (a[i] !== b[j][1]) fresh.push(b[j][0]);
		} else if (j && d[i][j] === d[i][j - 1] + 1) {
			j--;
			fresh.push(b[j][0]);
		} else i--;
	}
	return { n: d[a.length][b.length], lines: fresh.reverse() };
}

/** How many `;` part statements: those in strings and comments do not. */
export function semicolons(text: string): number {
	const rest = text.replace(/'''[^]*?'''|"""[^]*?"""|'(?:\\.|[^'\\\n])*'|"(?:\\.|[^"\\\n])*"|#.*/g, '');
	return rest.split(';').length - 1;
}

/** Why a submission would not be taken, or null. */
export function refusal({ base, max }: Edit, text: string): string | null {
	const { n, lines: fresh } = changes(base, text);
	if (n > max) return `${n} lines differ from the given program, and at most ${max} may.`;
	const rows = text.replaceAll('\r\n', '\n').split('\n');
	const long = fresh.find((k) => rows[k - 1].trimEnd().length > MAX_LINE);
	if (long) return `Line ${long} has ${rows[long - 1].trimEnd().length} characters; a line you change may have ${MAX_LINE}.`;
	return semicolons(text) > semicolons(base) ? 'A line holds one statement: no `;`.' : null;
}
