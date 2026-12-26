import { error } from '@sveltejs/kit';
import { dev } from '$app/environment';
import { shutBy } from '$lib/server/concepts';
import { renderMarkdown } from '$lib/server/markdown';
import { mentionsFor } from '$lib/server/mentions';
import { getPage, getProblem, localize, needsPage, withPage } from '$lib/server/problems';
import { CONTENT_LANGS, type AnswerField, type ContentLang } from '$lib/types';
import type { PageServerLoad } from './$types';

// A proof sheet (D-020): every page of one variant of a problem on one screen, figures and widgets
// included, for composers and reviewers. The dev server only; no sign-in (hooks.server.ts).
export const load: PageServerLoad = async ({ params, url }) => {
	if (!dev) error(404, 'Not found');
	const listed = await getProblem(params.slug);
	if (!listed) error(404, 'Problem not found');
	const variants = listed.variants ?? 0;
	const v = variants ? Math.min(Math.max(Number(url.searchParams.get('v') ?? 0) || 0, 0), variants - 1) : null;
	const asked = url.searchParams.get('lang') ?? 'en';
	const lang = (asked in CONTENT_LANGS ? asked : 'en') as ContentLang;
	const here = localize(listed, lang);
	const problem = needsPage(listed) ? withPage(here, await getPage(listed.slug, v, true, lang)) : here;
	const shut = shutBy(listed, false); // as somebody sees it who has not solved it
	const named = await mentionsFor(null, new Set(), listed.slug);
	const pages: { title: string; html: string; fields?: AnswerField[] }[] = [{ title: 'Overview', html: renderMarkdown(problem.statement, problem.figures, shut, named) }];
	for (const c of problem.checkpoints ?? []) {
		// a figure or a listing the answer is given on belongs to the form, not to the brief: here it stands below it
		const fields = c.fields?.filter((f) => f.handles || f.listing);
		pages.push({ title: `${c.index + 1}. ${c.title}: brief`, html: renderMarkdown(c.statement, problem.figures, shut, named), fields });
		if (c.after) pages.push({ title: `${c.index + 1}. ${c.title}: after`, html: renderMarkdown(c.after, problem.figures, shut, named) });
	}
	// ?page=K keeps only page K (from 0), for a screenshot of one page (web/scripts/proof-sheet.mjs)
	const only = url.searchParams.get('page');
	const shown = only === null ? pages : pages.slice(Number(only), Number(only) + 1);
	return { slug: listed.slug, title: listed.title, variant: v, variants, lang, pages: shown, count: pages.length };
};
