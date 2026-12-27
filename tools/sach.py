#!/usr/bin/env python3
"""Tủ sách /sach-tieng-han/: trang danh sách + mỗi cuốn một trang chi tiết.
Chạy: python3 tools/sach.py && python3 tools/build.py   (sinh noi-dung/8x-sach-*.html, không sửa tay file sinh ra)
Thêm sách: thêm một dòng vào SACH. Ảnh bìa: đặt assets/sach/<slug>.jpg là tự hiện. Link mua: điền 'mua' (trống thì nút mua và dòng “link tiếp thị” tự ẩn).
Không chép nội dung sách; chỉ ghi thông tin xuất bản và lời giới thiệu tự viết."""
import re, os, json, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOC = '/sach-tieng-han/'
NHOM = [('gt', 'Giáo trình Seoul', 'Học nền theo thứ tự, từ bảng chữ cái đến trung cấp.'),
        ('th', 'Sách ôn thi TOPIK II tổng hợp', 'Một cuốn đủ Nghe, Viết, Đọc: học dạng câu trước khi làm đề.'),
        ('de', 'Bộ đề thi thử TOPIK II', 'Dành cho lúc đã nắm dạng câu, cần làm trọn đề và canh giờ.'),
        ('kn', 'Sách từng kỹ năng TOPIK II', 'Yếu phần nào, bù phần đó.')]
def b(slug, nhom, ten, viet, bia, mau, nxb, nam, trang, isbn, ngan, hop, chua, diem, mua='', cap='TOPIK 3–6'):
    return dict(slug=slug, nhom=nhom, ten=ten, viet=viet, bia=bia, mau=mau, nxb=nxb, nam=nam, trang=trang, isbn=isbn, ngan=ngan, hop=hop, chua=chua, diem=diem, mua=mua, cap=cap)
def seoul(q, nam, trang, isbn, cap, ngan, hop, chua):
    return b('seoul-' + q.lower(), 'gt', f'서울대 한국어 {q}', f'Giáo trình Seoul {q}', f'서울대 한국어 {q}', '#53468F', 'Twoponds', nam, trang, isbn, ngan, hop, chua,
             ['Mỗi bài có đủ nghe, nói, đọc, viết', 'Bộ sách chia 6 trình độ, mỗi trình độ hai quyển A và B, khoảng 200 giờ học'], cap=cap)
SACH = [
 seoul('1A', 2013, 259, '9788953934283', 'Sơ cấp 1', 'Quyển đầu tiên cho người mới bắt đầu.', 'Bạn mới học, chưa biết hoặc vừa thuộc bảng chữ cái.', 'Bạn đã nói được câu đơn, chia được đuôi -아요/어요: xem 1B.'),
 seoul('1B', 2013, 243, '9788953934290', 'Sơ cấp 1', 'Nửa sau của trình độ 1, nối tiếp 1A.', 'Bạn đã học xong 1A.', 'Bạn chưa chắc phần chia đuôi câu cơ bản của 1A.'),
 seoul('2A', 2013, 271, '9788953934306', 'Sơ cấp 2', 'Câu dài hơn, bắt đầu nối vế.', 'Bạn đã xong 1A và 1B.', 'Bạn chưa nói được quá khứ, tương lai.'),
 seoul('2B', 2013, 275, '9788953934313', 'Sơ cấp 2', 'Quyển cuối của sơ cấp, chạm tới văn viết.', 'Bạn đã xong 2A, muốn chuẩn bị lên trung cấp.', 'Bạn cần luyện thi ngay: học quyển này song song với luyện đề.'),
 seoul('3A', 2015, 284, '9788953949522', 'Trung cấp 3', 'Bước vào trung cấp, trọng tâm là nói lại lời người khác.', 'Bạn đã học khoảng 400 giờ, tức là xong 2B hoặc tương đương.', 'Bạn sắp thi trong một, hai tháng: nên luyện đề theo dạng trước.'),
 seoul('3B', 2016, None, '9788953949539', 'Trung cấp 3', 'Hoàn thành trình độ 3, nối tiếp 3A.', 'Bạn đã xong 3A.', 'Bạn chưa quen câu gián tiếp ở 3A.'),
 seoul('4A', 2015, 264, '9788953949560', 'Trung cấp 4', 'Nửa đầu của trình độ 4.', 'Bạn đã xong 3A và 3B.', 'Bạn chỉ cần thi TOPIK 3: ưu tiên luyện đề.'),
 seoul('4B', 2015, 248, '9788953949577', 'Trung cấp 4', 'Nửa sau của trình độ 4, chủ đề trừu tượng hơn.', 'Bạn đã xong 4A.', 'Bạn chưa đọc được đoạn văn dài về chủ đề xã hội.'),
 b('cool-topik-2-tong-hop','th','COOL TOPIK II 종합서','Cool TOPIK II, sách tổng hợp','COOL TOPIK II','#C2413A','Hangeul Park',2021,404,'9791167340108','Có bảng từ vựng dịch sẵn tiếng Việt.','Bạn mới bắt đầu ôn TOPIK II, muốn có từ vựng kèm nghĩa tiếng Việt.','Bạn đã quen hết dạng câu, chỉ cần thêm đề.',['Từ vựng dịch 4 thứ tiếng, có tiếng Việt','Có ngữ pháp cơ bản kèm ví dụ','Học theo dạng câu, sau đó có đề thi thử']),
 b('hapgyeok-recipe-topik-2','th','TOPIK II 합격 레시피','TOPIK II “Công thức đỗ”','합격 레시피','#A9651B','Hangeul Park',2019,408,'9788955186260','Chia câu hỏi theo từng cấp 3, 4, 5, 6.','Bạn biết mình nhắm cấp mấy và muốn học đúng phần câu của cấp đó.','Bạn cần lời giải thích bằng tiếng Việt.',['Phân tích từng câu trong đề','Xếp hạng chủ đề hay ra','Chia đề theo mức điểm từng cấp']),
 b('sidae-topik-2-mot-lan-do','th','TOPIK II 한 번에 통과하기 (2026)','TOPIK II “Một lần là đỗ”, bản 2026','한 번에 통과하기','#1F5C99','Sidae Gosi',2026,660,'9791143404084','Dày và nhiều nội dung nhất nhóm tổng hợp.','Bạn tự học dài hơi, muốn lý thuyết và đề trong một cuốn.','Bạn còn ít thời gian, dễ ngợp với sách dày.',['Lý thuyết từ vựng, ngữ pháp theo chủ đề và cấp','5 đề thi thử','Giải thích tiếng Hàn, Anh, Trung']),
 b('topik-2-mot-cuon-la-ok','th','TOPIK II 한 권이면 OK (영어판)','TOPIK II “Một cuốn là OK”, bản tiếng Anh','한 권이면 OK','#2F7A6B','Dongyang Books',2018,272,'9791157682942','Mỏng, gọn, có bản dịch tiếng Anh.','Bạn muốn xem nhanh các dạng câu và đọc được tiếng Anh.','Bạn cần nhiều đề mới để luyện.',['Phân tích dạng câu rồi luyện tập','Có đề thật để làm quen','Kèm sổ từ vựng và ngữ pháp mỗi ngày']),
 b('ebs-topik-2-de-thi-thu','de','EBS TOPIK II 실전모의고사','EBS TOPIK II, đề thi thử','EBS 실전모의고사','#22477F','EBS',2025,598,'9788954794961','5 đề, kèm phiếu tô OMR như thi thật.','Bạn thi giấy, muốn tập tô phiếu và canh giờ.','Bạn chưa biết các dạng câu.',['5 đề thi thử','Có phiếu OMR để tập tô','Khổ lớn 268 × 385 mm'] ),
 b('cool-topik-2-de-thi-thu','de','COOL TOPIK II 실전 모의고사','Cool TOPIK II, đề thi thử','COOL 모의고사','#C2413A','Hangeul Park',2023,396,'9791167340405','5 đề TOPIK II, thêm 2 đề thi Nói.','Bạn định thi cả TOPIK Nói.','Bạn đang học đến sơ cấp.',['5 đề TOPIK II','2 đề TOPIK Nói','Tóm tắt dạng câu trước khi làm đề']),
 b('hot-topik-2-actual-test','de','HOT TOPIK II Actual Test','Hot TOPIK II, đề thi thử','HOT TOPIK II','#B5462B','Hangeul Park',2020,492,'9788955188448','5 đề với phần giải thích chi tiết.','Bạn tự học, cần lời giải kỹ để tự sửa lỗi.','Bạn muốn đề cập nhật theo các kỳ gần đây.',['5 đề thi thử','Phân tích và chiến lược từng câu','Lời giải chi tiết']),
 b('hapgyeok-recipe-de-thi-thu','de','TOPIK II 합격 레시피 실전모의고사','TOPIK II “Công thức đỗ”, đề thi thử','레시피 모의고사','#A9651B','Hangeul Park',2020,418,'9788955186277','Có đề riêng theo từng cấp trước khi làm đề đầy đủ.','Bạn đã học cuốn “Công thức đỗ” bản tổng hợp.','Bạn muốn đề cập nhật theo các kỳ gần đây.',['Đề chia theo cấp','Đề thi thử đầy đủ','File nghe đúng nhịp thời gian thi']),
 b('sidae-topik-2-de-thi-thu','de','TOPIK II 실전 모의고사 (2026)','TOPIK II đề thi thử Sidae, bản 2026','실전 모의고사 7회','#1F5C99','Sidae Gosi',2026,436,'9791143404091','5 đề giấy và 2 đề thi trên máy (IBT).','Bạn thi IBT, cần làm quen với thi trên máy.','Bạn cần từ vựng dịch tiếng Việt.',['7 đề: 5 đề trong sách, 2 đề IBT trực tuyến','Từ hay gặp dịch Anh, Trung, Nhật','Kèm sổ từ và ngữ pháp']),
 b('cool-topik-2-doc','kn','COOL TOPIK II 읽기','Cool TOPIK II, Đọc','COOL 읽기','#C2413A','Hangeul Park',2022,268,'9791167340115','Chia 50 câu Đọc thành 8 dạng.','Bạn mất nhiều điểm phần Đọc, hay thiếu giờ.','Bạn thiếu từ vựng: học từ trước.',['8 dạng câu Đọc','Chiến lược cho từng câu 1–50','Trình bày cả cách giải']),
 b('cool-topik-2-viet','kn','COOL TOPIK II 쓰기','Cool TOPIK II, Viết','COOL 쓰기','#C2413A','Hangeul Park',2022,264,'9791167340139','Có sẵn lịch học 3 tuần và 5 tuần.','Bạn hay bỏ trống phần Viết, cần học lại từ cách đặt câu.','Bạn cần người sửa bài: sách không chấm được bài của bạn.',['Lịch học 3 tuần hoặc 5 tuần','Học từ nền tảng viết câu','Câu dự đoán để luyện']),
 b('cool-topik-2-tu-vung','kn','COOL TOPIK II 중급 어휘','Cool TOPIK II, từ vựng trung cấp','COOL 어휘','#C2413A','Hangeul Park',2023,472,'9791167340122','Khổ nhỏ, kèm sổ từ và tấm che màu.','Bạn đang lên cấp 3, 4 và thiếu từ.','Bạn đã chắc từ trung cấp, cần từ cao cấp.',['Khổ nhỏ 148 × 210 mm','Kèm sổ từ, phiếu bài tập, tấm che','Có file nghe miễn phí']),
 b('hot-topik-2-nghe','kn','HOT TOPIK II 듣기','Hot TOPIK II, Nghe','HOT 듣기','#B5462B','Hangeul Park',2024,244,'9791167340757','Dựa trên đề kỳ 83 và 91.','Bạn nghe không kịp, muốn luyện theo từng dạng.','Bạn chỉ cần làm trọn đề Nghe.',['Phân tích từ đề kỳ 83 và 91','Có từ vựng theo dạng câu','Có lời nghe và đáp án']),
]
e = html.escape
def bia(s):
    p = f'/assets/sach/{s["slug"]}.jpg'
    if os.path.exists(R + p): return f'<img class="bia" src="{p}" alt="Bìa sách {e(s["ten"])}" loading="lazy">'
    return f'<span class="bia ve" style="--c:{s["mau"]}" aria-hidden="true"><b class="ko" lang="ko">{e(s["bia"])}</b><i>{e(s["nxb"])}</i></span>'
CSS = '''<style>
.sa .bia{display:block;width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:4px 10px 10px 4px;box-shadow:0 8px 20px rgba(61,51,112,.18)}
.sa .ve{background:linear-gradient(90deg,rgba(0,0,0,.22) 0 5%,transparent 5%),var(--c);color:#fff;padding:16% 10% 10% 15%;display:flex;flex-direction:column;justify-content:space-between}
.sa .ve b{font-size:23px;line-height:1.25;word-break:keep-all}.sa .ve i{font-style:normal;font-size:13px}
.sa .tb{font-size:15px;color:var(--muted);background:var(--soft);border-radius:12px;padding:10px 14px;margin:0 0 18px}
.sa .loc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}
.sa .loc button{font:600 15.5px inherit;font-family:inherit;min-height:44px;padding:8px 16px;border:1.5px solid var(--line);border-radius:22px;background:#fff;color:var(--ink);cursor:pointer}
.sa .loc button[aria-pressed=true]{background:var(--pur);border-color:var(--pur);color:#fff}
.sa .nh h2{font-size:clamp(22px,3vw,28px);margin:34px 0 2px}.sa .nh>p{margin:0 0 18px;color:var(--muted)}
.sa .ke{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px 24px}
.sa .q{display:flex;flex-direction:column;text-decoration:none;color:var(--ink)}
.sa .q .bia{margin-bottom:14px;transition:transform .15s}.sa .q:hover .bia{transform:translateY(-4px)}
.sa .q h3{font-size:17.5px;line-height:1.35;margin:0 0 4px}.sa .q small{font-size:14px;color:var(--muted)}.sa .q p{font-size:15.5px;line-height:1.5;margin:6px 0 10px}
.sa .q em{margin-top:auto;font-style:normal;font-weight:700;color:var(--pur);font-size:15.5px}
.sa .sach{display:grid;grid-template-columns:200px minmax(0,1fr);gap:28px;align-items:center;border:1px solid var(--line);border-radius:18px;padding:22px;margin:0 0 24px}
.sa dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 16px;margin:0 0 16px;font-size:16px}.sa dt{color:var(--muted)}.sa dd{margin:0;font-weight:600}
.sa .cho{font-size:15px;color:var(--gold-d);margin:10px 0 0}
.sa details{border:1px solid var(--line);border-radius:14px;margin:0 0 10px}
.sa summary{cursor:pointer;display:grid;grid-template-columns:64px minmax(0,1fr) auto;gap:10px;padding:14px 16px;list-style:none}.sa summary::-webkit-details-marker{display:none}
.sa summary b{color:var(--pur)}.sa summary em{font-style:normal;font-size:14.5px;color:var(--muted)}
.sa details ul{list-style:none;margin:0;padding:0 16px 8px}.sa details li{border-top:1px solid var(--line);display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 16px;padding:11px 0;font-size:16px}.sa details small{font-size:15px;color:var(--muted)}
@media(max-width:900px){.sa .ke{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:620px){.sa .ke{grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 16px}.sa .ve b{font-size:19px}.sa .sach{grid-template-columns:minmax(0,1fr)}.sa .sach .bia{max-width:160px}}
</style>'''
QC = '<p class="tb"><b>Trang có link tiếp thị.</b> Nari nhận hoa hồng nếu bạn mua sách qua link ở đây, giá bạn trả không đổi.</p>'
def ngu_phap():
    t = open(R + '/ngu-phap-tieng-han/index.html', encoding='utf-8').read(); g = {}; kq = {}
    for l in open(R + '/data/ngu-phap-seoul.txt', encoding='utf-8'):
        m = re.match(r'(\d+)\|([^|]+)\|', l)
        if m: g[m[1]] = m[2]
    for li in re.findall(r'<li\b.*?</li>', t, re.S):
        n = re.search(r'class="so">(\d+)<', li); k = re.search(r'(\d[AB]) · Bài (\d+)', li); x = re.search(r'class="t ko" lang="ko">(.*?)</span>(?=<span class="tr"|</|<span)', li, re.S)
        if not (n and k): continue
        x = re.sub('<[^>]+>', '', re.search(r'class="t ko" lang="ko">(.*?)<span class="tr"', li, re.S)[1])
        h = re.search(r'href="([^"]+)"', li)
        kq.setdefault(k[1], {}).setdefault(int(k[2]), []).append((h and h[1], x, g.get(n[1], '')))
    return kq
CD = {  # chủ đề từng bài, viết gọn từ mục lục nhà sách công khai
 '3A': ['Đón người mới, kể lại điều nghe được', 'Nhờ vả, nói lại lời yêu cầu', 'Thời tiết, chuyện ngoài dự đoán', 'Ăn uống, nhận xét sau khi thử', 'Mua sắm, phân vân và tiếc nuối', 'Lịch hẹn, giải thích lý do', 'Đồ dùng trục trặc, cách xử lý', 'Tai nạn, sự cố', 'Ngày Hangeul, văn hóa Hàn Quốc'],
 '3B': ['Kết hôn, dự định tương lai', 'Công việc, giờ giấc tự do', 'Tập thể dục và sức khỏe', 'Trang phục, ngoại hình', 'Nhớ quê, tuổi tác', 'Tiết kiệm điện', 'Nhạc cụ truyền thống gayageum', 'Quan hệ, chuyện yêu đương', 'Đồ vỡ, sự cố trong nhà'],
 '4A': ['Năng khiếu và nghề nghiệp', 'Sống khỏe', 'Thể thao', 'Nam và nữ', 'Tục ngữ, quán ngữ', 'Biểu diễn và lễ hội', 'Đúng và sai', 'Thế giới thú vị', 'Văn hóa đại chúng Hàn Quốc'],
 '4B': ['Chuyện xưa, thần thoại', 'Ngôn ngữ và đời sống', 'Bảo vệ môi trường', 'Du lịch', 'Thế giới con số', 'Động vật và thực vật', 'Bí ẩn khoa học', 'Gặp gỡ và chia ly', 'Truyện Heungbu và Nolbu'],
}
K = 'https://product.kyobobook.co.kr/detail/'; Y = 'https://www.yes24.com/product/goods/'; H = 'https://www.sisabooks.com/hangeul/shop/view?book_num='
XEM = {  # trang giới thiệu của nhà xuất bản / nhà sách, chỉ hiện khi chưa có ảnh bìa
 'seoul-1a': K+'S000000767606', 'seoul-1b': K+'S000000767607', 'seoul-2a': K+'S000000767608', 'seoul-2b': K+'S000000767609',
 'seoul-3a': Y+'23348187', 'seoul-3b': Y+'24346149', 'seoul-4a': Y+'23557953', 'seoul-4b': Y+'23904773',
 'cool-topik-2-tong-hop': H+'103390', 'hapgyeok-recipe-topik-2': H+'103080', 'sidae-topik-2-mot-lan-do': K+'S000218796342', 'topik-2-mot-cuon-la-ok': Y+'66794720',
 'ebs-topik-2-de-thi-thu': 'https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=373408155', 'cool-topik-2-de-thi-thu': H+'103464', 'hot-topik-2-actual-test': H+'103161',
 'hapgyeok-recipe-de-thi-thu': H+'103164', 'sidae-topik-2-de-thi-thu': K+'S000218973179', 'cool-topik-2-doc': H+'103401', 'cool-topik-2-viet': H+'103429', 'cool-topik-2-tu-vung': H+'103483',
 'hot-topik-2-nghe': 'https://examplus.co.kr/product/%ED%95%9C%EA%B8%80%ED%8C%8C%ED%81%AC-%ED%95%9C%EA%B5%AD%EC%96%B4%EB%8A%A5%EB%A0%A5%EC%8B%9C%ED%97%98-hot-topik-2-%EB%93%A3%EA%B8%B0/4659/',
}
GT = {  # giới thiệu tự viết bằng tiếng Việt, dựa trên thông tin nhà xuất bản công bố
 'cool-topik-2-tong-hop': 'Cuốn này dành cho người muốn ôn TOPIK II từ đầu đến cuối trong một quyển. Bạn học từ và ngữ pháp trước, rồi làm quen từng dạng câu Nghe, Viết, Đọc. Mỗi dạng có câu đề thật làm mẫu và bài tương tự để luyện. Từ vựng ghi kèm cụm hay dùng, từ đồng nghĩa, trái nghĩa và nghĩa tiếng Việt, nên người tự học ở Việt Nam dễ dùng.',
 'hapgyeok-recipe-topik-2': 'Điểm riêng của cuốn này là chia đề theo cấp. Nhắm cấp 3 thì bạn học đúng nhóm câu của cấp 3, chắc rồi mới lên phần cấp 4, 5, 6. Phần Nghe xếp theo tình huống, phần Đọc xếp theo loại văn bản, chủ đề hay ra được xếp hạng để bạn biết nên ôn gì trước. Giáo viên cũng dùng được để soạn bài.',
 'cool-topik-2-de-thi-thu': 'Sách để luyện đề ở giai đoạn cuối. Phần đầu nhắc lại các dạng câu và mẹo làm từng phần, sau đó là 5 đề trọn vẹn. Đề có đưa chủ đề thời sự vào, giúp bạn thêm từ mới và kiến thức nền. Sổ tay bỏ túi tiện xem lại ngay trước ngày thi.',
 'hot-topik-2-actual-test': 'Sách tách làm hai phần: quyển đề và quyển giải. Quyển đề có 5 đề để bạn làm như thi thật. Quyển giải phân tích từng câu và hướng làm bài, hợp với người tự học cần biết vì sao mình sai.',
 'hapgyeok-recipe-de-thi-thu': 'Cuốn luyện đề đi cùng “Công thức đỗ” bản tổng hợp. Bạn làm đề nhỏ theo cấp mình nhắm trước, quen rồi mới sang đề đầy đủ. File nghe chạy đúng nhịp thời gian như phòng thi. Đầu sách giải có bảng tóm tắt loại bài và cách làm của từng câu.',
 'cool-topik-2-doc': 'Sách chuyên phần Đọc, đi từ dạng câu đến từng câu cụ thể. Câu nào từ 1 đến 50 cũng có mẹo riêng, câu đề thật giải mẫu và bài luyện thêm. Phần đáp án trình bày cả cách suy luận, nên bạn tự học được mà không cần lớp.',
 'cool-topik-2-viet': 'Sách dành cho người sợ phần Viết. Nội dung gói trong những quy tắc cần nhất, đi lần lượt từ câu 51 đến câu 54. Mỗi câu hỏi có nhiều câu trả lời mẫu để bạn thấy cùng một ý có thể viết theo nhiều cách. Có bài luyện viết canh giờ và lịch học để theo.',
 'cool-topik-2-tu-vung': 'Sách học từ theo ngày: 50 ngày, 15 chủ đề, mỗi ngày một bài. Từ cần học trước được đánh dấu để bạn không bị ngợp. Tấm che màu và phiếu bài tập giúp tự kiểm tra ngay trên sách. Trang nhà xuất bản không ghi có nghĩa tiếng Việt hay không, bạn nên hỏi người bán trước khi mua.',
 'hot-topik-2-nghe': 'Sách chuyên phần Nghe, chia làm hai chặng: câu 1–30 cho người nhắm cấp 3–4, câu 31–50 cho người nhắm cấp 5–6. Bạn chỉ cần học chặng hợp với mình rồi làm đề thử ở cuối sách. Phụ lục gom sẵn từ và cụm hay gặp theo từng dạng câu.',
}
ML = {  # mục lục tóm tắt bằng tiếng Việt: (phần, nội dung)
 'cool-topik-2-tong-hop': [('Chương 1', 'Từ vựng và ngữ pháp cần biết'), ('Chương 2 · Nghe', '6 dạng: chọn tranh, nối lời thoại, nắm diễn biến, chi tiết, ý chính, thái độ người nói'), ('Chương 2 · Viết', '2 dạng: hoàn thành đoạn, viết bài'), ('Chương 2 · Đọc', '8 dạng: ngữ pháp, diễn đạt tương đương, tiêu đề, chi tiết, ý chính, quan hệ câu, điền theo ngữ cảnh, thái độ và cảm xúc'), ('Sách kèm', '3 đề thi thử, đáp án và giải thích')],
 'hapgyeok-recipe-topik-2': [('Cấp 3', 'Ngữ pháp và từ vựng, tình huống, chi tiết, ý chính, sắp xếp câu, điền trống, biểu đồ'), ('Cấp 4', 'Hội thoại trang trọng, văn nghị luận và giải thích, tiêu đề báo, bài viết cá nhân'), ('Cấp 5', 'Thảo luận, bài giảng, phỏng vấn; văn giải thích dài'), ('Cấp 6', 'Tiểu thuyết, phim tài liệu, bài giảng, viết theo chủ đề'), ('Cuối mỗi cấp', '1 đề thi thử của cấp đó')],
 'topik-2-mot-cuon-la-ok': [('Nghe', 'Mẹo thi, từ vựng và ngữ pháp hôm nay, phân tích dạng câu, luyện tập, đáp án'), ('Viết', 'Cùng trình tự như phần Nghe'), ('Đọc', 'Cùng trình tự như phần Nghe'), ('Sổ tay', 'Từ vựng, ngữ pháp, quán ngữ và tục ngữ hay gặp')],
 'cool-topik-2-de-thi-thu': [('Phần 1', 'Dạng câu Nghe, Viết, Đọc'), ('Phần 2', '5 đề thi thử'), ('Phụ lục', '2 đề thi Nói, phiếu tô OMR'), ('Sách kèm', 'Đáp án, giải thích và sổ tay ôn gấp')],
 'hot-topik-2-actual-test': [('Sách đề', '5 đề thi thử'), ('Sách giải', 'Giới thiệu TOPIK II, phân tích và chiến lược từng câu, lời giải 5 đề')],
 'hapgyeok-recipe-de-thi-thu': [('Đề theo cấp', 'Cấp 3, 4, 5, 6, mỗi cấp 2 đề'), ('Đề đầy đủ', '3 đề thi thử'), ('Sách giải', 'Bảng liên kết các phần, chiến lược từng dạng, lời giải')],
 'cool-topik-2-doc': [('Phần 1', '8 dạng câu: ngữ pháp, chủ đề, chi tiết, sắp xếp câu, điền trống, tiêu đề báo, ý chính, cảm xúc'), ('Phần 2', 'Luyện câu 1–27'), ('Phần 3', 'Luyện câu 28–50'), ('Phần 4', '2 đề thi thử'), ('Sách kèm', 'Đáp án và giải thích')],
 'cool-topik-2-viet': [('Mở đầu', 'Lịch học 3 tuần và 5 tuần'), ('Câu 51', 'Văn bản thực tế, luyện viết trong 5 phút'), ('Câu 52', 'Hòa hợp câu, từ nối, đuôi văn viết, luyện viết trong 5 phút'), ('Câu 53', 'Cách viết giấy ô, 8 kiểu biểu đồ, luyện viết trong 10 phút'), ('Câu 54', 'Phân tích đề, lập dàn ý, mở – thân – kết, luyện viết trong 30 phút'), ('Cuối sách', '5 đề thi thử, đáp án, phiếu OMR')],
 'cool-topik-2-tu-vung': [('Ngày 1–10', 'Con người; suy nghĩ và cảm xúc'), ('Ngày 11–20', 'Đời sống hằng ngày; giải trí'), ('Ngày 21–30', 'Quốc gia, chính trị; xã hội hiện đại; văn hóa'), ('Ngày 31–41', 'Sức khỏe; công việc; kinh tế, tiêu dùng'), ('Ngày 42–50', 'Giao tiếp; môi trường; khoa học; sự cố; giáo dục'), ('Phụ lục', 'Học thêm, đáp án, lời nghe')],
 'hot-topik-2-nghe': [('Phần 1', 'Dạng 1–10, câu 1–30, nhắm cấp 3–4'), ('Phần 2', 'Dạng 11–20, câu 31–50, nhắm cấp 5–6'), ('Phần 3', '2 đề thi thử'), ('Phụ lục', 'Lời nghe, đáp án, từ vựng theo dạng câu')],
}
def ghi(so, slug, meta, body):
    open(f'{R}/noi-dung/{so}-sach-{slug}.html', 'w', encoding='utf-8').write('<!--' + json.dumps(meta, ensure_ascii=False) + '-->\n' + CSS + '\n<div class="sa">' + body + '</div>\n')
def the(s):
    i = ' · '.join(x for x in [s['cap'], s['nxb'], s['nam'] and str(s['nam'])] if x)
    return f'<a class="q" href="{GOC}{s["slug"]}/">{bia(s)}<h3>{e(s["viet"])}</h3><small>{i}</small><p>{e(s["ngan"])}</p><em>Xem chi tiết ›</em></a>'
def main():
    NP = ngu_phap()
    thieu = any(not os.path.exists(f'{R}/assets/sach/{s["slug"]}.jpg') for s in SACH)
    h = '<div class="wrap"><article><p class="crumb"><a href="/">Trang chủ</a> › Tủ sách</p><h1>Tủ sách tiếng Hàn và TOPIK</h1><p class="lead">Giáo trình, sách ôn và bộ đề TOPIK II ở một chỗ. Bấm vào từng cuốn để xem sách hợp với ai và có gì bên trong.</p>' + (QC if any(x['mua'] for x in SACH) else '') + '<div class="loc" role="group" aria-label="Lọc sách"><button aria-pressed="true" data-l="">Tất cả</button>' + ''.join(f'<button aria-pressed="false" data-l="{k}">{t}</button>' for k, t in [('gt', 'Giáo trình'), ('th', 'Ôn tổng hợp'), ('de', 'Bộ đề'), ('kn', 'Từng kỹ năng')]) + '</div>'
    if thieu: h += '<p class="cho">Bìa trên trang là hình minh họa. Bấm vào từng cuốn để mở trang có bìa thật.</p>'
    for k, t, m in NHOM:
        h += f'<section class="nh" data-n="{k}"><h2>{t}</h2><p>{m}</p><div class="ke">' + ''.join(the(s) for s in SACH if s['nhom'] == k) + '</div></section>'
    h += '''<script>(function(){var b=document.querySelectorAll('.loc button');b.forEach(function(x){x.onclick=function(){b.forEach(function(y){y.setAttribute('aria-pressed',y===x)});document.querySelectorAll('.nh').forEach(function(n){n.hidden=!!x.dataset.l&&n.dataset.n!==x.dataset.l})}})})()</script>'''
    h += '</article></div>'
    ghi(80, 'danh-sach', dict(path=GOC, nav='tl', type='page', title='Giáo trình tiếng Hàn và sách ôn thi TOPIK II nên mua', h1='Tủ sách tiếng Hàn và TOPIK', desc='Giáo trình Seoul 1A–4B, sách ôn TOPIK II, bộ đề thi thử, sách từng kỹ năng: hợp với ai, có gì bên trong, mua bản nào.', lead='Giáo trình, sách ôn và bộ đề TOPIK II ở một chỗ. Bấm vào từng cuốn để xem sách hợp với ai và có gì bên trong.', crumb=[['Trang chủ', '/'], ['Tủ sách', GOC]]), h)
    for i, s in enumerate(SACH):
        tt = [('Tên sách', f'<span class="ko" lang="ko">{e(s["ten"])}</span>'), ('Trình độ', s['cap']), ('Nhà xuất bản', s['nxb']), ('Năm', s['nam']), ('Độ dày', s['trang'] and f'{s["trang"]} trang'), ('ISBN', s['isbn'])]
        mua = f'<a class="btn main" href="{e(s["mua"])}" rel="sponsored nofollow noopener" target="_blank">Mua sách này</a>' if s['mua'] else ''
        if not os.path.exists(f'{R}/assets/sach/{s["slug"]}.jpg'): mua += f'<p style="margin:12px 0 0"><a href="{e(XEM[s["slug"]])}" target="_blank" rel="nofollow noopener">Xem bìa thật và giới thiệu sách (tiếng Hàn) ›</a></p>'
        h = (QC if s['mua'] else '') + f'<div class="sach">{bia(s)}<div><dl>' + ''.join(f'<dt>{a}</dt><dd>{v}</dd>' for a, v in tt if v) + f'</dl>{mua}</div></div>'
        if s['slug'] in GT: h += f'<h2>Giới thiệu sách</h2><p>{e(GT[s["slug"]])}</p>'
        h += f'<h2>Sách hợp với ai?</h2><div class="tw"><table><tr><th>Nên chọn khi</th><th>Chưa nên chọn khi</th></tr><tr><td>{e(s["hop"])}</td><td>{e(s["chua"])}</td></tr></table></div><h2>Điểm nổi bật</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in s['diem']) + '</ul>'
        if s['slug'] in ML: h += '<h2>Mục lục tóm tắt</h2><div class="tw"><table>' + ''.join(f'<tr><th scope="row" style="width:34%">{x}</th><td>{y}</td></tr>' for x, y in ML[s['slug']]) + '</table></div>'
        if s['nhom'] == 'gt':
            q = s['slug'][-2:].upper(); d = NP[q]; n = sum(map(len, d.values())); mo = sum(1 for v in d.values() for x in v if x[0])
            h += f'<div class="box warn"><p><b>Đừng mua nhầm.</b> <span class="ko" lang="ko">서울대 한국어</span> (Twoponds) và <span class="ko" lang="ko">서울대 한국어+</span> (NXB Đại học Quốc gia Seoul) là hai bộ khác nhau. Trang này theo bộ Twoponds.</p></div>'
            h += f'<h2>{"Mục lục và ngữ pháp" if q in CD else "Ngữ pháp từng bài"}: {len(d)} bài, {n} mẫu</h2><p>' + ('Bấm vào từng mẫu để xem giải thích tiếng Việt do Nari tự soạn.' if mo == n else f'Đã có bài giải thích cho {mo} mẫu, các mẫu còn lại đang mở dần.' if mo else 'Bài giải thích tiếng Việt đang được mở dần.') + '</p>'
            for j, (bai, v) in enumerate(sorted(d.items())):
                h += f'<details{" open" if not j else ""}><summary><b>Bài {bai}</b><span>{CD[q][(bai-1) % 9] if q in CD else ""}</span><em>{len(v)} mẫu</em></summary><ul>' + ''.join('<li>' + (f'<a class="ko" lang="ko" href="{u}">{x}</a>' if u else f'<span class="ko" lang="ko">{x}</span>') + (f'<small>{y}</small>' if y else '') + '</li>' for u, x, y in v) + '</ul></details>'
            if q == '3A': h += '<h2>Lịch tự học 10 tuần</h2><p>Mỗi tuần một bài, khoảng 10 giờ. Tuần 10 ôn lại.</p><div class="tw"><table><tr><th>Ngày</th><th>Việc cần làm</th></tr><tr><td>1</td><td>Học từ mới, đọc trước ngữ pháp ở trên</td></tr><tr><td>2–3</td><td>Học ngữ pháp trong sách, mỗi mẫu tự đặt 3 câu</td></tr><tr><td>4</td><td>Nghe hai lần không nhìn lời, lần ba mới mở lời</td></tr><tr><td>5</td><td>Đọc bài đọc, gạch các mẫu vừa học</td></tr><tr><td>6</td><td>Viết 5–7 câu theo chủ đề, làm bài tập</td></tr><tr><td>7</td><td>Ôn lỗi sai trong tuần</td></tr></table></div>'
        else:
            h += '<h2>Học kèm miễn phí trên Nari</h2><ul><li><a href="/luyen-de/">Luyện đề theo từng dạng câu</a></li><li><a href="/ngu-phap-topik/cau-1-2/">Ngữ pháp TOPIK câu 1–2</a> và <a href="/ngu-phap-topik/cau-3-4/">câu 3–4</a></li><li><a href="/viet-topik/">Cách viết TOPIK II</a></li></ul>'
        cung = [x for x in SACH if x['nhom'] == s['nhom'] and x is not s]
        k = [x for x in SACH if x['nhom'] == s['nhom']].index(s); v = max(0, min(k - 1, len(cung) - 4)); cung = cung[v:v + 4]
        h += '<h2>Sách cùng nhóm</h2><div class="ke">' + ''.join(the(x) for x in cung) + f'</div><p><a href="{GOC}">‹ Về tủ sách</a></p>'
        ghi(81, s['slug'], dict(path=f'{GOC}{s["slug"]}/', nav='tl', type='article', title=f'{s["viet"]}: hợp với ai, có gì bên trong', h1=s['viet'], lead=s['ngan'], desc=f'{s["viet"]} ({s["ten"]}): {s["ngan"]} {s["hop"]}', crumb=[['Trang chủ', '/'], ['Tủ sách', GOC], [s['viet'], f'{GOC}{s["slug"]}/']]), h)
    print(len(SACH), 'sách;', {q: sum(map(len, d.values())) for q, d in NP.items()})
if __name__ == '__main__': main()
