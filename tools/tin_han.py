#!/usr/bin/env python3
"""Seri "Hàn Quốc có gì mới?" /han-quoc-co-gi-moi/ (cô 31/12): data/tin-han/NNN-<slug>.json → noi-dung/82-tin-han-*.html.
Trên là tin tiếng Việt (ai cũng đọc được), dưới là bài học như loạt "Đọc báo Hàn cùng cô": nguyên văn + dịch, từ vựng, bài tập.
Dùng: python3 tools/tin_han.py && python3 tools/build.py. Chỉ dùng bài 공공누리 제1유형, luôn ghi nguồn."""
import glob, html, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = '/han-quoc-co-gi-moi/'
e = lambda s: html.escape(s, quote=False)
CSS = '''<style>
.th-n{border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin:0 0 14px}.th-n h3{margin:0 0 6px;font-size:19px}.th-n p{margin:0}
.th-lk{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 20px}.th-lk a,.th-nut{display:inline-flex;align-items:center;font:600 16px 'Be Vietnam Pro',sans-serif;min-height:44px;padding:8px 18px;border:1.5px solid var(--pur);border-radius:22px;background:#fff;color:var(--pur);text-decoration:none;cursor:pointer}.th-nut[aria-pressed=true]{background:var(--pur);color:#fff}
.th-d{border-left:4px solid #D4A843;padding:2px 0 2px 16px;margin:0 0 22px}.th-d .k{font-size:19px;line-height:1.75;font-weight:600;word-break:keep-all;margin:0}.th-d .v{margin:6px 0 0;color:var(--muted)}.th-an .v:not(.mo){filter:blur(6px);cursor:pointer;user-select:none}
.th-t{width:100%;border-collapse:collapse;margin:0 0 22px}.th-t td{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}.th-t td:first-child{font-weight:700;color:var(--pur);word-break:keep-all;width:46%}
.th-b{border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:0 0 14px}.th-b p{margin:0 0 6px;word-break:keep-all}.th-b .o{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.th-b button{font:600 17px 'Noto Sans KR',sans-serif;min-height:44px;padding:8px 18px;border:1.5px solid var(--line);border-radius:12px;background:#fff;color:var(--ink);cursor:pointer}.th-b .d{border-color:var(--ok);background:#eaf6ee}.th-b .s{border-color:var(--red);background:#fdeeee}.th-b .g{margin:10px 0 0}
</style>'''
JS = '''<script>(function(){var b=document.getElementById('thche'),d=document.getElementById('thdoc');b.onclick=function(){var a=d.classList.toggle('th-an');b.setAttribute('aria-pressed',a);d.querySelectorAll('.mo').forEach(function(x){x.classList.remove('mo')})};
d.addEventListener('click',function(ev){if(ev.target.classList.contains('v'))ev.target.classList.add('mo')});
document.querySelectorAll('.th-b').forEach(function(q){q.querySelectorAll('button').forEach(function(n,i){n.onclick=function(){q.querySelectorAll('button').forEach(function(x){x.classList.remove('s')});n.classList.add(i==q.dataset.d?'d':'s');if(i==q.dataset.d)q.querySelector('.g').hidden=false}})})})()</script>'''

def ghi(ten, meta, body): open(os.path.join(R, 'noi-dung', ten), 'w', encoding='utf-8').write('<!--' + json.dumps(meta, ensure_ascii=False) + '-->' + body)

def main():
    ds = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(R, 'data/tin-han/*.json')))]
    for J in ds:
        p = f'{G}{J["slug"]}/'; bt = J['bai_tap']
        da = [ord(x) - 65 for x in re.findall(r'\d-([A-D])', bt['dap_an'])]; assert len(da) == len(bt['cau']) == len(J['giai'])
        o = lambda s: e(s).replace('(   )', '( ______ )')
        b = CSS + f'''<div class="th-lk"><a href="#tin-nhanh">📰 Chỉ đọc tin</a><a href="#hoc-tieng-han">📚 Học tiếng Hàn qua tin này</a></div>
<h2 id="tin-nhanh">Tin nhanh bằng tiếng Việt</h2>''' + ''.join(f'<div class="th-n"><h3>{e(a)}</h3><p>{e(c)}</p></div>' for a, c in J['tin']) + '<h2>Hiểu thêm</h2>' + ''.join(f'<div class="th-n"><h3>{e(a)}</h3><p>{e(c)}</p></div>' for a, c in J['hieu_them'])
        b += f'''<h2 id="hoc-tieng-han">Đọc nguyên văn báo Hàn</h2><p><b lang="ko">{e(J["tieu_de_ko"])}</b></p><p>Em đọc tiếng Hàn trước rồi mới xem bản dịch. Bấm “Che bản dịch” để tự thử sức, chạm vào dòng mờ để xem từng câu.</p><p><button class="th-nut" id="thche" type="button" aria-pressed="false">Che bản dịch</button></p><div id="thdoc">''' + ''.join(f'<div class="th-d"><p class="k" lang="ko">{e(k)}</p><p class="v">{e(v)}</p></div>' for k, v in J['doc']) + '</div>'
        for g in J['tu']: b += f'<h2>{e(g["ten"])}</h2><table class="th-t">' + ''.join(f'<tr><td lang="ko">{e(k)}</td><td>{e(v)}</td></tr>' for k, v in g['ds']) + '</table>'
        b += '<h2>Bài tập: chọn từ điền vào chỗ trống</h2>' + ''.join(f'<div class="th-b" data-d="{d}"><p><b>{i}. <span lang="ko">{o(k)}</span></b></p><p>{o(v)}</p><div class="o">' + ''.join(f'<button type="button" lang="ko">{e(w)}</button>' for w in bt['chon']) + f'</div><p class="g" hidden>✅ {e(g)}</p></div>' for i, ((k, v), d, g) in enumerate(zip(bt['cau'], da, J['giai']), 1))
        b += f'<h2>Nguồn</h2><p>Bài gốc: <a href="{J["link"]}" rel="nofollow noopener" target="_blank">{e(J["nguon"])}</a>, giấy phép <span lang="ko">공공누리 제1유형 (출처표시)</span>. Tóm tắt, bản dịch tiếng Việt, từ vựng và bài tập: Nari TOPIK.</p><p><a href="{G}">← Xem các tin khác của “Hàn Quốc có gì mới?”</a></p>' + JS
        ghi(f'82-tin-han-{J["so"]:03d}.html', {'path': p, 'nav': 'tin', 'title': J['title'], 'h1': J['h1'], 'desc': J['desc'], 'lead': J['tom_tat'], 'crumb': [['Trang chủ', '/'], ['Hàn Quốc có gì mới?', G], [f'#{J["so"]}', p]]}, b)
    the = ''.join(f'<div class="th-n"><p>#{J["so"]} · {J["ngay"]} · {e(J["chu_de"])}</p><h3><a href="{G}{J["slug"]}/">{e(J["h1"])}</a></h3><p>{e(J["tom_tat"])}</p></div>' for J in reversed(ds))
    ghi('82-tin-han-danh-sach.html', {'path': G, 'nav': 'tin', 'title': 'Hàn Quốc có gì mới? Tin Hàn bằng tiếng Việt', 'h1': 'Hàn Quốc có gì mới?', 'desc': 'Tin Hàn Quốc tóm tắt bằng tiếng Việt, kèm nguyên văn báo Hàn có bản dịch, từ vựng và bài tập cho người học tiếng Hàn, ôn TOPIK II.', 'lead': 'Muốn biết tin thì đọc phần tiếng Việt. Đang học tiếng Hàn thì đọc tiếp nguyên văn báo Hàn, từ vựng và bài tập.', 'crumb': [['Trang chủ', '/'], ['Hàn Quốc có gì mới?', G]]}, CSS + '<h2>Tin mới nhất</h2>' + the)

if __name__ == '__main__': main()
