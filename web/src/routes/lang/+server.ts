import { redirect } from '@sveltejs/kit';
import { CONTENT_LANGS, type ContentLang } from '$lib/types';
import { setContentLang } from '$lib/server/lang';
import type { RequestHandler } from './$types';

/** Pick the content language (D-021), then go back to the page the learner was on. */
export const GET: RequestHandler = ({ url, cookies }) => {
	const to = url.searchParams.get('to') ?? '';
	if (to in CONTENT_LANGS) setContentLang(cookies, to as ContentLang, url.protocol === 'https:');
	const next = url.searchParams.get('next') ?? '/';
	redirect(303, next.startsWith('/') && !next.startsWith('//') ? next : '/');
};
