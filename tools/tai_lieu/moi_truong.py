"""PDF từ vựng TOPIK II chủ đề Môi trường — kiểu ĐƠN GIẢN (cô chốt 13/12): nền trắng như bản web, chữ to, dãn dòng,
không chữ Hán, lời mời Zalo + QR chỉ ở cuối. → $NARI_PDF_WORK/tu-vung-moi-truong.html (in bằng in_mt.js)."""
import sys; sys.path.insert(0, '.')
from mau import W, FONTS, qr, logo
from moi_truong_data import NHOM, DOI, QUIZ, so_tu

N = '①②③④'
WEB = 'naritopik.com/tu-vung-topik-moi-truong'

CSS = r'''
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Be Vietnam Pro','Noto Sans KR',sans-serif;color:#22203a;-webkit-print-color-adjust:exact;print-color-adjust:exact}
[lang=ko],.ko{font-family:'Noto Sans KR','Be Vietnam Pro',sans-serif}
.page{width:210mm;height:297mm;background:#fff;padding:12mm 15mm 10mm;display:flex;flex-direction:column;page-break-after:always}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #e6e1f3;padding-bottom:3mm;margin-bottom:5mm}
header img{height:10mm}header span{font-size:10pt;color:#6a6585}
main{flex:1;overflow:hidden}
footer{display:flex;justify-content:space-between;font-size:9.5pt;color:#8a85a5;border-top:1px solid #e6e1f3;padding-top:2.5mm}
h1{font-size:22pt;font-weight:800;color:#2e2463;line-height:1.3;margin-bottom:3mm}
h1 span{color:#53468F}
.lead{font-size:12.5pt;line-height:1.75;color:#3a3556;margin-bottom:6mm}
h2{font-size:15pt;font-weight:800;color:#2e2463;margin:6mm 0 3mm}
table{width:100%;border-collapse:separate;border-spacing:0;border:1px solid #e3ddf2;border-radius:3mm;overflow:hidden}
th{background:#efebf9;color:#2e2463;text-align:left;font-size:11pt;font-weight:700;padding:2.6mm 3.4mm}
td{border-top:1px solid #ece8f5;padding:3mm 3.4mm;vertical-align:top;font-size:12pt;line-height:1.6}
td.w{width:36mm;font-weight:700;color:#2e2463;font-size:13pt}
td.m{width:52mm}
.cum{display:block;color:#53468F;font-weight:600;font-size:11.5pt;margin-top:.8mm}
.vi{display:block;color:#6a6585;font-style:italic;font-size:11pt;margin-top:.8mm}
.chips{display:flex;flex-wrap:wrap;gap:3mm}
.chip{border:1px solid #e3ddf2;border-radius:10mm;padding:1.6mm 4mm;font-size:12pt}
.chip b{color:#2e2463}
.qq{margin-bottom:5mm}
.qq p{font-size:13pt;line-height:1.7}
.ops{display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;font-size:12.5pt;line-height:1.7;padding-left:5mm}
.an{font-size:12pt;line-height:1.9}
.cta{display:flex;gap:6mm;align-items:center;border:1px solid #e3ddf2;border-radius:4mm;padding:5mm 6mm;margin-top:6mm;font-size:12pt;line-height:1.7}
.cta .qr{width:30mm;height:30mm;flex:none}.cta .qr svg{width:100%;height:100%}
.cta b{color:#2e2463}
'''

def bang(ds):
    rows = ''.join(f'<tr><td class="w ko">{w}</td><td class="m">{m}<span class="cum ko">{c}</span></td><td><span class="ko">{ex}</span><span class="vi">{vi}</span></td></tr>'
                   for w, m, c, ex, vi in ds)
    return f'<table><tr><th>Từ vựng</th><th>Nghĩa · cụm hay gặp</th><th>Ví dụ · dịch</th></tr>{rows}</table>'

blocks = [f'<div><h1>Từ vựng TOPIK II chủ đề Môi trường <span class="ko">환경</span></h1>'
          f'<p class="lead">{so_tu()} từ hay gặp trong đề thi, chia 4 nhóm. Học theo <b>cụm từ</b> (dòng màu tím), không học từ đơn lẻ: '
          f'đề hay hỏi từ nào đi với động từ nào, ví dụ <b class="ko">빙하가 녹다</b>, <b class="ko">가뭄이 들다</b>.</p></div>']
for i, (t, ko, ds) in enumerate(NHOM, 1):
    # chia mỗi nhóm 2 bảng 5 từ để ngắt trang gọn
    blocks.append(f'<div><h2>{i}. {t} <span class="ko">{ko}</span></h2>{bang(ds[:5])}</div>')
    blocks.append(f'<div style="margin-top:3mm">{bang(ds[5:])}</div>')
blocks.append('<div><h2>Đồng nghĩa – trái nghĩa</h2><div class="chips">' + ''.join(
    f'<span class="chip"><b class="ko">{a}</b> {r} <b class="ko">{b}</b> · {m}</span>' for a, r, b, m in DOI) + '</div></div>')
blocks.append('<div><h2>Kiểm tra 10 câu</h2><p class="lead" style="margin-bottom:4mm">Chọn từ thích hợp điền vào chỗ trống.</p></div>')
for i, (q, ops, c, why) in enumerate(QUIZ, 1):
    q = q.replace('(　　)', '(............)')
    blocks.append(f'<div class="qq"><p class="ko"><b>{i}.</b> {q}</p><div class="ops ko">{"".join(f"<span>{N[k]} {o}</span>" for k, o in enumerate(ops))}</div></div>')
blocks.append('<div><h2>Đáp án</h2><div class="an">' + '<br>'.join(
    f'<b>{i}. {N[c-1]} <span class="ko">{ops[c-1]}</span></b> — {why}' for i, (q, ops, c, why) in enumerate(QUIZ, 1)) + '</div></div>')
blocks.append(f'<div class="cta"><div class="qr">{qr}</div><div><b>Làm trắc nghiệm online, chấm điểm ngay:</b><br>{WEB}<br>'
              f'Câu nào chưa hiểu, quét mã nhắn Zalo cho Nari (0399 214 554) để được giải thích.</div></div>')

PAGE = (f'<div class="page"><header><img src="{logo}"><span>Hàn ngữ Nari · naritopik.com</span></header><main></main>'
        '<footer><span>Từ vựng TOPIK II · Môi trường · Tài liệu miễn phí, vui lòng không bán lại</span><span class="pg"></span></footer></div>')
JS = '''<script>
const T=document.getElementById('tpl').innerHTML, src=[...document.getElementById('flow').children];
function np(){document.body.insertAdjacentHTML('beforeend',T);const ps=document.querySelectorAll('.page');return ps[ps.length-1].querySelector('main')}
document.fonts.ready.then(()=>{let m=np();
for(const b of src){m.appendChild(b);if(m.scrollHeight>m.clientHeight+1&&m.children.length>1){m.removeChild(b);m=np();m.appendChild(b)}}
document.getElementById('flow').remove();const ps=document.querySelectorAll('.page');ps.forEach((p,i)=>p.querySelector('.pg').textContent='Trang '+(i+1)+' / '+ps.length);window.__done=ps.length});
</script>'''
html = f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Từ vựng TOPIK II chủ đề Môi trường · Hàn ngữ Nari</title>{FONTS}<style>{CSS}</style></head><body>
<template id="tpl">{PAGE}</template><div id="flow" style="position:absolute;left:-9999px;width:180mm">{''.join(blocks)}</div>{JS}</body></html>'''
(W / 'tu-vung-moi-truong.html').write_text(html)
