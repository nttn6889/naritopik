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

## Giấy luyện viết câu 51–54 (`giay_viet.js`)
Bố cục theo phiếu thi thật (25 ô/dòng; 53 = 12 dòng/300 ô, 54 = 28 dòng/700 ô ở mặt sau).
```bash
NARI_PDF_WORK=$NARI_PDF_WORK node giay_viet.js   # → giay-viet-topik-51-54-nari.pdf + giay-viet-1.png
```
Chép PDF vào `tai-lieu/`, ảnh trang 1 (thu về rộng 520px, .jpg) vào `tai-lieu/anh/giay-viet.jpg`.

## Phiếu trả lời Viết khuôn phiếu thi, A4 ngang (`giay_viet_thi.js`)
`NARI_PDF_WORK=$NARI_PDF_WORK node giay_viet_thi.js` → `phieu-tra-loi-topik-viet-nari.pdf` + `phieu-thi-1.png`; chép PDF vào `tai-lieu/`, ảnh trang 1 (735×520 .jpg) vào `tai-lieu/anh/phieu-tra-loi-viet.jpg`.
