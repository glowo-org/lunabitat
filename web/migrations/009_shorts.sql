-- F-012: every answer to a short question. The memory model replays them with the submissions
-- (M-009), so nothing derived is kept. `skills` is what the question reviewed when it was asked,
-- the main one first: a question can be renamed or dropped later without losing its history.
create table short_answers (
	id serial primary key,
	user_id integer not null references users (id) on delete cascade,
	question text not null,
	version integer not null,
	kind text not null,
	skills text[] not null,
	-- What was answered: option indexes, or the number typed; null for "I don't remember".
	answer jsonb,
	correct boolean not null,
	-- Time with the question on screen, and the time its author expected.
	ms integer not null,
	seconds integer not null,
	created_at timestamptz not null default now(),
	-- What the learner says is wrong with the question; it is not asked again in that version.
	flag text
);
create index short_answers_user on short_answers (user_id, id desc);
