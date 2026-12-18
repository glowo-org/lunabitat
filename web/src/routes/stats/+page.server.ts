import { requireUser } from '$lib/server/guard';
import { statsFor } from '$lib/server/stats';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals }) => ({ stats: await statsFor(requireUser(locals).id) });
