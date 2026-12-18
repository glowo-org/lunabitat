import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { listShorts, nextShort } from '$lib/server/shorts';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ locals, cookies }) => {
	const user = requireUser(locals);
	const [session, bank] = await Promise.all([nextShort(user.id, contentLang(cookies)), listShorts()]);
	return { session, covered: [...new Set([...bank.questions.values()].map((q) => q.skill))] };
};
