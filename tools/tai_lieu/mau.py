import json, re, sys, os, pathlib
W = pathlib.Path(os.environ['NARI_PDF_WORK'])
R = pathlib.Path(__file__).resolve().parents[2]
NM = (W/'node_modules/@fontsource').as_uri()
icon = (R/'assets/nari-topik-bieu-tuong.svg').as_uri()
logo = (R/'assets/nari-topik-ngang.svg').as_uri()
qr = (W/'qr-zalo.svg').read_text()

FONTS = ''.join(f'<link rel="stylesheet" href="{NM}/{f}/{w}.css">' for f in ['be-vietnam-pro','noto-sans-kr'] for w in (400,500,700,800) if not (f=='noto-sans-kr' and w==800))

CSS = r'''
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--t:#53468F;--td:#2e2463;--v:#D4A843;--d:#E0313F;--l:#f4f1fb}
body{font-family:'Be Vietnam Pro','Noto Sans KR',sans-serif;color:#22203a;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ko,.kr{font-family:'Noto Sans KR','Be Vietnam Pro',sans-serif}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;
  background:radial-gradient(120% 60% at 0% 0%,#7b5cd6 0%,transparent 55%),radial-gradient(90% 60% at 100% 100%,#c06ad8 0%,transparent 55%),linear-gradient(135deg,#2a1f5c,#4a2f8f 45%,#2a1f5c);padding:6mm}
/* dải ánh sáng quanh viền */
.page:before{content:'';position:absolute;inset:4.2mm;border-radius:7mm;border:1.2px solid rgba(255,255,255,.55);box-shadow:0 0 14px rgba(196,170,255,.9),inset 0 0 10px rgba(196,170,255,.6)}
.sheet{position:relative;height:100%;background:#fff;border-radius:5.5mm;padding:0 11mm;display:flex;flex-direction:column;overflow:hidden}
.wm{position:absolute;left:50%;top:54%;width:125mm;transform:translate(-50%,-50%);opacity:.075;pointer-events:none;text-align:center}
.wm img{width:100%}
.wm b{display:block;font-size:15mm;font-weight:800;color:var(--t);letter-spacing:1mm;margin-top:-6mm}
header{display:flex;align-items:center;justify-content:space-between;padding:4.5mm 0 3mm;border-bottom:1.6px solid var(--t);position:relative}
header:after{content:'';position:absolute;left:0;bottom:-1.6px;width:38mm;height:1.6px;background:linear-gradient(90deg,var(--v),var(--d))}
header img{height:12mm}
.hinfo{text-align:right;font-size:8.6pt;line-height:1.45;color:#4a4566}
.hinfo b{color:var(--t)}
footer{margin-top:auto;display:flex;align-items:center;gap:4mm;border-top:1px solid #ddd6f0;padding:2.6mm 0 3.6mm;font-size:8.2pt;color:#5a5578}
footer .qr{width:15mm;height:15mm;flex:none}
footer .qr svg{width:100%;height:100%}
footer .ft{flex:1;line-height:1.5}
footer .ft b{color:var(--t)}
footer .pg{flex:none;background:var(--t);color:#fff;font-weight:700;border-radius:20px;padding:1mm 3.4mm;font-size:8.5pt}
main{position:relative;padding-top:4mm}
.tag{display:inline-block;background:linear-gradient(90deg,#ef6a1f,#f39a2b);color:#fff;font-weight:800;font-size:8.6pt;letter-spacing:.3px;border-radius:2mm;padding:1mm 2.6mm}
.tag.t{background:var(--t)}
h1{font-size:19pt;font-weight:800;color:var(--td);line-height:1.2;margin:2mm 0 1mm}
h1 .ko{color:var(--t);font-weight:700}
.lead{font-size:9.4pt;color:#4a4566;line-height:1.5;margin-bottom:3mm}
table{width:100%;border-collapse:separate;border-spacing:0;font-size:9.3pt;border:1px solid #d9d1ef;border-radius:3mm;overflow:hidden}
th{background:var(--t);color:#fff;text-align:left;font-weight:700;padding:1.8mm 2.4mm;font-size:8.8pt}
td{padding:1.7mm 2.4mm;border-top:1px solid #ebe6f6;vertical-align:top;line-height:1.42;background:rgba(255,255,255,.55)}
tr:nth-child(even) td{background:rgba(240,236,250,.6)}
td.n{width:7mm;color:var(--t);font-weight:800;text-align:center}
td.p{width:33mm;font-weight:700;color:var(--td);font-size:10.6pt}
td.m{width:40mm;color:#3a3556}
.ex{font-size:10pt}
.ex u{text-decoration:none;background:#fde9b8;border-radius:1mm;padding:0 .6mm;font-weight:700;color:#7a3d00}
.vi{color:#6a6585;font-size:8.6pt;font-style:italic}
.vi b{color:#7a3d00;font-style:normal;font-weight:600}
.box{margin-top:3.2mm;border-radius:3mm;padding:2.6mm 3.4mm;font-size:9.1pt;line-height:1.5}
.box h3{font-size:9.6pt;font-weight:800;margin-bottom:1mm}
.note{background:#fff8e6;border:1px solid #f0d58f}
.note h3{color:#9a6b00}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.quiz{background:#f4f1fb;border:1px solid #d9d1ef}
.quiz h3{color:var(--t)}
.quiz .q{font-size:10pt;margin:1mm 0}
.quiz .ops{display:grid;grid-template-columns:1fr 1fr;gap:.6mm 3mm;font-size:9.6pt}
.ans{font-size:7.8pt;color:#8a85a5;margin-top:1.2mm}
.cta{margin-top:3.2mm;display:flex;align-items:center;gap:3mm;background:linear-gradient(90deg,#2e2463,#53468F);color:#fff;border-radius:3mm;padding:2.6mm 3.6mm;font-size:9pt;line-height:1.45}
.cta b{color:#ffd77a}
.cta .k{flex:none;font-size:15pt}
.chips{display:flex;flex-wrap:wrap;gap:1.4mm;margin-top:1mm}
.chip{border:1px solid #d9d1ef;background:#fff;border-radius:10mm;padding:.5mm 2.4mm;font-size:9pt}
.chip .kr{font-weight:700;color:var(--td)}
.sec{display:flex;align-items:center;gap:2mm;font-size:10.4pt;font-weight:800;color:var(--td);margin:3.4mm 0 1.6mm}
.sec:before{content:'';width:1.4mm;height:4.4mm;border-radius:1mm;background:linear-gradient(var(--v),var(--d))}
'''

def shell(body, page, title):
    return f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{title}</title>{FONTS}<style>{CSS}</style></head><body>
<div class="page"><div class="sheet">
<div class="wm"><img src="{icon}"><b>HÀN NGỮ NARI</b></div>
<header><img src="{logo}"><div class="hinfo"><b>Hàn ngữ Nari · Cô Ngân</b><br>🌐 naritopik.com &nbsp;·&nbsp; 💬 Zalo 0399 214 554</div></header>
<main>{body}</main>
<footer><div class="qr">{qr}</div><div class="ft"><b>Quét mã để nhắn Zalo cô Ngân</b> — hỏi bài, xin lộ trình ôn TOPIK miễn phí.<br>Luyện đề có giải thích: <b>naritopik.com/luyen-de</b> · Tài liệu miễn phí, không bán lại.</div><div class="pg">{page}</div></footer>
</div></div></body></html>'''

def hl(s):
    return re.sub(r'__(.+?)__', r'<u>\1</u>', s)
def hlv(s):
    return re.sub(r'\[(.+?)\]', r'<b>\1</b>', s)

# ---------- Ngữ pháp câu 1–2: nhóm Thời gian – trình tự ----------
d = json.load(open(R/'data/ngu-phap.json'))
g = d['12'][0]
rows = ''.join(f'<tr><td class="n">{i}</td><td class="p ko">{w["p"]}</td><td class="m">{w["m"]}</td><td><div class="ex ko">{hl(w["ex"])}</div><div class="vi">{hlv(w["v"])}</div></td></tr>' for i,w in enumerate(g['w'],1))
body = f'''<span class="tag">NGỮ PHÁP TOPIK II · CÂU 1–2</span> <span class="tag t">Nhóm 1 / 13</span>
<h1>Thời gian – trình tự <span class="ko">시간·순서</span></h1>
<p class="lead">Câu 1–2 cho một câu có chỗ trống, chọn ngữ pháp hợp nghĩa. Mẹo: đọc vế trước và vế sau, hỏi <b>“hai việc xảy ra theo thứ tự nào?”</b> rồi mới nhìn đáp án. Nhóm này gặp gần như mọi kỳ thi.</p>
<table><tr><th>#</th><th>Ngữ pháp</th><th>Nghĩa</th><th>Ví dụ · dịch</th></tr>{rows}</table>
<div class="grid2">
<div class="box note"><h3>📌 Cô Ngân lưu ý</h3>{g['gn'][1]}<br>Dễ nhầm: <span class="ko"><b>-다가</b></span> (đang làm thì đổi việc) ≠ <span class="ko"><b>-았/었다가</b></span> (làm xong rồi đổi sang việc ngược lại).</div>
<div class="box quiz"><h3>✍️ Làm thử 1 câu</h3>
<div class="q ko">버스에서 졸다가 내릴 곳을 (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) 다시 돌아왔다.</div>
<div class="ops ko"><span>① 지나치려고</span><span>② 지나쳐서</span><span>③ 지나치든지</span><span>④ 지나치도록</span></div>
<div class="ans">Đáp án: ② — “ngủ gật nên đi quá chỗ xuống, đành quay lại”. Giải thích từng đáp án: naritopik.com/luyen-de</div></div>
</div>
<div class="cta"><span class="k">🎯</span><div>Đã biết nghĩa nhưng vẫn chọn sai? <b>Nhắn Zalo cô Ngân</b> để được gửi thêm câu luyện nhóm này kèm giải thích — hoặc vào <b>naritopik.com</b> làm đề thật có chấm điểm.</div></div>'''
(W/'mau-ngu-phap.html').write_text(shell(body,'Trang 3','Ngữ pháp TOPIK câu 1–4 · Hàn ngữ Nari'))

# ---------- Từ vựng chủ đề (mẫu chủ đề 01) ----------
V = [('병원','病院','bệnh viện','병원에 가다 · 입원하다'),('진찰','診察','khám bệnh','진찰을 받다'),('처방','處方','kê đơn','처방을 받다 · 처방전'),
('증상','症狀','triệu chứng','증상이 나타나다'),('통증','痛症','cơn đau','통증을 느끼다'),('입원','入院','nhập viện','입원 치료를 받다'),
('퇴원','退院','xuất viện','퇴원 수속을 밟다'),('예방','豫防','phòng ngừa','질병을 예방하다'),('면역력','免疫力','sức đề kháng','면역력이 떨어지다'),
('회복','回復','hồi phục','건강을 회복하다'),('부작용','副作用','tác dụng phụ','부작용이 생기다'),('건강 검진','健康檢診','khám sức khỏe định kỳ','건강 검진을 받다')]
rows = ''.join(f'<tr><td class="n">{i}</td><td class="p kr">{a}</td><td class="m kr" style="width:30mm;color:#8a6a1a">{b}</td><td style="width:42mm">{c}</td><td class="kr">{e}</td></tr>' for i,(a,b,c,e) in enumerate(V,1))
body = f'''<span class="tag">TỪ VỰNG TOPIK II · 55 CHỦ ĐỀ</span> <span class="tag t">Chủ đề 01 / 55</span>
<h1>Sức khỏe – Bệnh viện <span class="ko">건강·병원</span></h1>
<p class="lead">Chủ đề hay ra ở Nghe câu 1–12, Đọc câu 5–8 (quảng cáo, thông báo) và bài đọc dài về y học. Học theo <b>cụm từ</b> (cột phải) chứ không học từ đơn.</p>
<table><tr><th>#</th><th>Từ vựng</th><th>Hán tự</th><th>Nghĩa</th><th>Cụm hay gặp</th></tr>{rows}</table>
<div class="sec">Đồng nghĩa · Trái nghĩa</div>
<div class="chips">
<span class="chip"><span class="kr">입원</span> ↔ <span class="kr">퇴원</span> nhập ↔ xuất viện</span>
<span class="chip"><span class="kr">악화되다</span> ↔ <span class="kr">호전되다</span> xấu đi ↔ chuyển biến tốt</span>
<span class="chip"><span class="kr">낫다</span> ≈ <span class="kr">회복하다</span> khỏi bệnh</span>
<span class="chip"><span class="kr">병</span> ≈ <span class="kr">질병</span> bệnh</span>
<span class="chip"><span class="kr">건강하다</span> ↔ <span class="kr">허약하다</span> khỏe ↔ yếu ớt</span></div>
<div class="sec">Địa điểm liên quan</div>
<div class="chips"><span class="chip"><span class="kr">약국</span> nhà thuốc</span><span class="chip"><span class="kr">응급실</span> phòng cấp cứu</span><span class="chip"><span class="kr">보건소</span> trạm y tế</span><span class="chip"><span class="kr">한의원</span> phòng khám Đông y</span><span class="chip"><span class="kr">접수처</span> quầy tiếp nhận</span></div>
<div class="grid2">
<div class="box note"><h3>💬 Quán ngữ · cách nói hay gặp</h3><span class="kr"><b>병 주고 약 주다</b></span> — vừa đấm vừa xoa (gây hại rồi lại giúp).<br><span class="kr"><b>몸이 무겁다</b></span> — người mệt mỏi, uể oải.</div>
<div class="box quiz"><h3>✍️ Kiểm tra nhanh</h3><div class="q kr">약을 먹은 후에 (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)이 생기면 바로 의사와 상담하세요.</div>
<div class="ops kr"><span>① 예방</span><span>② 부작용</span><span>③ 면역력</span><span>④ 퇴원</span></div><div class="ans">Đáp án: ② 부작용 (tác dụng phụ)</div></div>
</div>
<div class="cta"><span class="k">📚</span><div>Muốn học đủ 55 chủ đề có <b>thẻ ghi nhớ + kiểm tra 10 câu</b>? Vào <b>naritopik.com/luyen-de/#tu-vung</b> hoặc nhắn Zalo cô Ngân để nhận lộ trình.</div></div>'''
(W/'mau-tu-vung.html').write_text(shell('<style>td{padding:1.25mm 2.4mm}.sec{margin:2.6mm 0 1.2mm}</style>'+body,'Trang 5','Từ vựng TOPIK 55 chủ đề · Hàn ngữ Nari'))

# ---------- Ngữ pháp đồng nghĩa câu 3–4 ----------
LBL = {'T':('= Thay thế được','#1f8a5b','#e3f6ec'),'C':('≈ Thay được có điều kiện','#a8620a','#fff1dc'),'L':('≠ Không thay cho nhau','#b3261e','#fde7e6')}
def card(g):
    k,t = g['gn']; lb,fg,bg = LBL[k]
    so, ten = g['vi'].split(' · ',1)
    eq = f' <i>{"=" if k=="T" else "≈"}</i> '.join(f'<span>{w["p"]}</span>' for w in g['w'])
    rows = ''.join(f'<tr><td class="p ko">{w["p"]}</td><td class="m">{w["m"]}</td><td><div class="ex ko">{hl(w["ex"])}</div>{'<div class="vi">'+hlv(w["v"])+'</div>' if i==0 else ''}</td></tr>' for i,w in enumerate(g['w']))
    return f'''<div class="gc"><div class="gh"><span class="gn">{so.replace("Nhóm ","")}</span><b>{ten}</b> <span class="ko gk">{g["ko"]}</span><span class="lb" style="color:{fg};background:{bg}">{lb}</span></div>
<div class="eq ko">{eq}</div><table>{rows}</table><div class="tip">💡 {t}</div></div>'''
CSS34 = '''<style>
.gc{border:1px solid #d9d1ef;border-radius:3mm;margin-bottom:2.6mm;overflow:hidden;background:rgba(255,255,255,.5)}
.gh{display:flex;align-items:center;gap:2mm;background:linear-gradient(90deg,#efeafb,#fff);padding:1.6mm 2.6mm;font-size:10.6pt;color:var(--td)}
.gn{background:var(--t);color:#fff;font-weight:800;border-radius:1.6mm;padding:.3mm 1.8mm;font-size:9pt}
.gk{color:var(--t);font-weight:700}
.lb{margin-left:auto;font-size:8pt;font-weight:700;border-radius:10mm;padding:.5mm 2.4mm}
.eq{padding:1.4mm 2.6mm .4mm;font-size:10.2pt;font-weight:700;color:var(--td)}
.eq i{font-style:normal;color:#1f8a5b;margin:0 1mm}
.eq span{background:#f4f1fb;border-radius:1.2mm;padding:.2mm 1.4mm}
.gc table{border:0;border-radius:0;font-size:9pt}
.gc td{padding:.9mm 2.6mm}
.gc td.p{width:36mm;font-size:9.8pt}.gc td.m{width:36mm}
.gc .ex{font-size:9.4pt}.gc .vi{font-size:8.2pt}
.tip{font-size:8.5pt;color:#5a4a10;background:#fff8e6;border-top:1px solid #f3e2b0;padding:1.2mm 2.6mm}
</style>'''
gs = d['34'][:3]
body = CSS34 + f'''<span class="tag">NGỮ PHÁP ĐỒNG NGHĨA · CÂU 3–4</span> <span class="tag t">Nhóm 01–03 / 43</span>
<h1>Chọn ngữ pháp <span style="color:#ef6a1f">nghĩa tương tự</span> <span class="ko">비슷한 의미</span></h1>
<p class="lead">Câu 3–4 gạch chân một ngữ pháp, hỏi đáp án nào <b>gần nghĩa nhất</b>. Học theo <b>nhóm</b>: nhớ cả nhóm “bằng nhau” thì nhìn đáp án là nhận ra ngay. Nhãn <b style="color:#1f8a5b">=</b> thay thoải mái · <b style="color:#a8620a">≈</b> thay có điều kiện (đọc dòng 💡).</p>
{''.join(card(g) for g in gs)}
<div class="box quiz" style="margin-top:0"><h3>✍️ Làm thử — chọn đáp án gần nghĩa với phần gạch chân</h3>
<div class="q ko">아무리 친한 친구 사이라도 자주 만나지 않으면 <u style="text-decoration:underline;text-underline-offset:2px">멀어지기 마련이다</u>.</div>
<div class="ops ko" style="grid-template-columns:repeat(4,1fr)"><span>① 멀어질 뻔했다</span><span>② 멀어지곤 한다</span><span>③ 멀어지는 법이다</span><span>④ 멀어질 리가 없다</span></div>
<div class="ans">Đáp án: ③ (nhóm 03 · lẽ thường). ① suýt nữa · ② thường hay · ④ không lý nào — đều khác nghĩa.</div></div>
<div class="cta"><span class="k">🎯</span><div>Còn <b>40 nhóm</b> nữa trong bộ đầy đủ. Muốn luyện câu 3–4 đề thật có giải thích từng đáp án? Vào <b>naritopik.com/luyen-de</b> hoặc <b>nhắn Zalo cô Ngân</b>.</div></div>'''
(W/'mau-dong-nghia.html').write_text(shell(body,'Trang 18','Ngữ pháp đồng nghĩa TOPIK câu 3–4 · Hàn ngữ Nari'))
