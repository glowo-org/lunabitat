import { json } from '@sveltejs/kit';
import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { answerShort } from '$lib/server/shorts';
import type { RequestHandler } from './$types';

export const POST: RequestHandler = async ({ request, locals, cookies }) => {
	const user = requireUser(locals);
	const { id, version, answer, ms, hinted } = await request.json();
	const result = await answerShort(user.id, contentLang(cookies), { id: String(id), version: Number(version), answer: answer ?? null, ms: Number(ms), hinted: hinted === true });
	return json(result, { status: 'refused' in result ? 422 : 200 });
};
