import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import type { Topic } from '$lib/types';
import { cached } from './cached';
import { JUDGE, PYTHON, ROOT } from './paths';

const run = promisify(execFile);

/** The syllabus's topics in file order: blocks of each subject, then CV's topics (judge.py syllabus). */
export const listTopics = cached(60_000, async (): Promise<Topic[]> => {
	const { stdout } = await run(PYTHON, [JUDGE, 'syllabus'], { cwd: ROOT, maxBuffer: 16 * 1024 * 1024 });
	return JSON.parse(stdout) as Topic[];
});

/** The gates of the blocks (F-010). A gate counts for its block alone: it does not train the skills it checks,
 * nor say anything about their memory, so that passing it leaves the practice still to do. */
export async function gateSlugs(): Promise<Set<string>> {
	return new Set((await listTopics()).flatMap((t) => (t.gate ? [t.gate] : [])));
}
