// Screenshots of a problem's pages as the learner sees them, figures and widgets included (D-020),
// one PNG per page, for composers and reviewers who read images. Needs the dev server up
// (`web-dev` in .claude/launch.json) and Google Chrome.
//
//   node web/scripts/proof-sheet.mjs <slug> [--v N] [--lang vi] [--page K] [--out DIR] [--height PX] [--base URL]
//
// Without --page, every page of variant N (default 0): the overview, then each checkpoint's brief
// and after pages, each screenshot as tall as the page. Prints the files written.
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

const lang = opt('lang', 'en');
const sheet = `${base}/dev/pages/${slug}?v=${v}&lang=${lang}`;
const res = await fetch(sheet);
if (!res.ok) throw new Error(`${sheet}: ${res.status} (is the dev server up?)`);
const html = await res.text();
const count = Number(/data-count="(\d+)"/.exec(html)?.[1] ?? 0);
const pages = opt('page') !== undefined ? [Number(opt('page'))] : [...Array(count).keys()];

const chrome = (extra, url) =>
	execFileSync('google-chrome', ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=3000', ...extra, url], {
		stdio: ['ignore', 'pipe', 'ignore'],
		timeout: 60_000,
		encoding: 'utf8'
	});

for (const k of pages) {
	const url = `${sheet}&page=${k}`;
	const file = path.join(out, `${slug}-v${v}${lang === 'en' ? '' : `-${lang}`}-p${k}.png`);
	// the page measures itself (data-height on <body>), unless --height says otherwise
	const measured = Number(/data-height="(\d+)"/.exec(chrome(['--window-size=900,1000', '--dump-dom'], url))?.[1] ?? 2000);
	const height = Number(opt('height', String(Math.min(measured + 8, 12000))));
	chrome([`--window-size=900,${height}`, `--screenshot=${file}`], url);
	console.log(file);
}
