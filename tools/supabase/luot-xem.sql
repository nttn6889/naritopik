-- Đếm lượt truy cập naritopik.com + báo cáo ở /hoc/admin.html (tab Tổng quan).
-- Chạy MỘT lần: Supabase → project naritopik → SQL Editor → dán cả file → Run. Chạy lại cũng không mất dữ liệu.
-- Không lưu email, tên, IP: "khach" là mã ngẫu nhiên của từng trình duyệt.

create table if not exists public.luot_xem (
  id    uuid primary key,
  luc   timestamptz not null default now(),
  ngay  date not null default (now() at time zone 'Asia/Ho_Chi_Minh')::date,  -- ngày theo giờ Việt Nam
  khach text not null,
  trang text not null,
  ten   text,
  nguon text,
  may   text,
  giay  int  not null default 0
);
create index if not exists luot_xem_ngay  on public.luot_xem (ngay);
create index if not exists luot_xem_khach on public.luot_xem (khach, ngay);

-- Khóa bảng: không ai đọc / ghi thẳng, chỉ qua 2 hàm dưới
alter table public.luot_xem enable row level security;
revoke all on public.luot_xem from anon, authenticated;

-- Trang web gọi khi mở trang (giay = 0) và khi rời trang (cùng id, giay = số giây đã xem)
create or replace function public.ghi_luot_xem(p_id uuid, p_khach text, p_trang text, p_ten text, p_nguon text, p_may text, p_giay int)
returns void language plpgsql security definer set search_path = '' as $$
declare v_ngay date := (now() at time zone 'Asia/Ho_Chi_Minh')::date;
begin
  if p_id is null or p_khach !~ '^[a-z0-9-]{8,40}$' or p_trang !~ '^/' then return; end if;
  update public.luot_xem set giay = greatest(giay, least(coalesce(p_giay, 0), 14400)) where id = p_id and khach = p_khach;
  if found then return; end if;
  -- chặn một trình duyệt gửi quá nhiều
  if (select count(*) from public.luot_xem where khach = p_khach and ngay = v_ngay) >= 500 then return; end if;
  insert into public.luot_xem (id, ngay, khach, trang, ten, nguon, may, giay)
  values (p_id, v_ngay, p_khach, left(p_trang, 200), left(p_ten, 160), left(p_nguon, 80), left(p_may, 20),
          greatest(0, least(coalesce(p_giay, 0), 14400)))
  on conflict (id) do nothing;
end $$;

-- Báo cáo từ ngày … đến ngày …: chỉ quản trị viên xem được
create or replace function public.bao_cao_truy_cap(p_tu date, p_den date)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not exists (select 1 from public.profiles where id = (select auth.uid()) and is_admin) then
    raise exception 'Chỉ quản trị viên xem được báo cáo';
  end if;
  return (
    with x as (select *, split_part(split_part(trang, '?', 1), '/', 2) as phan
               from public.luot_xem where ngay between p_tu and p_den)
    select jsonb_build_object(
      'luot',  (select count(*) from x),
      'khach', (select count(distinct khach) from x),
      'moi',   (select count(*) from (select distinct khach from x) k
                where not exists (select 1 from public.luot_xem c where c.khach = k.khach and c.ngay < p_tu)),
      'giay',  (select coalesce(sum(giay), 0) from x),
      'dang',  (select count(distinct khach) from public.luot_xem where luc > now() - interval '5 minutes'),
      'bat_dau', (select min(ngay) from public.luot_xem),
      'phan',  (select coalesce(jsonb_agg(t order by t.khach desc, t.luot desc), '[]') from
                (select phan, count(*) luot, count(distinct khach) khach, sum(giay) giay from x group by phan) t),
      'trang', (select coalesce(jsonb_agg(t order by t.khach desc, t.luot desc), '[]') from
                (select trang, (array_agg(ten order by luc desc))[1] ten, count(*) luot, count(distinct khach) khach, sum(giay) giay
                 from x group by trang order by count(distinct khach) desc, count(*) desc limit 100) t),
      'nguon', (select coalesce(jsonb_agg(t order by t.khach desc, t.luot desc), '[]') from
                (select nguon, count(*) luot, count(distinct khach) khach from x where nguon <> 'noi-bo' group by nguon) t),
      'may',   (select coalesce(jsonb_agg(t order by t.khach desc), '[]') from
                (select may, count(distinct khach) khach from x group by may) t),
      'ngay',  (select coalesce(jsonb_agg(t order by t.ngay desc), '[]') from
                (select ngay, count(*) luot, count(distinct khach) khach, sum(giay) giay from x group by ngay) t)
    )
  );
end $$;

revoke all on function public.ghi_luot_xem(uuid, text, text, text, text, text, int) from public;
grant execute on function public.ghi_luot_xem(uuid, text, text, text, text, text, int) to anon, authenticated;
revoke all on function public.bao_cao_truy_cap(date, date) from public, anon;
grant execute on function public.bao_cao_truy_cap(date, date) to authenticated;
notify pgrst, 'reload schema';
