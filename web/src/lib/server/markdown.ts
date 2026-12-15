import { Marked, type TokenizerAndRendererExtension, type Tokens } from 'marked';
import markedKatex from 'marked-katex-extension';

// Statements may hold LaTeX: $…$ inline, $$…$$ on lines of their own (problems/AUTHORING.md).
// KaTeX renders it here, on the server, so pages need only its stylesheet (+layout.svelte).
// A formula KaTeX cannot parse shows in red instead of breaking the page. nonStandard: a formula may
// touch the text around it, as in "($x$)"; a literal dollar sign is written \$.

/** The drawings of the page being rendered: name → SVG or widget HTML, made by the judge (D-020). */
let figures: Record<string, string> = {};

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

const md = new Marked(markedKatex({ throwOnError: false, nonStandard: true }), { extensions: [figure] });

/** Problem statements are our own files, so their HTML is trusted. `drawings` are the figures the
 * judge drew for the page (`figures` of `judge.py page` or `list`). */
export function renderMarkdown(source: string, drawings: Record<string, string> = {}): string {
	figures = drawings;
	try {
		return md.parse(source, { async: false }) as string;
	} finally {
		figures = {};
	}
}
