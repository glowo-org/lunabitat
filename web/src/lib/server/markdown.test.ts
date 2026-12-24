import assert from 'node:assert/strict';
import { test } from 'node:test';
import { renderMarkdown, type Mentions } from './markdown.ts';

const named: Mentions = new Map([
	['Where the Basis Lands', { slug: 'columns-of-a-matrix', status: 'ac' }],
	["Otsu's Threshold", { slug: 'otsu-threshold', status: 'none' }]
]);

test('a problem named by its title is a link in a new tab, with how far the reader is', () => {
	const html = renderMarkdown('You need *Where the Basis Lands*.', {}, new Set(), named);
	assert.match(html, /<a class="mention" data-status="ac" href="\/problem\/columns-of-a-matrix" target="_blank" rel="noopener" title="Solved"><em>Where the Basis Lands<\/em><\/a>\./);
	assert.match(renderMarkdown("*Otsu's Threshold*", {}, new Set(), named), /href="\/problem\/otsu-threshold"/);
});

test('other words in italics, bold titles and pages without problems to name stay as they are', () => {
	assert.match(renderMarkdown('*every* pixel', {}, new Set(), named), /<em>every<\/em> pixel/);
	assert.doesNotMatch(renderMarkdown('**Where the Basis Lands**', {}, new Set(), named), /mention/);
	assert.doesNotMatch(renderMarkdown('*Where the Basis Lands*'), /mention/); // nothing is left from the page before
});

test('a concept is a button, shut while it would give the solution away', () => {
	assert.match(renderMarkdown('the [dot product](concept:dot-product)'), /<span role="button"[^>]*data-concept="dot-product">dot product<\/span>/);
	assert.match(renderMarkdown('[x](concept:otsu)', {}, new Set(['otsu'])), /data-concept="otsu" data-shut/);
});

test('hints follow the question closed, one after the other, with formulas and concepts in them', () => {
	const html = renderMarkdown('Find $x$.\n\n<!-- hints -->\nLook at the [foot](concept:foot).\n\n<!-- hint -->\nMeasure from $A$.\n<!-- /hints -->\n\nMore text.');
	assert.match(html, /<div class="hints"><details><summary>Hint \(1\/2\)<\/summary><p>Look at the <span role="button"/);
	assert.match(html, /<details><summary>Another hint \(2\/2\)<\/summary><p>Measure from <span class="math"><span class="katex">/);
	assert.match(html, /<\/details><\/div>\s*<p>More text\.<\/p>/);
	assert.doesNotMatch(html, /<details open|<!--/);
	assert.match(renderMarkdown('Q\n<!-- hints -->\nOnly one.\n<!-- /hints -->'), /<p>Q<\/p>\s*<div class="hints"><details><summary>Hint<\/summary><p>Only one\.<\/p>\s*<\/details><\/div>/);
});

test('a formula stays with the brackets and punctuation that touch it, and only a long one may break', () => {
	const html = renderMarkdown('The point ($p$), on $l$. Then $a x + b y + c = 3 x + 4 y - 12$, and *so $q$* on.');
	assert.match(html, /The point <span class="math">\(<span class="katex">.*?<\/span>\),<\/span> on <span class="math">/);
	assert.match(html, /<\/span>\.<\/span> Then <span class="math long"><span class="katex">/);
	assert.match(html, / and <em>so <span class="math">/);
	// a long one takes the comma into its last piece, which does not break
	assert.match(html, /<span class="mclose">,<\/span><\/span><\/span><\/span><\/span> and <em>/);
	assert.doesNotMatch(html, /<!--/);
	assert.match(renderMarkdown('$$\nx = 1\n$$'), /^(?!.*class="math)/s);
});

test('Vietnamese words in a formula keep their letters whole', () => {
	const html = renderMarkdown('$$\nx = 1 \\text{, nên giấy } y\n$$\n\nVà $\\text{gốc ở giữa}$.');
	for (const word of ['ê', 'ấ', 'ố', 'ở', 'ữ']) assert.match(html, new RegExp(`<span class="mord[^"]*">${word}</span>`));
	assert.equal(html.match(/class="words"/g)?.length, 2);
	assert.doesNotMatch(html, /[\u4e00-\u9fff]|katex-accent/);
	assert.doesNotMatch(renderMarkdown('$x \\times y$'), /words/);
});
