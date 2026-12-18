import { json } from '@sveltejs/kit';
import type { Sure } from '$lib/memory/shorts';
import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { nextShort, rateShort } from '$lib/server/shorts';
import type { RequestHandler } from './$types';

const SURE: Sure[] = ['sure', 'unsure', 'guess'];

export const GET: RequestHandler = async ({ locals, cookies, setHeaders }) => {
	setHeaders({ 'cache-control': 'no-store' });
	return json(await nextShort(requireUser(locals).id, contentLang(cookies)));
};

/** The next question, after saying how sure one was of the answer before it. */
export const POST: RequestHandler = async ({ request, locals, cookies }) => {
	const user = requireUser(locals);
	const { answerId, sure } = await request.json();
	if (SURE.includes(sure)) await rateShort(user.id, Number(answerId), sure);
	return json(await nextShort(user.id, contentLang(cookies)));
};
