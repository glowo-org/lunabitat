import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { changes, refusal, semicolons } from './edits.ts';

const cases: { name: string; base: string[]; text: string[]; n: number; lines: number[] }[] = JSON.parse(
	readFileSync(new URL('../../../judge/edits_cases.json', import.meta.url), 'utf8')
);

for (const c of cases) {
	test(`changed lines, as the judge counts them: ${c.name}`, () => {
		assert.deepEqual(changes(c.base.join('\n'), c.text.join('\n')), { n: c.n, lines: c.lines });
	});
}

test('what is refused before it is sent', () => {
	const edit = { base: 'a = 1\nb = 2\nc = 3\n', max: 1 };
	assert.equal(refusal(edit, 'a = 1\nb = 5\nc = 3\n'), null);
	assert.match(refusal(edit, 'a = 4\nb = 5\nc = 3\n')!, /^2 lines differ .* at most 1 may\.$/);
	assert.match(refusal(edit, `a = 1\nb = ${'1 + '.repeat(30)}1\nc = 3\n`)!, /^Line 2 has 125 characters/);
	assert.equal(refusal(edit, 'a = 1\r\nb = 2\r\nc = 3\r\n'), null, 'line ends of a file from Windows');
	assert.match(refusal(edit, 'a = 1\nb = 2; d = 4\nc = 3\n')!, /one statement/);
	assert.equal(refusal(edit, 'a = 1\nb = "x;y"  # one; two\nc = 3\n'), null, 'a ; in a string or a comment');
});

test('the ; that part statements', () => {
	const all: [string, number][] = [
		['a = 1; b = 2;', 2],
		[`a = 'it\\'s;' ; b = "#;"`, 1],
		[`"""one;\ntwo; '"""\na = 1 # ; `, 0],
		["a = 'open; b = 1\nc = 2; d = 3", 2]
	];
	for (const [text, n] of all) assert.equal(semicolons(text), n, text);
});
