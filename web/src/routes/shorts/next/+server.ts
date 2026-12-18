import { json } from '@sveltejs/kit';
import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { nextShort } from '$lib/server/shorts';
import type { RequestHandler } from './$types';

export const GET: RequestHandler = async ({ locals, cookies, setHeaders }) => {
	setHeaders({ 'cache-control': 'no-store' });
	return json(await nextShort(requireUser(locals).id, contentLang(cookies)));
};
