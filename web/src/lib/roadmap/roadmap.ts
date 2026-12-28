// The roadmap (F-010, D-030): the learning maps with what the learner has done on them. Each skill is
// coloured by its practice problems. A gate counts for its block alone: passed, the block is learnt, and
// its skills keep the colour their own problems gave them. A stage is done once every block in it is
// learnt; one without a gate yet keeps it open. Nothing is locked: what is still missing is said. Pure: server/roadmap.ts reads the history.
import type { Block, BlockState, GateResult, MapPlace, Problem, Roadmap, RoadmapBlock, RoadmapStage, SkillState, StageState, Syllabus } from '../types.ts';

export type Input = {
	syllabus: Syllabus;
	/** Easiest first. */
	problems: { slug: string; title: string; rating: number; skills?: string[] }[];
	solved: Set<string>;
	attempted: Set<string>;
	/** Per gate, for those the learner has tried. */
	results: Map<string, GateResult>;
};

export function drawRoadmap({ syllabus, problems, solved, attempted, results }: Input): Roadmap {
	const { blocks: plan } = syllabus;
	const isGate = new Set(plan.flatMap((b) => (b.gate ? [b.gate] : [])));
	const blockOf = new Map<string, Block>();
	const usedBy = new Map<string, string[]>();
	for (const b of plan)
		for (const [id, k] of Object.entries(b.skills)) {
			blockOf.set(id, b);
			for (const a of k.after) usedBy.set(a, [...(usedBy.get(a) ?? []), id]);
		}
	const training = new Map<string, string[]>();
	for (const p of problems) if (!isGate.has(p.slug)) for (const s of p.skills ?? []) training.set(s, [...(training.get(s) ?? []), p.slug]);

	const skills: Roadmap['skills'] = {};
	for (const b of plan)
		for (const [id, k] of Object.entries(b.skills)) {
			const slugs = training.get(id) ?? [];
			const state: SkillState = !slugs.length ? 'gap'
				: slugs.some((s) => solved.has(s)) ? 'practised'
				: slugs.some((s) => attempted.has(s)) ? 'tried' : 'open';
			skills[id] = { id, block: b.id, text: k.text, after: k.after, usedBy: usedBy.get(id) ?? [], state, problems: slugs };
		}

	// the blocks a block builds on, through its skills' prerequisites; and all of those under it
	const before = new Map(plan.map((b) => [b.id, [...new Set(Object.values(b.skills).flatMap((k) => k.after.map((a) => blockOf.get(a)!).filter((x) => x && x !== b)))]]));
	const under = new Map<string, Set<string>>();
	const reach = (id: string): Set<string> => {
		let all = under.get(id);
		if (!all) {
			under.set(id, (all = new Set()));
			for (const todo = [id]; todo.length; )
				for (const x of before.get(todo.pop()!)!) if (!all.has(x.id)) { all.add(x.id); todo.push(x.id); }
		}
		return all;
	};

	/** Nothing to wait for: its gate is passed, or it has none yet and every skill in it is practised. */
	const settled = (b: Block) => (b.gate ? !!results.get(b.gate)?.passed : Object.keys(b.skills).every((id) => skills[id].state === 'practised'));
	const blocks: Roadmap['blocks'] = {};
	for (const { skills: own, train: _, ...b } of plan) {
		const ids = Object.keys(own);
		const states = ids.map((id) => skills[id].state);
		const gateResult = (b.gate && results.get(b.gate)) || null;
		// a group of Bits & Bobs has no order: it waits for nothing
		const mine = before.get(b.id)!.filter((x) => b.stage && x.subject === b.subject);
		const others = before.get(b.id)!.filter((x) => !mine.includes(x));
		let state: BlockState = gateResult?.passed ? 'learnt'
			: !b.gate && states.every((s) => s === 'gap') ? 'coming'
			: gateResult || states.some((s) => s === 'practised' || s === 'tried') ? 'progress' : 'ready';
		// only the nearest: not one that another of them builds on itself
		const nearest = mine.filter((x) => !mine.some((y) => y !== x && reach(y.id).has(x.id)));
		const waitsOn = state === 'learnt' ? [] : nearest.filter((x) => !settled(x)).map((x) => x.title);
		if (state === 'ready' && waitsOn.length) state = 'waiting';
		blocks[b.id] = { ...b, gateResult, state, waitsOn, uses: others.map((x) => x.title), skills: ids };
	}

	const stages: Roadmap['stages'] = {};
	for (const s of syllabus.stages) {
		const own = plan.filter((b) => b.stage === s.id).map((b) => blocks[b.id]);
		const gated = own.filter((b) => b.gate);
		const passed = gated.filter((b) => b.state === 'learnt').length;
		const state: StageState = own.every((b) => b.state === 'coming') ? 'coming'
			: passed === own.length ? 'done'
			: own.some((b) => b.state === 'learnt' || b.state === 'progress') ? 'progress' : 'ready';
		stages[s.id] = { ...s, state, blocks: own.map((b) => b.id), gates: gated.length, passed };
	}

	const ways = syllabus.way.flat();
	const next = ways.flatMap((s) => stages[s]?.blocks ?? []).map((id) => blocks[id]).find((b) => !!task(b, skills, solved)) ?? null;

	// the way may take the stages of a subject out of their numbers (cv/3 before cv/2); the branches come after it
	const turn = new Map(ways.map((s, i) => [s, i]));
	const subjects = syllabus.subjects.map(({ id, kind, aim }) => {
		const own = inOrder(syllabus.stages.filter((s) => s.subject === id))
			.sort((a, b) => (turn.get(a.id) ?? ways.length) - (turn.get(b.id) ?? ways.length))
			.map((s) => stages[s.id]);
		const all = own.length ? own.flatMap((s) => s.blocks) : plan.filter((b) => b.subject === id).map((b) => b.id);
		const on = all.map((b) => blocks[b]).find((b) => task(b, skills, solved)) ?? blocks[all[0]];
		return { id, kind, aim, stage: on?.stage ?? null, start: on ? startOf(on, skills) : null };
	});

	const shown = new Set([...isGate, ...Object.values(skills).flatMap((k) => k.problems)]);
	return {
		subjects, stages, blocks, skills,
		problems: Object.fromEntries(problems.filter((p) => shown.has(p.slug)).map(({ slug, title, rating }) =>
			[slug, { title, rating, status: solved.has(slug) ? 'ac' : attempted.has(slug) ? 'tried' : 'none' }])),
		next: next && { block: next.id, problem: task(next, skills, solved)! }
	};
}

/**
 * Where a problem stands on the map: under the skills it trains, or at the end of a block, as its gate.
 * The skills are for following one's progress from a solved problem; before that they say nothing, and
 * some of their names would give the solution away.
 */
export function placeOf(p: Pick<Problem, 'slug' | 'skills'>, blocks: Block[], solved: boolean): MapPlace {
	const at = (b: Block) => ({ block: b.id, title: b.title, subject: b.subject });
	const closes = blocks.find((b) => b.gate === p.slug);
	if (closes) return { skills: [], gate: { skill: Object.keys(closes.skills)[0], ...at(closes) } };
	const skills = (p.skills ?? []).flatMap((id) => blocks.filter((b) => id in b.skills).map((b) => ({ id, ...at(b) })));
	return { skills: skills.length && !solved ? null : skills, gate: null };
}

/** The address that shows a skill on the map, its block in sight. */
export const onMap = (skill: string, block: string) => `/roadmap?skill=${skill}#block-${block}`;

/** The core stages first, then the branches; each in the order of the file. */
export function inOrder<T extends { kind: RoadmapStage['kind'] }>(stages: T[]): T[] {
	return [...stages.filter((s) => s.kind === 'core'), ...stages.filter((s) => s.kind !== 'core')];
}

/** What is left to do in a block: the easiest problem of its first skill not practised yet, then its gate. */
function task(b: RoadmapBlock, skills: Roadmap['skills'], solved: Set<string>): string | null {
	if (b.state === 'learnt') return null;
	const skill = b.skills.map((id) => skills[id]).find((k) => k.state === 'tried' || k.state === 'open');
	return skill?.problems.find((p) => !solved.has(p)) ?? b.gate;
}

/** The skill to show first: where the gate stopped, else one being worked on, else the next to start. */
function startOf(b: RoadmapBlock, skills: Roadmap['skills']): string | null {
	const stopped = b.gateResult && !b.gateResult.passed ? b.gateResult.skill : null;
	const first = (want: SkillState) => b.skills.find((id) => skills[id].state === want);
	return stopped ?? first('tried') ?? first('open') ?? b.skills[0] ?? null;
}
