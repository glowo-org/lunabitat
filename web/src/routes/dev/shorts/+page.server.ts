import { error } from '@sveltejs/kit';
import { dev } from '$app/environment';
import { listConcepts } from '$lib/server/concepts';
import { renderMarkdown } from '$lib/server/markdown';
import { inline, listShorts } from '$lib/server/shorts';
import { CONTENT_LANGS, type ContentLang } from '$lib/types';
import type { PageServerLoad } from './$types';

// Every short question with its key, for authors and reviewers (F-012): ?skill=, ?lang=, ?v= (the first
// version shown), ?n= (how many). The dev server only; no sign-in (hooks.server.ts).
export const load: PageServerLoad = async ({ url }) => {
	if (!dev) error(404, 'Not found');
	const at = (k: string, fallback: string) => url.searchParams.get(k) ?? fallback;
	const lang = (at('lang', 'en') in CONTENT_LANGS ? at('lang', 'en') : 'en') as ContentLang;
	const [first, count, skill] = [Number(at('v', '0')), Number(at('n', '1')), at('skill', '')];
	const bank = await listShorts();
	const summary = (await listConcepts()).get(skill.split('/')[0])?.[lang];
	const all = [...bank.questions.values()];
	return {
		lang,
		skills: [...new Set(all.map((q) => q.skill))],
		summary: summary ? { title: summary.title, html: renderMarkdown(summary.text, summary.figures) } : null,
		questions: all.filter((q) => !skill || q.skill === skill || q.id === skill).map(({ versions, ...q }) => ({
			...q,
			of: versions.length,
			versions: versions.slice(first, first + count).map((v, i) => {
				const page = v[lang];
				const html = (t: string) => inline(t, page);
				return {
					index: first + i,
					askHtml: renderMarkdown(page.ask, page.figures),
					whyHtml: html(page.why),
					hints: page.hints.map(html),
					key: v.key,
					options: page.options?.map((o, k) => ({ html: html(o), slip: typeof page.slips?.[k] === 'string' ? html(page.slips[k] as string) : null })) ?? null,
					slips: q.kind === 'number' ? (page.slips as [number, string][]).map(([x, t]) => ({ x, html: html(t) })) : []
				};
			})
		}))
	};
};
