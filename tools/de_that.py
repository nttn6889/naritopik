"""Sinh trang “Đề thật” kiểu hai trang vở: trái = câu đề gốc, phải = học liệu (Từ vựng · Ngữ pháp · Tách cụm · Giải thích đáp án).
Nguồn: data/de-that/topik-<kỳ>/<phan>-<số>.json (soạn tay / Claude soạn, định dạng xem doc-02.json). File nghe nằm cạnh trang (de-thi-topik/topik-<kỳ>/<slug>/).
Ra: /de-thi-topik/topik-<kỳ>/ (trang đề: mục lục câu + từ vựng gộp) và /de-thi-topik/topik-<kỳ>/<slug>/ (từng câu).
Gọi từ tools/build.py: de_that.build(globals()) — dùng layout/write/crumbs/... của build."""
import json, os, glob, html, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA = os.path.join(ROOT, 'data', 'de-that')
NUM = '①②③④'
PHAN = {'doc': ('Đọc', '읽기', 'đọc'), 'nghe': ('Nghe', '듣기', 'nghe')}


def esc(s):
    return html.escape(str(s), quote=True)


JS = '''<script>(function(){var d=document;d.documentElement.classList.add('js');if(/[?&]nhung/.test(location.search))d.documentElement.classList.add('nhung');
var tabs=[].slice.call(d.querySelectorAll('.tabs a')),panes=[].slice.call(d.querySelectorAll('.pane'));
function show(id){var ok=panes.some(function(p){return p.id===id});if(!ok)id=panes[0].id;
panes.forEach(function(p){p.hidden=p.id!==id});tabs.forEach(function(a){var on=a.getAttribute('href')==='#'+id;a.classList.toggle('on',on);a.setAttribute('aria-selected',on)})}
tabs.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();history.replaceState(null,'',a.getAttribute('href'));show(a.getAttribute('href').slice(1))})});
function h(){show((location.hash||'').slice(1))}h();addEventListener('hashchange',h);
var kq=d.querySelector('.kq'),box=d.querySelector('.ops');
function mark(i,user){var b=box.querySelectorAll('.op');b.forEach(function(x){x.classList.remove('ok','sai')});
var ans=+box.dataset.ans;b[i].classList.add(i===ans?'ok':'sai');
kq.hidden=false;kq.className='kq '+(i===ans?'dung':'nham');
kq.innerHTML=i===ans?'✔ Chính xác! Xem tab <a href="#giai-thich">Giải thích đáp án</a> để hiểu vì sao các đáp án khác sai.':'✘ Chưa đúng. Thử lại, hoặc mở <a href="#giai-thich">Giải thích đáp án</a>.';
kq.querySelector('a').addEventListener('click',function(e){e.preventDefault();history.replaceState(null,'','#giai-thich');show('giai-thich')})}
if(box){box.querySelectorAll('.op').forEach(function(b,i){b.addEventListener('click',function(){mark(i)})});
var sa=d.getElementById('xem-dap-an');if(sa)sa.addEventListener('click',function(){mark(+box.dataset.ans)})}
d.querySelectorAll('.che-nghia').forEach(function(b){b.addEventListener('click',function(){var t=b.closest('.pane');t.classList.toggle('che');b.textContent=t.classList.contains('che')?'Hiện nghĩa':'Che nghĩa'})});
d.addEventListener('click',function(e){var c=e.target.closest('.pane.che td.nghia');if(c)c.classList.toggle('hien');
var s=e.target.closest('.say');if(s&&window.speechSynthesis){var u=new SpeechSynthesisUtterance(s.dataset.say);u.lang='ko-KR';u.rate=.9;speechSynthesis.cancel();speechSynthesis.speak(u)}})})();</script>'''


def load(ky):
    out = []
    for f in sorted(glob.glob(os.path.join(DATA, f'topik-{ky}', '*.json'))):
        out.append(json.load(open(f, encoding='utf-8')))
    out.sort(key=lambda q: (0 if q['phan'] == 'doc' else 1, q['so']))
    return out


def BL(s):
    return esc(s).replace('(    )', '(&nbsp;&nbsp;&nbsp;&nbsp;)')


def say(t):
    return f' <button type="button" class="say" data-say="{esc(t)}" aria-label="Nghe phát âm {esc(t)}">🔊</button>'


def trang_trai(q):
    ph, ph_ko, _ = PHAN[q['phan']]
    h = [f'<div class="gl"><b>TOPIK II · 제{q["ky"]}회</b> · {ph_ko} ({ph}) · <span class="so">{q["so"]}번</span></div>',
         f'<p class="hd ko">※ {BL(q["huong_dan"])}</p><p class="note">{BL(q["huong_dan_vi"])}</p>']
    if q.get('audio'):
        h.append(f'<div class="aud"><audio controls preload="none" src="{esc(q["audio"])}">Trình duyệt chưa hỗ trợ phát âm thanh.</audio>'
                 '<p class="note">Bấm phát và nghe như khi thi. Lời thoại đầy đủ có ở tab “Tách cụm”.</p></div>')
    if q.get('anh'):
        h.append(f'<figure class="anh"><img src="{esc(q["anh"])}" alt="{esc(q.get("anh_alt", ""))}" loading="lazy"></figure>')
        h.append('<div class="qc"><p class="note">Chữ trong ảnh:</p>' + ''.join(
            f'<p class="ko">{esc(a)}</p><p class="note">{esc(b)}</p>' for a, b in zip(q['qc'], q['qc_vi'])) + '</div>')
    if q.get('de'):
        h.append(f'<p class="de ko">{esc(q["de"]).replace("(    )", "<span class=blank>(&nbsp;&nbsp;&nbsp;&nbsp;)</span>")}</p>'
                 f'<p class="note de-vi">{BL(q["de_vi"])}</p>')
    h.append(f'<ol class="ops" data-ans="{q["dap_an"]}">')
    for i, o in enumerate(q['opts']):
        h.append(f'<li><button type="button" class="op" aria-label="Chọn đáp án {i + 1}"><span class="no">{NUM[i]}</span>'
                 f'<span class="ko">{esc(o)}</span></button><small class="note">{esc(q["opts_vi"][i])}</small></li>')
    h.append('</ol><div class="kq" hidden role="status"></div>')
    h.append('<p class="acts"><button type="button" id="xem-dap-an" class="btn-nho">Xem đáp án</button></p>')
    h.append('<p class="nguon">Câu đề trích từ đề thi TOPIK II do Viện Giáo dục Quốc tế Quốc gia Hàn Quốc (NIIED) công bố, dùng để học tập. '
             'Phần giải thích bên phải do cô Ngân soạn.</p>')
    return ('<section class="trang trai" aria-label="Câu đề gốc"><div class="trai-in">' + ''.join(h) + '</div>'
            f'<div class="so-trang">Trang đề · TOPIK II 제{q["ky"]}회 {q["so"]}번</div></section>')


def pane_tu(q):
    rows = ''.join(f'<tr><td class="ko tu">{esc(t[0])}{say(t[0])}</td><td class="loai">{esc(t[1])}</td>'
                   f'<td class="nghia">{esc(t[2])}</td><td class="gc">{esc(t[3])}</td></tr>' for t in q['tu'])
    return (f'<section class="pane" id="tu-vung"><h2>Từ vựng trong câu {q["so"]} đề TOPIK II kỳ {q["ky"]}</h2>'
            '<p class="note">Bấm “Che nghĩa” rồi tự nhớ nghĩa, chạm vào ô để xem lại. Bấm 🔊 để nghe phát âm.</p>'
            '<p class="acts"><button type="button" class="btn-nho che-nghia">Che nghĩa</button></p>'
            '<div class="scroll"><table class="t"><thead><tr><th>Từ</th><th>Loại</th><th>Nghĩa tiếng Việt</th><th>Ghi chú · Hán tự</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></section>')


def pane_np(q):
    h = [f'<section class="pane" id="ngu-phap"><h2>Ngữ pháp trong câu {q["so"]} đề TOPIK II kỳ {q["ky"]}</h2>']
    for g in q['np']:
        vd = ''.join(f'<li><span class="ko">{esc(a)}</span>{say(a)}<br><span class="note">{esc(b)}</span></li>' for a, b in g['vd'])
        h.append(f'<article class="np"><h3 class="ko">{esc(g["mau"])}</h3><p><b>Nghĩa:</b> {esc(g["nghia"])}</p>'
                 f'<p><b>Cấu tạo:</b> {esc(g["cau_tao"])}</p><ul class="vd">{vd}</ul>'
                 f'<p class="luuy"><b>Lưu ý:</b> {esc(g["luu_y"])}</p></article>')
    h.append('<p class="note">Muốn ôn cả nhóm ngữ pháp câu 1–4? Xem <a href="/ngu-phap-topik/cau-1-2/">ngữ pháp TOPIK câu 1–2</a> và <a href="/ngu-phap-topik/cau-3-4/">câu 3–4</a>.</p></section>')
    return ''.join(h)


def pane_tach(q):
    nghe = q['phan'] == 'nghe'
    h = [f'<section class="pane" id="tach-cum"><h2>{"Lời thoại song ngữ và tách cụm" if nghe else "Tách cụm và dịch câu"} · câu {q["so"]}</h2>']
    if nghe:
        h.append('<div class="loi"><h3>Kịch bản bài nghe</h3>' + ''.join(
            f'<div class="dl"><span class="ai">{esc(a)}</span><div><span class="ko">{esc(k)}</span>{say(k)}<div class="note">{esc(v)}</div></div></div>'
            for a, k, v in q['loi_thoai']) + '</div>')
    h.append('<p class="note">Tách câu thành từng cụm theo vai trò, dịch từng cụm rồi ghép lại theo trật tự tiếng Việt.</p>')
    for b in q['tach']:
        rows = ''.join(f'<tr><td class="ko">{esc(a)}</td><td class="loai">{esc(v)}</td><td>{esc(n)}</td></tr>' for a, v, n in b['cum'])
        h.append(f'<div class="tc"><h3>{esc(b["nhan"])}</h3><div class="scroll"><table class="t"><thead><tr><th>Cụm</th><th>Vai trò</th><th>Nghĩa</th></tr></thead><tbody>{rows}</tbody></table></div>'
                 f'<p class="dich"><b>Dịch:</b> {esc(b["dich"])}</p>' + (f'<p class="note">{b["mo_ta"]}</p>' if b.get('mo_ta') else '') + '</div>')
    h.append('</section>')
    return ''.join(h)


def pane_giai(q):
    g = q['giai']
    buoc = ''.join(f'<li><b>{esc(a)}.</b> {b}</li>' for a, b in g['buoc'])
    dh = ''.join(f'<tr><td class="ko">{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in g['dau_hieu'])
    hu = ''.join(f'<tr><td class="ko">{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in g['ho_ung'])
    lt = ''.join(f'<tr class="{"dung" if t == "ĐÚNG" else "sai"}"><td class="no">{esc(n)}</td><td class="ko">{esc(o)}</td>'
                 f'<td class="tt">{esc(t)}</td><td>{esc(w)}</td></tr>' for n, o, t, w in g['loai_tru'])
    return (f'<section class="pane" id="giai-thich"><h2>Giải thích đáp án câu {q["so"]} · loại trừ từng đáp án</h2>'
            f'<p class="dapan">Đáp án đúng: <b>{NUM[q["dap_an"]]} <span class="ko">{esc(q["opts"][q["dap_an"]])}</span></b></p>'
            f'<h3>Cách làm từng bước</h3><ol class="buoc">{buoc}</ol>'
            f'<h3>Dấu hiệu nhận biết</h3><div class="scroll"><table class="t"><thead><tr><th>Dấu hiệu</th><th>Nghĩa</th><th>Cho biết</th></tr></thead><tbody>{dh}</tbody></table></div>'
            f'<h3>Hô ứng (cặp từ – ngữ pháp đi cùng nhau)</h3><div class="scroll"><table class="t"><thead><tr><th>Cặp hô ứng</th><th>Giải thích</th></tr></thead><tbody>{hu}</tbody></table></div>'
            f'<h3>Loại trừ từng đáp án</h3><div class="scroll"><table class="t lt"><thead><tr><th></th><th>Đáp án</th><th></th><th>Vì sao</th></tr></thead><tbody>{lt}</tbody></table></div>'
            f'<div class="meo"><b>💡 Mẹo làm nhanh:</b> {esc(g["meo"])}</div>'
            f'<div class="bay"><b>⚠ Bẫy của câu này:</b> {esc(g["bay"])}</div></section>')


def trang_phai(q):
    tabs = [('tu-vung', '1 · Từ vựng'), ('ngu-phap', '2 · Ngữ pháp'), ('tach-cum', '3 · Tách cụm'), ('giai-thich', '4 · Giải thích')]
    nav = '<nav class="tabs" aria-label="Học liệu câu này">' + ''.join(
        f'<a href="#{i}" role="tab">{t}</a>' for i, t in tabs) + '</nav>'
    return ('<section class="trang phai" aria-label="Học liệu"><div class="gl"><b>Học liệu Nari TOPIK</b> · cô Ngân soạn</div>'
            + nav + '<div class="panes">' + pane_tu(q) + pane_np(q) + pane_tach(q) + pane_giai(q) + '</div>'
            f'<div class="so-trang">Trang học liệu · Nari TOPIK · câu {q["so"]}</div></section>')


def build(B):
    """B = globals() của build.py"""
    layout, write, crumbs, article_ld, UPSELL = B['layout'], B['write'], B['crumbs'], B['article_ld'], B['UPSELL']
    sha, OLD, HASH, TODAY, NGAY, ma_cu, SITE = B['sha'], B['OLD'], B['HASH'], B['TODAY'], B['NGAY'], B['ma_cu'], B['SITE']
    kys = sorted(int(os.path.basename(d).split('-')[1]) for d in glob.glob(os.path.join(DATA, 'topik-*')))

    def xuat(path, title, desc, body, ld):
        t = layout(path, title, desc, body, 'de', ld, 'article')
        h = sha(t)
        d = OLD[path][1] if path in OLD and OLD[path][0] in {h} | ma_cu(t) else TODAY
        HASH[path] = h
        vn = datetime.date.fromisoformat(d).strftime('%d/%m/%Y')
        write(path, t.replace(NGAY + 'VN', vn).replace(NGAY, d), d)

    for ky in kys:
        qs = load(ky)
        hub = f'/de-thi-topik/topik-{ky}/'
        for i, q in enumerate(qs):
            path = f'{hub}{q["slug"]}/'
            seo = q['seo']
            cr, cld = crumbs([('Trang chủ', '/'), ('Đề thi TOPIK', '/de-thi-topik/'), (f'Đề kỳ {ky}', hub), (f'{PHAN[q["phan"]][0]} câu {q["so"]}', path)])
            faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in q['faq']]}
            ald = article_ld(path, seo['title'], seo['desc'])
            ld = [ald, cld, faq]
            if q.get('audio'):
                ld.append({'@context': 'https://schema.org', '@type': 'AudioObject', 'name': f'TOPIK II 제{ky}회 듣기 {q["so"]}번',
                           'contentUrl': SITE + path + q['audio'], 'encodingFormat': 'audio/mpeg', 'inLanguage': 'ko'})
            prv = qs[i - 1] if i else None
            nxt = qs[i + 1] if i + 1 < len(qs) else None
            pn = '<nav class="pn">' + (f'<a href="{hub}{prv["slug"]}/">‹ {PHAN[prv["phan"]][0]} câu {prv["so"]}</a>' if prv else '<span></span>') \
                + f'<a href="{hub}">Tất cả câu đề {ky}</a>' + (f'<a href="{hub}{nxt["slug"]}/">{PHAN[nxt["phan"]][0]} câu {nxt["so"]} ›</a>' if nxt else '<span></span>') + '</nav>'
            lk = ''.join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in q['lien_ket'])
            faqh = '<section class="faq"><h2>Câu hỏi thường gặp</h2>' + ''.join(f'<h3>{esc(a)}</h3><p>{esc(b)}</p>' for a, b in q['faq']) + '</section>'
            body = (f'<link rel="stylesheet" href="/assets/de-that.css?v=2"><div class="wrap dt"><article>{cr}<h1>{esc(seo["h1"])}</h1>'
                    f'<p class="lead">{esc(q["tom_tat"])}</p><div class="meta"><span>✍️ Cô Ngân · Nari TOPIK</span><span>Dạng câu: {esc(q["dang"])}</span><span>Cập nhật {NGAY}VN</span></div>'
                    f'<div class="vo">{trang_trai(q)}{trang_phai(q)}</div>{pn}{faqh}'
                    f'<section class="lk"><h2>Học tiếp</h2><ul><li><a href="{hub}">Từ vựng và đáp án đề TOPIK II kỳ {ky}</a></li>{lk}</ul></section>'
                    f'{UPSELL}</article></div>{JS}')
            xuat(path, seo['title'], seo['desc'], body, ld)

        # trang đề: mục lục câu + từ vựng gộp
        the = ''.join(
            f'<a class="card" href="{hub}{q["slug"]}/"><div class="ic">{"📖" if q["phan"] == "doc" else "🎧"}</div>'
            f'<h3>{PHAN[q["phan"]][0]} câu {q["so"]}: {esc(q["opts"][q["dap_an"]])}</h3><p>{esc(q["dang"])}. Đáp án {NUM[q["dap_an"]]}, từ vựng, ngữ pháp, tách cụm.</p><span class="more">Xem lời giải ›</span></a>'
            for q in qs)
        seen, rows = set(), []
        for q in qs:
            for t in q['tu']:
                if t[0] in seen:
                    continue
                seen.add(t[0])
                rows.append(f'<tr><td class="ko tu">{esc(t[0])}</td><td class="loai">{esc(t[1])}</td><td>{esc(t[2])}</td>'
                            f'<td><a href="{hub}{q["slug"]}/#tu-vung">{PHAN[q["phan"]][0]} câu {q["so"]}</a></td></tr>')
        title = f'Đề thi TOPIK II kỳ {ky} (제{ky}회): đáp án, từ vựng, ngữ pháp từng câu'
        desc = f'Giải chi tiết đề TOPIK II kỳ {ky}: đáp án, từ vựng, ngữ pháp, tách cụm dịch câu và cách loại trừ từng đáp án. Trình bày hai trang như quyển vở.'
        cr, cld = crumbs([('Trang chủ', '/'), ('Đề thi TOPIK', '/de-thi-topik/'), (f'Đề kỳ {ky}', hub)])
        il = {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': f'{PHAN[q["phan"]][0]} câu {q["so"]} đề TOPIK II kỳ {ky}', 'url': SITE + hub + q['slug'] + '/'} for i, q in enumerate(qs)]}
        body = (f'<link rel="stylesheet" href="/assets/de-that.css?v=2"><div class="wrap narrow dt"><article>{cr}<h1>{esc(title)}</h1>'
                f'<p class="lead">Mỗi câu của đề TOPIK II kỳ {ky} (제{ky}회) được trình bày như hai trang vở: bên trái là <b>câu đề gốc</b>, bên phải là <b>học liệu</b> gồm từ vựng, ngữ pháp, tách cụm dịch câu và giải thích đáp án (dấu hiệu, hô ứng, loại trừ).</p>'
                f'<div class="meta"><span>✍️ Cô Ngân · Nari TOPIK</span><span>Cập nhật {NGAY}VN</span></div>'
                f'<h2 id="cau">Các câu đã có lời giải</h2><div class="grid">{the}</div>'
                '<p class="note">Đề được giải dần từng câu. Câu nào xong sẽ có thẻ ở trên và từ vựng của câu đó được thêm vào bảng bên dưới.</p>'
                f'<h2 id="tu-vung-theo-de">Từ vựng theo đề kỳ {ky}</h2><p>Tổng hợp từ vựng của các câu đã giải, kèm link về câu có từ đó.</p>'
                f'<div class="scroll"><table class="t"><thead><tr><th>Từ</th><th>Loại</th><th>Nghĩa</th><th>Gặp ở</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
                f'{UPSELL}</article></div>')
        xuat(hub, title, desc, body, [article_ld(hub, title, desc), cld, il])
