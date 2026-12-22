import { contentLang } from '$lib/server/lang';
import { listOpen } from '$lib/server/open';
import type { LayoutServerLoad } from './$types';

export const load: LayoutServerLoad = async ({ locals, cookies }) => ({
	user: locals.user,
	lang: contentLang(cookies),
	// what the sidebar shows (F-014): the problems being solved, and whether it is folded
	open: locals.user ? await listOpen(locals.user.id) : [],
	folded: cookies.get('sidebar') === 'folded'
});
