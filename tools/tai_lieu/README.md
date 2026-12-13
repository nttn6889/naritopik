# PDF tài liệu miễn phí (/tai-lieu/)

Sinh PDF ngữ pháp câu 1–2 và câu 3–4 từ `data/ngu-phap.json` (HTML → PDF bằng Chromium/Playwright).

```bash
export NARI_PDF_WORK=/đường/dẫn/thư-mục-tạm
cd $NARI_PDF_WORK && npm i @fontsource/be-vietnam-pro @fontsource/noto-sans-kr qrcode
node -e "require('qrcode').toString('https://zalo.me/0399214554',{type:'svg',margin:0,color:{dark:'#3b2f78',light:'#0000'}},(e,s)=>require('fs').writeFileSync('qr-zalo.svg',s))"
cd <kho naritopik>/tools/tai_lieu && python3 cau34.py   # sinh cả mẫu + câu 1–2 + câu 3–4 (.html)
node in2.js && node in3.js                             # xuất PDF + ảnh từng trang
```
Rồi chép 2 file PDF vào `tai-lieu/` (tên `ngu-phap-topik-cau-1-2-nari.pdf`, `…-cau-3-4-nari.pdf`) và ảnh trang 1 vào `tai-lieu/anh/`.
Câu làm thử viết tay trong `cau12.py` (`Q`) và `cau34.py` (`QZ`).

## Từ vựng chủ đề Môi trường (13/12)
Kiểu PDF đơn giản (cô chốt 13/12): nền trắng như web, chữ to, dãn dòng, KHÔNG chữ Hán, ô trống viết `(............)`. Dữ liệu chung `moi_truong_data.py` → PDF: `python3 moi_truong.py && node in_mt.js` (chép thành `tai-lieu/tu-vung-topik-moi-truong-nari.pdf`, ảnh trang 1 → `tai-lieu/anh/moi-truong.jpg`);
bài web: `python3 moi_truong_web.py` → `noi-dung/41-tu-vung-moi-truong.html` (`/tu-vung-topik-moi-truong/`, có 10 câu trắc nghiệm tự chấm).
