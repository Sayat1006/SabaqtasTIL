create function pg_temp.ok(c boolean, m text) returns void language plpgsql as $$ begin if c is not true then raise exception 'FAIL: %', m; end if; end $$;
create function pg_temp.fails(q text, m text) returns void language plpgsql as $$ begin
  begin execute q; exception when others then return; end; raise exception 'FAIL (өтіп кетті): %', m; end $$;
insert into public.app_settings values ('functions_url', 'https://x.test/functions/v1');
insert into auth.users (id, email, raw_user_meta_data) values
 ('00000000-0000-0000-0000-0000000000a1', 'admin@x.kz', '{"full_name":"Әкімші"}'), ('00000000-0000-0000-0000-0000000000b1', 'a@x.kz', '{"full_name":"Бірінші"}'), ('00000000-0000-0000-0000-0000000000b2', 'b@x.kz', null);
update public.profiles set is_admin = true where email = 'admin@x.kz';
select pg_temp.ok((select count(*) = 2 and bool_and(trial) and min(paid_until) = kz_today() + 3 from subscriptions where user_id = '00000000-0000-0000-0000-0000000000b1'), 'сынақ екі курсқа ашылады');

set role authenticated; set test.uid = '00000000-0000-0000-0000-0000000000b1'; set test.role = 'authenticated';
select pg_temp.ok((select count(*) from profiles) = 1, 'мұғалім тек өз профилін көреді');
select pg_temp.ok((select count(*) from subscriptions) = 2, 'мұғалім тек өз жазылымын көреді');
update profiles set courses = '{til-5}', classes_set = true, days = '{"til-5":[1,3,5]}' where id = auth.uid();
select pg_temp.fails('update profiles set is_admin = true', 'мұғалім өзін әкімші ете алмайды');
select pg_temp.fails('update subscriptions set paid_until = ''2099-01-01''', 'мұғалім жазылымын ұзарта алмайды');
select pg_temp.fails('insert into payment_requests (user_id, courses, plan, amount) values (auth.uid(), ''{til-5}'', ''year'', 1)', 'өтінімді тікелей жазуға болмайды');
select pg_temp.fails('insert into prices (plan, course, price) values (''month'', ''til-5'', 1)', 'мұғалім баға қоя алмайды');
select pg_temp.fails('select admin_grant_subscription(auth.uid(), ''{til-5}'', kz_today() + 9)', 'мұғалім жазылым бере алмайды');
select pg_temp.fails('select request_subscription(''{til-5}'', ''year'')', 'бағасы қойылмаса, өтінім қабылданбайды');
insert into downloads (user_id, course, n, kind) values (auth.uid(), 'til-5', 2, 'sa');
select pg_temp.fails('delete from downloads', 'жүктеу журналын өшіруге болмайды');
select pg_temp.fails('insert into downloads (user_id, course, n, kind) values (''00000000-0000-0000-0000-0000000000b2'', ''til-5'', 2, ''ws'')', 'басқаның атынан жүктеу жазуға болмайды');
select pg_temp.fails('insert into messages (user_id, from_admin, body) values (auth.uid(), true, ''x'')', 'әкімші болып жазуға болмайды');
insert into messages (user_id, body) values (auth.uid(), 'Сәлем');
insert into board_opens (v, n) values ('til-5', 2);
insert into ai_usage (course, n) values ('til-5', 2);
select pg_temp.fails('select * from app_settings', 'баптау жабық');
select pg_temp.fails('select * from tg_daily_log', 'журнал жабық');

set test.uid = '00000000-0000-0000-0000-0000000000a1';
insert into prices (plan, course, price) values ('month', 'til-5', 100), ('month', 'adebiet-5', 100), ('year', 'til-5', 500), ('year', 'adebiet-5', 500), ('year', 'all', 800);
insert into promo_codes (code, kind, value, max_uses) values ('SYNAQ10', 'pct', 10, 1);
insert into free_periods (starts, ends, courses, max_files) values (kz_today(), kz_today() + 2, '{til-5,adebiet-5}', 20);
select pg_temp.ok((select count(*) from profiles) = 3, 'әкімші бәрін көреді');

set test.uid = '00000000-0000-0000-0000-0000000000b1';
select pg_temp.ok((quote_subscription('{til-5,adebiet-5}', 'year')->>'amount')::int = 800, 'екі пән бірге');
select pg_temp.ok((quote_subscription('{til-5,adebiet-5}', 'month')->>'amount')::int = 200, 'жиынтық баға жоқ болса, қосынды');
select pg_temp.ok((quote_subscription('{til-5,til-5}', 'year', 'synaq10')->>'amount')::int = 450, 'промокод, қайталанған курс бір рет');
select pg_temp.fails('select request_subscription(''{til-9}'', ''year'')', 'жоқ курс');
select pg_temp.fails('select request_subscription(''{}'', ''year'')', 'бос таңдау');
select request_subscription('{til-5}', 'year', 'SYNAQ10') as rid \gset
select pg_temp.fails(format('select decide_request(%L, true)', :'rid'), 'мұғалім өз өтінімін растай алмайды');
set test.uid = '00000000-0000-0000-0000-0000000000a1';
select decide_request(:'rid', true);
select pg_temp.fails(format('select decide_request(%L, true)', :'rid'), 'екі рет растауға болмайды');
select pg_temp.ok((select not trial and paid_until = (kz_today() + interval '1 year')::date from subscriptions where user_id = '00000000-0000-0000-0000-0000000000b1' and course = 'til-5'), 'жазылым 1 жылға');
select pg_temp.ok((select trial from subscriptions where user_id = '00000000-0000-0000-0000-0000000000b1' and course = 'adebiet-5'), 'екінші пән өзгермейді');
select pg_temp.ok(admin_grant_subscription('00000000-0000-0000-0000-0000000000b2', '{til-5,adebiet-5}', kz_today() + 30) = 2, 'әкімші береді');
select pg_temp.ok(admin_revoke_subscription('00000000-0000-0000-0000-0000000000b2', '{til-5}') = 1, 'әкімші алады');
select pg_temp.ok((admin_usage(7)->>'active')::int = 1, 'қолданылу есебі');

set test.uid = '00000000-0000-0000-0000-0000000000b1';
select pg_temp.ok((quote_subscription('{til-5}', 'year', 'SYNAQ10')->>'error') is not null, 'промокод таусылды');
insert into classes (name, grade, students) values ('5А', 5, '[{"n":1,"name":"Айгүл С."}]');
insert into homeworks (code, v, n, questions, due) values ('abcd2345', 'til-5', 2, '[{"text":"?","options":["а","б"],"correct":"а"}]', kz_today() + 1);
select code from live_start('Сабақ') \gset
update live_sessions set question = '{"id":"q1","open":true,"correct":"A"}' where code = :'code';
select tg_link_code();
set test.uid = '00000000-0000-0000-0000-0000000000b2';
select pg_temp.ok((select count(*) from classes) + (select count(*) from homeworks) + (select count(*) from live_sessions) = 0, 'басқа мұғалімнің сыныбы көрінбейді');

reset role; set role anon; set test.uid = ''; set test.role = 'anon';
select pg_temp.ok((select count(*) from prices) = 5 and (select count(*) from free_periods) = 1, 'баға мен тегін кезең ашық');
select pg_temp.fails('select * from profiles', 'профильдер жабық');
select pg_temp.fails('select user_id from reviews', 'пікір авторының id-і жабық');
select id from reviews;
select pg_temp.ok(not (hw_get('abcd2345')->'questions'->0 ? 'correct'), 'оқушыға дұрыс жауап берілмейді');
select pg_temp.ok((hw_submit('abcd2345', 'Айгүл', '["а"]')->>'score')::int = 1, 'үй тапсырмасы тексеріледі');
select live_join(:'code', 'Айгүл') as j \gset
select pg_temp.ok(not (live_state(:'code')->'question' ? 'correct'), 'сұрақтың жауабы жасырын');
select pg_temp.ok(live_answer(:'code', (:'j'::jsonb->>'pid')::uuid, (:'j'::jsonb->>'secret')::uuid, 'q1', 'A'), 'жауап қабылданады');
select pg_temp.fails('select tg_link_code()', 'кірмегенге код берілмейді');
reset role;
select pg_temp.ok((select array_agg(body->>'type' order by body->>'type') = '{decided,msg,request}' from net.calls), 'ботқа үш хабар кетеді');
