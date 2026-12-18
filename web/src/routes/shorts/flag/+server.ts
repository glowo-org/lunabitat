import { requireUser } from '$lib/server/guard';
import { flagShort } from '$lib/server/shorts';
import type { RequestHandler } from './$types';

export const POST: RequestHandler = async ({ request, locals }) => {
	const user = requireUser(locals);
	const { answerId, note } = await request.json();
	await flagShort(user.id, Number(answerId), String(note ?? ''));
	return new Response(null, { status: 204 });
};
