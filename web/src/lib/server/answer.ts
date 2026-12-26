const MAX_CODE_BYTES = 256 * 1024;
import { DEFAULT_GRADER, isGrader, type GraderId } from '$lib/graders';
import { refusal, type Edit } from '$lib/edits';
import type { AnswerField } from '$lib/types';

const MAX_PREDICTIONS_BYTES = 64 * 1024 * 1024; // judge/judge.py MAX_PREDICTIONS_MB
const MAX_TEXT_CHARS = 20_000; // judge/grader.py MAX_ANSWER_CHARS
const MAX_ENTRY_CHARS = 120; // judge/answers.py
const MAX_FREE_CHARS = 8_000;

export type Answer = { code: string; upload?: { name: string; data: Buffer }; grader?: GraderId };

/**
 * The answer in a submit form: code (typed, or an uploaded .py) for a code checkpoint, an .npy
 * file for a predictions one (D-011), written text for a text one (D-012). A message instead
 * when it cannot be judged.
 */
export async function readAnswer(
	form: FormData,
	kind: 'code' | 'predictions' | 'text' | 'answer',
	fields: AnswerField[] = [],
	edit: Edit | null = null
): Promise<Answer | { message: string; code: string }> {
	const file = form.get('file');
	if (kind === 'answer') return readFields(form, fields);
	if (kind === 'text') {
		const text = String(form.get('code') ?? '');
		if (!text.trim()) return { message: 'The answer is empty.', code: text };
		if (text.length > MAX_TEXT_CHARS) return { message: `The answer is longer than ${MAX_TEXT_CHARS.toLocaleString('en')} characters.`, code: text };
		const grader = form.get('grader') ?? DEFAULT_GRADER;
		if (!isGrader(grader)) return { message: 'Pick a model to grade the answer.', code: text };
		return { code: text, grader };
	}
	if (kind === 'predictions') {
		if (!(file instanceof File) || file.size === 0) return { message: 'Choose an .npy file of predictions.', code: '' };
		if (file.size > MAX_PREDICTIONS_BYTES) return { message: 'The file is larger than 64 MB.', code: '' };
		const data = Buffer.from(await file.arrayBuffer());
		if (data.subarray(0, 6).toString('latin1') !== '\x93NUMPY') {
			return { message: 'This is not an .npy file: save it with np.save("predictions.npy", predictions).', code: '' };
		}
		return { code: '', upload: { name: file.name, data } };
	}
	let code = String(form.get('code') ?? '');
	if (file instanceof File && file.size > 0) code = await file.text();
	if (!code.trim()) return { message: 'The solution is empty.', code };
	if (new TextEncoder().encode(code).length > MAX_CODE_BYTES) return { message: 'The solution is larger than 256 KB.', code };
	const refused = edit && refusal(edit, code);
	if (refused) return { message: refused, code };
	return { code };
}

/** What is still missing in a form that is not complete. */
function unfinished(fields: AnswerField[]): string {
	const parts = [fields.some((f) => f.handles) && 'place everything on the figure', fields.some((f) => f.listing) && 'mark at least one line', fields.some((f) => !f.handles && !f.listing) && 'fill in every box'].filter(Boolean).join(', ');
	return `${parts[0].toUpperCase()}${parts.slice(1)}.`;
}

/**
 * An answer form (D-018) as the JSON the judge reads (judge/answers.py): one entry per input, as
 * typed; the judge evaluates them. `code` carries the same JSON back to refill a refused form.
 */
function readFields(form: FormData, fields: AnswerField[]): Answer | { message: string; code: string } {
	const get = (name: string) => String(form.get(name) ?? '').trim();
	const values: Record<string, unknown> = {};
	let empty = false;
	let long = false;
	const cell = (name: string) => {
		const v = get(name);
		if (!v) empty = true;
		if (v.length > MAX_ENTRY_CHARS) long = true;
		return v;
	};
	for (const f of fields) {
		const key = `f:${f.name}`;
		if (f.shape === null) {
			const v = get(key);
			if (!v) empty = true;
			if (v.length > MAX_FREE_CHARS) long = true;
			values[f.name] = v;
		} else if (f.shape.length === 0) {
			values[f.name] = cell(key);
		} else if (f.shape.length === 1) {
			values[f.name] = Array.from({ length: f.shape[0] }, (_, i) => cell(`${key}:${i}`));
		} else {
			values[f.name] = Array.from({ length: f.shape[0] }, (_, i) => Array.from({ length: f.shape![1] }, (_, j) => cell(`${key}:${i}:${j}`)));
		}
	}
	const code = JSON.stringify({ fields: values });
	if (!fields.length) return { message: 'This checkpoint has no form.', code };
	if (empty) return { message: unfinished(fields), code };
	if (long) return { message: `An entry is longer than ${MAX_ENTRY_CHARS} characters.`, code };
	return { code };
}
