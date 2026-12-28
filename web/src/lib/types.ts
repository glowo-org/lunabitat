import type { Edit } from './edits';

/** One step of a multi-step problem (D-011), done inside an attempt (D-014). */
export type Checkpoint = {
	index: number;
	title: string;
	/** code: a solve() function; predictions: an uploaded .npy of outputs for the given inputs;
	 * text: a written answer, graded by an AI model against `rubric` (D-012); answer: numbers,
	 * vectors and matrices typed into a form (D-018) */
	kind: 'code' | 'predictions' | 'text' | 'answer';
	needs: string[];
	statement: string;
	time_budget: number | null;
	entry: string;
	libraries: string[];
	/** Pages shown once the checkpoint is AC (after.md), split at `<!-- page -->` lines. */
	after: string | null;
	/** A text checkpoint's rubric.md, shown on its submit page: the criteria the grader applies. */
	rubric?: string | null;
	/** The program a code step hands out, of which at most `max` lines may change (D-031). */
	edit?: Edit | null;
	/** An answer checkpoint's form, for the attempt's variant (judge.py page). */
	fields?: AnswerField[];
	/** The skills this checkpoint names in its own frontmatter: a gate's one skill per checkpoint (F-010). */
	skills?: string[];
};

/** The learning maps (judge.py syllabus, D-027): subjects cut into stages, stages into blocks, blocks into skills. */
export type Syllabus = {
	subjects: Subject[];
	stages: Stage[];
	blocks: Block[];
	/** The core stages in the order to take them, a step at a time (problems/syllabus/path.md). */
	way: string[][];
};
/** `extra` is Bits & Bobs: groups for the taking, without stages. */
export type Subject = { id: string; title: string; kind: 'destination' | 'foundation' | 'extra' | null; serves: string | null; aim: string | null };
export type Stage = {
	/** `cv/1`: the subject and the number. */
	id: string;
	subject: string;
	n: number;
	title: string;
	/** A stage that is not `core` is a branch, which nobody has to take. */
	kind: 'core' | 'deep' | 'niche' | 'crossing' | null;
	/** The stages to have done before, from any subject. */
	needs: string[];
	goal: string | null;
	read: string | null;
};
export type Block = {
	id: string;
	subject: string;
	/** Null for a group of Bits & Bobs. */
	stage: string | null;
	title: string;
	goal: string | null;
	train: string | null;
	gate: string | null;
	skills: Record<string, { text: string; after: string[] }>;
};

/** One field of an answer form (judge/answers.py): `shape` null when the learner types rows freely. */
export type AnswerField = {
	name: string;
	/** Markdown with LaTeX, as the problem wrote it; `labelHtml` once rendered for the page. */
	label: string;
	labelHtml?: string;
	shape: number[] | null;
	/** Names in front of the rows and above the columns of boxes, if the problem gives them. */
	rows?: string[];
	columns?: string[];
	/** What is accepted, where many answers are; else a value near the exact one. */
	accepted?: string;
	up_to: 'sign' | 'scale' | 'order' | 'span' | null;
	tolerance: number;
	/** Answered on a figure (D-031): the things to place, one per entry, and how near each has to be. */
	handles?: Handles;
	within?: number;
	/** A text whose lines are marked (D-031): the field holds their numbers, from 1. */
	listing?: string;
	/** The line above the listing that names its columns; it cannot be marked. */
	heading?: string;
	/** A figure of the brief shown again above the field, as HTML drawn by the judge. */
	figure?: string;
};

/** A figure to answer on (judge/draw.py `Handles`): `map` is [x of 0, pixels per unit, y of 0, pixels per unit up],
 * `frame` its left, top, right and bottom edge in pixels. */
export type Handles = {
	kind: 'point' | 'x' | 'y' | 'arrow';
	svg: string;
	width: number;
	height: number;
	map: [number, number, number, number];
	frame: [number, number, number, number];
	items: { at: [number, number]; name: string; color: string; from?: number | [number, number]; to?: number }[];
	/** Write the values below the figure. */
	read: boolean;
	/** Draw a line through the handles in their order. */
	join: boolean;
	/** Draw a line across the frame through every placed slider. */
	rule?: boolean;
	/** Write below the figure how long the line to each placed point is, in the units of the figure. */
	measure?: boolean;
};

export type Problem = {
	slug: string;
	title: string;
	/** The subject it stands under (a file of problems/syllabus/). */
	subject: string;
	rating: number;
	tags: string[];
	similar?: string[];
	/** Skill ids from the syllabus (problems/syllabus/), the checkpoints' included. */
	skills?: string[];
	/** The model that wrote the problem, and the one that reviewed it (problems/AUTHORING.md). */
	composer?: string;
	reviewer?: string;
	/** When the problem joined the bank (ISO time), from git; none while it is not committed. */
	added?: string;
	libraries: string[];
	/** What the judging machine must offer, e.g. ['gpu'] (D-010). */
	needs: string[];
	statement: string;
	entry: string;
	/** The program a one-step problem hands out (D-031). */
	edit?: Edit | null;
	checkpoints?: Checkpoint[];
	/** How many variants the problem has (F-011); 0 when it has none. */
	variants?: number;
	/** Concepts its pages name that would give its solution away: they open once it is solved (D-022). */
	after_ac?: string[];
	/** Skills of the problem that it only uses and another one teaches: their concepts are open (D-022). */
	assumes?: string[];
	/** Drawings its pages name, `![caption](figure:name)` → SVG or widget HTML (D-020): from `judge.py
	 * list` for the overview and the pages of a problem without variants, from `judge.py page` for a variant. */
	figures?: Record<string, string>;
	/** The problem in other content languages (D-021), from `judge.py list`: English where a page has no
	 * translation. The overview's figures, and every page's for a problem without variants. */
	translations?: Record<string, Translation>;
};

export type Translation = {
	title: string;
	statement: string;
	checkpoints: { title: string; statement: string; after: string | null }[];
	figures: Record<string, string>;
	/** Whether every page has a translation; else the pages without one show in English. */
	complete: boolean;
};

/** Content languages (D-021): the interface stays English, statements may be read in either. */
export const CONTENT_LANGS = { en: 'English', vi: 'Tiếng Việt' } as const;
export type ContentLang = keyof typeof CONTENT_LANGS;

export type ProblemSummary = Omit<Problem, 'statement' | 'checkpoints' | 'figures' | 'translations'> & {
	checkpoints?: Omit<Checkpoint, 'statement' | 'after'>[];
};

/** A concept as the panel shows it (F-014). `html` is null while it is shut: it would give away the
 * problem it was opened from. `problems` are where the user learnt it (`solved`), or could, when it is a skill. */
export type ConceptView = { id: string; title: string; html: string | null; problems: { slug: string; title: string }[]; solved: boolean };

/** A problem the user has opened and means to solve, in the sidebar (F-014). */
export type OpenProblem = {
	slug: string;
	title: string;
	subject: string;
	solved: boolean;
	attempt: { id: number; passed: number; checkpoints: number } | null;
};

import type { Reason, ShortKind, Sure } from './memory/shorts';

export type Verdict = 'QUEUED' | 'RUNNING' | 'AC' | 'WA' | 'TLE' | 'RTE' | 'MLE' | 'JUDGE_ERROR';

/** Items right (F-009): `correct` of `total`; AC needs every test to reach `need`. */
export type ShareScore = { score: number; correct: number; total: number; need: number };
/** A measured value in a unit of its own (D-031), the mean or the worst over the tests, with its pass mark;
 * `and` says in words what else must hold. */
export type UnitScore = { value: number; unit: string; better: 'higher' | 'lower'; pass: number; and?: string };
export type Score = ShareScore | UnitScore;

export type TestResult = {
	test: number;
	verdict: string;
	time: number | null;
	mem?: number | null;
	score?: Omit<ShareScore, 'score'> | UnitScore;
};

/** One picture or block of numbers of a drawn test (judge/visual.py). */
export type Panel = { title: string; caption?: string | null; image?: string; width?: number; height?: number; text?: string };
export type VisualRow = { label: string | null; panels: Panel[] };
/** A drawn sample test; `npz` (statement samples only) is its arguments and expected output. */
export type TestVisual = { test: number; rows: VisualRow[]; npz?: string };

/** `inputs`: a predictions checkpoint's test set without answers, to download (D-011). */
export type Samples = { samples: TestVisual[]; reference: Score | null; inputs?: string; try?: string };

export type Submission = {
	id: number;
	slug: string;
	created: string;
	verdict: Verdict;
	n_tests?: number;
	failed_test?: number;
	max_time?: number;
	detail?: string;
	tests?: TestResult[];
	score?: Score;
	/** The machine that judged (or is judging) it (D-010). */
	worker?: string;
	needs?: string[];
	checkpoint?: number;
	/** The attempt it belongs to, for a checkpoint of a multi-step problem (D-014). */
	attempt_id?: number;
	visuals?: TestVisual[];
	/** A text checkpoint's grade, criterion by criterion (D-012). */
	feedback?: Feedback;
	/** The model the learner picked to grade a written answer (D-012). */
	grader?: string;
	/** The variant of the problem it answers (F-011). */
	variant?: number;
};

/** The AI grader's verdict on each rubric criterion; `quote_found` is false when the quote is not in the answer. */
export type Feedback = {
	/** The model that graded it, as the provider named it. */
	model?: string;
	criteria?: { id: number; title: string; points: number; max: number; comment: string; quote: string; quote_found: boolean }[];
	/** An answer checkpoint (D-018): which fields are right, and a hint that gives nothing away; `entries`
	 * says it of each thing placed on a figure (D-031). */
	fields?: { name: string; ok: boolean; message: string | null; entries?: boolean[]; marks?: boolean }[];
};

/** How an attempt ended (D-014): AC, the last verdict on the checkpoint where it stopped, or UNFINISHED. */
export type AttemptVerdict = Exclude<Verdict, 'QUEUED' | 'RUNNING'> | 'UNFINISHED';

/** One walk through a multi-step problem (D-014). */
export type Attempt = {
	id: number;
	slug: string;
	checkpoints: number;
	started: string;
	finished?: string;
	verdict?: AttemptVerdict;
	/** The checkpoint it stopped at, once finished. */
	stopped_at?: number;
	/** Checkpoints 0 … passed − 1 are AC. */
	passed: number;
	/** The checkpoint being worked on: the first not passed, or the last once all are. */
	current: number;
	/** A submission of this attempt is queued or being judged. */
	pending: boolean;
	/** The variant it is done on (F-011), for a problem that has variants. */
	variant?: number;
};

/** A row of a submissions list: a one-step submission, or a whole attempt (D-014). */
export type Entry = { kind: 'submission'; at: string; submission: Submission } | { kind: 'attempt'; at: string; attempt: Attempt };

// ---- the roadmap (F-010, D-030): drawn by lib/roadmap/roadmap.ts

/** What the practice problems of a skill say; a block's gate says nothing about it. */
export type SkillState = 'practised' | 'tried' | 'open' | 'gap';
/** learnt: its gate is passed. */
export type BlockState = 'learnt' | 'progress' | 'ready' | 'waiting' | 'coming';
/** done: every block in it is learnt, so never while one of them has no gate yet. */
export type StageState = 'done' | 'progress' | 'ready' | 'coming';

export type RoadmapSkill = {
	id: string;
	block: string;
	text: string;
	after: string[];
	/** Skills that list this one in their `after`: what it opens the way to. */
	usedBy: string[];
	state: SkillState;
	/** Problems that train it, easiest first; the gate of its block is not one. */
	problems: string[];
};

export type RoadmapBlock = Omit<Block, 'skills' | 'train'> & {
	/** passed, or stopped at a skill (the latest attempt has a wrong answer it has not mended) */
	gateResult: GateResult | null;
	state: BlockState;
	/** The blocks of the same subject it builds on directly that are not learnt yet (a soft lock: it stays open). */
	waitsOn: string[];
	/** Blocks of other subjects it builds on. */
	uses: string[];
	skills: string[];
};
export type GateResult = { passed: true } | { passed: false; skill: string | null };

export type RoadmapStage = Stage & {
	state: StageState;
	blocks: string[];
	/** How many of its blocks have a gate, and how many of those are passed. */
	gates: number;
	passed: number;
};

export type Roadmap = {
	/** In the order of the maps. `stage` is the one to open: the first on the way with something left to do. `start` is the skill to show first. */
	subjects: { id: string; kind: Subject['kind']; aim: string | null; stage: string | null; start: string | null }[];
	stages: Record<string, RoadmapStage>;
	blocks: Record<string, RoadmapBlock>;
	skills: Record<string, RoadmapSkill>;
	problems: Record<string, { title: string; rating: number; status: 'ac' | 'tried' | 'none' }>;
	/** The block to go on with, the first on the way with something left to do, and the problem to do there (its gate, once the skills are practised). */
	next: { block: string; problem: string } | null;
};

/** Where a problem stands on the roadmap, as its page says it. */
export type MapPlace = {
	/** The skills it trains, each with the block it is in; null while the problem is unsolved, which its page says. */
	skills: { id: string; block: string; title: string; subject: string }[] | null;
	/** For a gate, the block it closes; its skills are not listed, since its steps are found one by one. */
	gate: { skill: string; block: string; title: string; subject: string } | null;
};

/** One version of a short question (F-012) in one language, as `judge.py shorts` renders it. */
export type ShortPage = {
	ask: string;
	why: string;
	/** Opened one by one before the answer, each giving away more. */
	hints: string[];
	options?: string[];
	/** Per option what its mistake is, or for a number the wrong values worth naming. */
	slips?: (string | null)[] | [number, string][];
	figures?: Record<string, string>;
};
export type ShortQuestion = {
	id: string;
	/** Changes with its file: a reported question comes back once it was rewritten. */
	rev: string;
	skill: string;
	also: string[];
	kind: ShortKind;
	seconds: number;
	gist: string;
	composer: string | null;
	reviewer: string | null;
	versions: ({ key: number | number[] } & Record<ContentLang, ShortPage>)[];
};

/** A question on screen: HTML, no key. */
export type ShortCard = {
	id: string;
	version: number;
	kind: ShortKind;
	reason: Reason;
	askHtml: string;
	options: string[] | null;
	hints: string[];
};
export type ShortReason = 'unclear' | 'unlearnt' | 'wrong';
/** What comes back for an answer. */
export type ShortResult = {
	answerId: number;
	correct: boolean;
	/** The right options (for `order`, in order), or null for a number. */
	key: number[] | null;
	/** The right number, as text. */
	value: string | null;
	slipHtml: string | null;
	whyHtml: string;
	skill: string;
	/** When the skill fades now, in days; null while the answer counts for nothing yet. */
	fadesIn: number | null;
	/** The skill has been missed too often today to ask more of it. */
	enough: boolean;
	/** The model that wrote the question. */
	composer: string | null;
};
/** A short question answered before, as the list of the recent ones shows it. */
export type ShortDone = {
	/** Of the answer. */
	id: number;
	at: string;
	skill: string;
	/** The question on one line, without its figure and code; null once it is no longer in the bank. */
	askHtml: string | null;
	outcome: 'right' | 'wrong' | 'forgotten';
	sure: Sure | null;
	hints: number;
	ms: number;
	/** The learner reported the question: the answer does not count. */
	void: boolean;
};
/** One learner day (`dayOf`) of them, newest first. `whole` is false for the day at which the list ends. */
export type ShortsDay = { day: number; ago: number; answered: number; right: number; whole: boolean; shorts: ShortDone[] };
/** All of one, opened from that list. */
export type ShortReview = {
	skill: string;
	kind: ShortKind;
	askHtml: string;
	options: string[] | null;
	/** Option indexes, or the number typed; null for "I don't remember". */
	answer: number[] | string | null;
	/** The question was rewritten since: the answer was given to another text or another key. */
	changed: boolean;
	composer: string | null;
} & Pick<ShortResult, 'key' | 'value' | 'slipHtml' | 'whyHtml'>;
