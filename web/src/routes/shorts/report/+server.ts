import { error, json } from '@sveltejs/kit';
import { requireUser } from '$lib/server/guard';
import { reportShort } from '$lib/server/shorts';
import type { ShortReason } from '$lib/types';
import type { RequestHandler } from './$types';

const REASONS: ShortReason[] = ['unclear', 'unlearnt', 'wrong'];

export const POST: RequestHandler = async ({ request, locals }) => {
	const user = requireUser(locals);
	const { id, version, reason, note } = await request.json();
	if (!REASONS.includes(reason)) error(400, 'Say what is the matter with the question.');
	const out = await reportShort(user.id, { id: String(id), version: Number(version), reason, note: String(note ?? '') });
	if (!out) error(404, 'This question no longer exists.');
	return json(out);
};
