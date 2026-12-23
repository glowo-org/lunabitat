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
