import { requireUser } from '$lib/server/guard';
import { roadmapFor } from '$lib/server/roadmap';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => {
	const user = requireUser(locals);
	return { roadmap: await roadmapFor(user.id) };
};
