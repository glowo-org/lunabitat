// The problems the user has opened and means to solve (F-014): what the sidebar lists. A problem joins
// when it is opened unsolved, or attempted again, and leaves when the user takes it out.
import type { OpenProblem } from '$lib/types';
import { listAttempts } from './attempts';
import { db } from './db';
import { listProblems } from './problems';
import { solvedSlugs } from './submissions';

/** Newest first, by when each was first opened, so the list does not jump around in use. */
export async function listOpen(userId: number): Promise<OpenProblem[]> {
	const rows = await db()<{ slug: string }[]>`select slug from open_problems where user_id = ${userId} order by opened_at desc, slug`;
	if (!rows.length) return [];
	const [all, solved, attempts] = await Promise.all([listProblems(), solvedSlugs(userId), listAttempts(userId)]);
	const bySlug = new Map(all.map((p) => [p.slug, p]));
	return rows.flatMap(({ slug }) => {
		const p = bySlug.get(slug);
		if (!p) return []; // renamed or gone
		const a = attempts.find((a) => a.slug === slug && !a.finished);
		return [{
			slug,
			title: p.title,
			subject: p.subject ?? 'cv',
			solved: solved.has(slug),
			attempt: a ? { id: a.id, passed: a.passed, checkpoints: a.checkpoints } : null
		}];
	});
}

/** The user is at a problem: it joins the list unless it is solved and no attempt at it is under way. */
export async function markOpen(userId: number, slug: string): Promise<void> {
	if (!(await listProblems()).some((p) => p.slug === slug)) return;
	if ((await solvedSlugs(userId)).has(slug) && !(await listAttempts(userId, slug)).some((a) => !a.finished)) return;
	await db()`insert into open_problems (user_id, slug) values (${userId}, ${slug}) on conflict do nothing`;
}

export async function takeOut(userId: number, slug: string): Promise<void> {
	await db()`delete from open_problems where user_id = ${userId} and slug = ${slug}`;
}
