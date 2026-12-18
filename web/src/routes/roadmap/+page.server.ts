import { requireUser } from '$lib/server/guard';
import { fadesIn } from '$lib/server/memory';
import { roadmapFor } from '$lib/server/roadmap';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => {
	const user = requireUser(locals);
	const [roadmap, fades] = await Promise.all([roadmapFor(user.id), fadesIn(user.id)]);
	return { roadmap, fades };
};
