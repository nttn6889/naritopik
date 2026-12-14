"""Loạt bài “Thử thách TOPIK mỗi ngày” (/thu-thach-topik/…): mỗi thử thách đăng ở nhóm Zalo là 1 bài ngắn trên web
(câu điền từ tự chấm / chọn đáp án, đáp án đủ câu + dịch, link bài trước – bài sau). Cô yêu cầu 14/12/2026.
Thêm bài: thêm 1 mục vào BAI rồi chạy `cd tools/tai_lieu && python3 thu_thach.py`, rồi build.
Sinh noi-dung/50-thu-thach-hub.html + noi-dung/51-…html (mỗi bài 1 file)."""
import json, pathlib, html
R = pathlib.Path(__file__).resolve().parents[2]
HUB = '/thu-thach-topik/'
N = '①②③④'
e = html.escape

# Mỗi bài: slug, ngày đăng Zalo, chủ đề, tiêu đề ngắn, từ vựng [(từ, nghĩa)], phần giải thích (html), và câu hỏi.
# Câu điền: {'q': câu có ___, 'a': [đáp án chấp nhận], 'full': câu đủ, 'vi': dịch}
# Câu chọn: {'q': câu hỏi (có thể có ___), 'ops': [4], 'c': số đúng 1–4, 'full', 'vi', 'why'}
BAI = [
 dict(slug='moi-truong-1', ngay='13/12/2026', chu_de='Môi trường', ten='오염되다 · 배출하다 · 일회용품',
      tv=[('오염되다', 'bị ô nhiễm'), ('배출하다', 'thải ra, xả ra'), ('일회용품', 'đồ dùng một lần'), ('재활용', 'tái chế'), ('줄이다', 'giảm, cắt giảm')],
      ghi='Chỗ trống ③ đứng trước danh từ 매연 nên động từ phải ở dạng định ngữ <b lang="ko">-는</b>: <b lang="ko">배출하는 매연</b> (khói được thải ra).',
      cau=[dict(q='플라스틱 ___ 사용을 줄이기 위해 텀블러를 가지고 다닙니다.', a=['일회용품'], full='플라스틱 일회용품 사용을 줄이기 위해 텀블러를 가지고 다닙니다.', vi='Để giảm dùng đồ nhựa dùng một lần, tôi mang theo bình riêng.'),
           dict(q='공장에서 나온 폐수 때문에 강물이 ___.', a=['오염되었습니다', '오염됐습니다', '오염되었다', '오염됐다', '오염되었어요', '오염됐어요'], full='공장에서 나온 폐수 때문에 강물이 오염되었습니다.', vi='Vì nước thải từ nhà máy, nước sông đã bị ô nhiễm.'),
           dict(q='자동차가 ___ 매연이 공기를 더럽힙니다.', a=['배출하는'], full='자동차가 배출하는 매연이 공기를 더럽힙니다.', vi='Khói do ô tô thải ra làm bẩn không khí.')]),
 dict(slug='moi-truong-2', ngay='14/12/2026', chu_de='Môi trường', ten='미세먼지 · 분리수거 · 절약하다',
      tv=[('미세먼지', 'bụi mịn'), ('분리수거', 'phân loại rác'), ('지구 온난화', 'trái đất nóng lên'), ('생태계', 'hệ sinh thái'), ('절약하다', 'tiết kiệm')],
      ghi='Chỗ trống ③ đứng trước <b lang="ko">수 있다</b> nên dùng <b lang="ko">-(으)ㄹ 수 있다</b> (có thể): <b lang="ko">절약할 수 있습니다</b>.',
      cau=[dict(q='오늘은 ___ 농도가 높으니 마스크를 꼭 쓰세요.', a=['미세먼지'], full='오늘은 미세먼지 농도가 높으니 마스크를 꼭 쓰세요.', vi='Hôm nay nồng độ bụi mịn cao, nhớ đeo khẩu trang nhé.'),
           dict(q='한국에서는 쓰레기를 버릴 때 반드시 ___를 해야 합니다.', a=['분리수거'], full='한국에서는 쓰레기를 버릴 때 반드시 분리수거를 해야 합니다.', vi='Ở Hàn Quốc, khi vứt rác nhất định phải phân loại rác.'),
           dict(q='안 쓰는 전등을 끄면 에너지를 ___ 수 있습니다.', a=['절약할'], full='안 쓰는 전등을 끄면 에너지를 절약할 수 있습니다.', vi='Tắt đèn không dùng thì có thể tiết kiệm năng lượng.')]),
 dict(slug='moi-truong-3', ngay='15/12/2026', chu_de='Môi trường', ten='Ngữ pháp V-기 위해(서)',
      tv=[('대기 오염', 'ô nhiễm không khí'), ('대중교통', 'phương tiện công cộng'), ('전등', 'đèn điện'), ('지키다', 'giữ gìn, bảo vệ'), ('실천하다', 'thực hành, bắt tay làm')],
      ghi='<b lang="ko">V-기 위해(서)</b> = để (làm gì), nói mục đích. Ví dụ: <span lang="ko">환경을 보호하기 위해 일회용품 사용을 줄여야 한다.</span> (Để bảo vệ môi trường, phải giảm dùng đồ một lần.)',
      cau=[dict(q='대기 오염을 ___ 위해 대중교통을 이용합시다.', a=['줄이기'], full='대기 오염을 줄이기 위해 대중교통을 이용합시다.', vi='Hãy đi phương tiện công cộng để giảm ô nhiễm không khí.'),
           dict(q='에너지를 ___ 위해 안 쓰는 전등을 끕시다.', a=['절약하기', '아끼기'], full='에너지를 절약하기 위해 안 쓰는 전등을 끕시다.', vi='Hãy tắt đèn không dùng để tiết kiệm năng lượng.'),
           dict(q='지구를 ___ 위해 작은 일부터 실천해야 한다.', a=['지키기', '보호하기', '살리기'], full='지구를 지키기 위해 작은 일부터 실천해야 한다.', vi='Để bảo vệ Trái Đất, phải bắt tay làm từ việc nhỏ.')]),
 dict(slug='moi-truong-4', ngay='16/12/2026', chu_de='Môi trường', ten='Đọc hiểu: cốc cá nhân thay cốc dùng một lần',
      tv=[('개인 컵', 'cốc cá nhân'), ('일회용 컵', 'cốc dùng một lần'), ('할인하다', 'giảm giá'), ('여전히', 'vẫn, vẫn còn'), ('-는 편이다', 'thuộc loại…, khá là…')],
      doan='최근 카페에서 일회용 컵 대신 개인 컵을 사용하는 사람이 늘고 있다. 개인 컵을 가져오면 음료 가격을 할인해 주는 카페도 많아졌다. 하지만 일회용 컵 사용량은 여전히 많은 편이다.',
      doan_vi='Gần đây ở quán cà phê, số người dùng cốc cá nhân thay cho cốc dùng một lần đang tăng. Quán giảm giá đồ uống khi khách mang cốc riêng cũng nhiều lên. Tuy nhiên lượng cốc dùng một lần vẫn còn khá nhiều.',
      ghi='Bẫy hay gặp ở dạng “chọn nội dung giống”: đáp án sai đổi <b lang="ko">많아졌다</b> (nhiều lên) thành <b lang="ko">모든</b> (tất cả), hoặc đổi chiều <b lang="ko">늘다 ↔ 줄다</b>.',
      cau=[dict(q='Chọn nội dung giống với đoạn văn.', ops=['개인 컵을 사용하는 사람이 줄고 있다.', '모든 카페가 개인 컵 할인을 해 준다.', '개인 컵을 가져오면 할인을 받을 수 있는 카페가 있다.', '이제 일회용 컵은 거의 사용되지 않는다.'], c=3,
                full='개인 컵을 가져오면 할인을 받을 수 있는 카페가 있다.', vi='Có những quán cà phê giảm giá nếu mang cốc riêng.',
                why='Căn cứ: “개인 컵을 가져오면 음료 가격을 할인해 주는 카페도 많아졌다.” ① sai (늘고 있다 = đang tăng); ② sai (không phải 모든 카페); ④ sai (사용량은 여전히 많은 편이다).')]),
 dict(slug='moi-truong-5', ngay='17/12/2026', chu_de='Môi trường', ten='Viết câu 53: mô tả xu hướng tăng',
      tv=[('증가하다', 'tăng'), ('감소하다', 'giảm'), ('두 배로', 'gấp hai lần'), ('추세', 'xu hướng'), ('배출량', 'lượng thải ra')],
      ghi='Mẫu câu câu 53: <b lang="ko">N이/가 A에서 B(으)로 크게 증가하였다</b> · <b lang="ko">N은/는 꾸준히 감소하는 추세이다</b> · <b lang="ko">이러한 변화의 원인으로는 N을/를 들 수 있다</b>. Bài viết dùng đuôi văn viết <b lang="ko">-다</b>.',
      viet=dict(de='Lượng rác thải nhựa đã tăng gấp 2 lần trong 10 năm.', mau='플라스틱 쓰레기 배출량은 10년 동안 두 배로 증가하였다.',
                khac=['플라스틱 쓰레기 배출량이 10년 사이에 두 배로 늘었다.', '10년 동안 플라스틱 쓰레기 배출량은 두 배가 되었다.']),
      cau=[]),
 dict(slug='moi-truong-6', ngay='18/12/2026', chu_de='Môi trường', ten='Nghe đề thật kỳ 102 câu 15: thẻ giao thông khí hậu',
      tv=[('기후', 'khí hậu'), ('출시하다', 'tung ra, phát hành'), ('실물 카드', 'thẻ vật lý'), ('수익금', 'tiền thu được'), ('기부되다', 'được quyên góp')],
      nghe='/luyen-de/thi-thu/audio/Etk102n-15.mp3',
      ghi='Lời thoại đầy đủ kèm dịch ở bài <a href="/nghe-topik-chu-de-moi-truong/">Nghe TOPIK chủ đề Môi trường</a> (bài 2).',
      cau=[dict(q='Nghe và chọn nội dung giống với nội dung đã nghe.', ops=['정부는 이 교통 카드를 지난달에 출시했다.', '실물 카드와 모바일 카드 중 선택할 수 있다.', '수익금의 일부가 기후 관련 단체로 전달된다.', '공공 자전거 요금 할인은 포함되어 있지 않다.'], c=3,
                full='수익금의 일부가 기후 관련 단체로 전달된다.', vi='Một phần tiền thu được sẽ được chuyển cho tổ chức về khí hậu.',
                why='Căn cứ: “카드 판매 수익금의 일부는 기후 관련 단체에 기부될 예정입니다.” ① sai (다음 달 = tháng sau); ② sai (모바일 카드로만 = chỉ thẻ di động); ④ sai (공공 자전거 요금도 할인).')]),
 dict(slug='moi-truong-7', ngay='19/12/2026', chu_de='Môi trường', ten='Mini test cuối tuần: 5 câu',
      tv=[('농도', 'nồng độ'), ('멸종 위기에 처하다', 'lâm vào nguy cơ tuyệt chủng'), ('자가용', 'xe riêng'), ('가뭄이 들다', 'bị hạn hán'), ('홍수가 나다', 'xảy ra lũ lụt')],
      ghi='Nhớ cụm: <b lang="ko">가뭄이 들다</b> nhưng <b lang="ko">홍수가 나다</b>; <b lang="ko">멸종 위기에 처하다</b>.',
      cau=[dict(q='오늘은 ___ 농도가 높으니 외출할 때 마스크를 쓰세요.', ops=['미세먼지', '태양광', '자원', '캠페인'], c=1, full='오늘은 미세먼지 농도가 높으니 외출할 때 마스크를 쓰세요.', vi='Hôm nay nồng độ bụi mịn cao, ra ngoài hãy đeo khẩu trang.', why=''),
           dict(q='숲이 사라지면서 많은 동물들이 멸종 위기에 ___.', ops=['낭비했다', '처해 있다', '배출되었다', '절약했다'], c=2, full='숲이 사라지면서 많은 동물들이 멸종 위기에 처해 있다.', vi='Rừng biến mất nên nhiều loài động vật đang đứng trước nguy cơ tuyệt chủng.', why=''),
           dict(q='자가용 대신 ___을/를 이용하면 대기 오염을 줄일 수 있다.', ops=['폐수', '악취', '대중교통', '가뭄'], c=3, full='자가용 대신 대중교통을 이용하면 대기 오염을 줄일 수 있다.', vi='Đi phương tiện công cộng thay xe riêng thì giảm được ô nhiễm không khí.', why=''),
           dict(q='안 쓰는 전등을 꺼서 에너지를 ___.', ops=['낭비하자', '파괴하자', '오염시키자', '절약하자'], c=4, full='안 쓰는 전등을 꺼서 에너지를 절약하자.', vi='Hãy tắt đèn không dùng để tiết kiệm năng lượng.', why=''),
           dict(q='비가 오랫동안 오지 않아 ___이/가 들었다.', ops=['가뭄', '홍수', '빙하', '해수면'], c=1, full='비가 오랫동안 오지 않아 가뭄이 들었다.', vi='Lâu ngày không mưa nên bị hạn hán.', why='')]),
]

BLANK = '<span class="bl">(............)</span>'
CSS = '''<style>
.tt [lang=ko]{word-break:keep-all}.tt .q{border:1px solid #e3ddf2;border-radius:14px;padding:14px 16px;margin:12px 0;background:#fff}
.tt .q p{margin:0 0 8px;font-size:18px;line-height:1.7}.tt .bl{color:#53468F;font-weight:700;white-space:nowrap}
.tt .row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.tt input{font:inherit;font-size:17px;padding:8px 12px;border:1.5px solid #d9d1ef;border-radius:10px;min-width:180px;flex:1}
.tt button{font:inherit;font-size:15px;font-weight:700;border:0;border-radius:10px;padding:9px 14px;cursor:pointer;background:#53468F;color:#fff}
.tt button.ph{background:#f2effa;color:#53468F}
.tt .op{display:grid;grid-template-columns:1fr 1fr;gap:8px}.tt .op button{background:#fff;color:#22203a;border:1.5px solid #d9d1ef;text-align:left;font-weight:500}
.tt .op button.ok{background:#e3f6ec;border-color:#1f8a5b;color:#145c3c;font-weight:700}.tt .op button.no{background:#fde7e6;border-color:#b3261e}
.tt .kq{display:none;margin-top:10px;background:#fff8e6;border:1px solid #f0d58f;border-radius:10px;padding:10px 12px;line-height:1.7}
.tt .q.xong .kq{display:block}.tt .kq i{color:#6a6585}.tt .msg{font-weight:700;margin-left:4px}
.tt .tv{display:grid;grid-template-columns:1fr 1fr;gap:6px 18px;padding:0;list-style:none}.tt .tv b{color:#2e2463}
.tt .nav2{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:18px 0}
.tt .nav2 a{flex:1;min-width:200px;border:1px solid #d9d1ef;border-radius:12px;padding:12px 14px;text-decoration:none;background:#f7f5fc}
.tt .doan{background:#f7f5fc;border-left:5px solid #D4A843;padding:12px 16px;border-radius:8px;font-size:18px;line-height:1.8}
@media(max-width:560px){.tt .op,.tt .tv{grid-template-columns:1fr}}
</style>'''
JS = '''<script>
(()=>{const chuan=s=>s.replace(/\\s+/g,'').replace(/[.。]/g,'');
document.querySelectorAll('.tt .q').forEach(q=>{
 const a=JSON.parse(q.dataset.a||'[]'),inp=q.querySelector('input'),m=q.querySelector('.msg');
 q.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{
  if(b.dataset.k==='xem'){q.classList.add('xong');return}
  const ok=a.some(x=>chuan(x)===chuan(inp.value));m.textContent=ok?'✓ Đúng rồi!':'✗ Chưa đúng, thử lại hoặc xem đáp án';m.style.color=ok?'#1f8a5b':'#b3261e';if(ok)q.classList.add('xong')});
 if(inp)inp.onkeydown=ev=>{if(ev.key==='Enter')q.querySelector('[data-k=kt]').click()};
 const c=q.dataset.c;q.querySelectorAll('.op button').forEach(b=>b.onclick=()=>{if(q.classList.contains('xong'))return;q.classList.add('xong');
  q.querySelectorAll('.op button').forEach(x=>{if(x.dataset.i===c)x.classList.add('ok')});if(b.dataset.i!==c)b.classList.add('no')});
});})();
</script>'''

def cau_html(i, c):
    q = e(c['q']).replace('___', BLANK)
    kq = f'<div class="kq"><b lang="ko">{e(c["full"])}</b><br><i>{e(c["vi"])}</i>' + (f'<br>{e(c["why"])}' if c.get('why') else '') + '</div>'
    if 'ops' in c:
        ops = ''.join(f'<button type="button" data-i="{k}" lang="ko">{N[k-1]} {e(o)}</button>' for k, o in enumerate(c['ops'], 1))
        return f'<div class="q" data-c="{c["c"]}"><p><b>{i}.</b> <span lang="ko">{q}</span></p><div class="op">{ops}</div>{kq}</div>'
    return (f'<div class="q" data-a=\'{e(json.dumps(c["a"], ensure_ascii=False))}\'><p><b>{i}.</b> <span lang="ko">{q}</span></p>'
            f'<div class="row"><input lang="ko" placeholder="Gõ từ điền vào chỗ trống" aria-label="Đáp án câu {i}"><button type="button" data-k="kt">Kiểm tra</button>'
            f'<button type="button" class="ph" data-k="xem">Xem đáp án</button><span class="msg"></span></div>{kq}</div>')

def page(k, b):
    prev = BAI[k - 1] if k > 0 else None; nxt = BAI[k + 1] if k + 1 < len(BAI) else None
    path = f'{HUB}{b["slug"]}/'; so = k + 1
    loai = 'viết câu' if b.get('viet') else ('chọn đáp án' if b['cau'] and 'ops' in b['cau'][0] else 'điền từ vào chỗ trống')
    tv = ''.join(f'<li><b lang="ko">{w}</b> – {m}</li>' for w, m in b['tv'])
    body = [CSS, '<div class="tt">',
            f'<p>Bài {so} của loạt <a href="{HUB}">Thử thách TOPIK mỗi ngày</a> (chủ đề {b["chu_de"]}, đăng ở nhóm Zalo ngày {b["ngay"]}). Làm thử trước, rồi bấm xem đáp án có câu đầy đủ và dịch tiếng Việt.</p>',
            f'<h2>Từ vựng của bài</h2><ul class="tv">{tv}</ul>']
    if b.get('doan'):
        body.append(f'<h2>Đoạn văn</h2><div class="doan" lang="ko">{e(b["doan"])}</div><details><summary>Dịch đoạn văn</summary><p>{e(b["doan_vi"])}</p></details>')
    if b.get('nghe'):
        body.append(f'<h2>Bài nghe</h2><audio controls preload="none" src="{b["nghe"]}" style="width:100%"></audio>')
    if b['cau']:
        body.append(f'<h2>Thử thách: {loai}</h2>' + ''.join(cau_html(i, c) for i, c in enumerate(b['cau'], 1)))
    if b.get('viet'):
        v = b['viet']
        body.append(f'<h2>Thử thách: viết câu tiếng Hàn</h2><div class="q"><p>Viết bằng văn viết đuôi <b lang="ko">-다</b>: “{e(v["de"])}”</p>'
                    f'<div class="row"><input lang="ko" placeholder="Viết câu của em"><button type="button" class="ph" data-k="xem">Xem câu mẫu</button><span class="msg"></span></div>'
                    f'<div class="kq"><b lang="ko">{e(v["mau"])}</b><br>Cách viết khác cũng đúng:<br>' + '<br>'.join(f'<span lang="ko">{e(x)}</span>' for x in v['khac']) + '</div></div>')
    body.append(f'<h2>Ghi nhớ</h2><p>{b["ghi"]}</p>')
    nav = '<div class="nav2">' + (f'<a href="{HUB}{prev["slug"]}/">← Bài {so-1}: <span lang="ko">{e(prev["ten"])}</span></a>' if prev else '') + \
          (f'<a href="{HUB}{nxt["slug"]}/" style="text-align:right">Bài {so+1}: <span lang="ko">{e(nxt["ten"])}</span> →</a>' if nxt else f'<a href="{HUB}" style="text-align:right">Tất cả bài thử thách →</a>') + '</div>'
    body.append('<h2>Học tiếp</h2>' + nav + '<p>Ôn đủ chủ đề: <a href="/tu-vung-topik-moi-truong/">40 từ vựng Môi trường + trắc nghiệm + PDF</a> · <a href="/nghe-topik-chu-de-moi-truong/">Nghe đề thật chủ đề Môi trường</a>. Muốn luyện cùng cô mỗi ngày: nhóm Zalo “Đội chinh phục TOPIK 3-4-5” (Zalo 0399 214 554).</p>')
    body.append('</div>' + JS)
    meta = {'path': path, 'nav': 'tl', 'type': 'article',
            'title': f'Thử thách TOPIK bài {so}: {b["ten"]}'[:68],
            'h1': f'Thử thách TOPIK bài {so} · {b["chu_de"]}: {b["ten"]}',
            'desc': f'Bài {so} chủ đề {b["chu_de"]}: {loai} TOPIK II, có tự chấm, đáp án đủ câu kèm dịch tiếng Việt và từ vựng cần nhớ.'[:160],
            'lead': f'Làm thử {loai} → bấm kiểm tra → xem câu đầy đủ kèm dịch. Mỗi bài 3–5 phút.',
            'crumb': [['Trang chủ', '/'], ['Thử thách TOPIK mỗi ngày', HUB], [f'Bài {so}', path]]}
    return meta, '\n'.join(body)

out = R / 'noi-dung'
for k, b in enumerate(BAI):
    meta, body = page(k, b)
    (out / f'{51 + k:02d}-thu-thach-{b["slug"]}.html').write_text('<!--' + json.dumps(meta, ensure_ascii=False) + '-->\n' + body + '\n')
the = ''.join(f'<a class=card href="{HUB}{b["slug"]}/"><h3>Bài {k+1} · <span lang="ko">{e(b["ten"])}</span></h3><p>Chủ đề {b["chu_de"]} · nhóm Zalo {b["ngay"]}</p></a>' for k, b in enumerate(BAI))
hub_meta = {'path': HUB, 'nav': 'tl', 'type': 'page', 'title': 'Thử thách TOPIK mỗi ngày: điền từ, ngữ pháp, đọc, nghe',
            'h1': 'Thử thách TOPIK mỗi ngày', 'desc': 'Mỗi ngày 1 bài ngắn luyện TOPIK II theo chủ đề: điền từ, ngữ pháp, đọc hiểu, viết, nghe đề thật. Có tự chấm, đáp án đủ câu kèm dịch.',
            'lead': 'Mỗi ngày 1 bài 3–5 phút, cùng bài cô đăng ở nhóm Zalo “Đội chinh phục TOPIK 3-4-5”. Làm thử, tự chấm, xem đáp án có dịch.',
            'crumb': [['Trang chủ', '/'], ['Thử thách TOPIK mỗi ngày', HUB]]}
(out / '50-thu-thach-hub.html').write_text('<!--' + json.dumps(hub_meta, ensure_ascii=False) + '-->\n<h2>Chủ đề Môi trường (환경)</h2><div class=grid>' + the + '</div>\n<p>Học kèm: <a href="/tu-vung-topik-moi-truong/">40 từ vựng Môi trường</a> · <a href="/nghe-topik-chu-de-moi-truong/">Nghe đề thật chủ đề Môi trường</a>.</p>\n')
print('ok', len(BAI))
