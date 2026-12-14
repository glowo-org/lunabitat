// Screenshots of a problem's pages as the learner sees them, figures and widgets included (D-020),
// one PNG per page, for composers and reviewers who read images. Needs the dev server up
// (`web-dev` in .claude/launch.json) and Google Chrome.
//
//   node web/scripts/proof-sheet.mjs <slug> [--v N] [--page K] [--out DIR] [--height PX] [--base URL]
//
// Without --page, every page of variant N (default 0): the overview, then each checkpoint's brief
// and after pages. Prints the files written.
import { execFileSync } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const slug = args[0];
const opt = (name, fallback) => {
	const i = args.indexOf(`--${name}`);
	return i >= 0 ? args[i + 1] : fallback;
};
if (!slug || slug.startsWith('--')) throw new Error('usage: proof-sheet.mjs <slug> [--v N] [--page K] [--out DIR] [--base URL]');
const base = opt('base', 'http://localhost:5173');
const v = opt('v', '0');
const out = opt('out', path.join(process.env.TMPDIR ?? '/tmp', 'proof-sheets'));
mkdirSync(out, { recursive: true });

const sheet = `${base}/dev/pages/${slug}?v=${v}`;
const res = await fetch(sheet);
if (!res.ok) throw new Error(`${sheet}: ${res.status} (is the dev server up?)`);
const html = await res.text();
const count = Number(/data-count="(\d+)"/.exec(html)?.[1] ?? 0);
const pages = opt('page') !== undefined ? [Number(opt('page'))] : [...Array(count).keys()];

for (const k of pages) {
	const file = path.join(out, `${slug}-v${v}-p${k}.png`);
	execFileSync(
		'google-chrome',
		['--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=3000', `--window-size=900,${opt('height', '2000')}`, `--screenshot=${file}`, `${sheet}&page=${k}`],
		{ stdio: 'ignore', timeout: 60_000 }
	);
	console.log(file);
}
