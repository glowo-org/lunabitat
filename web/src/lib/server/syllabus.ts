import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import type { Topic } from '$lib/types';
import { JUDGE, PYTHON, ROOT } from './paths';

const run = promisify(execFile);
const TTL_MS = 60_000;
let cache: { at: number; topics: Topic[] } | null = null;

/** The syllabus's topics in file order: blocks of each subject, then CV's topics (judge.py syllabus). */
export async function listTopics(): Promise<Topic[]> {
	if (cache && Date.now() - cache.at < TTL_MS) return cache.topics;
	const { stdout } = await run(PYTHON, [JUDGE, 'syllabus'], { cwd: ROOT, maxBuffer: 16 * 1024 * 1024 });
	cache = { at: Date.now(), topics: JSON.parse(stdout) as Topic[] };
	return cache.topics;
}
