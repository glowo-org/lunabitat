import type { Cookies } from '@sveltejs/kit';
import { CONTENT_LANGS, type ContentLang } from '$lib/types';

// The content language the learner picked (D-021), kept in a cookie: statements and checkpoint pages
// are shown in it where a translation exists. The interface itself stays English.
export const LANG_COOKIE = 'content_lang';

export function contentLang(cookies: Cookies): ContentLang {
	const v = cookies.get(LANG_COOKIE);
	return v && v in CONTENT_LANGS ? (v as ContentLang) : 'en';
}

export function setContentLang(cookies: Cookies, lang: ContentLang, secure: boolean) {
	cookies.set(LANG_COOKIE, lang, { path: '/', maxAge: 60 * 60 * 24 * 365, httpOnly: true, sameSite: 'lax', secure });
}
