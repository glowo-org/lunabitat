-- F-012: what the learner says about a short question, before or after answering it. A reported
-- question is not asked again until its file changes (`rev`); `unlearnt` is about the skill: it counts
-- as not learnt until a problem that teaches it is solved again (M-009).
create table short_reports (
	id serial primary key,
	user_id integer not null references users (id) on delete cascade,
	question text not null,
	version integer not null,
	rev text not null,
	skill text not null,
	reason text not null check (reason in ('unclear', 'unlearnt', 'wrong')),
	note text,
	created_at timestamptz not null default now()
);
create index short_reports_user on short_reports (user_id, id desc);

insert into short_reports (user_id, question, version, rev, skill, reason, note, created_at)
	select user_id, question, version, '', skills[1], 'wrong', nullif(flag, ''), created_at from short_answers where flag is not null;

-- `flag` is no longer used. Whether the reminder was open before the answer; and answers that do not
-- count, because the learner then reported the question.
alter table short_answers add column hinted boolean not null default false;
alter table short_answers add column void boolean not null default false;
