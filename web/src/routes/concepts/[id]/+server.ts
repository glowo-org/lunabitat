import { error, json } from '@sveltejs/kit';
import { conceptView } from '$lib/server/concepts';
import { contentLang } from '$lib/server/lang';
import { CONTENT_LANGS, type ContentLang } from '$lib/types';
import type { RequestHandler } from './$types';

/** A concept for the panel. `?from=` names the problem on screen, whose solution must not leak;
 * `?lang=` is for the proof sheets, which pick a language in their address. */
export const GET: RequestHandler = async ({ params, url, locals, cookies, setHeaders }) => {
	const asked = url.searchParams.get('lang') ?? '';
	const lang = asked in CONTENT_LANGS ? (asked as ContentLang) : contentLang(cookies);
	const view = await conceptView(params.id, lang, locals.user?.id ?? null, url.searchParams.get('from'));
	if (!view) error(404, 'No such concept');
	setHeaders({ 'cache-control': 'no-store' });
	return json(view);
};
