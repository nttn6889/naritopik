"""Ngữ pháp tiếng Hàn theo giáo trình Seoul 1A–4B, trang công khai /ngu-phap-tieng-han/ (cô 26/12). build.py gọi build().

- data/ngu-phap-seoul-ten.json : 273 mẫu [tên, tên rút gọn, cuốn, bài] — chỉ tên mẫu + số bài.
- data/ngu-phap-seoul.txt      : nội dung các mẫu ĐÃ MỞ. Mẫu nào có trong file này thì mục lục mới có link và có trang riêng.
    số|nghĩa ngắn|cách dùng|cách chia (" ; ")|lưu ý (" ; ")      ← lời giải thích tự soạn, KHÔNG chép sách Seoul
    > câu Hàn (⟦…⟧ = chỗ tô) <TAB> câu Việt <TAB> mã mục 한국어기초사전      ← câu ví dụ, giữ nguyên văn từ điển
    > câu Hàn <TAB> câu Việt <TAB> tự soạn      ← từ điển không có câu nào thì Nari tự soạn (cô 27/12); trang ghi rõ, không ghi nguồn từ điển
- Nguồn câu ví dụ: 한국어기초사전 (국립국어원), CC BY-SA 2.0 KR: phải ghi nguồn + giữ cùng giấy phép (khung NGUON cuối bài).
- data/ngu-phap-hoc-sau/<số>.json: có file thì trang mẫu đó thêm thẻ “Học sâu” (cô 28/12), xem ngu_phap_hoc_sau.py.
- Bản nháp lời giải thích đủ 273 mẫu: kho nari-giaoan tools/ngu_phap_cong_khai/soan.txt.
"""
import json, os, re
from html import escape
import ngu_phap_hoc_sau

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
GOC = '/ngu-phap-tieng-han/'
TEN = json.load(open(os.path.join(ROOT, 'data/ngu-phap-seoul-ten.json')))
SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
NGUON = ('<p class="nguon">Câu ví dụ tiếng Hàn: <a href="https://krdict.korean.go.kr/" rel="noopener">한국어기초사전</a>, Viện Quốc ngữ Hàn Quốc (국립국어원), '
         'giấy phép <a href="https://creativecommons.org/licenses/by-sa/2.0/kr/" rel="license noopener">CC BY-SA 2.0 KR</a>. '
         'Nari TOPIK dịch sang tiếng Việt và tô màu phần ngữ pháp; bản dịch câu ví dụ dùng cùng giấy phép này.</p>')
TU = 'tự soạn'
NGUON_TU = '<p class="nguon">Câu ví dụ trong bài này do Nari TOPIK tự soạn.</p>'
NGUON_LAN = '<p class="nguon">Câu có ghi “Nari soạn” do Nari TOPIK tự soạn, không lấy từ từ điển.</p>'


def nguon(ex):
    t = [x[2] == TU for x in ex]
    return NGUON_TU if t and all(t) else NGUON + (NGUON_LAN if any(t) else '')


CSS = '''<style>
.ns{--v:#6a27ae;--vd:#331573;--so:#1f43a3;max-width:1180px;margin:22px auto 44px;background:#fff;border-radius:22px;box-shadow:0 4px 26px rgba(76,40,150,.12);overflow:hidden}
body{background:#f1effc}
.ns .dau{position:relative;background:#f3f0fe;border-bottom:1px solid #ece6fa}.ns .dau>*{position:relative}
.ns .dau::before{content:"";position:absolute;right:0;top:0;height:100%;aspect-ratio:598/154;background:url(/assets/ngu-phap-seoul.jpg) right top/100% 100% no-repeat;-webkit-mask:linear-gradient(90deg,transparent,#000 30%);mask:linear-gradient(90deg,transparent,#000 30%)}
.ns .duong{display:flex;flex-wrap:wrap;gap:4px 9px;padding:14px 28px 0;font-size:15.5px;font-weight:500;color:var(--vd)}.ns .duong a{color:inherit;text-decoration:none}.ns .duong a:hover{text-decoration:underline}
.ns .ten{display:flex;align-items:center;gap:18px;padding:10px 28px 16px}
.ns .bt{flex:none;width:54px;height:54px;border-radius:14px;background:linear-gradient(145deg,#9a4fd6,#6a27ae);display:grid;place-items:center;color:#fff}.ns .bt svg{width:32px}
.ns .ten h1{margin:0;font-size:31px;line-height:1.3;font-weight:800;color:var(--vd);border-left:2px solid var(--vd);padding-left:20px;letter-spacing:0}
.ns .dem{flex:none;display:flex;align-items:center;gap:9px;background:#e6d9fb;color:#5a1fa8;border-radius:999px;padding:7px 18px;font-weight:700}.ns .dem svg{width:22px}
.ns .than{padding:18px 30px 36px}.ns .cg{color:var(--muted);font-size:15.5px;margin:0 0 14px}
.ns .tl{display:inline-block;border:1px solid #9a92b5;border-radius:4px;padding:0 5px;margin-right:2px;font:500 .78em/1.45 "Be Vietnam Pro",sans-serif;color:#4a4366}
.ns .ml{columns:2;column-gap:44px;list-style:none;margin:0;padding:0}.ns .ml li{break-inside:avoid}
.ns .ml li>*{display:flex;align-items:baseline;gap:10px;padding:6px 8px;border-radius:8px;font-size:18px;line-height:1.5;color:var(--ink);text-decoration:none}
.ns .ml a:hover{background:#f1e9fd}.ns .ml .so{flex:none;width:42px;font-weight:700;color:var(--so)}.ns .ml .t{flex:1;min-width:0}.ns .ml .tr{flex:none;font-size:15px}
.ns .ml a .t{font-weight:500;color:var(--v)}.ns .ml .cho,.ns .ml .cho .so,.ns .ml .cho .tl{color:#77718b}
.ns .tb{display:flex;align-items:center;gap:16px;background:linear-gradient(100deg,#5b2aa8,#8a45cf);color:#fff;border-radius:14px;padding:14px 20px}
.ns .tb .so{flex:none;width:58px;height:58px;border-radius:50%;background:var(--vd);border:4px solid #d3b6f5;display:grid;place-items:center;font-size:19px;font-weight:700}
.ns .tb h1{margin:0;font-size:27px;line-height:1.35;letter-spacing:0;color:#fff}.ns .tb .tl{color:#fff;border-color:#fff}.ns .tb .tr{margin-left:auto;white-space:nowrap}
.ns h2{display:flex;gap:12px;align-items:center;font-size:22px;margin:34px 0 10px}.ns h2 .ko{background:var(--v);color:#fff;border-radius:7px;padding:2px 13px;font-size:17px}
.ns .giai{border:2px solid #d9c6f4;border-bottom-width:7px;border-radius:16px;padding:16px 20px;font-size:18px;margin:0}
.ns .chia{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:0;padding:0}.ns .chia li{background:#f5f0fd;border:1px solid #e2d6f6;border-radius:10px;padding:6px 14px;font-size:18px}.ns .chia b{color:var(--v)}
.ns .vd{list-style:none;margin:0;padding:0}.ns .vd li{padding:10px 0;border-bottom:1px solid #eee9f8}.ns .vd .k{display:block;font-size:20px;line-height:1.6;cursor:pointer}.ns .vd mark{background:#fff3c4;color:var(--vd);font-weight:700;border-radius:3px;padding:0 2px}
.ns .vd .say{border:1px solid #ddd4f3;background:#fff;border-radius:8px;padding:2px 7px;font-size:15px;margin-right:9px;cursor:pointer}
.ns .vd .d{display:block;width:fit-content;max-width:100%;margin:5px 0 0 44px;border-radius:6px;padding:1px 10px;font-size:16.5px;cursor:pointer;color:#40395a}
.js .ns .vd li:not(.mo) .d{background:#ece5f9;color:transparent;user-select:none}
.ns .vd i{display:block;font-style:normal;padding-left:44px}
.ns .nut{border:1.5px solid var(--v);background:#fff;color:var(--v);border-radius:999px;padding:5px 16px;font:600 15px "Be Vietnam Pro",sans-serif;cursor:pointer;text-decoration:none}.ns .nut:hover{background:#f1e9fd}
.ns .luu{margin:0;padding:0 0 0 22px;font-size:17.5px}.ns .luu li{margin:7px 0}.ns .nguon{font-size:14px;color:var(--muted);border-top:1px solid #eee9f8;margin:30px 0 0;padding-top:12px}
.ns .bn{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-top:24px}
@media(max-width:760px){.ns{margin:0;border-radius:0}.ns .dau{padding-top:78px}.ns .dau.gon{padding-top:0}.ns .dau::before{height:84px}.ns .dau.gon::before{display:none}.ns .duong{padding:10px 14px 0;font-size:14px}.ns .dau.gon .duong{padding-bottom:10px}
.ns .ten{padding:8px 14px 12px;gap:12px}.ns .bt{width:42px;height:42px;border-radius:11px}.ns .bt svg{width:25px}.ns .ten h1{font-size:20px;padding-left:12px}.ns .dem{position:absolute;left:14px;top:-70px;font-size:14px;padding:4px 12px}.ns .dem svg{width:17px}
.ns .than{padding:14px 12px 28px}.ns .ml{columns:1}.ns .ml li>*{font-size:17px;padding:8px 4px}.ns .tb{flex-wrap:wrap;padding:12px 14px}.ns .tb>div{flex:1;min-width:0}.ns .tb h1{font-size:21px}.ns .tb .tr{margin:0}.ns .vd .d{margin-left:0}.ns .vd i{padding-left:14px}.ns .vd .k{font-size:18px}}
@media(min-width:761px){.ns .dau.gon::before{opacity:.0}.ns .dau.gon .duong{padding-bottom:12px}}
</style>'''
JS = '''<script>document.documentElement.classList.add('js');document.addEventListener('click',function(e){var b=e.target.closest('.say');
if(b){if(window.speechSynthesis){speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(b.dataset.say);u.lang='ko-KR';u.rate=.9;speechSynthesis.speak(u)}return}
var n=e.target.closest('[data-hd]'),L=document.querySelectorAll('.vd li');if(n){var m=n.dataset.hd!=='1';n.dataset.hd=m?'1':'';n.textContent=(m?'Che':'Mở')+' dịch câu ví dụ';L.forEach(function(x){x.classList.toggle('mo',m)});return}
var l=e.target.closest('.vd li');if(l&&!String(getSelection()))l.classList.toggle('mo')})</script>'''

CHO, VAN, CUOI = 'g kk n d tt r m b pp s ss  j jj ch k t p h'.replace('ss  j', 'ss _ j').split(), \
    'a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i'.split(), \
    ' k k k n n n t l k m l l l p l m p p t t ng t t k t p t'.split(' ')


def slug(t):
    """Phiên âm La-tinh giản lược để làm đường dẫn: V-자마자 → v-jamaja."""
    o = ''
    for c in t:
        n = ord(c) - 0xAC00
        if 0 <= n < 11172:
            o += CHO[n // 588].replace('_', '') + VAN[n % 588 // 28] + CUOI[n % 28].strip()
        else:
            o += {'ㄹ': 'l', 'ㄴ': 'n', 'ㅂ': 'b', 'ㄷ': 'd', 'ㅅ': 's', 'ㅎ': 'h', 'ㅡ': 'eu', 'ㅁ': 'm'}.get(c, c)
    return re.sub(r'[^a-z0-9]+', '-', o.lower()).strip('-')[:60].strip('-')


def doc():
    D, g = {}, None
    for i, l in enumerate(open(os.path.join(ROOT, 'data/ngu-phap-seoul.txt')), 1):
        l = l.rstrip('\n')
        if not l or l[0] == '#':
            continue
        if l[0] == '>':
            a = l[1:].strip().split('\t')
            assert len(a) == 3 and all(a), f'ngu-phap-seoul.txt dòng {i}: câu ví dụ cần 3 cột'
            g['ex'].append(a)
        else:
            a = [x.strip() for x in l.split('|')]
            assert len(a) == 5, f'ngu-phap-seoul.txt dòng {i}: cần 5 cột'
            g = D[int(a[0])] = {'nghia': a[1], 'dung': a[2], 'chia': a[3].split(' ; '), 'luu': a[4].split(' ; '), 'ex': []}
    return D


def tl(s):
    return re.sub(r'A/V|[AVN]', r'<span class="tl">\g<0></span>', escape(s))


def hai(n):
    return f'{n:02d}'


def cau(ko, vi, ma=''):
    noi = escape(re.sub(r'[⟦⟧]|(가|나): ', '', ko))
    h = re.sub(r'⟦(.*?)⟧', r'<mark>\1</mark>', escape(ko)).replace(' 나: ', '<i>나: ', 1)
    h += '</i>' if '<i>' in h else ''
    v = escape(vi).replace(' B: ', '<br>B: ', 1) + (' (Nari soạn)' if ma == TU else '')
    return f'<li><span class="k ko" lang="ko"><button class="say" data-say="{noi}" aria-label="Nghe">🔊</button>{h}</span><span class="d">{v}</span></li>'


def build(B):
    D = doc()
    url = {n: f'{GOC}{slug(TEN[n - 1][0])}-{n}/' for n in D}
    bai = []
    for n in sorted(D):
        x = f'{TEN[n - 1][2]} Bài {TEN[n - 1][3]}'
        if x not in bai:
            bai.append(x)
    # ----- mục lục -----
    cr = [('Trang chủ', '/'), ('Ngữ pháp tiếng Hàn', GOC)]
    ld = B.crumbs(cr)[1]
    li = ''
    for n, (t, g, b, l) in enumerate(TEN, 1):
        o = f'<span class="so">{hai(n)}</span><span class="t ko" lang="ko">{tl(g or t)}</span><span class="tr">{b} · Bài {l}</span>'
        li += f'<li><a href="{url[n]}">{o}</a></li>' if n in D else f'<li><span class="cho">{o}</span></li>'
    mo = 'Bấm tên ngữ pháp để học.' if len(D) == len(TEN) else f'<b>Đang mở: {", ".join(bai)}</b>, bấm tên ngữ pháp để học; các bài sau mở dần.'
    body = f'''{CSS}<div class="ns"><div class="dau"><div class="duong"><a href="/">Trang chủ</a><span>›</span><span class="ko">서울대 한국어 1A–4B</span><span>›</span><b>Ngữ pháp</b></div>
<div class="ten"><span class="bt">{SV}<path d="M12 6.500C10 5 7 4.600 3 5v13.500c4-.400 7 0 9 1.500 2-1.500 5-1.900 9-1.500V5c-4-.400-7 0-9 1.500zM12 6.500V20"/></svg></span><h1>Ngữ pháp tiếng Hàn 1A–4B</h1><span class="dem">{SV}<path d="m12 3 9 5-9 5-9-5zM3 12l9 5 9-5M3 16l9 5 9-5"/></svg>{len(TEN)} ngữ pháp</span></div></div>
<div class="than"><p class="cg"><span class="tl">A</span> tính từ · <span class="tl">V</span> động từ · <span class="tl">N</span> danh từ. Thứ tự theo giáo trình 서울대 한국어, bên phải là cuốn và bài. {mo}</p>
<ol class="ml">{li}</ol></div></div>'''
    B.write(GOC, B.layout(GOC, 'Ngữ pháp tiếng Hàn 1A–4B: danh sách 273 mẫu theo giáo trình Seoul',
                          'Danh sách 273 ngữ pháp tiếng Hàn sơ cấp đến trung cấp theo thứ tự giáo trình Seoul 1A–4B: nghĩa, cách dùng, cách chia, câu ví dụ có dịch, lưu ý dễ nhầm.', body, 'npth', [ld]))
    # ----- từng mẫu -----
    ds = sorted(D)
    for k, n in enumerate(ds):
        g, (t, gon, b, l) = D[n], TEN[n - 1]
        ngan = gon or t
        cr = [('Trang chủ', '/'), ('Ngữ pháp tiếng Hàn', GOC), (ngan, url[n])]
        ld = B.crumbs(cr)[1]
        ti = f'Ngữ pháp {ngan}: nghĩa, cách dùng, ví dụ'
        de = f'{ngan} nghĩa là “{g["nghia"]}”. {g["dung"]}'
        de = de if len(de) <= 158 else de[:155].rsplit(' ', 1)[0] + '…'
        nav = lambda m, a, z: f'<a class="nut" href="{url[m]}">{a}<span class="ko" lang="ko">{escape((TEN[m - 1][1] or TEN[m - 1][0]).split(", ")[0])}</span>{z}</a>'
        chia = ''.join('<li class="ko">' + re.sub(r'(→|:) (.*)', r'\1 <b>\2</b>', escape(x)) + '</li>' for x in g['chia'])
        sau = ngu_phap_hoc_sau.the(n)
        mo_the = dong_the = js_the = ''
        if sau:
            mo_the = f'''{sau[0]}<div class="tabs" role="tablist"><button role="tab" data-t="bai" aria-selected="true">📖 Bài học</button><button role="tab" data-t="sau" aria-selected="false">🔎 Học sâu</button></div><div class="tam hien" data-t="bai">'''
            dong_the, js_the = f'</div><div class="tam hs" data-t="sau" id="hoc-sau-tam">{sau[1]}</div>', sau[2]
        body = f'''{CSS}<div class="ns"><div class="dau gon"><div class="duong"><a href="/">Trang chủ</a><span>›</span><a href="{GOC}">Ngữ pháp tiếng Hàn</a><span>›</span><b>{b} · Bài {l}</b></div></div>
<div class="than"><div class="tb"><span class="so">{hai(n)}</span><div><h1 class="ko" lang="ko">{tl(t)}</h1><span>{escape(g["nghia"])}</span></div><span class="tr">{b} · Bài {l}</span></div>{mo_the}
<h2><span class="ko">설명</span> Cách dùng</h2><p class="giai">{escape(g["dung"])}</p>
<h2><span class="ko">활용</span> Cách chia, cách ghép</h2><ul class="chia">{chia}</ul>
<h2><span class="ko">예문</span> Câu ví dụ</h2><p style="margin:0"><button class="nut" data-hd>Mở dịch câu ví dụ</button></p><ul class="vd">{"".join(cau(*x) for x in g["ex"])}</ul>
<h2><span class="ko">주의</span> Lưu ý</h2><ul class="luu">{"".join(f"<li>{escape(x)}</li>" for x in g["luu"])}</ul>
{nguon(g["ex"])}{dong_the}
<div class="bn">{nav(ds[k - 1], "← ", "") if k else "<span></span>"}<a class="nut" href="{GOC}">Mục lục</a>{nav(ds[k + 1], "", " →") if k + 1 < len(ds) else "<span></span>"}</div></div></div>{JS}{js_the}'''
        B.write(url[n], B.layout(url[n], ti, de, body, 'npth', [ld], 'article'))
