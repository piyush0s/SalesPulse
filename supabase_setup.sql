create table if not exists public.analysis_history (
    user_id uuid not null references auth.users(id) on delete cascade,
    session_id text not null,
    timestamp text not null,
    dataset_name text not null,
    total_rows integer not null,
    date_range text not null,
    num_products integer not null,
    num_areas integer not null,
    total_revenue numeric not null,
    total_units integer not null,
    best_season text not null,
    top_area text not null,
    insights_count integer not null,
    high_priority_count integer not null,
    filter_used text not null,
    insights_text text not null,
    primary key (user_id, session_id)
);

alter table public.analysis_history enable row level security;
drop policy if exists "Users manage their own analysis history"
    on public.analysis_history;
create policy "Users manage their own analysis history"
    on public.analysis_history
    for all
    to authenticated
    using (auth.uid() = user_id)
    with check (auth.uid() = user_id);
revoke all on public.analysis_history from anon;
grant select, insert, update, delete on public.analysis_history to authenticated;

create table if not exists public.user_preferences (
    user_id uuid primary key references auth.users(id) on delete cascade,
    analysis_scope text not null default 'All Data',
    dataset_name text,
    date_start text,
    date_end text
);

alter table public.user_preferences enable row level security;
drop policy if exists "Users manage their own preferences"
    on public.user_preferences;
create policy "Users manage their own preferences"
    on public.user_preferences
    for all
    to authenticated
    using (auth.uid() = user_id)
    with check (auth.uid() = user_id);
revoke all on public.user_preferences from anon;
grant select, insert, update, delete on public.user_preferences to authenticated;

insert into storage.buckets (id, name, public)
values ('salespulse-datasets', 'salespulse-datasets', false)
on conflict (id) do update set public = false;

drop policy if exists "Users manage their own dataset files"
    on storage.objects;
create policy "Users manage their own dataset files"
    on storage.objects
    for all
    to authenticated
    using (
        bucket_id = 'salespulse-datasets'
        and (storage.foldername(name))[1] = auth.uid()::text
    )
    with check (
        bucket_id = 'salespulse-datasets'
        and (storage.foldername(name))[1] = auth.uid()::text
    );
