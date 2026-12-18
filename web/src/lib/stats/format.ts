/** A learner day (`dayOf`) as a date, in words. */
export const dayText = (day: number, options: Intl.DateTimeFormatOptions) =>
	new Date(day * 86_400_000).toLocaleDateString('en-GB', { timeZone: 'UTC', ...options });

export const plural = (n: number, word: string) => `${n} ${word}${n === 1 ? '' : 's'}`;

/** A length of time: 48 s, 16 min, 1 h 5 min. */
export function spent(seconds: number): string {
	if (seconds < 60) return `${seconds} s`;
	const minutes = Math.round(seconds / 60);
	return minutes < 60 ? `${minutes} min` : `${Math.floor(minutes / 60)} h${minutes % 60 ? ` ${minutes % 60} min` : ''}`;
}

/** What a short question or a verdict says: right, right with a hint or not sure, missed. */
export const RIGHT = '#2f9e44';
export const EFFORT = '#9fd3aa';
export const MISSED = '#c0161b';
