import { json } from '@sveltejs/kit';
import { requireUser } from '$lib/server/guard';
import { listOpen, markOpen, takeOut } from '$lib/server/open';
import type { RequestHandler } from './$types';

const slugOf = async (request: Request) => String((await request.json()).slug ?? '');

/** The user is at a problem. Said by the page once it shows: a load also runs when a link is only hovered. */
export const POST: RequestHandler = async ({ request, locals }) => {
	const user = requireUser(locals);
	await markOpen(user.id, await slugOf(request));
	return json(await listOpen(user.id));
};

export const DELETE: RequestHandler = async ({ request, locals }) => {
	const user = requireUser(locals);
	await takeOut(user.id, await slugOf(request));
	return json(await listOpen(user.id));
};
