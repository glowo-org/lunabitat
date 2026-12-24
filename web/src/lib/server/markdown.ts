import { Marked, type RendererExtension, type TokenizerAndRendererExtension, type Tokens } from 'marked';
import markedKatex from 'marked-katex-extension';

// Statements may hold LaTeX: $…$ inline, $$…$$ on lines of their own (problems/AUTHORING.md).
// KaTeX renders it here, on the server, so pages need only its stylesheet (+layout.svelte).
// A formula KaTeX cannot parse shows in red instead of breaking the page. nonStandard: a formula may
// touch the text around it, as in "($x$)"; a literal dollar sign is written \$.

/** The drawings of the page being rendered: name → SVG or widget HTML, made by the judge (D-020). */
let figures: Record<string, string> = {};
/** The concepts the page may name but not open yet (D-022). */
let shut: ReadonlySet<string> = new Set();

/** The problems a page may name, by title, with how far the reader is with each. */
export type Mentions = ReadonlyMap<string, { slug: string; status: 'ac' | 'tried' | 'none' }>;
let mentions: Mentions = new Map();
const STATUS = { ac: 'Solved', tried: 'Tried, not solved yet', none: 'Not tried yet' };

type FigureToken = Tokens.Generic & { name: string; caption: Tokens.Generic[] };

/** `![caption](figure:name)` on a line of its own: the judge's drawing, with the caption under it. */
const figure: TokenizerAndRendererExtension = {
	name: 'figure',
	level: 'block',
	start: (src) => src.match(/^!\[[^\]\n]*\]\(figure:/m)?.index,
	tokenizer(src) {
		const m = /^!\[([^\]\n]*)\]\(figure:([\w-]+)\)[ \t]*(?:\n+|$)/.exec(src);
		if (!m) return undefined;
		return { type: 'figure', raw: m[0], name: m[2], caption: this.lexer.inlineTokens(m[1]) } as FigureToken;
	},
	renderer(token) {
		const t = token as FigureToken;
		const body = figures[t.name] ?? `<p class="error">Figure <code>${t.name}</code> is missing.</p>`;
		const caption = t.caption.length ? `<figcaption>${this.parser.parseInline(t.caption)}</figcaption>` : '';
		return `<figure class="figure">${body}${caption}</figure>\n`;
	}
};

type HintsToken = Tokens.Generic & { hints: Tokens.Generic[][] };

/** The hints that follow a question (F-015), closed: the next one shows once the one before is open (app.css). */
const hints: TokenizerAndRendererExtension = {
	name: 'hints',
	level: 'block',
	start: (src) => src.match(/^<!-- hints -->/m)?.index,
	tokenizer(src) {
		const m = /^<!-- hints -->[ \t]*\n([\s\S]*?)^<!-- \/hints -->[ \t]*(?:\n+|$)/m.exec(src);
		if (!m || m.index) return undefined;
		return { type: 'hints', raw: m[0], hints: m[1].split(/^<!-- hint -->[ \t]*$/m).map((h) => this.lexer.blockTokens(h.trim(), [])) } as HintsToken;
	},
	renderer(token) {
		const all = (token as HintsToken).hints;
		const label = (i: number) => (i ? 'Another hint' : 'Hint') + (all.length > 1 ? ` (${i + 1}/${all.length})` : '');
		return `<div class="hints">${all.map((h, i) => `<details><summary>${label(i)}</summary>${this.parser.parse(h)}</details>`).join('')}</div>\n`;
	}
};

const attr = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

const math = markedKatex({ throwOnError: false, nonStandard: true });
const renderer = (name: string) => math.extensions!.find((e) => 'renderer' in e && e.name === name) as RendererExtension;
const inline = renderer('inlineKatex');
const block = renderer('blockKatex');
const render = inline.renderer;
const renderBlock = block.renderer;
/** Vietnamese words in `\\text{…}`: KaTeX builds each accented letter out of pieces, and gets letters with
 * two accents wrong. It sees another letter it leaves whole (a CJK one, which no page has), and gets the
 * page's font (.words, app.css). */
const LETTER = /[À-ÖØ-öø-ſƠơƯư\u1ea0-\u1eff]/g;
const SHIFT = 0x4e00;
const whole = <T extends Tokens.Generic>(token: T): T => ({ ...token, text: token.text.replace(LETTER, (c: string) => String.fromCharCode(SHIFT + c.charCodeAt(0))) });
const back = (html: string) => html.replace(/[\u4e00-\u6cff]/g, (c) => String.fromCharCode(c.charCodeAt(0) - SHIFT));
const words = (token: Tokens.Generic) => token.text.search(LETTER) >= 0;
/** About how many signs of a formula one sees: a command counts as one, braces and spaces not at all. */
const signs = (tex: string) => tex.replace(/\\[a-zA-Z]+|\\./g, 'x').replace(/[{}\s_^]/g, '').length;
// a formula is marked here, and `keep` below puts it together with the signs that touch it
inline.renderer = function (token) {
	const html = render.call(this, whole(token));
	return `<!--m${signs(token.text) <= 14 ? '' : '+'}-->${words(token) ? `<span class="words">${back(html as string)}</span>` : html}<!--/m-->`;
};
block.renderer = function (token) {
	const html = renderBlock.call(this, whole(token));
	return words(token) ? `<div class="words">${back(html as string)}</div>` : html;
};
/** A formula and the brackets and punctuation that touch it stay on one line: browsers break a line
 * between them otherwise. A long formula may still break inside (.math.long, app.css), so the signs
 * after it go into its last piece. */
const keep = (html: string) =>
	html.replace(/([([“]?)<!--m(\+?)-->([\s\S]*?)<!--\/m-->([)\]”.,;:?!%]*)/g, (_, open, long, formula, close) => {
		if (!long) return `<span class="math">${open}${formula}${close}</span>`;
		const inside = close ? formula.replace(/(?:<\/span>){3}\s*$/, (end: string) => `<span class="mclose">${close}</span>${end}`) : formula;
		return `<span class="math long">${open}${inside}</span>`;
	});

const md = new Marked(math, {
	extensions: [figure, hints],
	renderer: {
		/** `[words](concept:id)`: a press opens the concept in the panel beside the page (F-014). */
		link({ href, tokens }) {
			if (!href.startsWith('concept:')) return false;
			const id = href.slice('concept:'.length);
			const closed = shut.has(id) ? ' data-shut title="Opens once your solution is accepted"' : '';
			// not a <button>: its words could not break across lines
			return `<span role="button" tabindex="0" class="concept" data-concept="${attr(id)}"${closed}>${this.parser.parseInline(tokens)}</span>`;
		},
		/** `*Title of a problem*`: a link to it in a new tab, with a mark for solved, tried or neither. */
		em({ text, tokens }) {
			const p = mentions.get(text);
			if (!p) return false;
			return `<a class="mention" data-status="${p.status}" href="/problem/${attr(p.slug)}" target="_blank" rel="noopener" title="${STATUS[p.status]}"><em>${this.parser.parseInline(tokens)}</em></a>`;
		}
	}
});

/** Problem statements are our own files, so their HTML is trusted. `drawings` are the figures the
 * judge drew for the page (`figures` of `judge.py page` or `list`); `closed` are the concepts that
 * would give away the problem being solved; `named` the problems it may link (mentions.ts). */
export function renderMarkdown(source: string, drawings: Record<string, string> = {}, closed: ReadonlySet<string> = new Set(), named: Mentions = new Map()): string {
	figures = drawings;
	shut = closed;
	mentions = named;
	try {
		return keep(md.parse(source, { async: false }) as string);
	} finally {
		figures = {};
		shut = new Set();
		mentions = new Map();
	}
}
