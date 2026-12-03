-- Bonos de la presentación de tesis de Gabi: el regalo de la sala (200) y tres minijuegos (100 cada uno).
-- Se cobran una sola vez, solo para la cuenta de Gabi y hasta el domingo 6 de diciembre de 2026 (hora de Bogotá).

create table public.special_claims (
  user_id uuid not null references public.profiles (id) on delete cascade,
  kind text not null,
  claimed_at timestamptz not null default now(),
  primary key (user_id, kind)
);

alter table public.special_claims enable row level security;

create policy "ver mis bonos" on public.special_claims
  for select to authenticated using (user_id = auth.uid());

create function public.claim_special(bonus text, score integer default 0) returns integer
language plpgsql security definer set search_path = public as $$
declare
  today date := public.bogota_today();
  reward integer;
  needed integer := 0;
  inserted integer;
begin
  if not exists (select 1 from public.profiles where id = auth.uid() and lower(display_name) = 'gabi') then
    return 0;
  end if;

  if today < date '2026-12-03' or today > date '2026-12-06' then
    return 0;
  end if;

  if bonus = 'gift' then
    reward := 200;
  elsif bonus = 'diplomas' then
    reward := 100; needed := 20;
  elsif bonus = 'nervios' then
    reward := 100; needed := 12;
  elsif bonus = 'huesos' then
    reward := 100; needed := 4;
  else
    raise exception 'Bono desconocido: %', bonus;
  end if;

  if score < needed then
    return 0;
  end if;

  insert into public.special_claims (user_id, kind) values (auth.uid(), bonus)
  on conflict do nothing;
  get diagnostics inserted = row_count;
  if inserted = 0 then
    return 0;
  end if;

  update public.profiles set coins = coins + reward where id = auth.uid();
  return reward;
end;
$$;

create function public.special_status() returns text[]
language sql stable security definer set search_path = public as $$
  select coalesce(array_agg(kind), '{}') from public.special_claims where user_id = auth.uid()
$$;

revoke all on function public.claim_special(text, integer) from public, anon;
revoke all on function public.special_status() from public, anon;
grant execute on function public.claim_special(text, integer) to authenticated;
grant execute on function public.special_status() to authenticated;
