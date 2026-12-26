-- Бағалар мен промокодтар — әкімші панельден (/admin → «Бағалар»). Бастапқы баға қойылмаған: әкімші өзі жазады.
-- prices: мерзім × курс; course = 'all' — барлық курс бірге. Соманы әрдайым дерекқор есептейді, браузер тек көрсетеді.
create table public.prices (
  plan text not null check (plan in ('month', 'year')),
  course text not null check (course = 'all' or course ~ '^(til|adebiet)-([5-9]|1[01])$'),
  price int check (price >= 0),
  sale_price int check (sale_price >= 0),
  sale_until date,
  updated_at timestamptz not null default now(),
  primary key (plan, course)
);
alter table public.prices enable row level security;
revoke all on public.prices from anon, authenticated;
grant select on public.prices to anon, authenticated;
grant insert, update, delete on public.prices to authenticated;
grant all on public.prices to service_role;
create policy prices_read on public.prices for select using (true);
create policy prices_admin on public.prices for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

create table public.promo_codes (
  code text primary key check (code = upper(code) and code ~ '^[A-Z0-9А-ЯӘҒҚҢӨҰҮҺІ_-]{3,32}$'),
  kind text not null check (kind in ('pct', 'sum')),
  value int not null check (value > 0 and (kind <> 'pct' or value <= 100)),
  plan text check (plan in ('month', 'year')),
  max_uses int check (max_uses > 0),
  used int not null default 0,
  valid_until date,
  active boolean not null default true,
  note text,
  created_at timestamptz not null default now()
);
alter table public.promo_codes enable row level security;
create policy promo_admin on public.promo_codes for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));


-- бір бағаның нақты мәні (жеңілдік мерзімін ескеріп)
create or replace function public.price_now(p_plan text, p_course text)
returns int language sql stable set search_path to 'public' as $$
  select case when sale_price is not null and (sale_until is null or sale_until >= kz_today()) then sale_price else price end
  from prices where plan = p_plan and course = p_course
$$;

-- таңдалған курстардың бағасы. Бірінің бағасы қойылмаса, null: ондай өтінім қабылданбайды
create or replace function public.plan_price(p_plan text, p_courses text[])
returns int language plpgsql stable set search_path to 'public' as $$
declare b int;
begin
  if not exists (select 1 from courses where id <> all (p_courses)) then
    b := price_now(p_plan, 'all');
    if b is not null then return b; end if;
  end if;
  if exists (select 1 from (select distinct unnest(p_courses) c) x where price_now(p_plan, c) is null) then return null; end if;
  return (select sum(price_now(p_plan, c))::int from (select distinct unnest(p_courses) c) x);
end $$;

create or replace function public.check_courses(p_courses text[]) returns text[]
language plpgsql stable set search_path to 'public' as $$
declare cs text[] := (select array_agg(distinct c order by c) from unnest(p_courses) c);
begin
  if cs is null then raise exception 'Кемінде бір пәнді таңдаңыз'; end if;
  if exists (select 1 from unnest(cs) c where c is null or c not in (select id from courses)) then raise exception 'Мұндай пән жоқ'; end if;
  return cs;
end $$;

-- промокодтың жеңілдігі: (discount, err) — err бос болса, код жарамды
create or replace function public.promo_discount(p_code text, p_plan text, p_base int, out discount int, out err text)
language plpgsql stable security definer set search_path to 'public' as $$
declare c promo_codes;
begin
  discount := 0; err := null;
  select * into c from promo_codes where code = upper(trim(p_code));
  if c.code is null or not c.active then err := 'Мұндай промокод жоқ.'; return; end if;
  if c.valid_until is not null and c.valid_until < kz_today() then err := 'Промокодтың мерзімі өтіп кеткен.'; return; end if;
  if c.max_uses is not null and c.used >= c.max_uses then err := 'Промокод таусылды.'; return; end if;
  if c.plan is not null and c.plan <> p_plan then
    err := 'Бұл промокод тек ' || case when c.plan = 'month' then '1 айлық' else '1 жылдық' end || ' жазылымға жарайды.'; return;
  end if;
  discount := least(p_base, case when c.kind = 'pct' then round(p_base * c.value / 100.0)::int else c.value end);
end $$;
revoke all on function public.promo_discount(text, text, int) from public, anon;

-- сатып алушыға соманы көрсету (промокодпен)
create or replace function public.quote_subscription(p_courses text[], p_plan text, p_promo text default null)
returns json language plpgsql stable security definer set search_path to 'public' as $$
declare base int; d int := 0; e text;
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  if p_plan not in ('month', 'year') then raise exception 'bad plan'; end if;
  base := plan_price(p_plan, check_courses(p_courses));
  if base is null then return json_build_object('base', 0, 'discount', 0, 'amount', 0, 'error', 'Бағасы әлі қойылмаған.'); end if;
  if coalesce(trim(p_promo), '') <> '' then select x.discount, x.err into d, e from promo_discount(p_promo, p_plan, base) x; end if;
  return json_build_object('base', base, 'discount', coalesce(d, 0), 'amount', base - coalesce(d, 0), 'error', e);
end $$;

create or replace function public.request_subscription(p_courses text[], p_plan text, p_promo text default null)
returns uuid language plpgsql security definer set search_path to 'public' as $$
declare rid uuid; cs text[]; base int; d int := 0; e text; pc text;
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  if p_plan not in ('month', 'year') then raise exception 'bad plan'; end if;
  cs := check_courses(p_courses);
  if (select count(*) from payment_requests where user_id = auth.uid() and status = 'pending') >= 5 then raise exception 'Қаралмаған өтінімдеріңіз көп. Алдымен солардың жауабын күтіңіз.'; end if;
  base := plan_price(p_plan, cs);
  if base is null then raise exception 'Бағасы әлі қойылмаған'; end if;
  if coalesce(trim(p_promo), '') <> '' then
    select x.discount, x.err into d, e from promo_discount(p_promo, p_plan, base) x;
    if e is not null then raise exception '%', e; end if;
    pc := upper(trim(p_promo));
  end if;
  insert into payment_requests (user_id, courses, plan, amount, base_amount, promo_code, discount)
  values (auth.uid(), cs, p_plan, base - d, base, pc, d)
  returning id into rid;
  return rid;
end $$;

-- төлем расталғанда промокодтың қолданылу санын арттыру
create or replace function public.decide_request(p_id uuid, p_approve boolean)
returns void language plpgsql security definer set search_path to 'public' as $$
declare r payment_requests; g text; base date; s subscriptions;
begin
  -- admins from the website, or the Telegram bot (service role) after checking the admin's chat
  if not (is_admin() or coalesce(auth.role(), '') = 'service_role') then raise exception 'forbidden'; end if;
  select * into r from payment_requests where id = p_id for update;
  if r.id is null or r.status <> 'pending' then raise exception 'request not pending'; end if;
  update payment_requests set status = case when p_approve then 'approved' else 'rejected' end, decided_at = now() where id = p_id;
  if p_approve then
    foreach g in array r.courses loop
      select * into s from subscriptions where user_id = r.user_id and course = g;
      base := case when s.id is null or s.trial or s.paid_until < kz_today() then kz_today() else s.paid_until end;
      insert into subscriptions (user_id, course, paid_until, trial)
      values (r.user_id, g, base + case when r.plan = 'month' then interval '1 month' else interval '1 year' end, false)
      on conflict (user_id, course) do update set paid_until = excluded.paid_until, trial = false, updated_at = now();
    end loop;
    if r.promo_code is not null then update promo_codes set used = used + 1 where code = r.promo_code; end if;
  end if;
end $$;

revoke all on public.promo_codes from anon;
grant select, insert, update, delete on public.promo_codes to authenticated;
grant all on public.promo_codes to service_role;
revoke all on function public.quote_subscription(text[], text, text), public.request_subscription(text[], text, text), public.decide_request(uuid, boolean) from public, anon;
grant execute on function public.quote_subscription(text[], text, text), public.request_subscription(text[], text, text) to authenticated;
grant execute on function public.decide_request(uuid, boolean) to authenticated, service_role;

-- Әкімші жазылымды өтінімсіз береді, ұзартады және алып тастайды (/admin → «Мұғалімдер» → «Жазылым»).
-- Екі функция да тек әкімшіге (is_admin()) рұқсат етеді; subscriptions кестесіне тікелей жазу құқығы керек емес.

-- Жазылым беру/ұзарту: таңдалған пәндерге p_until күніне дейін ақылы жазылым (сынақ белгісі алынады).
create or replace function public.admin_grant_subscription(p_user uuid, p_courses text[], p_until date)
returns int language plpgsql security definer set search_path to 'public' as $$
declare g text; n int := 0;
begin
  if not is_admin() then raise exception 'Тек әкімшіге рұқсат етілген'; end if;
  if p_user is null or p_until is null then raise exception 'Мұғалім мен мерзімді көрсетіңіз'; end if;
  if p_until < kz_today() then raise exception 'Мерзім бүгіннен ерте болмауы керек'; end if;
    foreach g in array check_courses(p_courses) loop
    update subscriptions set paid_until = p_until, trial = false, updated_at = now() where user_id = p_user and course = g;
    if not found then
      insert into subscriptions (user_id, course, paid_until, trial) values (p_user, g, p_until, false);
    end if;
    n := n + 1;
  end loop;
  return n;
end $$;

-- Жазылымды алып тастау: таңдалған пәндердің (null — барлығының) мерзімін кешеге қояды.
-- Жазба өшірілмейді: әкімші тізімінде «мерзімі өткен» болып көрінеді, тарих сақталады.
create or replace function public.admin_revoke_subscription(p_user uuid, p_courses text[] default null)
returns int language plpgsql security definer set search_path to 'public' as $$
declare n int;
begin
  if not is_admin() then raise exception 'Тек әкімшіге рұқсат етілген'; end if;
  update subscriptions set paid_until = kz_today() - 1, updated_at = now()
   where user_id = p_user and paid_until >= kz_today() and (p_courses is null or course = any (p_courses));
  get diagnostics n = row_count;
  return n;
end $$;

revoke all on function public.admin_grant_subscription(uuid, text[], date) from public, anon;
revoke all on function public.admin_revoke_subscription(uuid, text[]) from public, anon;
grant execute on function public.admin_grant_subscription(uuid, text[], date) to authenticated;
grant execute on function public.admin_revoke_subscription(uuid, text[]) to authenticated;

-- Әкімшіге: мұғалімдер қайта келіп жүр ме (жүктеу немесе тақта ашу бойынша)
create or replace function public.admin_usage(p_days integer default 7) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare r jsonb; d0 date := public.kz_today() - greatest(1, least(coalesce(p_days, 7), 90)) + 1;
begin
  if not public.is_admin() then raise exception 'forbidden'; end if;
  with t as (select id, days, tg_chat_id from public.profiles where not is_admin),
  a as (
    select user_id, (created_at at time zone 'Asia/Almaty')::date as d from public.downloads
    union select user_id, day from public.board_opens
  ),
  u as (select a.user_id, count(*) filter (where a.d >= d0) as cur, min(a.d) as first from a join t on t.id = a.user_id group by 1)
  select jsonb_build_object(
    'active', (select count(*) from u where cur > 0),
    'returned', (select count(*) from u where cur > 0 and (first < d0 or cur > 1)),
    'board', (select count(distinct b.user_id) from public.board_opens b join t on t.id = b.user_id where b.day >= d0),
    'days_set', (select count(*) from t where days <> '{}'::jsonb),
    'telegram', (select count(*) from t where tg_chat_id is not null)
  ) into r;
  return r;
end $$;
revoke all on function public.admin_usage(integer) from public, anon;
grant execute on function public.admin_usage(integer) to authenticated;

