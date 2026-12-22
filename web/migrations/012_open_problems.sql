-- F-014: the problems a user has opened and means to solve, kept in the sidebar until they take them out.
create table open_problems (
	user_id integer not null references users (id) on delete cascade,
	slug text not null,
	opened_at timestamptz not null default now(),
	primary key (user_id, slug)
);

-- an attempt under way is a problem being solved
insert into open_problems (user_id, slug, opened_at)
	select user_id, slug, max(started_at) from attempts where finished_at is null group by user_id, slug;
