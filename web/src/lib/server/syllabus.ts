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
