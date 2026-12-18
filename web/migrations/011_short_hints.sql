-- F-012: hints opened before the answer (instead of one reminder), and how sure the learner was of a
-- right answer: a lucky guess does not count as remembered (M-009). Null: not said.
alter table short_answers drop column hinted;
alter table short_answers add column hints smallint not null default 0;
alter table short_answers add column sure text check (sure in ('sure', 'unsure', 'guess'));
