-- SABAQTAS Тіл: негізгі кестелер. Жаңа, бос Supabase жобасына қолданылады (физика сайтының дерекқорынан бөлек).
-- Курс = пән + сынып (til-5, adebiet-5). Жаңа сынып қосылса: courses-қа бір жол + web/src/app/lib/config.ts + api/_courses.js.

create or replace function public.kz_today() returns date language sql stable set search_path = '' as $$
  select (now() at time zone 'UTC' + interval '5 hours')::date
$$;

-- ── Курстар ──
create table public.courses (
  id text primary key check (id ~ '^(til|adebiet)-([5-9]|1[01])$'),
  title text not null,
  sort int not null default 0
);
insert into public.courses (id, title, sort) values ('til-5', 'Қазақ тілі, 5-сынып', 1), ('adebiet-5', 'Қазақ әдебиеті, 5-сынып', 2);

-- ── Мұғалімдер ──
create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  full_name text not null default '' check (char_length(full_name) <= 120),
  phone text not null default '' check (char_length(phone) <= 40),
  school text not null default '' check (char_length(school) <= 160),
  is_admin boolean not null default false,
  courses text[] not null default '{}' check (cardinality(courses) <= 30),
  classes_set boolean not null default false,
  days jsonb not null default '{}'::jsonb check (jsonb_typeof(days) = 'object' and pg_column_size(days) < 2000), -- {"til-5":[1,3,5]}
  tg_chat_id bigint unique,
  tg_code text unique,
  trial_reminded_at timestamptz,
  created_at timestamptz not null default now()
);

create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = '' as $$
  select coalesce((select p.is_admin from public.profiles p where p.id = auth.uid()), false)
$$;

-- ── Жазылым ──
create table public.subscriptions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  course text not null references public.courses(id),
  paid_until date not null,
  trial boolean not null default false,
  updated_at timestamptz not null default now(),
  unique (user_id, course)
);

create table public.payment_requests (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  courses text[] not null check (cardinality(courses) >= 1),
  plan text not null check (plan in ('month', 'year')),
  amount int not null check (amount >= 0),
  base_amount int, promo_code text, discount int not null default 0,
  status text not null default 'pending' check (status in ('pending', 'approved', 'rejected')),
  created_at timestamptz not null default now(),
  decided_at timestamptz,
  payer_chat bigint, receipt_at timestamptz,
  notified boolean not null default false, notified_decision boolean not null default false
);
create index payment_requests_user_idx on public.payment_requests (user_id);

-- ── Жүктеулер (шекті санау және есеп үшін, api/download.js) ──
create table public.downloads (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  course text not null references public.courses(id),
  n int not null check (n between 1 and 200),
  kind text not null check (kind in ('kmzh', 'pres', 'ws', 'sa')),
  ip text check (ip is null or char_length(ip) <= 64),
  created_at timestamptz not null default now()
);
create index downloads_user_created_idx on public.downloads (user_id, created_at desc);
create index downloads_ip_idx on public.downloads (ip) where ip is not null;

create table public.blocked_users (
  user_id uuid primary key references auth.users(id) on delete cascade,
  reason text check (reason is null or char_length(reason) <= 200),
  created_by uuid default auth.uid() references auth.users(id) on delete set null,
  created_at timestamptz not null default now()
);

-- ── Тегін кезең ──
create table public.free_periods (
  id uuid primary key default gen_random_uuid(),
  starts date not null default public.kz_today(),
  ends date not null check (ends >= starts),
  courses text[] not null check (cardinality(courses) >= 1),
  max_files int check (max_files is null or max_files between 0 and 1000),
  note text check (note is null or char_length(note) <= 200),
  active boolean not null default true,
  created_by uuid default auth.uid() references auth.users (id) on delete set null,
  created_at timestamptz not null default now()
);

-- ── Тақта қай сабақпен ашылды ──
create table public.board_opens (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  v text not null check (char_length(v) <= 12),
  n int not null check (n between 1 and 200),
  day date not null default public.kz_today(),
  primary key (user_id, day, v, n)
);

-- ── Құқықтар ──
do $$ declare t text; begin
  foreach t in array array['courses','profiles','subscriptions','payment_requests','downloads','blocked_users','free_periods','board_opens'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('revoke all on public.%I from anon, authenticated', t);
    execute format('grant all on public.%I to service_role', t);
  end loop;
end $$;
grant select on public.courses, public.free_periods to anon, authenticated;
grant select on public.profiles, public.subscriptions, public.payment_requests, public.downloads to authenticated;
grant insert on public.downloads, public.board_opens to authenticated;
grant insert, update, delete on public.free_periods to authenticated;
grant select, insert, delete on public.blocked_users to authenticated;
-- мұғалім өз профилінің тек осы бағандарын өзгерте алады (is_admin, tg_* емес)
grant update (full_name, phone, school, courses, classes_set, days) on public.profiles to authenticated;

create policy courses_read on public.courses for select using (true);
create policy profiles_read on public.profiles for select to authenticated using (id = (select auth.uid()) or (select public.is_admin()));
create policy profiles_update on public.profiles for update to authenticated using (id = (select auth.uid())) with check (id = (select auth.uid()));
create policy subs_read on public.subscriptions for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy requests_read on public.payment_requests for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy downloads_read on public.downloads for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy downloads_insert on public.downloads for insert to authenticated with check (user_id = (select auth.uid()));
create policy blocked_own on public.blocked_users for select to authenticated using (user_id = (select auth.uid()));
create policy blocked_admin on public.blocked_users for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy free_read_anon on public.free_periods for select to anon using (active);
create policy free_read on public.free_periods for select to authenticated using (active or (select public.is_admin()));
create policy free_admin on public.free_periods for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy board_opens_insert on public.board_opens for insert to authenticated with check (user_id = (select auth.uid()) and day = public.kz_today());

-- ── Тіркелу: профиль және барлық курсқа 3 күндік сынақ ──
create or replace function public.handle_new_user() returns trigger language plpgsql security definer set search_path = '' as $$
declare m jsonb := coalesce(new.raw_user_meta_data, '{}'::jsonb);
begin
  insert into public.profiles (id, email, full_name, phone, school)
  values (new.id, new.email, left(coalesce(m->>'full_name', m->>'name', ''), 120), left(coalesce(m->>'phone', ''), 40), left(coalesce(m->>'school', ''), 160));
  insert into public.subscriptions (user_id, course, paid_until, trial) select new.id, c.id, public.kz_today() + 3, true from public.courses c;
  return new;
end $$;
revoke all on function public.handle_new_user() from public, anon, authenticated;
create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();

revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated, service_role;
