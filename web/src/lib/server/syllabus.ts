import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import type { Syllabus } from '$lib/types';
import { cached } from './cached';
import { JUDGE, PYTHON, ROOT } from './paths';

const run = promisify(execFile);

/** The learning maps and the way through them (judge.py syllabus). */
export const getSyllabus = cached(60_000, async (): Promise<Syllabus> => {
	const { stdout } = await run(PYTHON, [JUDGE, 'syllabus'], { cwd: ROOT, maxBuffer: 16 * 1024 * 1024 });
	return JSON.parse(stdout) as Syllabus;
});

/** The gates of the blocks (F-010). A gate counts for its block alone: it does not train the skills it checks,
 * nor say anything about their memory, so that passing it leaves the practice still to do. */
export async function gateSlugs(): Promise<Set<string>> {
	return new Set((await getSyllabus()).blocks.flatMap((b) => (b.gate ? [b.gate] : [])));
}
