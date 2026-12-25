// The statistics page's numbers (F-013): read the learner's history, let lib/stats count it.
import { shortsWorks } from '$lib/memory/shorts';
import { statistics, type Stats } from '$lib/stats/stats';
import { buildsOn, historyOf, shortAnswers, worksOf } from './memory';
import { checkpointCount } from './problems';
import { getSyllabus } from './syllabus';

export async function statsFor(userId: number, now = Date.now()): Promise<Stats> {
	const [history, answers, { blocks }, after] = await Promise.all([historyOf(userId), shortAnswers(userId), getSyllabus(), buildsOn()]);
	const problems = [...history.problems.values()];
	const subjects = Object.fromEntries(blocks.flatMap((b) => Object.keys(b.skills).map((id) => [id, b.subject])));
	const trained = new Set(problems.filter((p) => !history.gates.has(p.slug)).flatMap((p) => [...(p.skills ?? []), ...(p.checkpoints ?? []).flatMap((c) => c.skills ?? [])]));
	return statistics({
		now,
		runs: history.rows,
		answers,
		worksUntil: (until) => [
			...worksOf({ ...history, rows: history.rows.filter((r) => r.created_at.getTime() <= until) }),
			...shortsWorks(answers.filter((a) => a.at <= until))
		],
		after,
		subjects,
		problems: history.problems,
		multi: new Set(problems.filter((p) => checkpointCount(p) > 1).map((p) => p.slug)),
		bank: [...trained].filter((id) => id in subjects).length
	});
}
