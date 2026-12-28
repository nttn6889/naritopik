"""Thẻ “Học sâu” trong trang từng ngữ pháp /ngu-phap-tieng-han/ (cô 28/12). ngu_phap_seoul.py gọi the(n).

Mẫu nào có file data/ngu-phap-hoc-sau/<số mẫu>.json thì trang mẫu đó có 2 thẻ: Bài học · Học sâu (link #hoc-sau). Không có file thì trang giữ nguyên.
- th: tình huống {bt biểu tượng, ten, y, cum [[Hàn, Việt]], vd [[câu ⟦tô⟧, dịch, nguồn]]}
- duoi: [đuôi, nghĩa, câu ⟦tô⟧, dịch], duoi_ten = tên mục nếu không phải “Đuôi câu hay đi cùng” · nham: {ten, y, cau [[o|x, câu, dịch/lý do, mã từ điển?]]} · tuc: [tục ngữ, nghĩa]
- bt: k = go (ô [[đáp án|cách khác]]: [câu, dịch, mẹo, nguồn]) · chon ([đề, lựa chọn, số đáp án từ 0, giải thích, nguồn]) · noi ([đề, câu Hàn, dịch])
- Nguồn: mã mục 한국어기초사전 (câu giữ nguyên văn; bài điền chỉ đục ô) | “tự soạn” | “Đề TOPIK II kỳ …”. Trang công khai: KHÔNG chép câu, bài tập trong sách Seoul, 경희.
- Kiểm: python3 tools/ngu_phap_cong_khai/hoc_sau_kiem.py (kho nari-giaoan).
"""
import json, os, re
from html import escape

THU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../data/ngu-phap-hoc-sau')
E = lambda s: escape(s, quote=True)
dam = lambda s: re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', E(s))
to = lambda s: re.sub(r'⟦(.*?)⟧', r'<mark>\1</mark>', E(s))
noi = lambda s: E(re.sub(r'[⟦⟧]|\([^)]*\) ?|(가|나|남자|여자): ', '', re.sub(r'\[\[([^|\]]*).*?\]\]', r'\1', s)).strip())
nghe = lambda s: f'<button class="say" data-say="{noi(s)}" aria-label="Nghe">🔊</button>'
nguon = lambda m: f'<small class="ng">{E(m)}</small>' if m.startswith('Đề') else ''


def luot(h, tach=' 나: '):
    return h.replace(tach, '<br>' + tach.strip() + ' ')


def cau(ko, vi, ma):
    return f'<li>{nghe(ko)}<div><span class="ko" lang="ko">{luot(to(ko))}</span>{nguon(ma)}<span class="hd"><span>{luot(E(vi), " B: ")}</span></span></div></li>'


def bai(i, b):
    li = ''
    for j, c in enumerate(b['cau']):
        so = f'<b class="s">{j + 1}</b>'
        if b['k'] == 'go':
            c = c + [''] * (4 - len(c))
            o = lambda m: f'<input data-d="{m[1]}" size="{max(9, round(len(m[1].split("|")[0]) * 1.7))}" lang="ko" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Ô điền"><em class="da ko" lang="ko">{m[1].split("|")[0]}</em>'
            h = luot(re.sub(r'\[\[(.*?)\]\]', o, E(c[0])))
            h = re.sub(r'\(([^()]*[가-힣][^()]* \+ [^()]*)\)', r'<small class="gd">(\1)</small>', h)
            li += f'<li class="c">{so}<div><div class="ko" lang="ko">{h}</div>{nguon(c[3])}' + (f'<p class="gt">💡 {E(c[2])}</p>' if c[2] else '') + (f'<span class="hd"><span>{luot(E(c[1]), " B: ")}</span></span>' if c[1] else '') + '</div></li>'
        elif b['k'] == 'chon':
            c = c + [''] * (5 - len(c))
            op = ''.join(f'<button class="op ko" lang="ko" data-v="{int(k == c[2])}">{"①②③④"[k]} {E(x)}</button>' for k, x in enumerate(c[1]))
            de = to(c[0]).replace('\n', '<br>').replace('( )', '<u>&emsp;&emsp;&emsp;</u>')
            li += f'<li class="c">{so}<div><div class="ko" lang="ko">{de}</div>{nguon(c[4])}<div class="ops{" dai" if b.get("dai") else ""}">{op}</div><p class="gt">💡 {E(c[3])}</p></div></li>'
        else:
            v = f'<br><small>{E(c[2])}</small>' if len(c) > 2 else ''
            li += f'<li>{so}<div><div>{E(c[0])}</div><div class="gy"><button class="nut" data-gy>Xem câu gợi ý</button><p>{nghe(c[1])}<span class="ko" lang="ko">{E(c[1])}</span>{v}</p></div></div></li>'
    nut = {'go': '<button class="nut dac" data-kt>Kiểm tra</button><button class="nut" data-xem>Xem đáp án</button><button class="nut" data-lai>Làm lại</button><b class="diem" aria-live="polite"></b>',
           'chon': '<button class="nut" data-lai>Làm lại</button><b class="diem" aria-live="polite"></b>'}.get(b['k'], '')
    return f'<section class="lt" data-k="{b["k"]}"><h3><span class="s">{i}</span>{E(b["ten"])}</h3><p class="y">{E(b["de"])}</p><ol class="{"luoi" if b.get("luoi") else ""}">{li}</ol>' + (f'<p class="hang">{nut}</p>' if nut else '') + '</section>'


def the(n):
    f = os.path.join(THU, f'{n}.json')
    if not os.path.exists(f):
        return None
    D = json.load(open(f, encoding='utf-8'))
    h2 = lambda i, k, v: f'<h2 id="hs{i}"><span class="ko">{k}</span> {v}</h2>'
    th = ''.join(f'<section class="th"><h3><span class="tranh">{t["bt"]}</span>{i}. {E(t["ten"])}</h3><p class="y">{dam(t["y"])}</p><ul class="cum">'
                 + ''.join(f'<li><b class="ko" lang="ko">{E(a)}</b> {E(b)}</li>' for a, b in t['cum']) + '</ul><ul class="cv">' + ''.join(cau(*c) for c in t['vd']) + '</ul></section>' for i, t in enumerate(D['th'], 1))
    duoi = ''.join(f'<li><div><b class="ko" lang="ko">{E(a)}</b><span>{E(b)}</span></div><div>{nghe(c)}<span class="ko" lang="ko">{to(c)}</span><br><small>{E(d)}</small></div></li>' for a, b, c, d in D['duoi'])
    nham = ''.join(f'<section class="nh"><h3 class="ko">{E(x["ten"])}</h3><p class="y">{dam(x["y"])}</p><ul>' + ''.join(
        f'<li class="{c[0]}"><b>{"✓" if c[0] == "o" else "✗"}</b><div><span class="ko" lang="ko">{E(c[1])}</span><small>{E(c[2])}</small></div></li>' for c in x['cau']) + '</ul></section>' for x in D['nham'])
    tuc = f'<p class="tuc"><b class="ko" lang="ko">{E(D["tuc"][0])}</b>{E(D["tuc"][1])}</p>' if D.get('tuc') else ''
    body = f'''<p class="giai">{dam(D["tom"])}</p>
<p class="hang nhay"><button class="nut" data-toi="hs1">Tình huống</button><button class="nut" data-toi="hs2">{"Dạng hay gặp" if D.get("duoi_ten") else "Đuôi câu"}</button><button class="nut" data-toi="hs3">Dễ nhầm</button><button class="nut" data-toi="hs4">Luyện tập</button></p>
{h2(1, "상황", f"{len(D['th'])} tình huống hay dùng")}<p class="hang"><button class="nut" data-dich>Mở hết bản dịch</button></p>{th}
{h2(2, "활용", E(D.get("duoi_ten", "Đuôi câu hay đi cùng")))}<ul class="du">{duoi}</ul>
{h2(3, "비교", "Phân biệt, tránh nhầm")}<div class="nhs">{nham}</div>{tuc}
{h2(4, "연습", f"Luyện tập: {len(D['bt'])} bài")}{"".join(bai(i, b) for i, b in enumerate(D["bt"], 1))}
<p class="nguon">Câu ví dụ và câu điền tiếng Hàn lấy từ <a href="https://krdict.korean.go.kr/" rel="noopener">한국어기초사전</a>, Viện Quốc ngữ Hàn Quốc (국립국어원), giấy phép <a href="https://creativecommons.org/licenses/by-sa/2.0/kr/" rel="license noopener">CC BY-SA 2.0 KR</a>; Nari TOPIK dịch, tô màu, đục ô trống, phần này dùng cùng giấy phép. Câu đề thật có ghi kỳ thi và số câu (đề TOPIK II do 국립국제교육원 công khai). Các câu còn lại do Nari TOPIK tự soạn.</p>'''
    return CSS, body, JS


CSS = '''<style>
.tabs{display:flex;gap:8px;margin:16px 0 4px}.tabs button{flex:1;max-width:260px;border:2px solid var(--v);background:#fff;color:var(--v);border-radius:12px;padding:10px 14px;font:700 17px "Be Vietnam Pro",sans-serif;cursor:pointer}.tabs button[aria-selected=true]{background:var(--v);color:#fff}
html:not(.js) .tabs,.js .tam:not(.hien){display:none}
.hs{font-size:17px;line-height:1.6}.hs .giai{margin-top:14px}.hs h2{scroll-margin-top:120px}.hs h3{margin:0;font-size:19px;line-height:1.4;color:var(--vd);display:flex;gap:10px;align-items:center}.hs .y{margin:5px 0 10px}.hs small{font-size:15px;color:#5b5478}
.hs .hang{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}.hs .dac{background:var(--v);color:#fff}.hs .dac:hover{background:var(--vd)}
.hs ul,.hs ol{list-style:none;margin:0;padding:0}.hs mark{background:#fff3c4;color:var(--vd);font-weight:700;border-radius:3px;padding:0 2px}
.hs .say{border:1px solid #ddd4f3;background:#fff;border-radius:8px;padding:2px 7px;font-size:15px;margin-right:9px;cursor:pointer;flex:none}
.hs .th,.hs .lt{border:1.5px solid #e2d6f6;border-radius:16px;padding:16px 18px;margin:14px 0}.hs .tranh{font-size:25px}
.hs .cum{display:flex;flex-wrap:wrap;gap:8px}.hs .cum li{background:#f5f0fd;border-radius:9px;padding:4px 12px;font-size:16px}.hs .cum b{color:var(--v);font-size:18px}
.hs .cv li{display:flex;align-items:flex-start;padding:11px 0 0}.hs .cv li .ko{font-size:19.5px}.hs .cv li>div{min-width:0}
.hs .hd{display:block;margin-top:4px;cursor:pointer}.hs .hd>span{display:inline-block;border-radius:6px;padding:1px 10px;font-size:16.5px;color:#40395a}.js .hs .hd:not(.mo)>span{background:#ece5f9;color:transparent;user-select:none}
.hs .ng{display:block;font-weight:600;color:#1f43a3!important}
.hs .du li{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:4px 20px;padding:11px 0;border-bottom:1px solid #eee9f8}.hs .du li>div:first-child b{display:block;color:var(--v);font-size:18.5px}.hs .du li>div:last-child .ko{font-size:18.5px}
.hs .nhs{display:grid;grid-template-columns:1fr 1fr;gap:14px}.hs .nh{background:#faf8ff;border-radius:16px;padding:15px 18px}.hs .nh li{display:flex;gap:10px;padding:5px 0}.hs .nh li>b{flex:none;color:#147a43;font-size:18px}.hs .nh .x>b{color:#c0262d}.hs .nh .x .ko{text-decoration:line-through;text-decoration-color:#c0262d}.hs .nh small{display:block}.hs .nh li .ko{font-size:18.5px}
.hs .tuc{background:#fff8e1;border-radius:14px;padding:14px 18px;margin:16px 0 0}.hs .tuc b{display:block;font-size:20px;color:var(--vd)}
.hs .lt li{display:flex;gap:11px;padding:11px 0;border-top:1px solid #eee9f8}.hs .lt li>div{flex:1;min-width:0}.hs .lt li .ko{font-size:19px;line-height:1.75}.hs .s{flex:none;min-width:28px;height:28px;border-radius:50%;background:#e6d9fb;color:#5a1fa8;display:grid;place-items:center;font-size:15px;font-weight:700}.hs h3 .s{background:var(--v);color:#fff}
.hs .luoi{display:grid;grid-template-columns:1fr 1fr;column-gap:26px}
.hs input{font:500 18px "Noto Sans KR",sans-serif;color:var(--ink);border:0;border-bottom:2px solid var(--v);background:#f8f4ff;border-radius:6px 6px 0 0;padding:3px 8px;max-width:100%;text-align:center}.hs input.d{background:#dff5e6;border-color:#147a43}.hs input.sai{background:#fde4e4;border-color:#c0262d}
.hs .da,.hs .gt{display:none}.hs .da{font-style:normal;font-weight:700;color:#147a43;margin:0 6px}.hs .xong .da{display:inline}.hs .xong .gt{display:block}.hs .gt{margin:4px 0 0;font-size:16px;color:#40395a}
.hs .gd{white-space:nowrap}.hs .ko{word-break:keep-all;overflow-wrap:anywhere}.hs .ops{display:flex;flex-wrap:wrap;gap:8px;margin-top:7px}.hs .ops.dai{flex-direction:column}
.hs .op{border:1.5px solid #cdbcec;background:#fff;color:var(--ink);border-radius:10px;padding:6px 14px;font-size:18px;cursor:pointer;text-align:left}.hs .op:hover{background:#f5f0fd}.hs .xong .op{cursor:default}.hs .xong .op[data-v="1"]{background:#dff5e6;border-color:#147a43;font-weight:700}.hs .xong .op.sai{background:#fde4e4;border-color:#c0262d}
.hs .diem{color:#147a43;font-size:17px}.hs .gy{margin-top:6px}.hs .gy p{margin:6px 0 0}.js .hs .gy:not(.mo) p{display:none}
@media(max-width:760px){.hs h2{scroll-margin-top:90px}.hs .th,.hs .lt{padding:13px 12px}.hs .nhs,.hs .luoi,.hs .du li{grid-template-columns:minmax(0,1fr)}.hs .gd{white-space:normal}.tabs button{max-width:none}}
</style>'''

JS = r'''<script>(function(){var Q=function(s,r){return[].slice.call((r||document).querySelectorAll(s))},hs=document.getElementById('hoc-sau-tam');
function mo(t){Q('.tam').forEach(function(x){x.classList.toggle('hien',x.dataset.t===t)});Q('.tabs button').forEach(function(x){x.setAttribute('aria-selected',x.dataset.t===t)})}
function theo(){mo(location.hash==='#hoc-sau'?'sau':'bai')}theo();addEventListener('hashchange',theo);
Q('.tabs button').forEach(function(b){b.onclick=function(){mo(b.dataset.t);history.replaceState(null,'',b.dataset.t==='sau'?'#hoc-sau':location.pathname+location.search)}});
function g(s){return s.normalize('NFC').replace(/[\s.!?~]/g,'')}
function diem(B){var c=Q('.c',B),d=Q('.c.dung',B).length,x=Q('.c.xong,.c.dung',B).length;B.querySelector('.diem').textContent=x?'Đúng '+d+'/'+c.length:''}
function cham(B){Q('.c',B).forEach(function(c){if(c.classList.contains('xong'))return;var o=Q('input',c),tot=o.every(function(i){return i.dataset.d.split('|').some(function(a){return g(a)===g(i.value)})});
o.forEach(function(i){i.className=!i.value.trim()?'':tot?'d':'sai'});c.classList.toggle('dung',tot)});diem(B)}
hs.addEventListener('click',function(e){var t=e.target,b;if(t.closest('.say'))return;
if(b=t.closest('.hd')){if(!String(getSelection()))b.classList.toggle('mo');return}
if(!(b=t.closest('button')))return;var B=b.closest('.lt'),D=b.dataset;
if(D.toi)document.getElementById(D.toi).scrollIntoView({behavior:'smooth'});
else if('dich'in D){var m=!D.dich;D.dich=m?'1':'';b.textContent=(m?'Che':'Mở')+' hết bản dịch';Q('.cv .hd',hs).forEach(function(x){x.classList.toggle('mo',m)})}
else if('gy'in D){b.textContent=b.parentNode.classList.toggle('mo')?'Che câu gợi ý':'Xem câu gợi ý'}
else if('kt'in D)cham(B);
else if('xem'in D){cham(B);Q('.c',B).forEach(function(c){c.classList.add('xong')});diem(B)}
else if('lai'in D){Q('.c',B).forEach(function(c){c.classList.remove('xong','dung')});Q('input',B).forEach(function(i){i.value='';i.className=''});Q('.op',B).forEach(function(o){o.classList.remove('sai')});diem(B)}
else if(b.classList.contains('op')){var c=b.closest('.c');if(c.classList.contains('xong'))return;c.classList.add('xong');if(D.v==='1')c.classList.add('dung');else b.classList.add('sai');diem(B)}});
hs.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.isComposing&&e.target.matches('input'))cham(e.target.closest('.lt'))})})()</script>'''
