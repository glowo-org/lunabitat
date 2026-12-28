import { error, json } from '@sveltejs/kit';
import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { reviewShort } from '$lib/server/shorts';
import type { RequestHandler } from './$types';

/** One answer to a short question, with the question, its key and why (F-012). */
export const GET: RequestHandler = async ({ params, locals, cookies }) => {
	const user = requireUser(locals);
	const review = await reviewShort(user.id, Number(params.id), contentLang(cookies));
	if (!review) error(404, 'Not found');
	return json(review);
};
