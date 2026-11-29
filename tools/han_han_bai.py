"""Sinh bài SEO /tu-vung-han-han-topik/ từ dữ liệu app Hán Hàn (han-han/data.js, chép từ kho nari-giaoan).
Số liệu (số từ, số gốc, lượt ra đề, bảng 100 gốc / 30 từ) tự tính lại mỗi lần build → chép data.js mới là bài tự cập nhật.
Ghi ra noi-dung/40-tu-vung-han-han.html (file sinh ra — sửa lời văn ở đây, không sửa file đó).
Gọi từ tools/build.py trước build_noi_dung()."""
import json, os, html, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'noi-dung', '40-tu-vung-han-han.html')
PATH = '/tu-vung-han-han-topik/'


def esc(s):
    return html.escape(str(s), quote=True)


def so(n):
    return f'{n:,}'.replace(',', '.')


def nghia(s, k=2):
    out = []
    for p in re.split(r';\s*', s or ''):
        p = p.strip()
        if p and p not in out:
            out.append(p)
    return '; '.join(out[:k])


# Từ Hán Hàn đọc ra âm Hán Việt nhưng tiếng Việt hằng ngày dùng nghĩa khác — lời giải thích viết tay
BAY = [
    ('정보', 'Không phải chuyện gián điệp, 정보 chỉ là <b>thông tin</b> bình thường: 여행 정보 = thông tin du lịch.'),
    ('이용', 'Tiếng Việt “lợi dụng” mang nghĩa xấu, còn 이용 là <b>sử dụng (dịch vụ, phương tiện)</b>: 지하철을 이용하다 = đi tàu điện ngầm.'),
    ('환경', 'Không phải “hoàn cảnh gia đình” mà là <b>môi trường</b>: 환경 보호 = bảo vệ môi trường.'),
    ('자신', 'Nghĩa là <b>bản thân, chính mình</b>. Gặp rất nhiều trong bài đọc từ câu 30 trở đi.'),
    ('경우', 'Nghĩa là <b>trường hợp</b>: -는 경우에 = trong trường hợp…'),
    ('공부', 'Nghĩa là <b>học, học bài</b>. Từ quen từ sơ cấp nhưng âm Hán Việt dễ làm em nghĩ sang võ thuật.'),
    ('시장', 'Trong bài kinh tế là “thị trường”, nhưng ở đề nghe và đọc phần đầu 시장 thường là <b>cái chợ</b>.'),
    ('운동', 'Thường là <b>tập thể dục, thể thao</b>; trong bài xã hội mới có nghĩa “phong trào”.'),
    ('직장', 'Tiếng Việt không dùng từ này. Nghĩa là <b>nơi làm việc, chỗ làm</b>.'),
    ('인기', 'Nghĩa là <b>được yêu thích, nổi tiếng</b>: 인기가 많다 = được nhiều người thích.'),
]

FAQ = [
    ('Từ Hán Hàn chiếm bao nhiêu trong đề TOPIK II?',
     'Trong kho đề TOPIK II thật Nari thống kê có {tu} từ Hán Hàn khác nhau, viết từ {goc} chữ Hán. Từ càng khó (bài đọc xã hội, kinh tế, khoa học) thì càng nhiều từ Hán Hàn.'),
    ('Có cần biết chữ Hán mới học được từ Hán Hàn không?',
     'Không cần viết được chữ Hán. Em chỉ cần nhớ mỗi âm tiết tiếng Hàn ứng với âm Hán Việt nào (학 = học, 생 = sinh). Chữ Hán chỉ để phân biệt các gốc cùng âm như 사 = sự / sử / xã.'),
    ('Nên học bao nhiêu gốc chữ Hán để thi TOPIK II?',
     'Lộ trình của Nari có 1.000 gốc chia 4 giai đoạn. Chỉ 100 gốc đầu trong bảng trên đã có mặt trong {pt_tu}% số từ Hán Hàn và {pt_luot}% lượt xuất hiện trong đề, nên học 100 gốc này trước.'),
    ('Học từ Hán Hàn ở đâu miễn phí?',
     'App Nari Hán Hàn miễn phí, không cần đăng nhập: tra cứu toàn bộ từ trong đề theo gốc chữ Hán, có âm Hán Việt và số lần ra đề, cài được lên màn hình điện thoại.'),
]


def main():
    t = open(os.path.join(ROOT, 'han-han', 'data.js'), encoding='utf-8').read()
    H = json.loads(t[t.index('{'):t.rindex('}') + 1])
    C, W = H['c'], H['w']
    goc = sorted(C.items(), key=lambda x: -x[1][4])
    top = goc[:100]
    ts = {c for c, _ in top}
    n_tu = sum(1 for w in W if ts & set(w[1]))
    luot = sum(w[4] for w in W)
    luot_top = sum(w[4] for w in W if ts & set(w[1]))
    pt_tu, pt_luot = round(100 * n_tu / len(W)), round(100 * luot_top / luot)
    by_c = {}
    for w in sorted(W, key=lambda w: -w[4]):
        if w[3]:
            for c in set(w[1]):
                by_c.setdefault(c, []).append(w)
    wm = {w[0]: w for w in W}
    gd = {}
    for v in C.values():
        gd[v[5]] = gd.get(v[5], 0) + 1
    v = dict(tu=so(len(W)), goc=so(len(C)), pt_tu=pt_tu, pt_luot=pt_luot)

    # bảng 100 gốc
    rows = []
    for i, (c, x) in enumerate(top, 1):
        vd = ' · '.join(f'<span lang="ko">{esc(w[0])}</span> {esc(w[2])}' for w in by_c.get(c, [])[:3])
        rows.append(f'<tr><td>{i}</td><td><span class="hz">{c}</span><br><span lang="ko">{esc(x[0])}</span></td>'
                    f'<td><b>{esc(x[1])}</b> · {esc(x[2])}<div class="vd">{vd}</div></td><td>{so(x[4])}</td></tr>')
    bang_goc = ('<div class="tw"><table class="goc"><thead><tr><th>#</th><th>Gốc</th><th>Hán Việt · nghĩa · từ hay gặp</th>'
                '<th>Lượt ra đề</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')

    # 30 từ ra đề nhiều nhất (bỏ từ chưa có nghĩa)
    tw = [w for w in sorted(W, key=lambda w: -w[4]) if w[3]][:30]
    bang_tu = ('<div class="tw"><table><thead><tr><th>#</th><th>Từ</th><th>Chữ Hán</th><th>Hán Việt</th><th>Nghĩa</th><th>Lượt</th></tr></thead><tbody>'
               + ''.join(f'<tr><td>{i}</td><td lang="ko"><b>{esc(w[0])}</b></td><td class="hz">{esc(w[1])}</td><td>{esc(w[2])}</td>'
                         f'<td>{esc(nghia(w[3]))}</td><td>{so(w[4])}</td></tr>' for i, w in enumerate(tw, 1))
               + '</tbody></table></div>')

    bay = ''.join(f'<li><b lang="ko">{k}</b> {esc(wm[k][1])} · Hán Việt <i>{esc(wm[k][2])}</i>: {s}</li>' for k, s in BAY if k in wm)
    faq = [(q, a.format(**v)) for q, a in FAQ]
    faq_html = ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in faq)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage',
          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}

    meta = {
        'path': PATH, 'nav': 'hh',
        'title': 'Từ vựng Hán Hàn trong đề thi TOPIK II: 100 gốc chữ Hán hay gặp',
        'h1': 'Từ vựng Hán Hàn xuất hiện trong đề thi TOPIK II: 100 gốc chữ Hán gặp nhiều nhất',
        'desc': f'Thống kê {v["tu"]} từ Hán Hàn trong đề TOPIK II thật theo {v["goc"]} gốc chữ Hán. 100 gốc hay gặp nhất kèm âm Hán Việt, nghĩa, số lần ra đề và từ ví dụ.',
        'lead': f'Nari đã đếm từng từ Hán Hàn trong kho đề TOPIK II thật: <b>{v["tu"]} từ</b>, viết từ <b>{v["goc"]} chữ Hán</b>. '
                f'Chỉ <b>100 gốc</b> trong bảng dưới đã có mặt trong <b>{pt_tu}%</b> số từ đó và chiếm <b>{pt_luot}%</b> lượt xuất hiện trong đề.',
        'crumb': [['Trang chủ', '/'], ['Học Hán Hàn', '/hoc-han-han/'], ['Từ vựng Hán Hàn trong đề TOPIK', PATH]],
        'ld': [ld],
        'related': '<div class=related><h2>Học tiếp</h2><div class=grid>'
                   '<a class=card href=/han-han/bai-01/><h3>Bài 1: 10 gốc mở đầu</h3><p>用 使 利 活 動 生 學 行 旅 事 — hơn 50 từ, câu đề thật, bài luyện.</p></a>'
                   '<a class=card href=/han-han/bai-02/><h3>Bài 2: 시간 · 물건</h3><p>運 物 件 發 人 氣 故 間 時 食 — phân biệt 발전 · 발달 · 개발.</p></a>'
                   '<a class=card href=/han-han/><h3>Tra cứu Hán Hàn</h3><p>Tra mọi từ trong đề theo gốc chữ Hán, miễn phí.</p></a>'
                   '<a class=card href=/hoc-han-han/><h3>Cài app lên điện thoại</h3><p>Học mỗi ngày, không cần đăng nhập.</p></a></div></div>',
    }
    body = f'''<style>.hz{{font-size:1.3em;font-weight:700;color:var(--pur,#53468F)}}.goc td:nth-child(2){{text-align:center;white-space:nowrap}}.vd{{font-size:.88em;color:var(--muted,#5f5a78);margin-top:3px}}</style>
<h2>Từ Hán Hàn là gì, vì sao quan trọng với TOPIK II?</h2>
<p>Từ Hán Hàn (한자어) là từ tiếng Hàn gốc chữ Hán. Tiếng Việt cũng có rất nhiều từ Hán Việt, nên người Việt có lợi thế lớn:
nghe <span lang="ko">학생</span> là đoán ra <b>học sinh</b>, nghe <span lang="ko">문제</span> là đoán ra <b>vấn đề</b>.</p>
<p>Ở TOPIK II, bài đọc và bài nghe càng về sau càng nói về xã hội, kinh tế, môi trường, khoa học. Đó là chỗ từ Hán Hàn dày đặc nhất.
Học theo <b>gốc chữ</b> thay vì học từng từ rời: biết một gốc là đoán được cả chục từ trong đề.</p>
<div class="box tip"><b>Số liệu bài này</b>: {v["tu"]} từ Hán Hàn, {v["goc"]} gốc chữ Hán, đếm từ kho đề TOPIK II thật trong app Nari Hán Hàn.
“Lượt ra đề” = số lần các từ chứa gốc đó xuất hiện trong đề.</div>

<h2>Quy luật đoán âm Hán Việt từ tiếng Hàn</h2>
<p>Nhìn phụ âm cuối (받침) của âm tiết tiếng Hàn là đoán được vần Hán Việt khá chắc:</p>
<div class="tw"><table><thead><tr><th>Phụ âm cuối</th><th>Vần Hán Việt</th><th>Ví dụ</th></tr></thead><tbody>
<tr><td lang="ko">ㄱ</td><td>-c, -ch</td><td><span lang="ko">학</span> học · <span lang="ko">국</span> quốc · <span lang="ko">력</span> lực</td></tr>
<tr><td lang="ko">ㄹ</td><td>-t</td><td><span lang="ko">발</span> phát · <span lang="ko">활</span> hoạt · <span lang="ko">물</span> vật</td></tr>
<tr><td lang="ko">ㅂ</td><td>-p</td><td><span lang="ko">업</span> nghiệp · <span lang="ko">법</span> pháp · <span lang="ko">합</span> hợp</td></tr>
<tr><td lang="ko">ㄴ</td><td>-n</td><td><span lang="ko">간</span> gian · <span lang="ko">문</span> vấn · <span lang="ko">분</span> phân</td></tr>
<tr><td lang="ko">ㅁ</td><td>-m</td><td><span lang="ko">감</span> cảm · <span lang="ko">심</span> tâm · <span lang="ko">점</span> điểm</td></tr>
<tr><td lang="ko">ㅇ</td><td>-ng, -nh</td><td><span lang="ko">동</span> động · <span lang="ko">생</span> sinh · <span lang="ko">정</span> định</td></tr>
</tbody></table></div>
<p>Một âm tiếng Hàn có thể ứng với nhiều chữ Hán: <span lang="ko">사</span> = 事 sự, 史 sử, 社 xã… Vì vậy bảng dưới ghi cả chữ Hán để em không nhầm gốc.</p>

<h2>100 gốc chữ Hán gặp nhiều nhất trong đề TOPIK II</h2>
<p>Xếp theo lượt ra đề, gốc nhiều nhất ở trên. Học từ trên xuống: 10 gốc đầu đã gặp trong hàng nghìn câu đề.</p>
{bang_goc}

<h2>30 từ Hán Hàn ra đề nhiều nhất</h2>
<p>Đây là những từ em gần như chắc chắn gặp lại trong đề thi tới, nên thuộc hết trước khi thi.</p>
{bang_tu}

<h2>Bẫy: đọc âm Hán Việt nhưng nghĩa khác tiếng Việt</h2>
<p>Âm Hán Việt giúp đoán nghĩa nhanh, nhưng có những từ tiếng Việt hằng ngày dùng nghĩa khác. Mấy từ dưới đây ra đề nhiều và hay làm em hiểu sai:</p>
<ul>{bay}</ul>

<h2>Học từ Hán Hàn theo lộ trình nào?</h2>
<p>App Nari Hán Hàn chia <b>1.000 gốc</b> hay gặp nhất thành 4 giai đoạn: giai đoạn 1 có {gd.get(1, 0)} gốc, giai đoạn 2 có {gd.get(2, 0)},
giai đoạn 3 có {gd.get(3, 0)}, giai đoạn 4 có {gd.get(4, 0)}. Mỗi bài 10 gốc, khoảng 25 phút:</p>
<ol><li>Đọc âm Hán Việt của từ quen để thấy quy luật.</li><li>Học từng gốc và “gia đình từ” của nó.</li>
<li>Gặp lại từ trong câu đề thật.</li><li>Tự luyện, rồi mở app ôn lại hằng ngày.</li></ol>
<p><a class="btn" href="/han-han/bai-01/">Học Bài 1 ngay ›</a> <a class="btn ghost" href="/han-han/bai-02/">Bài 2</a> <a class="btn ghost" href="/hoc-han-han/">Cài app miễn phí</a></p>

<h2>Câu hỏi thường gặp</h2>
{faq_html}
'''
    open(OUT, 'w', encoding='utf-8').write('<!--' + json.dumps(meta, ensure_ascii=False) + '-->' + body)


if __name__ == '__main__':
    main()
