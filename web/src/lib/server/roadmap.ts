// The roadmap (F-010, D-019 phase 2): the syllabus's blocks, each skill coloured by the practice problems
// the user has done with it. A gate counts for its block alone: passed, the block is learnt, and its
// skills keep the colour their own problems gave them. One that stopped short names the skill of the
// checkpoint it stopped at (each gate checkpoint names its one skill, verify checks it).
import type { Problem, Roadmap, RoadmapTopic, SkillState, Topic, TopicState } from '$lib/types';
import { db } from './db';
import { listProblems } from './problems';
import { gateSlugs, listTopics } from './syllabus';
import { attemptedSlugs, solvedSlugs } from './submissions';

type GateRow = { slug: string; checkpoints: number; verdict: string | null; passed: number[]; missed: number[] };

/** Each gate's result for the user: passed in any attempt, or where the latest attempt stopped. */
async function gateResults(userId: number, gates: Problem[]): Promise<Map<string, RoadmapTopic['gateResult']>> {
	const out = new Map<string, RoadmapTopic['gateResult']>();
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
	const [topics, all, solved, attempted, isGate] = await Promise.all([listTopics(), listProblems(), solvedSlugs(userId), attemptedSlugs(userId), gateSlugs()]);
	const bySlug = new Map(all.map((p) => [p.slug, p]));
	const status = (slug: string) => (solved.has(slug) ? 'ac' : attempted.has(slug) ? 'tried' : 'none') as 'ac' | 'tried' | 'none';
	const gates = all.filter((p) => isGate.has(p.slug));
	const results = await gateResults(userId, gates);

	const topicOf = new Map<string, Topic>();
	for (const t of topics) for (const s of Object.keys(t.skills)) topicOf.set(s, t);
	const usedBy = new Map<string, string[]>();
	for (const t of topics)
		for (const [s, k] of Object.entries(t.skills)) for (const a of k.after) usedBy.set(a, [...(usedBy.get(a) ?? []), s]);
	const training = new Map<string, Problem[]>();
	for (const p of all) if (!isGate.has(p.slug)) for (const s of p.skills ?? []) training.set(s, [...(training.get(s) ?? []), p]);

	const skills: Roadmap['skills'] = {};
	for (const t of topics) {
		for (const [id, k] of Object.entries(t.skills)) {
			const ps = (training.get(id) ?? []).sort((a, b) => a.rating - b.rating || a.slug.localeCompare(b.slug));
			let state: SkillState;
			if (!ps.length) state = 'gap';
			else if (ps.some((p) => solved.has(p.slug))) state = 'practised';
			else if (ps.some((p) => attempted.has(p.slug))) state = 'tried';
			else state = 'open';
			skills[id] = { id, topic: t.id, text: k.text, after: k.after, usedBy: usedBy.get(id) ?? [], state, problems: ps.map((p) => p.slug) };
		}
	}

	// blocks a topic builds on, through its skills' prerequisites
	const before = (t: Topic) =>
		[...new Set(Object.values(t.skills).flatMap((k) => k.after.map((a) => topicOf.get(a)!).filter((x) => x && x.id !== t.id)))];
	const reach = (t: Topic, seen = new Set<string>()): Set<string> => {
		for (const x of before(t)) if (!seen.has(x.id)) { seen.add(x.id); reach(x, seen); }
		return seen;
	};
	const learnt = (t: Topic) => !!(t.gate && results.get(t.gate)?.passed);
	const out: RoadmapTopic[] = topics.map((t) => {
		const ids = Object.keys(t.skills);
		const states = ids.map((id) => skills[id].state);
		const result = t.gate ? results.get(t.gate) ?? null : null;
		let state: TopicState = learnt(t) ? 'learnt'
			: states.every((s) => s === 'gap') ? 'coming'
			: result || states.some((s) => s === 'practised' || s === 'tried') ? 'progress' : 'ready';
		// the blocks it builds on directly (not through another of them), those not learnt yet
		const direct = before(t).filter((x) => x.subject === t.subject);
		const nearest = direct.filter((x) => !direct.some((y) => y.id !== x.id && reach(y).has(x.id)));
		const waitsOn = state === 'learnt' ? [] : nearest.filter((x) => !learnt(x)).map((x) => x.title);
		if (state === 'ready' && waitsOn.length) state = 'waiting';
		const uses = before(t).filter((x) => x.subject !== t.subject).map((x) => x.title);
		return { id: t.id, subject: t.subject, title: t.title, tier: t.tier, goal: t.goal, gate: t.gate, gateResult: result, state, waitsOn, uses, skills: ids };
	});

	const subjects = [...new Set(topics.map((t) => t.subject))].sort((a, b) => (a === 'cv' ? 1 : 0) - (b === 'cv' ? 1 : 0));
	const startOf = (subject: string) => {
		const ts = out.filter((t) => t.subject === subject);
		const first = (want: SkillState) => ts.flatMap((t) => t.skills).find((id) => skills[id].state === want);
		const next = ts.find((t) => t.state !== 'learnt' && t.state !== 'coming');
		const stopped = ts.map((t) => t.gateResult).find((g) => g && !g.passed && g.skill);
		return (stopped && !stopped.passed && stopped.skill) || (first('tried') ?? next?.skills.find((id) => skills[id].state === 'open') ?? ts[0]?.skills[0] ?? null);
	};
	const starts = Object.fromEntries(subjects.map((s) => [s, startOf(s)]));

	const problems: Roadmap['problems'] = {};
	for (const k of Object.values(skills)) for (const slug of k.problems) {
		const p = bySlug.get(slug)!;
		problems[slug] = { title: p.title, rating: p.rating, status: status(slug) };
	}
	for (const t of out) if (t.gate && bySlug.has(t.gate)) {
		const g = bySlug.get(t.gate)!;
		problems[t.gate] = { title: g.title, rating: g.rating, status: status(t.gate) };
	}
	return { subjects, topics: out, skills, problems, starts };
}
