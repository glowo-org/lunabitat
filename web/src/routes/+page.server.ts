import { applyFilters, listProblems, readFilters, readSort, sortProblems, summary } from '$lib/server/problems';
import { requireUser } from '$lib/server/guard';
import { attemptedSlugs, solvedSlugs } from '$lib/server/submissions';
import { grouped } from '$lib/subjects';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ url, locals }) => {
	const user = requireUser(locals);
	const [all, solved, attempted] = await Promise.all([listProblems(), solvedSlugs(user.id), attemptedSlugs(user.id)]);
	const filters = readFilters(url.searchParams);
	const sort = readSort(url.searchParams);
	return {
		problems: sortProblems(applyFilters(all, filters, solved), sort).map(summary),
		total: all.length,
		subjects: grouped(all.map((p) => p.subject)),
		tags: [...new Set(all.flatMap((p) => p.tags))].sort(),
		filters,
		sort,
		solved: [...solved],
		attempted: [...attempted]
	};
};
