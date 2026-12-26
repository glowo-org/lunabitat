<script lang="ts">
	import type { EditorView } from '@codemirror/view';
	import type { Attachment } from 'svelte/attachments';
	import { changes, type Edit } from '$lib/edits';

	let { slug, starter, initial, edit = null }: { slug: string; starter: string; initial?: string; edit?: Edit | null } = $props();

	// What the form submits. Starts from the code sent back after a failed submit, else the
	// template; once the editor loads, it holds the editor's text (a saved draft, if any).
	let code = $derived(initial ?? starter);
	let view: EditorView | null = null;
	// A program that was handed out (D-031): how many of its lines differ by now.
	const changed = $derived(edit ? changes(edit.base, code) : null);

	const storageKey = () => `lunabitat:draft:${slug}`;

	function save(text: string) {
		try {
			localStorage.setItem(storageKey(), text);
		} catch {
			// storage unavailable: the draft just lives as long as the page
		}
	}

	function savedDraft(): string | null {
		try {
			return localStorage.getItem(storageKey());
		} catch {
			return null;
		}
	}

	// CodeMirror touches the DOM, so it is loaded and mounted only in the browser.
	const mount: Attachment<HTMLDivElement> = (node) => {
		let gone = false;
		import('$lib/editor').then(({ createEditor }) => {
			if (gone) return;
			const doc = initial ?? savedDraft() ?? starter;
			code = doc;
			view = createEditor(node, doc, (text) => {
				code = text;
				save(text);
			});
		});
		return () => {
			gone = true;
			view?.destroy();
			view = null;
		};
	};

	function reset() {
		if (view) view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: starter } });
		else {
			code = starter;
			save(starter);
		}
	}
</script>

<input type="hidden" name="code" value={code} />
<div class="editor" {@attach mount}></div>
{#if edit && changed}
	<p class={['changed', changed.n > edit.max && 'over']} aria-live="polite">
		<strong>{changed.n} {changed.n === 1 ? 'line' : 'lines'} changed</strong>{changed.lines.length ? ` (${changed.lines.slice(0, 12).join(', ')})` : ''},
		at most {edit.max} allowed
	</p>
{/if}
<div class="row">
	<span class="muted">Draft saved in this browser · VS Code shortcuts (Ctrl+D, Alt+↑/↓, Ctrl+/, …)</span>
	<button type="button" class="secondary" onclick={reset}>{edit ? 'Back to the given program' : 'Reset to template'}</button>
</div>

<style>
	.changed {
		margin: 0;
		font-size: 0.9em;
	}
	.over {
		color: var(--bad);
	}
	.editor {
		min-height: 26rem;
	}
	.row {
		display: flex;
		justify-content: space-between;
		align-items: center;
		gap: 1rem;
		font-size: 0.85em;
	}
</style>
