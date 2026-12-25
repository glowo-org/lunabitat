// What the user has done on the learning maps (F-010, D-030), for lib/roadmap to draw. A gate that stopped
// short names the skill of the checkpoint it stopped at (each gate checkpoint names its one skill, verify checks it).
import { drawRoadmap } from '$lib/roadmap/roadmap';
import type { GateResult, Problem, Roadmap } from '$lib/types';
import { db } from './db';
import { listProblems } from './problems';
import { attemptedSlugs, solvedSlugs } from './submissions';
import { gateSlugs, getSyllabus } from './syllabus';

type GateRow = { slug: string; checkpoints: number; verdict: string | null; passed: number[]; missed: number[] };

/** Each gate's result for the user: passed in any attempt, or where the latest attempt stopped. */
async function gateResults(userId: number, gates: Problem[]): Promise<Map<string, GateResult>> {
	const out = new Map<string, GateResult>();
	if (!gates.length) return out;
	const sql = db();
	const rows = await sql<GateRow[]>`
		select a.slug, a.checkpoints, a.verdict,
			coalesce((select array_agg(distinct s.checkpoint) from submissions s where s.attempt_id = a.id and s.verdict = 'AC'), '{}') as passed,
			coalesce((select array_agg(distinct s.checkpoint) from submissions s
				where s.attempt_id = a.id and s.verdict not in ('AC', 'QUEUED', 'RUNNING')), '{}') as missed
		from attempts a where a.user_id = ${userId} and a.slug in ${sql(gates.map((g) => g.slug))}
		order by a.id desc`;
	for (const g of gates) {
		const mine = rows.filter((r) => r.slug === g.slug);
		if (!mine.length) continue;
		if (mine.some((r) => r.verdict === 'AC' || new Set(r.passed).size >= r.checkpoints)) {
			out.set(g.slug, { passed: true });
			continue;
		}
		const latest = mine[0];
		const open = latest.missed.filter((k) => !latest.passed.includes(k)).sort((a, b) => a - b);
		if (open.length) out.set(g.slug, { passed: false, skill: g.checkpoints?.[open[0]]?.skills?.[0] ?? null });
	}
	return out;
}

export async function roadmapFor(userId: number): Promise<Roadmap> {
	const [syllabus, problems, solved, attempted, gates] = await Promise.all([getSyllabus(), listProblems(), solvedSlugs(userId), attemptedSlugs(userId), gateSlugs()]);
	return drawRoadmap({ syllabus, problems, solved, attempted, results: await gateResults(userId, problems.filter((p) => gates.has(p.slug))) });
}
