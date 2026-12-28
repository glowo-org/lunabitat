import { error } from '@sveltejs/kit';
import { listEntries, openAttempt } from '$lib/server/attempts';
import { shutBy } from '$lib/server/concepts';
import { requireUser } from '$lib/server/guard';
import { renderMarkdown } from '$lib/server/markdown';
import { contentLang } from '$lib/server/lang';
import { mentionsFor } from '$lib/server/mentions';
import { checkpointOf, deliverable, getProblem, getSamples, listProblems, localize, similarTo } from '$lib/server/problems';
import { solvedSlugs } from '$lib/server/submissions';
import { getSyllabus } from '$lib/server/syllabus';
import { placeOf } from '$lib/roadmap/roadmap';
import type { ContentLang, Problem } from '$lib/types';
import type { PageServerLoad } from './$types';

/** What the learner should know before reading the problem: shown in a box above its tags. */
function warningsFor(p: Problem, lang: ContentLang): string[] {
	const out: string[] = [];
	if (lang !== 'en') {
		const t = p.translations?.[lang];
		if (!t) out.push('This problem has no Vietnamese translation yet, so it is shown in English.');
		else if (!t.complete) out.push('Some pages of this problem have no Vietnamese translation yet; they are shown in English.');
	}
	return out;
}

export const load: PageServerLoad = async ({ params, locals, cookies }) => {
	const user = requireUser(locals);
	const listed = await getProblem(params.slug);
	if (!listed) error(404, 'Problem not found');
	const lang = contentLang(cookies);
	const problem = localize(listed, lang);
	const solved = await solvedSlugs(user.id);
	const common = {
		similar: similarTo(problem, await listProblems()),
		recent: await listEntries(user.id, problem.slug, 5),
		html: renderMarkdown(problem.statement, problem.figures, shutBy(listed, solved.has(listed.slug)), await mentionsFor(user.id, solved, listed.slug)),
		warnings: warningsFor(listed, lang),
		place: placeOf(listed, (await getSyllabus()).blocks, solved.has(listed.slug))
	};
	if (problem.checkpoints?.length) {
		// D-014: the statement is an overview; the checkpoints' briefs are pages of an attempt.
		return {
			...common,
			multi: true,
			steps: [], // the checkpoints are found in the attempt, not on this page
			open: await openAttempt(user.id, problem.slug),
			samples: null
		};
	}
	const c = checkpointOf(problem, 0)!;
	return {
		...common,
		multi: false,
		steps: [deliverable(c)],
		open: null,
		// Streamed: the first view after a change to the problem draws the samples (a few seconds).
		samples: getSamples(problem.slug, 0)
			.then(({ dir: _, ...found }) => found)
			.catch((e) => {
				console.error(`samples of ${problem.slug}`, e);
				return null;
			})
	};
};
