import { redirect, type Handle, type ServerInit } from '@sveltejs/kit';
import { dev } from '$app/environment';
import { SESSION_COOKIE, clearSessionCookie, setSessionCookie, validateSession } from '$lib/server/auth';
import { accessEnabled, verifyAccessToken } from '$lib/server/cfaccess';
import { listConcepts } from '$lib/server/concepts';
import { closeDb } from '$lib/server/db';
import { startLocalWorker, stopLocalWorker } from '$lib/server/jobs/local';
import { listProblems } from '$lib/server/problems';
import { listShorts } from '$lib/server/shorts';
import { getSyllabus } from '$lib/server/syllabus';

export const init: ServerInit = async () => {
	// adapter-node already handles SIGTERM: it stops accepting requests and closes connections,
	// then emits this event. What is left is ours: the submission being judged here goes back to
	// the queue (D-010), then the database pool closes.
	(process as NodeJS.EventEmitter).once('sveltekit:shutdown', async () => {
		await stopLocalWorker();
		await closeDb();
	});
	await startLocalWorker();
	// have the bank at hand before the first visit
	if (!dev) Promise.all([listProblems(), getSyllabus(), listShorts(), listConcepts()]).catch((e) => console.error('warming up failed', e));
};

const PUBLIC_PATHS = new Set(['/login']);

// D-007: in production every request must carry a valid Cloudflare Access token.
// F-006 option A: and every page needs a signed-in user.
export const handle: Handle = async ({ event, resolve }) => {
	if (accessEnabled()) {
		const accessToken = event.request.headers.get('cf-access-jwt-assertion');
		let ok = false;
		try {
			ok = accessToken !== null && (await verifyAccessToken(accessToken));
		} catch (e) {
			console.error('Cloudflare Access check failed', e);
		}
		if (!ok) return new Response('Forbidden: this request did not come through Cloudflare Access.', { status: 403 });
	}

	const token = event.cookies.get(SESSION_COOKIE);
	event.locals.user = null;
	if (token) {
		const session = await validateSession(token);
		if (session) {
			event.locals.user = session.user;
			setSessionCookie(event.cookies, event.url, token, session.expires);
		} else {
			clearSessionCookie(event.cookies, event.url);
		}
	}

	// /dev/…: proof sheets of problem pages for composers and reviewers, on the dev server only (D-020),
	// and the concepts they open
	const devSheet = dev && /^\/(dev|concepts)\//.test(event.url.pathname);
	if (!event.locals.user && !PUBLIC_PATHS.has(event.url.pathname) && !devSheet) {
		const next = event.url.pathname + event.url.search;
		redirect(303, next === '/' ? '/login' : `/login?next=${encodeURIComponent(next)}`);
	}
	return resolve(event);
};
