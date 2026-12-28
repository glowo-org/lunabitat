import { listEntries } from '$lib/server/attempts';
import { requireUser } from '$lib/server/guard';
import { contentLang } from '$lib/server/lang';
import { listProblems } from '$lib/server/problems';
import { recentShorts } from '$lib/server/shorts';
import type { PageServerLoad } from './$types';

/** Two views, each loaded only when it is looked at: the problems, and the short questions (?view=shorts). */
export const load: PageServerLoad = async ({ locals, url, cookies }) => {
	const user = requireUser(locals);
	if (url.searchParams.get('view') === 'shorts') {
		const lang = contentLang(cookies);
		return { view: 'shorts' as const, lang, ...(await recentShorts(user.id, lang)) };
	}
	const titles = Object.fromEntries((await listProblems()).map((p) => [p.slug, p.title]));
	return { view: 'problems' as const, entries: await listEntries(user.id), titles };
};
