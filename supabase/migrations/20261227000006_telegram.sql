-- Telegram хабарламалары: дерекқор оқиғалары supabase/functions/telegram функциясын шақырады.
-- Функцияның мекенжайы кодта емес, app_settings кестесінде: ('functions_url', 'https://<жоба>.supabase.co/functions/v1').
-- Ол жол жоқ болса, хабар жіберілмейді, қалғаны жұмыс істей береді. Бот токені дерекқорда сақталмайды (Edge Functions → Secrets).
create extension if not exists pg_net with schema extensions;
create extension if not exists pg_cron;

create table public.app_settings (name text primary key, value text not null);
alter table public.app_settings enable row level security;
revoke all on public.app_settings from anon, authenticated;
grant all on public.app_settings to service_role;

create table public.tg_daily_log (day date primary key, sent int not null default 0, sent_at timestamptz not null default now());
create table public.tg_weekly_log (week date primary key, sent int not null default 0, sent_at timestamptz not null default now());
alter table public.tg_daily_log enable row level security;
alter table public.tg_weekly_log enable row level security;
revoke all on public.tg_daily_log, public.tg_weekly_log from anon, authenticated;
grant all on public.tg_daily_log, public.tg_weekly_log to service_role;

create or replace function public.call_bot(p_body jsonb) returns void language plpgsql security definer set search_path = '' as $$
declare u text := (select value from public.app_settings where name = 'functions_url');
begin
  if coalesce(u, '') = '' then return; end if;
  perform net.http_post(url := u || '/telegram', body := p_body, headers := '{"Content-Type":"application/json"}'::jsonb);
exception when others then raise warning 'call_bot: %', sqlerrm; -- хабар кетпесе де, өтінім не хат сақталуы керек
end $$;
revoke all on function public.call_bot(jsonb) from public, anon, authenticated;

create or replace function public.bot_event() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  perform public.call_bot(jsonb_build_object('type', tg_argv[0], 'id', new.id));
  return new;
end $$;
revoke all on function public.bot_event() from public, anon, authenticated;
create trigger messages_notify after insert on public.messages for each row execute function public.bot_event('msg');
create trigger requests_notify after insert on public.payment_requests for each row execute function public.bot_event('request');
create trigger requests_decided after update of status on public.payment_requests for each row
  when (old.status = 'pending' and new.status <> 'pending') execute function public.bot_event('decided');

-- Мұғалімнің чатын байланыстыру: бір реттік код (кабинет → Telegram)
create or replace function public.tg_link_code() returns text language plpgsql security definer set search_path = '' as $$
declare c text := substr(replace(gen_random_uuid()::text, '-', ''), 1, 20);
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  update public.profiles set tg_code = c where id = auth.uid();
  return c;
end $$;
create or replace function public.tg_unlink() returns void language sql security definer set search_path = '' as $$
  update public.profiles set tg_chat_id = null, tg_code = null where id = auth.uid()
$$;
revoke all on function public.tg_link_code(), public.tg_unlink() from public, anon;
grant execute on function public.tg_link_code(), public.tg_unlink() to authenticated;

-- Кесте (UTC): күн сайын 19:00 ертеңгі сабақ, 10:00 сынақтың соңғы күні; дүйсенбі 08:00 аптаның сабақтары (Қазақстан уақыты)
select cron.schedule('til-tomorrow', '0 14 * * *', $cron$select public.call_bot('{"type":"tomorrow"}'::jsonb)$cron$);
select cron.schedule('til-trial-end', '0 5 * * *', $cron$select public.call_bot('{"type":"trial_end"}'::jsonb)$cron$);
select cron.schedule('til-weekly', '0 3 * * 1', $cron$select public.call_bot('{"type":"weekly"}'::jsonb)$cron$);
