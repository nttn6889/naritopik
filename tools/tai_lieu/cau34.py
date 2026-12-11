import sys; sys.path.insert(0,'.')
import mau, cau12
from mau import W, FONTS, CSS, d, qr, card, CSS34
from cau12 import X, PAGE, JS
N='①②③④'
def U(s): return s.replace('<<','<u>').replace('>>','</u>')
QZ = {
5:[('이 식당은 분위기가 <<좋을 뿐만 아니라>> 음식도 맛있다.',['좋길래','좋은 데다가','좋더라도','좋을 텐데'],2,'nhóm 05 · không những… mà còn'),
   ('아무리 친한 친구 사이라도 자주 만나지 않으면 <<멀어지기 마련이다>>.',['멀어질 뻔했다','멀어지곤 한다','멀어지는 법이다','멀어질 리가 없다'],3,'nhóm 03 · lẽ thường')],
10:[('길이 많이 <<막히는 바람에>> 약속 시간에 늦었다.',['막히는 통에','막히도록','막히더라도','막히는 대로'],1,'nhóm 06 · lý do dẫn đến kết quả xấu'),
   ('회의가 <<끝나자마자>> 사장님께 보고를 드리겠습니다.',['끝나도록','끝나는 대로','끝나더니','끝나려면'],2,'nhóm 08 · ngay khi vừa')],
15:[('아이가 감기에 <<걸리지 않도록>> 옷을 따뜻하게 입혔다.',['걸리지 않게','걸리지 않아서','걸리지 않으면','걸리지 않는데'],1,'nhóm 11 · để không'),
   ('그 이야기는 사실이 아니라 <<소문에 불과하다>>.',['소문일 리가 없다','소문일 뿐이다','소문인 셈이다','소문이기 마련이다'],2,'nhóm 14 · chẳng qua chỉ là')],
20:[('마침 전화를 <<하려던 참이었는데>> 친구에게서 먼저 전화가 왔다.',['하려고 했는데','하고 나서','할 뻔했는데','하곤 했는데'],1,'nhóm 16 · đang định'),
   ('행복은 <<마음먹기 나름이다>>.',['마음먹기에 달려 있다','마음먹을 뿐이다','마음먹을 만하다','마음먹은 셈이다'],1,'nhóm 19 · tùy vào')],
25:[('동생은 엄마가 부르는 소리를 듣고도 <<못 들은 척했다>>.',['못 들은 체했다','못 들을 뻔했다','못 들은 셈이다','못 들을 리가 없다'],1,'nhóm 23 · giả vờ'),
   ('사람마다 얼굴이 <<다르듯이>> 생각도 다르다.',['다른 반면에','다른 것처럼','다르더라도','다르길래'],2,'nhóm 25 · so sánh')],
30:[('이 휴대폰은 화면이 <<큰 반면에>> 무게가 가볍다.',['큰 데 반해','크길래','큰 탓에','크도록'],1,'nhóm 26 · đối lập'),
   ('그는 몸이 <<아픈데도>> 회사에 출근했다.',['아프지만','아파서','아프려면','아플까 봐'],1,'nhóm 28 · mặc dù')],
35:[('친구가 그 식당이 <<맛있다기에>> 가 봤다.',['맛있다고 해서','맛있어도','맛있으려면','맛있을 텐데'],1,'nhóm 32 · nghe nói là… nên'),
   ('그렇게 성실한 사람이 약속을 <<잊었을 리가 없다>>.',['잊지 않았을 것이다','잊을 뻔했다','잊은 셈이다','잊을지도 모른다'],1,'nhóm 35 · không đời nào')],
40:[('그는 너무 <<긴장한 나머지>> 준비한 말을 다 잊어버렸다.',['긴장한 탓에','긴장하도록','긴장할수록','긴장하려고'],1,'nhóm 40 · vì quá… đến nỗi'),
   ('이 노래는 <<듣기만 하면>> 기분이 좋아진다.',['들을 때마다','듣고 나서','듣는 대신에','들을 겸'],1,'nhóm 36 · hễ cứ… là')],
43:[('손을 깨끗이 <<씻고 나서>> 음식을 만드세요.',['씻은 다음에','씻는 김에','씻다가','씻느라고'],1,'nhóm 42 · xong rồi mới'),
   ('날씨가 <<춥길래>> 두꺼운 옷을 입고 나왔다.',['춥기에','추운데도','춥도록','추울수록'],1,'nhóm 41 · thấy… nên')],
}
def quiz(k):
    a = k-4 if k!=43 else 41
    qs=''.join(f'<div class="qq"><div class="ko q">{i}. {U(q)}</div><div class="ops ko">{"".join(f"<span>{N[j]} {o}</span>" for j,o in enumerate(ops))}</div><div class="ans">Đáp án {N[c-1]} — {why}.</div></div>' for i,(q,ops,c,why) in enumerate(QZ[k],1))
    return f'<section class="qb"><h3>✍️ Làm thử · ôn nhóm {a:02d}–{k:02d} <small>chọn đáp án gần nghĩa nhất với phần gạch chân</small></h3><div class="qg">{qs}</div></section>'
intro = '''<section><span class="tag">NGỮ PHÁP ĐỒNG NGHĨA · CÂU 3–4</span> <span class="tag t">43 nhóm · 111 mẫu</span>
<h1>Ngữ pháp câu 3–4 <span class="ko">의미가 가장 비슷한 것</span></h1>
<p class="lead">Câu 3–4 gạch chân một ngữ pháp, hỏi đáp án nào <b>gần nghĩa nhất</b> (2 điểm/câu). Học theo <b>nhóm</b>: nhớ cả nhóm “bằng nhau” thì nhìn đáp án là nhận ra ngay. Nhãn <b style="color:#1f8a5b">=</b> thay thế thoải mái · <b style="color:#a8620a">≈</b> thay được có điều kiện (đọc dòng 💡) · <b style="color:#b3261e">≠</b> giống nhau một phần, không thay cho nhau. Cứ khoảng 5 nhóm có một ô làm thử.</p></section>'''
blocks = intro
for i,g in enumerate(d['34'],1):
    blocks += card(g)
    if i in QZ: blocks += quiz(i)
blocks += '<section class="cta"><div class="qrw">'+qr+'</div><div><b class="big">Học xong rồi, làm đề vẫn sai?</b><br>Nhắn Zalo cho Nari, gửi câu bạn chưa hiểu — cô giải thích và gợi ý lộ trình ôn TOPIK phù hợp với bạn. Muốn tự luyện đề thật có chấm điểm thì vào <b>naritopik.com</b>.</div></section>'
X2 = X + '''
.gc{background:transparent}.gc td{background:transparent!important}.gc tr:nth-child(even) td{background:rgba(240,236,250,.45)!important}
.gc .tip{background:rgba(255,248,230,.8)}
.qb{border:1px solid #d9d1ef;background:rgba(244,241,251,.8);border-radius:3mm;padding:2.2mm 3mm;margin-bottom:2.6mm}
.qb h3{font-size:9.8pt;color:var(--t);margin-bottom:1.2mm}.qb h3 small{font-weight:500;color:#6a6585;font-size:8.4pt;margin-left:1mm}
.qg{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.qq .q{font-size:9.6pt;line-height:1.5}.qq u{text-underline-offset:2px;font-weight:700}
.qq .ops{font-size:9.2pt}
'''
html=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Ngữ pháp TOPIK II câu 3–4 · Hàn ngữ Nari</title>{FONTS}<style>{CSS}{X2}</style>{CSS34}</head><body>
<template id="tpl">{PAGE}</template><div id="flow" style="position:absolute;left:-9999px;width:180mm">{blocks}</div>{JS}</body></html>'''
(W/'ngu-phap-cau-3-4.html').write_text(html)
