// Screenshots of a problem's pages as the learner sees them, figures and widgets included (D-020),
// one PNG per page, for composers and reviewers who read images. Needs the dev server up
// (`web-dev` in .claude/launch.json) and a Chromium-family browser (Chrome, Chromium, Brave; or $CHROME).
//
//   node web/scripts/proof-sheet.mjs <slug> [--v N] [--lang vi] [--page K[,K…]] [--out DIR] [--height PX] [--base URL]
//
// Without --page, every page of variant N (default 0): the overview, then each checkpoint's brief
// and after pages, each screenshot as tall as the page. Prints the files written.
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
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
const pages = opt('page') !== undefined ? opt('page').split(',').map(Number) : [...Array(count).keys()];

// A Chromium-family browser: $CHROME, else the first of these on the PATH.
const browser =
	process.env.CHROME ??
	['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'brave-browser'].find((b) => {
		try {
			execFileSync('which', [b], { stdio: 'ignore' });
			return true;
		} catch {
			return false;
		}
	});
if (!browser) throw new Error('no Chromium-family browser found; set CHROME');
// The browser makes a new profile for every call and leaves the profile's cache behind (3.6 MB each
// time), so the caches of this run go into one folder that is removed at the end. A profile of our
// own (--user-data-dir) is no way out: with it --dump-dom does not return.
const cache = mkdtempSync(path.join(tmpdir(), 'proof-sheet-'));
process.on('exit', () => rmSync(cache, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 }));
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(signal, () => process.exit(1));
const chrome = (extra, url) =>
	execFileSync(browser, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000', ...extra, url], {
		stdio: ['ignore', 'pipe', 'ignore'],
		timeout: 60_000,
		env: { ...process.env, XDG_CACHE_HOME: cache },
		encoding: 'utf8'
	});

for (const k of pages) {
	const url = `${sheet}&page=${k}`;
	const file = path.join(out, `${slug}-v${v}${lang === 'en' ? '' : `-${lang}`}-p${k}.png`);
	// the page measures itself (data-height on <body>), unless --height says otherwise
	// measure twice if the first read finds no height (fonts and widgets were still loading)
	const measure = () => Number(/data-height="(\d+)"/.exec(chrome(['--window-size=900,1000', '--dump-dom'], url))?.[1] ?? 0);
	const measured = measure() || measure() || 6000;
	const height = Number(opt('height', String(Math.min(measured + 8, 12000))));
	chrome([`--window-size=900,${height}`, `--screenshot=${file}`], url);
	console.log(file);
}
