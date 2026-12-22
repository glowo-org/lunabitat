// The concepts pages lean on (D-022, F-014): the bank from the judge, and what is shut for whom.
import { execFile } from 'node:child_process';
import { readdir, stat } from 'node:fs/promises';
import path from 'node:path';
import { promisify } from 'node:util';
import type { ConceptView, ContentLang, Problem } from '$lib/types';
import { renderMarkdown } from './markdown';
import { JUDGE, PYTHON, ROOT } from './paths';
import { getProblem, listProblems } from './problems';
import { solvedSlugs } from './submissions';
import { gateSlugs } from './syllabus';

const run = promisify(execFile);
type Text = { title: string; text: string; figures: Record<string, string> };
export type Concept = { id: string; composer: string | null; reviewer: string | null } & Record<ContentLang, Text>;
let cache: { stamp: string; bank: Promise<Map<string, Concept>> } | null = null;

/** Changes when a concept's file does, or the drawing code: an edit shows without a restart. */
async function stampOf(): Promise<string> {
	const own = (await readdir(path.join(ROOT, 'concepts')).catch(() => [])).filter((f) => f.endsWith('.py')).map((f) => path.join('concepts', f));
	const summaries = (await readdir(path.join(ROOT, 'shorts')).catch(() => [])).map((s) => path.join('shorts', s, '_summary.py'));
	const files = [...own, ...summaries, path.join('judge', 'draw.py')].sort();
	const times = await Promise.all(files.map((f) => stat(path.join(ROOT, f)).then((s) => s.mtimeMs, () => 0)));
	return files.map((f, i) => `${f}:${times[i]}`).join('\n');
}

export async function listConcepts(): Promise<Map<string, Concept>> {
	const stamp = await stampOf();
	if (cache?.stamp === stamp) return cache.bank;
	const bank = run(PYTHON, [JUDGE, 'concepts'], { cwd: ROOT, maxBuffer: 64 * 1024 * 1024 }).then(({ stdout, stderr }) => {
		if (stderr.trim()) console.warn(stderr.trim());
		return new Map(Object.entries(JSON.parse(stdout) as Record<string, Concept>));
	});
	cache = { stamp, bank };
	bank.catch(() => (cache = null));
	return bank;
}

/**
 * The concepts that stay shut while a problem is unsolved: the skills it teaches, and those it names in
 * `after_ac` because they give its solution away. A skill it only uses (`assumes`) is open.
 */
export function shutBy(p: Pick<Problem, 'skills' | 'after_ac' | 'assumes'>, solved: boolean): Set<string> {
	return new Set(solved ? [] : [...(p.skills ?? []).filter((s) => !p.assumes?.includes(s)), ...(p.after_ac ?? [])]);
}

/** One concept as the panel shows it, opened from the problem `from` or from elsewhere. */
export async function conceptView(id: string, lang: ContentLang, userId: number | null, from: string | null): Promise<ConceptView | null> {
	const c = (await listConcepts()).get(id);
	if (!c) return null;
	const [solved, problem] = await Promise.all([userId === null ? new Set<string>() : solvedSlugs(userId), from ? getProblem(from) : undefined]);
	const shut = problem ? shutBy(problem, solved.has(problem.slug)) : new Set<string>();
	if (shut.has(id)) return { id, title: c[lang].title, html: null, problems: [], solved: false };
	return { id, title: c[lang].title, html: renderMarkdown(c[lang].text, c[lang].figures, shut), ...(await problemsFor(id, solved, from)) };
}

/** The problems the user learnt a skill with, easiest first; those it could be learnt with when there is none. */
export async function problemsFor(skill: string, solved: Set<string>, except: string | null = null): Promise<Pick<ConceptView, 'problems' | 'solved'>> {
	const [all, gates] = await Promise.all([listProblems(), gateSlugs()]);
	const ps = all.filter((p) => p.slug !== except && !gates.has(p.slug) && p.skills?.includes(skill));
	const mine = ps.filter((p) => solved.has(p.slug));
	return { problems: (mine.length ? mine : ps).slice(0, 3).map((p) => ({ slug: p.slug, title: p.title })), solved: mine.length > 0 };
}
