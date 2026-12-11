import sys; sys.path.insert(0,'.')
import mau
from mau import W, FONTS, CSS, icon, logo, qr, hl, hlv, d
Q = {
'V01_00':('집에 (　　) 손부터 씻었다.',['들어오자마자','들어오거나','들어오려면','들어오더라도'],1,'vừa về đến nhà là rửa tay ngay'),
'V01_01':('그는 무슨 음식을 (　　) 맛있게 먹는다.',['먹든지','먹으려고','먹자마자','먹느라고'],1,'dù ăn món gì cũng ăn ngon lành'),
'V01_02':('장학금을 (　　) 열심히 공부하고 있다.',['받기 위해서','받다가','받거나','받길래'],1,'học chăm để nhận học bổng'),
'V01_03':('날씨가 (　　) 사람들이 밖으로 많이 나온다.',['따뜻해지면','따뜻해지느라고','따뜻해지려고','따뜻해지거나'],1,'hễ trời ấm lên thì người ta ra ngoài nhiều'),
'V01_04':('아무리 (　　) 아침은 꼭 먹어야 한다.',['바쁘더라도','바빠서','바쁘려고','바쁘길래'],1,'dù bận đến mấy cũng phải ăn sáng'),
'V01_05':('오후에 비가 (　　) 우산을 챙겨 가세요.',['오느라고','올 텐데','오는 바람에','오길래'],2,'chiều chắc sẽ mưa nên hãy mang ô; vế sau là lời khuyên → -(으)ㄹ 텐데'),
'V01_06':('아침을 굶고 운동을 (　　) 어지러웠다.',['하든지','하려다가','했더니','하다시피'],3,'tôi nhịn sáng đi tập, kết quả là bị chóng mặt'),
'V01_07':('손님이 오기 전에 음식을 미리 (　　).',['만들어 놓았다','만들 뻔했다','만드는 편이다','만드나 보다'],1,'làm sẵn món ăn trước khi khách đến'),
'V01_08':('우리는 다음 주말에 같이 영화를 (　　).',['본 적이 있다','보기로 했다','보는 편이다','볼 뻔했다'],2,'đã hẹn cuối tuần sau cùng xem phim'),
'V01_09':('길이 너무 미끄러워서 (　　).',['넘어지기로 했다','넘어져 놓았다','넘어질 뻔했다','넘어지려고 했다'],3,'đường trơn quá nên suýt ngã'),
'V01_10':('바쁘더라도 (　　) 꼭 연락하세요.',['문자치고','문자로라도','문자만 못하게','문자야말로'],2,'dù bận thì ít nhất cũng nhắn tin liên lạc'),
'V01_11':('요즘은 커피를 (　　) 녹차를 마신다.',['마신 결과','마시기 십상이고','마시는 대신에','마신 셈 치고'],3,'uống trà xanh thay vì cà phê'),
'V01_12':('바람이 세게 불어서 문이 저절로 (　　).',['열라고 했다','열렸다','열겠냐고 했다','열겠다고 했다'],2,'cửa tự bật mở do gió → bị động -리-'),
}
N='①②③④'
def block(g, i):
    rows=''.join(f'<tr><td class="n">{j}</td><td class="p ko">{w["p"]}</td><td class="m">{w["m"]}</td><td><div class="ex ko">{hl(w["ex"])}</div><div class="vi">{hlv(w["v"])}</div></td></tr>' for j,w in enumerate(g['w'],1))
    q,ops,a,why=Q[g['id']]
    return f'''<section class="grp"><div class="gh"><span class="gn">{i:02d}</span><b>{g["vi"]}</b> <span class="ko gk">{g["ko"]}</span></div>
<table><tr><th>#</th><th>Ngữ pháp</th><th>Nghĩa</th><th>Ví dụ · dịch</th></tr>{rows}</table>
<div class="g2"><div class="nt"><b>Lưu ý:</b> {g["gn"][1]}</div>
<div class="qz"><b>Làm thử:</b> <span class="ko">{q}</span><div class="ops ko">{''.join(f'<span>{N[k]} {o}</span>' for k,o in enumerate(ops))}</div><div class="ans">Đáp án {N[a-1]} — {why}.</div></div></div></section>'''
intro = '''<section class="intro"><span class="tag">NGỮ PHÁP TOPIK II · CÂU 1–2</span> <span class="tag t">13 nhóm · 67 mẫu</span>
<h1>Ngữ pháp câu 1–2 <span class="ko">(　　)에 들어갈 가장 알맞은 것</span></h1>
<p class="lead">Câu 1–2 cho một câu có chỗ trống, chọn ngữ pháp hợp nghĩa nhất (2 điểm/câu). Cách làm: đọc vế trước và vế sau, xác định <b>quan hệ giữa hai vế</b> (thời gian, lý do, điều kiện, mục đích…) rồi mới nhìn đáp án. Tài liệu chia theo 13 nhóm quan hệ đó; mỗi nhóm có bảng mẫu, ví dụ, lưu ý dễ nhầm và một câu làm thử.</p></section>'''
blocks = intro + ''.join(block(g,i) for i,g in enumerate(d['12'],1)) + '''<section class="cta"><div class="qrw">'''+qr+'''</div><div><b class="big">Học xong rồi, làm đề vẫn sai?</b><br>Nhắn Zalo cho Nari, gửi câu bạn chưa hiểu — cô giải thích và gợi ý lộ trình ôn TOPIK phù hợp với bạn. Muốn tự luyện đề thật có chấm điểm thì vào <b>naritopik.com</b>.</div></section>'''
X = '''
main{flex:1;overflow:hidden}
.wm{z-index:5;opacity:1;top:0;left:0;width:100%;height:100%;transform:none}
.wm .lg{position:absolute;left:50%;top:50%;width:105mm;transform:translate(-50%,-50%);opacity:.09}
.wm .rp{position:absolute;inset:-40mm;display:flex;flex-wrap:wrap;align-content:space-around;justify-content:space-around;transform:rotate(-30deg);gap:24mm 14mm}
.wm .rp span{font-size:13pt;font-weight:800;color:rgba(83,70,143,.075);white-space:nowrap;letter-spacing:.5mm}
.grp{margin-bottom:4mm}
.gh{display:flex;align-items:center;gap:2mm;font-size:12.5pt;color:var(--td);margin:1mm 0 1.6mm}
.gn{background:var(--t);color:#fff;font-weight:800;border-radius:1.6mm;padding:.3mm 2mm;font-size:10pt}
.gk{color:var(--t);font-weight:700}
td{background:transparent!important}tr:nth-child(even) td{background:rgba(240,236,250,.45)!important}
td{padding:1.3mm 2.4mm}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;margin-top:1.8mm;font-size:8.8pt;line-height:1.45}
.nt{background:rgba(255,248,230,.8);border:1px solid #f0d58f;border-radius:2.4mm;padding:1.8mm 2.6mm}
.nt b{color:#9a6b00}
.qz{background:rgba(244,241,251,.8);border:1px solid #d9d1ef;border-radius:2.4mm;padding:1.8mm 2.6mm}
.qz b{color:var(--t)} .qz .ko{font-size:9.4pt}
.ops{display:grid;grid-template-columns:1fr 1fr;gap:0 2mm;margin-top:.6mm}
.cta{margin-top:2mm}.cta .qrw{width:22mm;height:22mm;background:#fff;border-radius:2mm;padding:1.4mm;flex:none}.cta .qrw svg{width:100%;height:100%}
.cta .big{font-size:11pt;color:#ffd77a}
footer .ft{font-size:8.4pt}
'''
WM = '<div class="wm"><img class="lg" src="'+icon+'"><div class="rp">'+''.join('<span>HÀN NGỮ NARI · Zalo 0399 214 554</span>' for _ in range(40))+'</div></div>'
PAGE = ('<div class="page"><div class="sheet">'+WM+'<header><img src="'+logo+'"><div class="hinfo"><b>Hàn ngữ Nari · Cô Ngân</b><br>🌐 naritopik.com &nbsp;·&nbsp; 💬 Zalo 0399 214 554</div></header><main></main>'
 '<footer><div class="qr">'+qr+'</div><div class="ft"><b>Quét mã nhắn Zalo cho Nari</b> để hỏi bài và nhận lộ trình ôn TOPIK miễn phí.<br>Tài liệu miễn phí của Hàn ngữ Nari · naritopik.com · vui lòng không bán lại.</div><div class="pg"></div></footer></div></div>')
JS = '''<script>
const T=document.getElementById('tpl').innerHTML, src=[...document.getElementById('flow').children];
function np(){document.body.insertAdjacentHTML('beforeend',T);const ps=document.querySelectorAll('.page');return ps[ps.length-1].querySelector('main')}
document.fonts.ready.then(()=>{let m=np();
for(const b of src){m.appendChild(b);if(m.scrollHeight>m.clientHeight+1&&m.children.length>1){m.removeChild(b);m=np();m.appendChild(b)}}
document.getElementById('flow').remove();const ps=document.querySelectorAll('.page');ps.forEach((p,i)=>p.querySelector('.pg').textContent='Trang '+(i+1)+' / '+ps.length);window.__done=ps.length});
</script>'''
html=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Ngữ pháp TOPIK II câu 1–2 · Hàn ngữ Nari</title>{FONTS}<style>{CSS}{X}</style></head><body>
<template id="tpl">{PAGE}</template><div id="flow" style="position:absolute;left:-9999px;width:180mm">{blocks}</div>{JS}</body></html>'''
(W/'ngu-phap-cau-1-2.html').write_text(html)
