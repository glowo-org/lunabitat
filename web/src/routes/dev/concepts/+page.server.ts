import { error } from '@sveltejs/kit';
import { dev } from '$app/environment';
import { listConcepts } from '$lib/server/concepts';
import { renderMarkdown } from '$lib/server/markdown';
import { CONTENT_LANGS, type ContentLang } from '$lib/types';
import type { PageServerLoad } from './$types';

// The proof sheet of the concepts (D-022), none shut: ?id=, ?lang=. The dev server only; no sign-in
// (hooks.server.ts).
export const load: PageServerLoad = async ({ url }) => {
	if (!dev) error(404, 'Not found');
	const asked = url.searchParams.get('lang') ?? 'en';
	const lang = (asked in CONTENT_LANGS ? asked : 'en') as ContentLang;
	const id = url.searchParams.get('id');
	const all = [...(await listConcepts()).values()].sort((a, b) => a.id.localeCompare(b.id));
	return {
		lang,
		ids: all.map((c) => c.id),
		concepts: all.filter((c) => !id || c.id === id).map((c) => ({ id: c.id, title: c[lang].title, html: renderMarkdown(c[lang].text, c[lang].figures) }))
	};
};
