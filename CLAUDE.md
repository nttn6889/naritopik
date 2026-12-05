# naritopik.com — trang công khai để Google tìm thấy (tầng miễn phí) + sau này VIP

Repo này chạy GitHub Pages ở tên miền `naritopik.com` (file `CNAME`). Học liệu nội bộ cho lớp ở repo `nttn6889/narikoreanbox` (hoc.naritopik.com).

## 3 tầng (cô chốt 26/10/2026)
- **Tầng 1 · Biết (miễn phí, trên site này):** kiến thức tóm tắt: bảng ngữ pháp câu 1–4, dấu hiệu từng dạng câu (bản tóm tắt), cấu trúc đề, giải đề thật 83/91/96/102 (đáp án + giải ngắn), danh sách từ vựng.
- **Tầng 2 · Luyện (VIP tự học, chưa làm — cần đăng nhập + thanh toán):** đề có chấm + giải thích từng lựa chọn sai, luyện theo dạng, lộ trình từ vựng, viết 51–54 so bài mẫu.
  Giá: 1 tháng 99.000đ · 3 tháng 199.000đ (khai trương 149.000đ cho 100 bạn đầu) · 6 tháng 299.000đ. Không bán gói ngày/tuần.
- **Tầng 3 · Sửa (học với cô):** giáo án / bản trình chiếu của cô **không bao giờ** đưa lên tầng 1–2; cô chấm 53/54, lộ trình riêng, app. Học viên lớp được dùng VIP miễn phí;
  đã mua VIP thì tiền VIP trừ vào học phí. Chấm viết lẻ cho người ngoài: không bán (giữ làm quyền lợi của lớp).
  Tầng 3 có 2 gói (cô chốt 2/11): **Cố vấn đồng hành 699.000đ/tháng** (kiểm tra đầu vào, lộ trình riêng, bài app, chấm chữa 2 bài viết/tuần, gọi 2 lần/tháng, hỏi đáp Zalo; chuyển lên lớp trừ 200.000đ tháng đầu)
  và **Lớp học với cô** (trang ghi “Theo khóa”, không ghi giá lớp; học phí lớp chỉ báo qua tin nhắn: lớp 1:1 ôn TOPIK 2.500.000đ/tháng, tuần 3 buổi; có bạn được báo 2.000.000đ/tháng. Học sinh tự ôn tới cấp 4 rồi vào lớp 2 tháng cuối thì tư vấn cố vấn 699k, không giảm giá).
- Không đưa nội dung chép từ sách (Seoul, Cool/Quick TOPIK, 합격 레시피, 박이정, EBS) lên site này.

## Cấu trúc
- Site tĩnh sinh bằng `python3 tools/build.py` → ghi `index.html` các thư mục + `sitemap.xml`, `robots.txt`. **Không sửa tay file sinh ra.**
  **Sitemap tự cập nhật** (cô 29/11): `.github/workflows/build.yml` chạy build mỗi lần đẩy `main`. Trang không do build sinh được tự quét (bỏ trang `noindex` / chuyển hướng) — không còn danh sách `STATIC`. `lastmod` và dòng “Cập nhật” của bài = ngày nội dung đổi lần cuối (so mã băm trong `data/sitemap-ngay.json`), không phải ngày build. Không cần bấm “Yêu cầu lập chỉ mục” cho từng bài.
- Bài viết tay: `noi-dung/*.html`, dòng đầu là chú thích JSON (`path`, `title` ≤ ~65 ký tự, `desc` ≤ ~160, `type: page|article`, `crumb`, `lead`, `h1`, `nav`, `related`, `ld`).
  Bài (`article`) tự có mục lục (≥ 3 `<h2>`), khung “Biết rồi, giờ luyện” (`UPSELL`), JSON-LD Article + Breadcrumb.
- Ngữ pháp: `python3 tools/lay_du_lieu.py ../narikoreanbox` → `data/ngu-phap.json` (nhóm V01_*/V03_* của kho từ + nghĩa câu ví dụ `EXV` + nhãn nhóm `GN` từ `ngu-phap-luyen/`),
  rồi build: trang `/ngu-phap-topik/cau-1-2|cau-3-4/` + mỗi nhóm một trang.
- `assets/site.css` giao diện chung (tím `#53468F`, vàng `#D4A843`, font Be Vietnam Pro). Logo trong `assets/`.
  **Đầu trang (cô 2/12: trang công khai → to, ấn tượng):** biểu tượng + chữ “Nari TOPIK” + slogan (`LOGO` trong `build.py`), menu chữ 16.5px đậm, mục đang xem có gạch vàng, nút “Học thử với cô” nổi; dải màu tím–vàng–đỏ trên cùng; logo ngang chính thức `nari-topik-ngang.svg` cao 92px (điện thoại 62px) như trang học liệu, slogan luôn hiện, không thu gọn khi cuộn (cô 2/12); link CSS có `?v=` (đổi CSS thì tăng số trong `CSS`); ≤1180px menu gập vào ☰. `ma_cu()` giữ ngày cập nhật cũ khi chỉ đổi đầu trang (đổi `LOGO` thì thêm bản trước vào danh sách trong `ma_cu`).
- `hoc-cung-co/`, `thi-thu/` = trang chuyển hướng sang hoc.naritopik.com (link quảng cáo cũ) — giữ nguyên.
- **`ve-co/` = trang Về cô thật, công khai** (cô chốt 29/11: trước đây bắt đăng nhập bên lop; nay bản chính ở đây, `lop`/`giaoan` mọi link Về cô trỏ về `https://naritopik.com/ve-co/`, `ve-co/` bên đó chỉ còn trang chuyển hướng). Menu trên cùng có “Học Hán Hàn” (`/hoc-han-han/`) và “Về cô”.
- `/bang-gia/hoc-theo-tiet/` (`noi-dung/11-hoc-theo-tiet.html`, cô yêu cầu 4/11): hướng dẫn công khai cho học sinh mới khi tư vấn — học theo **tiết** (1 tiết = 1 set Zoom 40′, buổi 2 tiết,
  tháng 24 tiết), quy định bù tiết (cô nghỉ / báo trước 24 giờ → bù đủ; không báo → tối đa 2 tiết/tháng; 1:1 và nhóm như nhau), các bước từ tư vấn đến học, ô tính số tiết đến ngày thi.
  CSS + biến màu bọc trong `.htt` (không đụng `site.css`). Link ở thẻ “Lớp học với cô” + câu hỏi thường gặp của Bảng giá, Tầng 3 trang chủ, chân trang. Ảnh + tin nhắn tư vấn ở kho `nari-lop` `quang-cao/hoc-theo-set/`.
- Thêm bài: tạo `noi-dung/NN-ten.html`, thêm thẻ vào trang hub (`19-viet-hub`, `29-de-thi-hub`, trang chủ), build, kiểm tra Playwright (khung 390px, không cuộn ngang), commit.
- **Lịch thi `/lich-thi-topik/`** (cô 29/11): `tools/lich_thi.py` lấy bảng 시험일정 của topik.go.kr → `data/lich-thi.json` → `build_lich_thi()` trong `build.py` sinh trang tĩnh (bảng PBT / IBT / Nói, câu hỏi thường gặp, JSON-LD Article + Breadcrumb + FAQPage; trạng thái “đang mở đăng ký” tính lại bằng JS trên máy người xem). Menu “Lịch thi”, thẻ ở trang chủ + Đề thi, chân trang. `.github/workflows/lich-thi.yml` chạy mỗi ngày: lịch đổi thì build + đẩy `main`. Bản chép script ở kho `nari-giaoan` (`tools/lich_thi.py`, trang `lich-thi/` của cô) — sửa script thì sửa cả hai.
  **Lịch tại Việt Nam** (cô 29/11): `tools/lich_thi_vn.py` đọc API IIG Việt Nam `online.iigvietnam.com/api/content/topik-schedule` → `data/lich-thi-vn.json` (giờ thi `gio_thi` chép tay, script giữ nguyên); cùng workflow mỗi ngày. **Giữ lịch cũ** (cô 29/11): cả hai script không xóa kỳ đã có, kỳ mới ghi ngày phát hiện `them`.
  **Ô “📢 Tin mới · Lịch đăng ký”** (`tin_moi()` trong `build.py`): các kỳ đang / sắp mở đăng ký (Việt Nam trước), nhãn MỚI 14 ngày, đếm ngày bằng JS, kỳ Hàn chưa có ở IIG ghi “IIG chưa công bố”; đầu trang lịch thi (cô 29/11: bỏ dải ở trang chủ, chỉ để nổi bật ở trang lịch thi).

## Hán Hàn (cô chốt 28/11 — app miễn phí làm phễu)
- `han-han/` = app Nari Hán Hàn (cài màn hình chính, không đăng nhập), `hoc-han-han/` = trang hướng dẫn cài app. **Bản chính ở kho `nari-giaoan`** (`han-han/`, `duyet/cai-app-han-han/`): sửa ở đó rồi chạy `bash tools/han_han/chep_naritopik.sh <kho naritopik>`; không sửa tay ở đây. Lời mời + chân trang trong app: `han-han/moi.js`. Ba trang này nằm trong `STATIC` của `tools/build.py` để vào sitemap; trang chủ có thẻ “App từ vựng Hán Hàn”, chân trang có link.
- **Bài SEO `/tu-vung-han-han-topik/`** (cô 29/11, để Google tìm “từ vựng Hán Hàn trong đề thi TOPIK”): sinh bằng `tools/han_han_bai.py` (build tự gọi) từ `han-han/data.js` → `noi-dung/40-tu-vung-han-han.html` (file sinh, sửa lời văn trong script). Số liệu, bảng 100 gốc, 30 từ tự tính lại khi chép `data.js` mới; mục “Bẫy” + câu hỏi thường gặp viết tay trong script. Link từ thẻ trang chủ + trang cài app (sửa ở bản chính giaoan `duyet/cai-app-han-han/`). Mỗi bài Hán Hàn một trang riêng (`han-han/bai-02/`… — 29/11 đã có Bài 2): soạn ở kho giaoan (`tools/han_han/baiNN.py` + `gen_bai.py`), `chep_naritopik.sh` tự chép mọi `bai-*` kèm tiêu đề / mô tả; sitemap tự nhận. Thêm bài mới thì thêm thẻ vào `related` trong `tools/han_han_bai.py`.

## /hoc/ — học có đăng nhập + thu phí (dựng 5/12/2026)
- Cô chốt 5/12: đặt chung tên miền tại `naritopik.com/hoc/` (không dùng kho riêng / tên miền phụ). Thư mục `hoc/` viết tay, build không sinh — sửa trực tiếp.
- Trang: `index.html` (khóa học), `course.html?id=`, `lesson.html?id=` (từ vựng + flashcard + ngữ pháp + bài tập, đọc nội dung JSON), `account.html`, `admin.html` (quản trị: đơn, học viên, cấp quyền tay, giao dịch SePay, khóa & bài). `course/lesson/account/admin` để `noindex`.
- Cấu hình ở `hoc/config.js` (khóa publishable Supabase — công khai được; VietinBank 101872781770). Không bao giờ để service_role / secret key trong kho này (kho công khai).
- Supabase project `naritopik` (ref `gkkzygwaarwsulvewjiu`, org Han Ngu Nari, đăng nhập dashboard bằng GitHub). Bảng: profiles, courses, lessons, lesson_contents (RLS: bài trả phí chỉ trả về khi có quyền), enrollments, orders, payment_logs. Hàm: create_order (giá lấy từ server, mã CK `NARIxxxxxx`), grant_course, admin_grant, admin_mark_paid.
- Đăng nhập Google: Google Cloud project `naritopik` (ferrous-byway-516809-f1), OAuth client web. Quản trị viên: nttn6889@gmail.com (`profiles.is_admin`).
- SePay: webhook "Nari TOPIK - mo khoa khoa hoc" → Edge Function `sepay-webhook` (Verify JWT tắt, xác thực header `Apikey` = secret `SEPAY_API_KEY`). Mã nguồn hàm + schema SQL lưu ngoài kho (chưa đưa vào đây).
- **Gói Nari Luyện (cô chốt 5/12, đã chạy thật):** `courses.kind` = `plan` (vip-1m 99k/30 ngày, vip-3m 149k gạch 199k/90 ngày, vip-6m 299k/180 ngày; `thu-2k` gói thử 2.000đ đã ẩn) · `access` (`vip`) · `course` (4 phần Luyện: luyen-doc, thi-thu, tu-vung, viet-51-54; price>0 = cần VIP, 0 = miễn phí). Mua gói → `grant_course` cấp quyền `vip` (cộng dồn hạn). Học viên lớp: Quản trị → Cấp quyền tay → "Nari Luyện (VIP)". Chỉ bán được `kind = plan`.
- Trang mua: `hoc/mua.html` (`?goi=vip-3m` mở thẳng hộp thanh toán). **Đồng bộ với `/bang-gia/`** (`noi-dung/10-bang-gia.html`): danh sách quyền lợi cột Tầng 2 = mảng `FEATURES` trong `mua.html`, giá ở bảng = giá trong Supabase — sửa thì sửa cả hai. Bảng giá ghi "Đang mở dần" vì 4 phần Luyện chưa có bài.
- **VietinBank + SePay:** nội dung CK bắt buộc bắt đầu bằng `SEVQR` (`BANK.PREFIX` trong `config.js`), thiếu là SePay không nhận. Đã thử thật 5/12: tự mở khóa OK.
- Đổi JS/CSS trong `hoc/` thì tăng `?v=` (style.css, app.js, config.js) — GitHub Pages cache lâu.
- **Bước 1 giao diện (cô 5/12):** đầu trang toàn site (`build.py`: `CTA` = nút “★ Nari Luyện” → /hoc/, `ACC` = nút Đăng nhập đọc phiên Supabase trong localStorage, đã đăng nhập thì hiện tên + “Học tiếp” → /hoc/hom-nay.html; `HEAD_CSS` CSS riêng; `ma_cu` bỏ 3 phần này khi so mã băm nên đổi đầu trang không làm đổi ngày cập nhật). Bỏ nút “Học thử với cô” trên menu (Zalo vẫn ở nút nổi). Trang chủ có khu `#nari-luyen` (4 phần + bảng Miễn phí/Nari Luyện). `/hoc/?login=1` tự mở đăng nhập rồi về `hom-nay.html` (trang “Hôm nay học gì”: đếm ngày đến kỳ PBT gần nhất từ `data/lich-thi-vn.json`, bài tiếp theo, tiến độ từng phần). Tiến độ lưu ở bảng `lesson_progress` (RLS: mỗi người tự xem/ghi của mình); làm hết bài tập thì tự lưu điểm, bài không có bài tập thì nút “Đánh dấu đã học xong”.
- Chưa làm: đưa bài vào 4 phần Luyện (lessons + lesson_contents); trang tĩnh cho bài học thử để Google đọc được.

## Việc tiếp theo
- Search Console: đã xác minh (thuộc tính miền) + sitemap gửi 28/11 (đọc OK). 5/12: 24 trang đã lập chỉ mục, 48 trang "Đã phát hiện – chưa lập chỉ mục" (site mới, cần thời gian + liên kết ngoài). Đã yêu cầu lập chỉ mục /hoc/ và /bang-gia/.
- Bài mới: câu 53, 54, giải đề thật, dấu hiệu từng dạng câu đọc (bản tóm tắt).
- Giai đoạn 2 (VIP): kho riêng tư + Cloudflare Pages + Supabase (tài khoản: miễn phí / VIP / lớp) + SePay (VietQR, webhook kích hoạt).
