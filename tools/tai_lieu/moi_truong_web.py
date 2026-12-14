"""Sinh noi-dung/41-tu-vung-moi-truong.html (bài SEO /tu-vung-topik-moi-truong/) từ moi_truong_data.py.
Chạy: cd tools/tai_lieu && python3 moi_truong_web.py  (rồi build như thường)."""
import json, pathlib, html
from moi_truong_data import NHOM, DOI, QUIZ, so_tu

R = pathlib.Path(__file__).resolve().parents[2]
PATH = '/tu-vung-topik-moi-truong/'
PDF = '/tai-lieu/tu-vung-topik-moi-truong-nari.pdf'
n = so_tu()
e = html.escape

faq = [
 ('Chủ đề môi trường hay xuất hiện ở phần nào của TOPIK II?',
  'Chủ đề môi trường hay gặp ở bài đọc dài (đoạn văn về xã hội, khoa học), các câu đọc biểu đồ và thông báo, phần Nghe dạng bản tin – phỏng vấn, và đặc biệt là đề viết câu 53 (mô tả biểu đồ) và câu 54 (bài luận nêu ý kiến).'),
 ('Nên học từ vựng môi trường theo cách nào?',
  'Học theo cụm từ thay vì từ đơn: ví dụ học 빙하가 녹다, 가뭄이 들다, 일회용품 사용을 줄이다. Đề trắc nghiệm thường hỏi từ nào đi với động từ nào, và khi viết câu 53–54 dùng đúng cụm sẽ tự nhiên hơn.'),
 ('Có bản PDF từ vựng môi trường để in không?',
  f'Có. Bản PDF {n} từ kèm cụm hay gặp, ví dụ có dịch và 10 câu kiểm tra có đáp án được tải miễn phí tại naritopik.com/tai-lieu/.'),
]
ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]

meta = {
 'path': PATH, 'nav': 'tl', 'type': 'article',
 'title': f'Từ vựng TOPIK II chủ đề Môi trường (환경): {n} từ + trắc nghiệm',
 'h1': f'Từ vựng TOPIK II chủ đề Môi trường (환경): {n} từ hay gặp trong đề thi',
 'desc': f'{n} từ vựng tiếng Hàn chủ đề môi trường hay gặp trong đề TOPIK II: cụm từ hay gặp, ví dụ có dịch, đồng nghĩa – trái nghĩa, bài trắc nghiệm tự chấm và PDF miễn phí.',
 'lead': f'Ô nhiễm, rác thải, biến đổi khí hậu, bảo vệ môi trường: <b>{n} từ</b> chia 4 nhóm, mỗi từ kèm <b>cụm hay gặp</b> và câu ví dụ có dịch. Cuối bài có <b>10 câu trắc nghiệm tự chấm</b> và bản <b>PDF</b> để in.',
 'crumb': [['Trang chủ', '/'], ['Tài liệu PDF', '/tai-lieu/'], ['Từ vựng chủ đề Môi trường', PATH]],
 'related': '<div class=related><h2>Đọc tiếp</h2><div class=grid><a class=card href=/thu-thach-topik/><h3>Thử thách TOPIK mỗi ngày</h3><p>Điền từ chủ đề môi trường, tự chấm, có dịch.</p></a><a class=card href=/nghe-topik-chu-de-moi-truong/><h3>Nghe TOPIK chủ đề Môi trường</h3><p>6 câu đề thật có file nghe, lời thoại dịch.</p></a><a class=card href=/tu-vung-han-han-topik/><h3>Từ vựng Hán Hàn trong đề TOPIK</h3><p>100 gốc chữ Hán gặp nhiều nhất.</p></a><a class=card href=/viet-topik/><h3>Viết TOPIK 51–54</h3><p>Dùng từ vựng chủ đề vào bài viết.</p></a><a class=card href=/tai-lieu/><h3>Tài liệu PDF miễn phí</h3><p>Ngữ pháp câu 1–4, từ vựng theo chủ đề.</p></a></div></div>',
 'ld': ld,
}

CSS = '''<style>
.mt{--v:#53468F;--g:#D4A843}
.mt .pdf{display:flex;gap:16px;align-items:center;background:linear-gradient(90deg,#2e2463,#53468F);color:#fff;border-radius:16px;padding:16px 20px;margin:18px 0}
.mt .pdf b{color:#ffd77a}.mt .pdf a{flex:none;background:#ffd77a;color:#2e2463;font-weight:800;text-decoration:none;border-radius:12px;padding:11px 16px;white-space:nowrap}
.mt .vt td:first-child{white-space:nowrap}.mt .kr{font-weight:700;color:#2e2463}.mt .hj{display:block;font-size:13px;color:#8a6a1a;font-weight:500}
.mt .cum{display:block;color:var(--v);font-weight:600;font-size:14.5px}.mt .vi{display:block;color:#6a6585;font-style:italic;font-size:14px}
.mt .chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}.mt .chip{border:1px solid #d9d1ef;background:#fff;border-radius:20px;padding:5px 12px;font-size:15px}
.mt .qz{border:1px solid #d9d1ef;background:#f7f5fc;border-radius:16px;padding:16px 18px;margin:16px 0}
.mt .qq{padding:12px 0;border-bottom:1px dashed #d9d1ef}.mt .qq:last-of-type{border-bottom:0}
.mt .qq p{margin:0 0 8px;font-size:16.5px}.mt .op{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.mt .op button{font:inherit;font-size:15.5px;text-align:left;padding:9px 12px;border:1.5px solid #d9d1ef;border-radius:10px;background:#fff;cursor:pointer;color:#22203a}
.mt .op button:hover{border-color:var(--v)}.mt .op button.ok{background:#e3f6ec;border-color:#1f8a5b;color:#145c3c;font-weight:700}
.mt .op button.no{background:#fde7e6;border-color:#b3261e;color:#8a1c16}.mt .op button:disabled{cursor:default}
.mt .gt{display:none;margin-top:8px;font-size:14.5px;background:#fff8e6;border:1px solid #f0d58f;border-radius:10px;padding:8px 12px}.mt .qq.xong .gt{display:block}
.mt .kq{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:12px;font-weight:700;color:#2e2463}
.mt .kq button{font:inherit;font-weight:700;border:0;border-radius:10px;padding:9px 14px;background:var(--v);color:#fff;cursor:pointer}
@media(max-width:560px){.mt .op{grid-template-columns:1fr}.mt .pdf{flex-direction:column;align-items:flex-start}}
</style>'''

def bang(ds):
    rows = ''.join(f'<tr><td><span class="kr" lang="ko">{w}</span></td>'
                   f'<td>{m}<span class="cum" lang="ko">{c}</span></td><td lang="ko">{ex}<span class="vi" lang="vi">{vi}</span></td></tr>'
                   for w, m, c, ex, vi in ds)
    return f'<div class="tw"><table class="vt"><tr><th>Từ vựng</th><th>Nghĩa · cụm hay gặp</th><th>Ví dụ · dịch</th></tr>{rows}</table></div>'

pdfbox = f'<div class="pdf"><div>📄 <b>Bản PDF {n} từ để in</b> (A4, chữ to, có ví dụ, 10 câu kiểm tra + đáp án). Miễn phí, không cần đăng ký.</div><a href="{PDF}" download>⬇ Tải PDF</a></div>'

body = [CSS, '<div class="mt">', pdfbox,
 '<h2>Từ vựng môi trường xuất hiện ở đâu trong đề TOPIK II?</h2>',
 '<p>Môi trường là một trong những chủ đề xã hội gặp đều đặn ở TOPIK II: bài đọc dài về khoa học – xã hội, câu đọc biểu đồ, bản tin trong phần Nghe, và nhất là <b>câu 53</b> (mô tả biểu đồ, ví dụ lượng rác thải hay lượng đồ dùng một lần thay đổi qua các năm) và <b>câu 54</b> (bài luận nêu cách bảo vệ môi trường).</p>',
 '<p>Cách học hiệu quả: học <b>cả cụm</b> (cột “cụm hay gặp”). Đề trắc nghiệm hay bẫy ở chỗ từ nào đi với động từ nào: <span lang="ko"><b>가뭄이 들다</b></span> nhưng <span lang="ko"><b>홍수가 나다</b></span>; <span lang="ko"><b>빙하가 녹다</b></span>, <span lang="ko"><b>멸종 위기에 처하다</b></span>.</p>']
for i, (t, ko, ds) in enumerate(NHOM, 1):
    body.append(f'<h2>{i}. {t} <span lang="ko">{ko}</span></h2>')
    body.append(bang(ds))
body.append('<h2>Đồng nghĩa – trái nghĩa cần nhớ</h2><div class="chips">' + ''.join(
    f'<span class="chip"><span class="kr" lang="ko">{a}</span> {r} <span class="kr" lang="ko">{b}</span> · {m}</span>' for a, r, b, m in DOI) + '</div>')
body.append('<h2>Dùng từ vựng môi trường khi viết câu 53–54</h2>'
 '<p>Vài câu mẫu dùng lại được (đuôi <span class="mau">-다</span> văn viết):</p><ul lang="ko">'
 '<li>일회용품 사용량은 2015년 이후 꾸준히 <b>증가하였다</b>. <span class="vi" lang="vi">Lượng đồ dùng một lần tăng đều từ sau năm 2015.</span></li>'
 '<li>환경을 <b>보호하기 위해서는</b> 개인과 정부가 함께 노력해야 한다. <span class="vi" lang="vi">Để bảo vệ môi trường, cá nhân và chính phủ phải cùng nỗ lực.</span></li>'
 '<li>무엇보다 작은 일부터 <b>실천하는 것이 중요하다</b>. <span class="vi" lang="vi">Quan trọng nhất là bắt tay làm từ việc nhỏ.</span></li></ul>'
 '<p>Muốn xem cách triển khai cả bài: <a href="/viet-topik/">hướng dẫn viết TOPIK 51–54</a>. Luyện nghe đề thật cùng chủ đề: <a href="/nghe-topik-chu-de-moi-truong/">6 câu Nghe TOPIK về môi trường</a>.</p>')

qs = ''.join(f'<div class="qq" data-c="{c}"><p lang="ko"><b>{i}.</b> {q}</p><div class="op" lang="ko">'
             + ''.join(f'<button type="button" data-i="{k}">{"①②③④"[k-1]} {o}</button>' for k, o in enumerate(ops, 1))
             + f'</div><div class="gt">Đáp án <b>{"①②③④"[c-1]} {ops[c-1]}</b> — {why}</div></div>'
             for i, (q, ops, c, why) in enumerate(QUIZ, 1))
body.append(f'<h2>Trắc nghiệm 10 câu: kiểm tra từ vựng môi trường</h2><p>Bấm chọn đáp án, trang chấm ngay và hiện giải thích.</p>'
 f'<div class="qz" id="quiz">{qs}<div class="kq"><span id="diem">Điểm: 0 / {len(QUIZ)}</span><button type="button" id="lai">Làm lại</button></div></div>')
body.append('<h2>Câu hỏi thường gặp</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq))
body.append(pdfbox + '</div>')
body.append('''<script>
(()=>{const z=document.getElementById('quiz');if(!z)return;let d=0,l=0;const N=z.querySelectorAll('.qq').length,D=document.getElementById('diem');
z.addEventListener('click',e=>{const b=e.target.closest('.op button');if(!b)return;const q=b.closest('.qq');if(q.classList.contains('xong'))return;
q.classList.add('xong');const c=q.dataset.c;q.querySelectorAll('button').forEach(x=>{x.disabled=true;if(x.dataset.i===c)x.classList.add('ok')});
if(b.dataset.i===c)d++;else b.classList.add('no');l++;D.textContent='Điểm: '+d+' / '+N+(l===N?(d>=8?' · Giỏi lắm! 🎉':' · Ôn lại bảng từ rồi làm lại nhé'):'')});
document.getElementById('lai').onclick=()=>{d=0;l=0;D.textContent='Điểm: 0 / '+N;z.querySelectorAll('.qq').forEach(q=>{q.classList.remove('xong');q.querySelectorAll('button').forEach(x=>{x.disabled=false;x.className=''})})};})();
</script>''')

out = '<!--' + json.dumps(meta, ensure_ascii=False) + '-->\n' + '\n'.join(body) + '\n'
(R / 'noi-dung/41-tu-vung-moi-truong.html').write_text(out)
print('ok', len(out))
