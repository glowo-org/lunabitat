import { dev } from '$app/environment';

/**
 * `load`, run again once its value is older than `ttl` ms, and never twice at a time. A page does not
 * wait for that: it gets the value at hand while the new one loads, since the bank only changes with a
 * deploy. On the dev server it waits, so an edit shows at the next reload.
 */
export function cached<T>(ttl: number, load: () => Promise<T>): () => Promise<T> {
	let held: { at: number; value: T } | null = null;
	let running: Promise<T> | null = null;
	return async () => {
		if (held && Date.now() - held.at < ttl) return held.value;
		running ??= load()
			.then((value) => (held = { at: Date.now(), value }).value)
			.finally(() => (running = null));
		if (!held || dev) return running;
		running.catch((e) => console.error('refresh failed, keeping what is at hand', e));
		return held.value;
	};
}
