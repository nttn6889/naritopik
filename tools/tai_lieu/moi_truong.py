"""PDF từ vựng TOPIK II chủ đề Môi trường → $NARI_PDF_WORK/tu-vung-moi-truong.html (in bằng in_mt.js)."""
import sys; sys.path.insert(0, '.')
from mau import W, FONTS, CSS, qr
from cau12 import X, PAGE, JS
from moi_truong_data import NHOM, DOI, QUIZ, so_tu

N = '①②③④'
intro = f'''<section class="intro"><span class="tag">TỪ VỰNG TOPIK II · THEO CHỦ ĐỀ</span> <span class="tag t">{so_tu()} từ · 4 nhóm</span>
<h1>Từ vựng chủ đề Môi trường <span class="ko">환경</span></h1>
<p class="lead">Môi trường là chủ đề hay gặp ở bài đọc dài, câu biểu đồ và bài viết 53–54 của TOPIK II. Học theo <b>cụm từ</b> (cột “Cụm hay gặp”), không học từ đơn lẻ: đề thi luôn ra từ đi kèm động từ của nó, ví dụ <span class="ko"><b>빙하가 녹다</b></span>, <span class="ko"><b>가뭄이 들다</b></span>.</p></section>'''

def bang(i, ten, ko, ds):
    rows = ''.join(f'<tr><td class="n">{j}</td><td class="p ko">{w}<div class="hj">{hj}</div></td><td class="m">{m}<div class="cum ko">{c}</div></td><td><div class="ex ko">{ex}</div><div class="vi">{vi}</div></td></tr>'
                   for j, (w, hj, m, c, ex, vi) in enumerate(ds, 1))
    return f'''<section class="grp"><div class="gh"><span class="gn">{i:02d}</span><b>{ten}</b> <span class="ko gk">{ko}</span></div>
<table><tr><th>#</th><th>Từ vựng</th><th>Nghĩa · cụm hay gặp</th><th>Ví dụ · dịch</th></tr>{rows}</table></section>'''

doi = '<section class="grp"><div class="gh"><span class="gn">+</span><b>Đồng nghĩa · Trái nghĩa</b></div><div class="chips">' + ''.join(
    f'<span class="chip"><span class="kr">{a}</span> {r} <span class="kr">{b}</span> <small>{m}</small></span>' for a, r, b, m in DOI) + '</div></section>'

def qblock(lo, hi):
    qs = ''.join(f'<div class="qq"><div class="ko q">{i}. {q}</div><div class="ops ko">{"".join(f"<span>{N[k]} {o}</span>" for k, o in enumerate(ops))}</div></div>'
                 for i, (q, ops, c, why) in enumerate(QUIZ[lo:hi], lo + 1))
    return qs

quiz = f'''<section class="qb"><h3>✍️ Kiểm tra 10 câu <small>chọn từ thích hợp điền vào (　　)</small></h3><div class="qg">{qblock(0, 10)}</div></section>
<section class="qb an"><h3>Đáp án</h3>{"<br>".join(f"<b>{i}. {N[c-1]} {ops[c-1]}</b> — {why}" for i, (q, ops, c, why) in enumerate(QUIZ, 1))}</section>'''

cta = '<section class="cta"><div class="qrw">' + qr + '</div><div><b class="big">Làm thử online có chấm điểm ngay</b><br>Bản web có bài trắc nghiệm tự chấm: <b>naritopik.com/tu-vung-topik-moi-truong</b>. Còn câu nào chưa hiểu, nhắn Zalo cho Nari, cô giải thích và gợi ý lộ trình ôn TOPIK phù hợp với bạn.</div></section>'

blocks = intro + ''.join(bang(i, t, k, ds) for i, (t, k, ds) in enumerate(NHOM, 1)) + doi + quiz + cta
X2 = X + '''
td.p{width:30mm}.hj{font-family:'Noto Sans KR',serif;font-size:7.6pt;color:#8a6a1a;font-weight:500;margin-top:.3mm}
td.m{width:44mm}.cum{font-size:8.6pt;color:var(--t);font-weight:600;margin-top:.4mm}
td{padding:1.1mm 2.2mm}.ex{font-size:9.4pt}.vi{font-size:8.2pt}
.chips{display:flex;flex-wrap:wrap;gap:1.4mm}.chip{border:1px solid #d9d1ef;background:#fff;border-radius:10mm;padding:.6mm 2.6mm;font-size:9.2pt}
.chip .kr{font-weight:700;color:var(--td)}.chip small{color:#6a6585;font-size:8pt}
.qb{border:1px solid #d9d1ef;background:rgba(244,241,251,.8);border-radius:3mm;padding:2.2mm 3mm;margin-bottom:2.6mm}
.qb h3{font-size:10pt;color:var(--t);margin-bottom:1.2mm}.qb h3 small{font-weight:500;color:#6a6585;font-size:8.4pt;margin-left:1mm}
.qg{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm 4mm}
.qq .q{font-size:9.6pt;line-height:1.5}.qq .ops{font-size:9.2pt}
.qb.an{font-size:8.6pt;line-height:1.55;background:rgba(255,248,230,.8);border-color:#f0d58f}.qb.an h3{color:#9a6b00}
'''
html = f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Từ vựng TOPIK II chủ đề Môi trường · Hàn ngữ Nari</title>{FONTS}<style>{CSS}{X2}</style></head><body>
<template id="tpl">{PAGE}</template><div id="flow" style="position:absolute;left:-9999px;width:180mm">{blocks}</div>{JS}</body></html>'''
(W / 'tu-vung-moi-truong.html').write_text(html)
