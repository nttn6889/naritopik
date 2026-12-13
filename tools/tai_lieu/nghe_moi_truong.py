"""Sinh noi-dung/42-nghe-moi-truong.html (/nghe-topik-chu-de-moi-truong/): câu Nghe TOPIK II đề thật về môi trường – tự nhiên.
Dữ liệu câu lấy từ luyen-de/thi-thu/<kỳ>-nghe.json (file nghe + lời thoại + dịch). Chạy: cd tools/tai_lieu && python3 nghe_moi_truong.py"""
import json, pathlib, html
R = pathlib.Path(__file__).resolve().parents[2]
PATH = '/nghe-topik-chu-de-moi-truong/'
N = '①②③④'

# (kỳ, [các câu dùng chung 1 file nghe], tiêu đề, đề bài tiếng Hàn của từng câu, từ vựng cần nhớ)
BAI = [
 ('102', [3], 'Biểu đồ: người tiêu dùng mua nông sản thân thiện môi trường',
  {3: '다음을 듣고 가장 알맞은 그래프를 고르십시오.'},
  [('친환경 농산물', 'nông sản thân thiện môi trường'), ('먹거리', 'đồ ăn, thực phẩm'), ('환경 보호', 'bảo vệ môi trường'), ('그 뒤를 잇다', 'đứng tiếp theo sau')]),
 ('102', [15], 'Bản tin: “Thẻ giao thông khí hậu”',
  {15: '다음을 듣고 들은 내용과 같은 것을 고르십시오.'},
  [('기후', 'khí hậu'), ('대중교통', 'phương tiện công cộng'), ('출시하다', 'tung ra, phát hành'), ('수익금', 'tiền lãi, tiền thu được'), ('기부되다', 'được quyên góp')]),
 ('102', [29, 30], 'Phỏng vấn: người điều phối điện và điện gió – điện mặt trời',
  {29: '남자가 누구인지 고르십시오.', 30: '들은 내용과 같은 것을 고르십시오.'},
  [('전기 공급', 'cung cấp điện'), ('정전', 'mất điện'), ('발전량', 'sản lượng phát điện'), ('풍력', 'năng lượng gió'), ('태양광', 'năng lượng mặt trời'), ('기상 자료', 'dữ liệu khí tượng')]),
 ('102', [45, 46], 'Bài giảng: thăm dò tài nguyên không gây phá hủy môi trường',
  {45: '들은 내용과 같은 것을 고르십시오.', 46: '여자의 말하는 방식으로 가장 알맞은 것을 고르십시오.'},
  [('지하자원', 'tài nguyên dưới lòng đất'), ('환경 파괴', 'phá hủy môi trường'), ('굴착', 'đào, khoan'), ('대안', 'phương án thay thế'), ('인공위성', 'vệ tinh nhân tạo')]),
 ('64', [16], 'Phỏng vấn: “bác sĩ” chữa bệnh cho cây',
  {16: '다음을 듣고 들은 내용과 같은 것을 고르십시오.'},
  [('주변 환경', 'môi trường xung quanh'), ('민감하다', 'nhạy cảm'), ('개선하다', 'cải thiện'), ('처방하다', 'kê đơn, cho thuốc')]),
 ('64', [25, 26], 'Phỏng vấn: túi xách tái chế từ quần áo cứu hỏa',
  {25: '남자의 중심 생각으로 가장 알맞은 것을 고르십시오.', 26: '들은 내용과 같은 것을 고르십시오.'},
  [('재활용하다', 'tái chế'), ('버려지다', 'bị vứt bỏ'), ('소재', 'chất liệu'), ('화제가 되다', 'gây chú ý, thành chủ đề bàn tán')]),
 ('60', [43, 44], 'Phim tài liệu: đười ươi dùng lá cây làm thuốc',
  {43: '이야기의 중심 내용으로 가장 알맞은 것을 고르십시오.', 44: '동물들이 이 나뭇잎을 꺼리는 이유로 맞는 것을 고르십시오.'},
  [('서식지', 'nơi sinh sống (của động vật)'), ('목격되다', 'được chứng kiến, bắt gặp'), ('꺼리다', 'ngại, tránh'), ('통증', 'cơn đau')]),
]

def load(ky):
    return {q['n']: q for q in json.load(open(R / f'luyen-de/thi-thu/{ky}-nghe.json'))['qs']}

e = html.escape
parts, so_cau = [], 0
for i, (ky, ns, ten, stems, tv) in enumerate(BAI, 1):
    qs = load(ky); q0 = qs[ns[0]]
    so_cau += len(ns)
    so = f'Câu {ns[0]}' + (f'–{ns[-1]}' if len(ns) > 1 else '')
    img = f'<img src="/luyen-de/thi-thu/{q0["image"]}" alt="Bốn biểu đồ của câu {ns[0]} đề TOPIK II kỳ {ky}" loading="lazy" style="max-width:100%;border:1px solid #e3ddf2;border-radius:12px;margin:8px 0">' if q0.get('image') else ''
    cau = ''
    for n in ns:
        q = qs[n]; ov = q.get('ov') or []
        ops = ''.join(f'<li><span lang="ko">{N[k]}{"" if o.startswith(("Tranh", "Biểu")) else " " + e(o)}</span>{f"<small>{e(ov[k])}</small>" if k < len(ov) and not o.startswith(("Tranh", "Biểu")) else ""}</li>' for k, o in enumerate(q['opts']))
        cau += (f'<div class="cq" data-a="{q["a"]}"><p><b>{n}.</b> <span lang="ko">{e(stems[n])}</span><br><small>{e(q.get("qv", ""))}</small></p>'
                f'<ol class="op">{ops}</ol><details><summary>Xem đáp án câu {n}</summary><p class="da">Đáp án <b>{N[q["a"]]}</b>'
                + (f' — <span lang="ko">{e(q["opts"][q["a"]])}</span>' if not q['opts'][0].startswith(('Tranh', 'Biểu')) else '') + '</p></details></div>')
    loi = ''.join(f'<p class="ln"><b>{e(r[0])}:</b> <span lang="ko">{e(r[1])}</span><br><i>{e(r[2])}</i></p>' for r in q0['k'] if len(r) > 2)
    tvh = ''.join(f'<li><b lang="ko">{w}</b> – {m}</li>' for w, m in tv)
    parts.append(f'''<h2>{i}. {ten} <small>({so} · kỳ {ky})</small></h2>
<div class="nb"><audio controls preload="none" src="/luyen-de/thi-thu/{q0["audio"]}"></audio>{img}{cau}
<details><summary>Lời thoại + dịch tiếng Việt</summary>{loi}</details>
<div class="tv"><b>Từ vựng cần nhớ:</b><ul>{tvh}</ul></div></div>''')

CSS = '''<style>
.nmt .nb{border:1px solid #e3ddf2;border-radius:16px;padding:16px 18px;margin:12px 0 26px;background:#fff}
.nmt audio{width:100%;margin-bottom:8px}
.nmt .cq{margin:12px 0}.nmt .cq p{margin:0 0 6px}.nmt .op{list-style:none;padding:0;margin:0 0 6px}
.nmt .op li{padding:6px 0;border-bottom:1px dashed #ece8f5}.nmt .op small{display:block;color:#6a6585}
.nmt details{margin:8px 0}.nmt summary{cursor:pointer;font-weight:700;color:#53468F}
.nmt .da{background:#e3f6ec;border:1px solid #1f8a5b;border-radius:10px;padding:8px 12px;margin-top:6px}
.nmt .ln{margin:8px 0}.nmt .ln i{color:#6a6585}
.nmt .tv{background:#f7f5fc;border-radius:12px;padding:10px 14px;margin-top:10px}.nmt .tv ul{margin:6px 0 0;padding-left:20px}
.nmt h2 small{font-weight:500;color:#6a6585;font-size:.7em}
</style>'''
intro = f'''<p>Môi trường, khí hậu, năng lượng và thiên nhiên là nhóm chủ đề gặp đều trong phần Nghe TOPIK II, từ câu biểu đồ (câu 3) đến bản tin, phỏng vấn và bài giảng dài (câu 45–46). Bài này gom <b>{so_cau} câu nghe đề thật</b> thuộc chủ đề đó, có <b>file nghe</b>, đề bài, đáp án, <b>lời thoại kèm dịch</b> và từ vựng cần nhớ.</p>
<div class="box"><p><b>Cách luyện:</b> nghe 1 lần không nhìn lời → chọn đáp án → mở đáp án → đọc lời thoại + dịch → nghe lại lần 2 và nhắc theo từng câu. Học trước <a href="/tu-vung-topik-moi-truong/">40 từ vựng chủ đề môi trường</a> sẽ nghe dễ hơn nhiều.</p></div>'''
faq = [('Câu nghe TOPIK II về môi trường thường ở dạng nào?', 'Hay gặp ở câu 3 (chọn biểu đồ theo kết quả khảo sát), câu 13–16 (bản tin, chọn nội dung giống), các câu phỏng vấn 25–30 và bài giảng, phim tài liệu ở câu 43–46.'),
       ('Làm sao nghe tốt chủ đề môi trường?', 'Học trước cụm từ chủ đề (기후 변화, 대중교통, 재활용, 환경 파괴…), luyện nghe đề thật theo chủ đề, đọc lời thoại kèm dịch rồi nghe lại và nhắc theo.')]
ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]
meta = {'path': PATH, 'nav': 'tl', 'type': 'article',
 'title': f'Luyện nghe TOPIK II chủ đề Môi trường: {so_cau} câu đề thật có dịch',
 'h1': f'Luyện nghe TOPIK II chủ đề Môi trường: {so_cau} câu đề thật có file nghe, đáp án, lời thoại dịch',
 'desc': f'{so_cau} câu Nghe TOPIK II đề thật (kỳ 60, 64, 102) về môi trường, khí hậu, năng lượng, thiên nhiên: file nghe, đáp án, lời thoại tiếng Hàn kèm dịch và từ vựng cần nhớ.',
 'lead': f'Nghe đề thật theo chủ đề: <b>{so_cau} câu</b> về môi trường – khí hậu – năng lượng – thiên nhiên, có <b>file nghe</b>, đáp án, <b>lời thoại kèm dịch</b> và từ vựng cần nhớ.',
 'crumb': [['Trang chủ', '/'], ['Tài liệu PDF', '/tai-lieu/'], ['Nghe TOPIK chủ đề Môi trường', PATH]],
 'related': '<div class=related><h2>Đọc tiếp</h2><div class=grid><a class=card href=/tu-vung-topik-moi-truong/><h3>40 từ vựng chủ đề Môi trường</h3><p>Cụm hay gặp, ví dụ, trắc nghiệm, PDF.</p></a><a class=card href=/luyen-de/#thi-thu><h3>Thi thử TOPIK II</h3><p>Làm cả đề có đồng hồ, chấm điểm ngay.</p></a></div></div>',
 'ld': ld}
body = CSS + '<div class="nmt">' + intro + ''.join(parts) + '<h2>Câu hỏi thường gặp</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq) + '</div>'
(R / 'noi-dung/42-nghe-moi-truong.html').write_text('<!--' + json.dumps(meta, ensure_ascii=False) + '-->\n' + body + '\n')
print('ok', so_cau)
