import { contentLang } from '$lib/server/lang';
import type { LayoutServerLoad } from './$types';

export const load: LayoutServerLoad = async ({ locals, cookies }) => ({ user: locals.user, lang: contentLang(cookies) });
