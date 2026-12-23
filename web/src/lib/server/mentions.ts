// The problems a page names (`*Where the Basis Lands*`), linked by markdown.ts with how far the user is.
import type { Mentions } from './markdown';
import { listProblems } from './problems';
import { attemptedSlugs } from './submissions';

/** Every problem but `except`, the one being read, by its title. `solved` is what `solvedSlugs` gave. */
export async function mentionsFor(userId: number | null, solved: ReadonlySet<string>, except: string): Promise<Mentions> {
	const [all, tried] = await Promise.all([listProblems(), userId === null ? new Set<string>() : attemptedSlugs(userId)]);
	return new Map(
		all.filter((p) => p.slug !== except).map((p) => [p.title, { slug: p.slug, status: solved.has(p.slug) ? 'ac' : tried.has(p.slug) ? 'tried' : 'none' }])
	);
}
