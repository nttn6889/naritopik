# naritopik.com — trang công khai để Google tìm thấy (tầng miễn phí) + sau này VIP

Repo này chạy GitHub Pages ở tên miền `naritopik.com` (file `CNAME`). Học liệu nội bộ cho lớp ở repo `nttn6889/narikoreanbox` (hoc.naritopik.com).

## 3 tầng (cô chốt 26/10/2026)
- **Tầng 1 · Biết (miễn phí, trên site này):** kiến thức tóm tắt: bảng ngữ pháp câu 1–4, dấu hiệu từng dạng câu (bản tóm tắt), cấu trúc đề, giải đề thật 83/91/96/102 (đáp án + giải ngắn), danh sách từ vựng.
- **Tầng 2 · Luyện (VIP tự học, chưa làm — cần đăng nhập + thanh toán):** đề có chấm + giải thích từng lựa chọn sai, luyện theo dạng, lộ trình từ vựng, viết 51–54 so bài mẫu.
  **Tên gói (cô chốt 27/12): Nari Open (miễn phí) · Nari VIP (tự luyện, tên cũ “Nari Luyện”) · Nari One (học cùng cô).**
  28/12: trang `/bang-gia/` gọi là **“Gói học”** (không ghi “Bảng giá”), bỏ hết câu hỏi thường gặp; **Nari One chỉ là cố vấn đồng hành**, lớp 1:1 / nhóm / khóa ngắn là các khóa riêng ở khu `#khoa-online` cùng trang (ảnh bìa `assets/khoa/`).
  Giá Nari VIP (cô chốt 27/12): **chỉ gói 1 tháng**, khuyến mãi 33.000đ (gạch 99.000đ); đã bỏ gói 3 và 6 tháng. Giá thật ở Supabase `courses.vip-1m`; `mua.html` có `GIA` = 33000, lệch thì không mở QR → đổi giá phải sửa cả hai.
- **Tầng 3 · Sửa (học với cô):** giáo án / bản trình chiếu của cô **không bao giờ** đưa lên tầng 1–2; cô chấm 53/54, lộ trình riêng, app. Học viên lớp được dùng VIP miễn phí;
  đã mua VIP thì tiền VIP trừ vào học phí. Chấm viết lẻ cho người ngoài: không bán (giữ làm quyền lợi của lớp).
  Tầng 3 có 2 gói (cô chốt 2/11): **Cố vấn đồng hành (Nari One) 199.000đ/tháng**, gạch 499.000đ (cô chốt 28/12) (kiểm tra đầu vào, lộ trình riêng, bài app, chấm chữa 2 bài viết/tuần, gọi 2 lần/tháng, hỏi đáp Zalo; đã bỏ ưu đãi trừ 200.000đ khi lên lớp)
  và **Lớp học với cô** (trang ghi “Theo khóa”, không ghi giá lớp; học phí lớp chỉ báo qua tin nhắn: lớp 1:1 ôn TOPIK 2.500.000đ/tháng, tuần 3 buổi; có bạn được báo 2.000.000đ/tháng. Học sinh tự ôn tới cấp 4 rồi vào lớp 2 tháng cuối thì tư vấn cố vấn 199k, không giảm giá).
- Không đưa nội dung chép từ sách (Seoul, Cool/Quick TOPIK, 합격 레시피, 박이정, EBS) lên site này.

## Cấu trúc
- Site tĩnh sinh bằng `python3 tools/build.py` → ghi `index.html` các thư mục + `sitemap.xml`, `robots.txt`. **Không sửa tay file sinh ra.**
  **Sitemap tự cập nhật** (cô 29/11): `.github/workflows/build.yml` chạy build mỗi lần đẩy `main`. Trang không do build sinh được tự quét (bỏ trang `noindex` / chuyển hướng) — không còn danh sách `STATIC`. `lastmod` và dòng “Cập nhật” của bài = ngày nội dung đổi lần cuối (so mã băm trong `data/sitemap-ngay.json`), không phải ngày build. Không cần bấm “Yêu cầu lập chỉ mục” cho từng bài.
- Bài viết tay: `noi-dung/*.html`, dòng đầu là chú thích JSON (`path`, `title` ≤ ~65 ký tự, `desc` ≤ ~160, `type: page|article`, `crumb`, `lead`, `h1`, `nav`, `related`, `ld`).
  Bài (`article`) tự có mục lục (≥ 3 `<h2>`), khung 3 cột gói **Nari Open · Nari VIP · Nari One** (`UPSELL`, tranh `assets/goi/`; cô chốt tên gói 27/12, giá khớp `/bang-gia/`), JSON-LD Article + Breadcrumb.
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

## Trang chủ `/` = Lộ trình tự học TOPIK 3·4·5 (cô chốt 25/12)
- `index.html` ở gốc **sinh từ kho giaoan**: bản chính `nari-giaoan/trang-chu-tu-hoc/` → `python3 tools/trang_chu_tu_hoc_web.py <kho naritopik>` (ở kho giaoan), rồi chạy build. Không sửa tay; `build.py` không sinh trang chủ nữa, chỉ quét vào sitemap.
- `lo-trinh-topik/` giữ ảnh + dữ liệu JS của trang chủ; `index.html` trong đó chuyển hướng về `/` (giữ `#cap=…`). Kỳ thi gần nhất đọc `data/lich-thi.json`.
- Trang chủ cũ (landing Nari Luyện, các ghi chú “Trang chủ” bên dưới) dời sang **`/cach-hoc/`** (`noi-dung/00-cach-hoc.html`); link cũ `/#cach-hoc`, `/#goi`… tự chuyển sang.

## Chọn giao diện điện thoại / máy tính (cô 25/12)
- Lần đầu vào naritopik.com bằng điện thoại (trang nào cũng vậy) hiện khung nhỏ cuối màn hình: 📱 Điện thoại | 🖥️ Máy tính; chọn xong nhớ trên trình duyệt đó (localStorage `nari-may-tinh`: `1` = máy tính, khung 1280px; `0` = điện thoại). Đổi lại: nút “Về bản điện thoại”, dòng “Xem giao diện máy tính” cuối trang, hoặc link kèm `?may-tinh=1` / `0`.
- Mã: `assets/may-tinh.js` (sửa thì tăng `?v=` trong `MAY_TINH` của `build.py`); `chen_may_tinh()` tự chèn vào mọi trang `.html`. Đổi đoạn chèn thì giữ bản trước (`MAY_TINH_V1`…) để build gỡ. Máy tính không tải file này.

## Ngữ pháp tiếng Hàn 1A–4B `/ngu-phap-tieng-han/` (cô 26/12)
- Mục lục 273 mẫu theo thứ tự giáo trình Seoul (chỉ tên mẫu + số bài), **đã mở đủ 273 mẫu** (28/12). Mỗi mẫu một trang tĩnh. Sinh bằng `tools/ngu_phap_seoul.py` (build tự gọi); thêm bài = thêm dòng vào `data/ngu-phap-seoul.txt` rồi build. Đã mở: 1A Bài 1.
- **Không chép sách Seoul**: lời giải thích tự soạn (nháp đủ 273 mẫu ở kho `nari-giaoan` `tools/ngu_phap_cong_khai/soan.txt`); câu ví dụ lấy nguyên văn 한국어기초사전 (CC BY-SA 2.0 KR), phải ghi nguồn + giữ giấy phép ở cuối bài.
- **Thẻ “Học sâu”** (cô 28/12): mẫu có file `data/ngu-phap-hoc-sau/<số>.json` thì trang có 2 thẻ Bài học · Học sâu (link `#hoc-sau`): tình huống dùng, đuôi hay đi cùng, dễ nhầm, bài tập có chấm. Khung + cách viết dữ liệu: đầu `tools/ngu_phap_hoc_sau.py`; kiểm nguồn câu: `nari-giaoan/tools/ngu_phap_cong_khai/hoc_sau_kiem.py`. Trang công khai nên không chép bài tập 경희 / Seoul. Cô duyệt khung 28/12; đã có 109–112 (2B Bài 12).
- Link vào: menu + thẻ trang chủ (sửa ở kho giaoan `tools/trang_chu_tu_hoc_web.py`), menu Phương pháp, chân trang.

## Đề công khai câu 1–20 `/de-cong-khai/ky-<N>/` (cô 25/12)
- Link gửi học sinh làm bài, không đăng nhập, `noindex`. Sinh từ kho giaoan: `python3 tools/de_cong_khai_web.py <kỳ> <kho naritopik>`; không sửa tay. Đã có kỳ 83.

## Tài liệu PDF miễn phí `/tai-lieu/` (cô 11/12 — phễu kéo học sinh nhắn Zalo)
- Trang `noi-dung/13-tai-lieu.html`; file trong `tai-lieu/` (PDF + ảnh bìa `anh/`). Menu trên cùng có mục riêng “Tài liệu PDF” (cô 11/12: để thẳng trên menu cho dễ tìm, không giấu trong ▾), thẻ dưới khu 3 thẻ đầu trang chủ, chân trang, hộp “Bản PDF để in” trên `/ngu-phap-topik/cau-1-2|cau-3-4/`.
- PDF sinh bằng `tools/tai_lieu/` (xem README): khung viền tím dải sáng, nền trắng, logo mờ + “HÀN NGỮ NARI · Zalo 0399 214 554” in chéo, đầu trang web + Zalo, chân trang QR Zalo. Cô chốt: ghi “Lưu ý” (không “Cô Ngân lưu ý”), chân trang không ghi link luyện đề, lời mời Zalo chỉ ở trang cuối.
- Đang chờ: bộ từ vựng 55 chủ đề, theo địa điểm, đồng nghĩa – trái nghĩa, quán ngữ (đã có trang mẫu chủ đề 01).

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
- **Trang chủ = landing bán Nari Luyện (cô 5/12, “đập đi xây lại”):** `noi-dung/00-trang-chu.html` tự chứa CSS (lớp `.lp`, motif phiếu trả lời OMR). Đầu trang có 2 câu làm thử (câu 1–2, câu 3–4) do mình soạn, giải thích từng đáp án; khu bản đồ đề TOPIK II (Nghe/Viết/Đọc) ↔ 4 phần Luyện; 3 bước học; cô Ngân + số liệu thật của site; bảng giá 4 cột (khớp /bang-gia/ và mua.html); kiến thức miễn phí; câu hỏi thường gặp (+FAQPage). Menu: “Học miễn phí ▾” (`NAV_FREE`: ngữ pháp, viết, đề thi, lịch thi, Hán Hàn) · Bảng giá · Về cô · ★ Nari Luyện · Đăng nhập. Ngày cập nhật giờ tính bằng `sha_nd()` (chỉ phần nội dung) nên sửa đầu trang/chân trang không đổi lastmod.
- **Cô 6/12 — menu chuẩn + trang Luyện đề:** menu (`layout()` trong `build.py`, hàm `dd`) = Khóa học ▾ (`NAV_KHOA`) · Luyện đề · Thi thử · Tài liệu ▾ (`NAV_FREE`) · Giới thiệu ▾ (`NAV_GT`: Về cô, Cách học) · Đăng nhập. **Không đưa Bảng giá lên menu** (cô: phản cảm khi mới vào), bỏ nút ★ Nari Luyện (Nari Luyện nằm ngay trong trang chủ `#tu-on`, `#goi`). Logo giữ to (80–92px, có slogan). Đăng nhập rồi thì nút tài khoản → `/luyen-de/`.
  Trang chủ: **không gọi “hai trang vở”** (tên nội bộ) → “Học từ vựng – ngữ pháp theo từng câu đề”; khu `#cach-hoc` giải thích vì sao học theo câu đề hiệu quả.
  **`/luyen-de/`** (`noi-dung/05-luyen-de.html`, lớp `.ld`): menu trái (chọn kỳ, Nghe / Đọc theo dạng câu, ✓ / ! câu đã làm — localStorage `nari-ld`; cuối menu là thẻ gói: Nari Luyện còn N ngày / chưa có gói + tài khoản) · phải = đề gốc | 4 tab Từ vựng · Ngữ pháp · Tách cụm · dịch · Giải thích (Tách cụm + Giải thích mở sau khi chọn đáp án), nút Câu trước / Câu tiếp, link `#<id>`. **3 câu đầu mỗi phần miễn phí**, còn lại cần VIP (`myAccess` của `/hoc/app.js`) — chỉ chặn ở trình duyệt, file `luyen-de/data/*.json` vẫn tải được (muốn chặn thật thì chuyển vào `lesson_contents` có RLS).
  Dữ liệu `luyen-de/data|audio|img/` **sinh từ kho giaoan**: `python3 tools/luyen_de_web.py <kho naritopik>` (bản chính `nari-giaoan/luyen-de/data/`) — không sửa tay. Thanh tiến độ các kỳ ở trang chủ vẫn ghi tay.
- **Cô 5/12 (bản 2) — khung Luyện TOPIK + menu mới:** menu trên (`layout()`): Trang chủ · Luyện TOPIK ▾ (`NAV_LUYEN_TOPIK`: 4 phần, link `/luyen-de/#<phần>`) · Phương pháp ▾ (`NAV_PP` = Cách học + `NAV_FREE`) · Khóa học ▾ (`NAV_KHOA`, đầu là Gói Nari Luyện `/nang-cap/`) · Về Nari · Đăng nhập.
  **`/luyen-de/` = trang Luyện TOPIK** (`noi-dung/05-luyen-de.html` chỉ có khung; CSS `luyen-de/app.css`, JS `luyen-de/app.js` — viết tay, đổi thì tăng `?v=`): menu trái cố định 4 phần Luyện đề · Thi thử · Từ vựng · Hán Hàn (phần đang mở xổ danh sách bài) + Tài liệu miễn phí; cuối menu thẻ **“★ Mở gói khóa học” → `/nang-cap/`** (có gói thì hiện còn N ngày) + đăng nhập.
  Đường dẫn: `#<phần>` = trang chủ phần (2 cột: giới thiệu | thẻ **học thử** làm được ngay, dưới là danh sách bài + 3 bước học); `#<phần>/<bài>` = trang làm bài; `#<kỳ>-<nghe|doc>-<câu>` (link cũ) = câu Luyện đề. Không có `#` → trang chủ Luyện đề.
  Thi thử: phòng thi có đồng hồ (Nghe 60′, Đọc 70′, hết giờ tự nộp), phiếu tô bên phải, nộp xong chấm điểm (2 điểm/câu, câu không công bố đoạn văn không tính), lọc câu sai, câu Nghe có kịch bản + dịch; đang làm dở lưu `nari-tt-run-<id>`. Từ vựng / Hán Hàn: trang trái bảng từ (che nghĩa), trang phải Thẻ ghi nhớ + Kiểm tra 10 câu (≥ 80% = xong). Tiến độ localStorage `nari-ld|tt|tv|hh`.
  Miễn phí: Luyện đề 3 câu đầu mỗi phần, Thi thử kỳ đầu danh sách (102), Từ vựng / Hán Hàn 3 bài đầu; còn lại cần VIP (chỉ chặn ở trình duyệt).
  Dữ liệu `luyen-de/thi-thu|tu-vung|han-han/` sinh bằng `python3 tools/luyen_web_them.py <kho naritopik>` ở kho **nari-giaoan** (Thi thử: đề 102, 64, 60 + file nghe; Từ vựng: nhóm “Cốt lõi · Tầng 1–4” của `thi-thu/vocab.json`; Hán Hàn: 100 gốc từ `han-han/data.js` của kho này). Không sửa tay.
  **`/nang-cap/`** (`noi-dung/06-nang-cap.html`, lớp `.nc`): landing gói Nari Luyện (gói mở khóa gì, 3 gói → `/hoc/mua.html?goi=…`, so sánh học thử / gói, 3 bước mua, câu hỏi thường gặp). Giá phải khớp `/bang-gia/` + `mua.html`.
- **25/12: `/luyen-de/` đổi sang tông tím – trắng** giống `/de-cong-khai/` (`#6D28D9` · `#9333EA` · `#F3E8FF` · viền `#C4B5FD` · chữ `#24104F`): số đáp án khoanh tròn, điện thoại đáp án một cột, thanh giờ + Nộp bài ở cuối màn hình. Khối cuối `luyen-de/app.css`. Nút phải có màu chữ rõ (iPhone tự tô xanh dương).
- Chưa làm: đưa bài vào 4 phần Luyện (lessons + lesson_contents); trang tĩnh cho bài học thử để Google đọc được.

## Thử thách mỗi ngày — nhóm Zalo 정복단 (cô 14/12)
- `hoc/thu-thach.html` (học sinh) + `hoc/thu-thach-admin.html` (cô: ai làm, điểm, câu sai nhiều, tin giao đề / bảng vàng / tổng kết tuần để chép dán Zalo). Viết tay, không do build sinh.
- Mỗi tuần 1 dạng đề: `hoc/thu-thach/tuan-NN.json` (6 đề × 4 câu, `ngay` = ngày mở đề, giờ VN; trước ngày đó đề bị khóa, admin xem được hết). Tuần đang chạy: `hoc/thu-thach/hien-tai.json`. Tuần 1 sinh bằng script ngoài kho (đáp án đúng được xáo đều ①–④).
- Chấm tự động, chỉ lưu **lần làm đầu** (bảng `challenge_attempts`, unique user+đề, không có quyền sửa); làm lại = luyện, không lưu. Chưa đăng nhập chỉ làm thử 2 câu đầu (`FREE`), câu 3–4 bị làm mờ + khung “Đăng nhập để làm tiếp” (cô 15/12: phải đăng nhập mới làm hết, không để làm xong rồi mới đòi đăng nhập); đăng nhập xong giữ nguyên 2 câu đã chọn.
- Bảng vàng công khai qua hàm `challenge_board` (chỉ tên ngắn 2 chữ cuối + ảnh, không email, không điểm). Cô chốt: công bố người đã làm, không gọi tên người chưa làm.
- Đăng nhập trong trình duyệt của Zalo/Facebook/TikTok (`inAppBrowser()` trong `hoc/app.js`): `login()` hiện hộp hướng dẫn “Mở bằng Safari/Chrome” + nút Chép link + “Vẫn đăng nhập ở đây” (cô 15/12: phải gõ email + mật khẩu mỗi lần; trình duyệt trong app không có tài khoản Google của máy, Google hay chặn).
- **Nguồn câu (cô 15/12):** lấy từ kho đề thật ở kho giaoan `thi-thu/de/` — 12 đề công khai `Etk035…Etk102.json` (đáp án `kb/EtkNNN.json` → `a`; kỳ 83, 91 chưa có kb) + 20 đề sách (Eebs, Ehot, Entk, Et300, Eys — chưa có đáp án). Câu đề thật có `nguon` (“Đề thật TOPIK II kỳ N · câu n”), giữ nguyên thứ tự đáp án gốc; tuần 1: Đề 1–6 = kỳ 60, 102, 96, 91, 83, 64 (cô 15/12: bỏ câu tự soạn, dùng toàn đề thật) (script `thay_de_that.py` ngoài kho). Đề sách chưa đưa lên vì quy định không chép sách lên site công khai — chờ cô quyết.
- Đáp án nằm trong file JSON công khai (thử thách miễn phí, chấp nhận).
- **Thử thách Hán Hàn (cô 18/12):** cùng trang, file `hoc/thu-thach/hh-NN.json` (nhóm Zalo Hán Hàn); trường tùy chọn `nhom`, `tieu_de`, `title`, `lop`, `zalo_tieu_de`, `zalo_dang`, `phut`, `zalo_tuan_sau`, `link_tuan` (link kèm `?tuan=`). Link học sinh: `/hoc/thu-thach.html?tuan=hh-01`, quản lý `/hoc/thu-thach-admin.html?tuan=hh-01`.

## Đếm lượt truy cập (cô 27/12)
- `assets/luot-xem.js` (build tự chèn vào mọi trang, `LUOT_XEM` trong `build.py`) → Supabase bảng `luot_xem` qua hàm `ghi_luot_xem`; báo cáo ở `hoc/admin.html` → Tổng quan (hôm nay / hôm qua / 7 / 30 ngày: số người, phần, từng trang, nguồn, loại máy) qua hàm `bao_cao_truy_cap` (chỉ admin). SQL: `tools/supabase/luot-xem.sql`, chạy tay một lần trong SQL Editor.
- Chỉ lưu mã ngẫu nhiên của trình duyệt, không lưu email / tên / IP. Máy đã mở trang Quản trị không được đếm (`nari-khong-dem`). Link quảng cáo muốn tách nguồn thì thêm `?utm_source=ten-nguon`. Thêm thư mục mới thì thêm tên vào `PHAN` trong `admin.html`.

## Việc tiếp theo
- Search Console: đã xác minh (thuộc tính miền) + sitemap gửi 28/11 (đọc OK). 5/12: 24 trang đã lập chỉ mục, 48 trang "Đã phát hiện – chưa lập chỉ mục" (site mới, cần thời gian + liên kết ngoài). Đã yêu cầu lập chỉ mục /hoc/ và /bang-gia/.
- Bài mới: câu 53, 54, giải đề thật, dấu hiệu từng dạng câu đọc (bản tóm tắt).
- Giai đoạn 2 (VIP): kho riêng tư + Cloudflare Pages + Supabase (tài khoản: miễn phí / VIP / lớp) + SePay (VietQR, webhook kích hoạt).

## Đọc truyện tranh `/truyen-tieng-han/` (cô 27/12)
- `noi-dung/80-truyen-cong-chua-ngu-1.html` (잠자는 왕녀, 방정환 1922, phần 1/6): tranh từng câu + nguyên văn + bản dịch (nút Che bản dịch), nghe đọc bằng giọng máy của trình duyệt (không có giọng Hàn thì ẩn nút), 4 câu đọc hiểu, từ vựng, bảng lời xưa ↔ bây giờ, ngữ pháp, nguồn.
- Tranh `assets/truyen/cong-chua-ngu/p<phần>-<số>.webp` sinh từ kho `nari-fb`: `python3 tools/fb_truyen_tranh.py web <thư mục>`. Kế hoạch 6 phần: `nari-fb/fb/doc-truyen/README.md`. Trang mới đẩy nhánh `claude/truyen-…`, cô duyệt mới lên `main`.

## Tủ sách `/sach-tieng-han/` (cô 28/12)
- Trang danh sách + mỗi cuốn một trang chi tiết. Sinh bằng `python3 tools/sach.py` (ghi `noi-dung/80-sach-danh-sach.html`, `81-sach-*.html`) rồi `python3 tools/build.py`; không sửa tay file sinh ra. Dữ liệu ở `tools/sach.py`: `SACH` (thông tin), `GT` (giới thiệu), `ML`/`CD` (mục lục tóm tắt), `XEM` (link trang nhà xuất bản).
- Link affiliate: điền `mua='…'` cho từng cuốn; trống thì nút mua và dòng “link tiếp thị” tự ẩn. Ảnh bìa: đặt `assets/sach/<slug>.jpg` (ảnh cô chụp hoặc đã được phép), tự thay bìa minh họa.
- Giới thiệu, mục lục viết lại bằng tiếng Việt, không chép nguyên văn. Mở thêm bài ngữ pháp Seoul thì chạy lại `tools/sach.py` để cập nhật link.

## Seri “Hàn Quốc có gì mới?” `/han-quoc-co-gi-moi/` (cô 31/12)
- Mỗi tin một trang: tin nhanh tiếng Việt ở trên, dưới là bài học (nguyên văn + dịch, từ vựng, bài tập). Dữ liệu `data/tin-han/NNN-<slug>.json` → `python3 tools/tin_han.py` rồi `python3 tools/build.py`; không sửa tay `noi-dung/82-tin-han-*`.
- Facebook chỉ 1 ảnh tiêu đề + caption có link về trang; ảnh và caption ở kho `nari-fb` (`fb/TIN-HAN.md`).
