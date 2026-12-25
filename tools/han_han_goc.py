# Trang "Học Hán Hàn theo gốc" — mỗi gốc 1 trang /han-han-theo-goc/<slug>/ (cô 17/12, cho nhóm Zalo Hán Hàn, người sơ cấp).
# Không hiện chữ Hán trên trang (cô chốt). Chạy: python3 tools/han_han_goc.py → ghi noi-dung/43-goc-<slug>.html, rồi build.
# Mỗi từ: (tiếng Hàn, Hán Việt, nghĩa tiếng Việt, tách gốc)
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

AM_BAL = [('발 PHÁT (ra)','phát ra, xảy ra, tìm ra, lớn mạnh','phat-phat-ra'),('발 PHÁT (tóc)','tóc','phat-toc'),('발 (gốc khác, thuần Hàn)','bát, bạt; bàn chân','')]

GOC = {
'hanh': dict(
  so=43, am='행', hv='HÀNH', ngan='đi, làm', app='%E8%A1%8C',
  intro='Gốc <b>행 (hành)</b> nghĩa gốc là “con đường, bước đi”. Từ “đi”, người ta dùng nó cho “làm, thực hiện”, rồi “lan ra”, và một cách đọc riêng là “hàng”.',
  vidu=('여행', '여 (lữ = đi xa) + 행 (hành = đi)', 'đi xa → <b>du lịch</b>'),
  nghia=[
   ('ĐI, DI CHUYỂN', 'Hành trình, bộ hành, phi hành: 행 ở đây là bước đi, sự di chuyển.', [
    ('여행','lữ hành','du lịch','여 lữ (đi xa) + 행 đi'),
    ('여행사','lữ hành xã','công ty du lịch','여행 + 사 xã (công ty)'),
    ('여행지','lữ hành địa','điểm du lịch','여행 + 지 địa (nơi)'),
    ('여행객','lữ hành khách','khách du lịch','여행 + 객 khách'),
    ('해외여행','hải ngoại lữ hành','du lịch nước ngoài','해외 hải ngoại (nước ngoài) + 여행'),
    ('신혼여행','tân hôn lữ hành','tuần trăng mật','신혼 tân hôn (mới cưới) + 여행'),
    ('비행','phi hành','bay','비 phi (bay) + 행 đi'),
    ('비행기','phi hành cơ','máy bay','비행 + 기 cơ (máy)'),
    ('보행','bộ hành','đi bộ','보 bộ (bước chân) + 행 đi'),
    ('보행자','bộ hành giả','người đi bộ','보행 + 자 giả (người)'),
    ('통행','thông hành','đi lại, qua lại','통 thông (thông qua) + 행 đi'),
    ('일방통행','nhất phương thông hành','đường một chiều','일방 (một phía) + 통행'),
    ('주행','tẩu hành','(xe) chạy','주 tẩu (chạy) + 행 đi'),
    ('운행','vận hành','(xe, tàu) chạy theo tuyến','운 vận (chuyển) + 행 đi'),
    ('행인','hành nhân','người qua đường','행 đi + 인 nhân (người)'),
    ('행진','hành tiến','diễu hành','행 đi + 진 tiến (tiến lên)'),
    ('행성','hành tinh','hành tinh','행 đi + 성 tinh (sao): sao đi quanh mặt trời'),
   ]),
   ('LÀM, THỰC HIỆN', 'Từ “đi” thành “làm”: đi làm một việc, thực hiện một việc.', [
    ('행동','hành động','hành động','행 làm + 동 động'),
    ('행위','hành vi','hành vi','행 làm + 위 vi (làm)'),
    ('행사','hành sự','SỰ KIỆN, lễ hội ⚠️','행 làm + 사 sự (việc): việc được tổ chức'),
    ('행사장','hành sự trường','nơi tổ chức sự kiện','행사 + 장 trường (nơi)'),
    ('진행','tiến hành','tiến hành, diễn ra','진 tiến + 행 làm'),
    ('진행자','tiến hành giả','người dẫn chương trình (MC)','진행 + 자 giả (người)'),
    ('실행','thực hành','thực hiện (kế hoạch)','실 thực (thật) + 행 làm'),
    ('시행','thi hành','thi hành (luật, chính sách)','시 thi (đưa ra) + 행 làm'),
    ('수행','toại hành','thực hiện, hoàn thành (nhiệm vụ)','수 toại (làm trọn) + 행 làm'),
    ('집행','chấp hành','thi hành (án, ngân sách)','집 chấp (cầm) + 행 làm'),
    ('병행','tịnh hành','làm song song','병 tịnh (cùng lúc) + 행 làm'),
    ('언행','ngôn hành','lời nói và việc làm','언 ngôn (lời) + 행 làm'),
    ('행정','hành chính','hành chính','행 làm + 정 chính (việc nước)'),
    ('폭행','bạo hành','hành hung, đánh người','폭 bạo (bạo lực) + 행 làm'),
   ]),
   ('LAN RA, ĐƯỢC LƯU HÀNH', 'Một thứ “đi” khắp nơi: lan ra, được nhiều người dùng.', [
    ('유행','lưu hành','thịnh hành, mốt','유 lưu (trôi, chảy) + 행 đi'),
    ('유행어','lưu hành ngữ','từ đang thịnh hành','유행 + 어 ngữ (từ)'),
    ('발행','phát hành','phát hành (sách, báo, tiền)','발 phát (đưa ra) + 행 đi'),
    ('흥행','hưng hành','ăn khách (phim, show)','흥 hưng (thịnh) + 행 đi'),
    ('현행','hiện hành','hiện hành, đang áp dụng','현 hiện (bây giờ) + 행 đi'),
   ]),
   ('HÀNG (đọc là “hàng”)', 'Cùng chữ nhưng đọc Hán Việt là “hàng”: hàng lối, cửa hàng.', [
    ('은행','ngân hàng','ngân hàng','은 ngân (bạc) + 행 hàng (cửa hàng)'),
   ]),
  ],
  bay=[('행','HẠNH','may mắn', 'Cùng đọc <b>행</b> nhưng là một gốc KHÁC: <b>hạnh</b> (may mắn). Không liên quan gì đến “đi, làm”. Học đủ ở trang <a href="/han-han-theo-goc/hanh-may-man/">gốc 행 (hạnh)</a>.', [
    ('행복','hạnh phúc','hạnh phúc','행 hạnh + 복 phúc'),
    ('행복감','hạnh phúc cảm','cảm giác hạnh phúc','행복 + 감 cảm'),
    ('행운','hạnh vận','may mắn','행 hạnh + 운 vận'),
    ('다행','đa hạnh','may quá, may mà','다 đa (nhiều) + 행 hạnh'),
    ('불행','bất hạnh','bất hạnh','불 bất (không) + 행 hạnh'),
  ]),
  ('행','HẠNH','cây mơ, cây hạnh','Gốc thứ ba đọc 행: <b>hạnh</b> là tên cây (cây mơ, cây hạnh). Ít gặp, nhưng có 2 từ trùng âm rất dễ nhầm:', [
    ('은행','ngân hạnh','quả bạch quả (ngân hạnh) ⚠️ trùng âm với 은행 ngân hàng','은 ngân (bạc) + 행 hạnh (cây)'),
    ('은행나무','ngân hạnh + 나무','cây bạch quả','은행 + 나무 (cây, từ thuần Hàn)'),
    ('행인','hạnh nhân','hạnh nhân ⚠️ trùng âm với 행인 người qua đường','행 hạnh + 인 nhân (hạt)'),
  ])],
  am_list=[('행 HÀNH / HÀNG','đi, làm; hàng','hanh'),('행 HẠNH','hạnh phúc, may mắn','hanh-may-man'),('행 HẠNH','cây mơ, cây hạnh (ít gặp)','')],
  meo='Gặp 행 thì nghĩ <b>“ĐI / LÀM”</b> trước (여행 = đi xa, 행동 = việc làm). Nghĩa là may mắn, vui vẻ (행복, 행운) thì đó là gốc <b>HẠNH</b>. 은행 là trường hợp riêng, nhớ luôn là “ngân hàng”.',
),
'hanh-may-man': dict(
  so=44, am='행', hv='HẠNH', ngan='hạnh phúc, may mắn', app='%E5%B9%B8',
  intro='Gốc <b>행 (hạnh)</b> nghĩa là “phúc, may”. Cùng đọc 행 như gốc <b>hành</b> (đi, làm) nhưng là một gốc hoàn toàn khác.',
  vidu=('행복', '행 (hạnh = may, phúc) + 복 (phúc)', 'may mắn, có phúc → <b>hạnh phúc</b>'),
  nghia=[
   ('HẠNH PHÚC, VUI SƯỚNG', 'Cảm giác sung sướng, đủ đầy.', [
    ('행복','hạnh phúc','hạnh phúc (danh từ)','행 hạnh + 복 phúc'),
    ('행복하다','hạnh phúc + 하다','hạnh phúc (tính từ)','행복 + 하다'),
    ('행복감','hạnh phúc cảm','cảm giác hạnh phúc','행복 + 감 cảm'),
    ('불행','bất hạnh','sự bất hạnh','불 bất (không) + 행 hạnh'),
    ('불행하다','bất hạnh + 하다','bất hạnh (tính từ)','불행 + 하다'),
   ]),
   ('MAY MẮN', 'Gặp chuyện tốt, thoát chuyện xấu.', [
    ('행운','hạnh vận','vận may, may mắn','행 hạnh + 운 vận (vận số)'),
    ('행운아','hạnh vận nhi','người may mắn','행운 + 아 nhi (đứa trẻ, người)'),
    ('다행','đa hạnh','may quá, may mà','다 đa (nhiều) + 행 hạnh'),
    ('다행히','đa hạnh + 히','may mà, may thay','다행 + 히 (đuôi trạng từ)'),
    ('천만다행','thiên vạn đa hạnh','may vô cùng, quá may','천만 (nghìn vạn) + 다행'),
   ]),
  ],
  bay=[('행','HÀNH','đi, làm','Cùng đọc <b>행</b> nhưng là gốc <b>hành</b>: đi, làm, lan ra, và đọc “hàng” trong 은행 ngân hàng. Học đủ 42 từ ở trang <a href="/han-han-theo-goc/hanh/">gốc 행 (hành)</a>.', [
    ('여행','lữ hành','du lịch','여 lữ (đi xa) + 행 đi'),
    ('행동','hành động','hành động','행 làm + 동 động'),
    ('행사','hành sự','sự kiện, lễ hội','행 làm + 사 sự (việc)'),
    ('은행','ngân hàng','ngân hàng','은 ngân (bạc) + 행 hàng'),
  ]),
  ('행','HẠNH','cây mơ, cây hạnh','Gốc thứ ba đọc 행, cũng là <b>hạnh</b> nhưng là tên cây. Ít gặp, có 2 từ trùng âm dễ nhầm:', [
    ('은행','ngân hạnh','quả bạch quả ⚠️ trùng âm với 은행 ngân hàng','은 ngân (bạc) + 행 hạnh (cây)'),
    ('행인','hạnh nhân','hạnh nhân ⚠️ trùng âm với 행인 người qua đường','행 hạnh + 인 nhân (hạt)'),
  ])],
  am_list=[('행 HÀNH / HÀNG','đi, làm; hàng','hanh'),('행 HẠNH','hạnh phúc, may mắn','hanh-may-man'),('행 HẠNH','cây mơ, cây hạnh (ít gặp)','')],
  meo='Từ có 행 mà nghĩa là <b>vui, may, phúc</b> → gốc HẠNH (행복, 행운, 다행, 불행). Nghĩa là <b>đi, làm</b> → gốc HÀNH (여행, 행동). Lưu ý thêm 요행 (cầu may, ăn may) cũng mang nghĩa may nhưng viết bằng gốc khác (hãnh).',
),
'nu-con-gai': dict(
  so=45, am='여', hv='NỮ', ngan='con gái, phụ nữ', app='%E5%A5%B3',
  intro='Gốc <b>여 (nữ)</b> nghĩa là “con gái, phụ nữ”. Gốc này vốn đọc <b>녀</b>: đứng đầu từ đổi thành 여 (여자), đứng sau thường giữ 녀 (자녀, 소녀).',
  vidu=('여학생', '여 (nữ = con gái) + 학생 (học sinh)', '→ <b>nữ sinh</b>'),
  nghia=[
   ('PHỤ NỮ, NỮ GIỚI', 'Chỉ người thuộc giới nữ. Đứng đầu từ đọc 여.', [
    ('여자','nữ tử','con gái, phụ nữ','여 nữ + 자 tử (người)'),
    ('여성','nữ tính','phụ nữ, nữ giới','여 nữ + 성 tính (giới)'),
    ('여학생','nữ học sinh','nữ sinh','여 nữ + 학생 học sinh'),
    ('여고','nữ cao','trường cấp 3 nữ','여 nữ + 고 cao (cấp 3)'),
    ('여왕','nữ vương','nữ hoàng','여 nữ + 왕 vương (vua)'),
    ('여배우','nữ bài ưu','nữ diễn viên','여 nữ + 배우 diễn viên'),
    ('여주인','nữ chủ nhân','bà chủ','여 nữ + 주인 chủ nhân'),
    ('여동생','nữ đồng sinh','em gái','여 nữ + 동생 em'),
    ('남녀','nam nữ','nam và nữ','남 nam + 녀 nữ'),
    ('남녀노소','nam nữ lão thiếu','mọi người (già trẻ gái trai)','남녀 + 노 lão (già) + 소 thiếu (trẻ)'),
   ]),
   ('CON GÁI (trong gia đình)', 'Đứng sau từ khác thường giữ âm 녀.', [
    ('자녀','tử nữ','con cái','자 tử (con trai) + 녀 nữ (con gái)'),
    ('장녀','trưởng nữ','con gái cả','장 trưởng + 녀 nữ'),
    ('손녀','tôn nữ','cháu gái','손 tôn (cháu) + 녀 nữ'),
    ('모녀','mẫu nữ','mẹ và con gái','모 mẫu (mẹ) + 녀 nữ'),
    ('소녀','thiếu nữ','cô bé, thiếu nữ','소 thiếu (nhỏ) + 녀 nữ'),
   ]),
  ],
  bay=[('여','KHÁC','ít gặp','Âm 여 còn vài gốc ít gặp. Chỉ cần biết từ, chưa cần học gốc:', [
    ('여론','dư luận','dư luận','여 dư (đông người, khác gốc dư = thừa) + 론 luận'),
    ('여전히','như tiền + 히','vẫn, vẫn như trước','여 như + 전 tiền (trước) + 히'),
    ('결여','khuyết như','thiếu, thiếu sót','결 khuyết (thiếu) + 여 như'),
    ('화려하다','hoa lệ','rực rỡ, lộng lẫy','화 hoa + 려 lệ (đẹp) + 하다'),
    ('여과','lự quá','lọc','여 lự (lọc) + 과 quá (qua)'),
  ], '⚠️ Âm 여 còn vài gốc ít gặp'),
  ('여','','','Rất nhiều từ bắt đầu bằng 여 là <b>từ thuần Hàn</b>, không có gốc Hán, nên đừng cố tìm âm Hán Việt. Người mới học hay gặp nhất:', [
    ('여기','—','ở đây','từ thuần Hàn'),
    ('여보세요','—','a lô (nghe điện thoại)','từ thuần Hàn'),
    ('여름','—','mùa hè','từ thuần Hàn'),
    ('여덟','—','số tám','từ thuần Hàn'),
    ('여러','—','nhiều, các','từ thuần Hàn'),
    ('여우','—','con cáo','từ thuần Hàn'),
  ], '⚠️ Không phải 여 nào cũng là gốc Hán!')], am_list=[('여 NỮ','con gái, phụ nữ','nu-con-gai'),('여 DỮ / DỰ','cho; tham gia','du-tham-gia'),('여 LỮ','đi xa','lu-di-xa'),('여 DƯ','thừa, còn lại','du-thua'),('여 (gốc khác)','dư luận, như, lệ, lự — ít gặp','')],
  meo='Thấy 여 đi với từ chỉ người (여자, 여학생, 여왕) → gốc <b>NỮ</b>. Đứng sau từ khác thì thường đọc <b>녀</b> (자녀, 소녀, 손녀).',
),
'du-tham-gia': dict(
  so=46, am='여', hv='DỮ / DỰ', ngan='cho; tham gia', app='%E8%88%87',
  intro='Gốc <b>여 (dữ / dự)</b> có nghĩa “cho, trao” và “tham dự, góp vào”. Tiếng Việt có “tham dự”, “can dự” cùng gốc này.',
  vidu=('참여', '참 (tham = tham gia) + 여 (dự = góp vào)', '→ <b>tham gia</b>'),
  nghia=[
   ('CHO, TRAO', 'Đưa cho người khác.', [
    ('대여','thải dữ','cho thuê, cho mượn','대 thải (cho vay) + 여 cho'),
    ('급여','cấp dữ','tiền lương','급 cấp (cấp phát) + 여 cho'),
    ('수여','thụ dữ','trao (bằng, giải thưởng)','수 thụ (trao) + 여 cho'),
    ('부여','phụ dữ','trao, gán (quyền, ý nghĩa)','부 phụ (gắn kèm) + 여 cho'),
    ('기여','ký dữ','đóng góp','기 ký (gửi) + 여 cho'),
    ('여건','dữ kiện','điều kiện, hoàn cảnh (cho sẵn)','여 cho + 건 kiện (việc)'),
   ]),
   ('THAM DỰ, DÍNH VÀO', 'Góp mặt, có phần trong một việc.', [
    ('참여','tham dự','tham gia','참 tham + 여 dự'),
    ('참여자','tham dự giả','người tham gia','참여 + 자 giả (người)'),
    ('참여율','tham dự suất','tỉ lệ tham gia','참여 + 율 suất (tỉ lệ)'),
    ('관여','quan dự','can dự, dính vào','관 quan (liên quan) + 여 dự'),
   ]),
   ('… HAY KHÔNG', 'Nghĩa phụ “và, với” → dùng để hỏi có hay không.', [
    ('여부','dữ phủ','có hay không','여 dữ (và) + 부 phủ (không)'),
   ]),
  ],
  bay=[('여','KHÁC','ít gặp','Âm 여 còn vài gốc ít gặp. Chỉ cần biết từ, chưa cần học gốc:', [
    ('여론','dư luận','dư luận','여 dư (đông người, khác gốc dư = thừa) + 론 luận'),
    ('여전히','như tiền + 히','vẫn, vẫn như trước','여 như + 전 tiền (trước) + 히'),
    ('결여','khuyết như','thiếu, thiếu sót','결 khuyết (thiếu) + 여 như'),
    ('화려하다','hoa lệ','rực rỡ, lộng lẫy','화 hoa + 려 lệ (đẹp) + 하다'),
    ('여과','lự quá','lọc','여 lự (lọc) + 과 quá (qua)'),
  ], '⚠️ Âm 여 còn vài gốc ít gặp'),
  ('여','','','Rất nhiều từ bắt đầu bằng 여 là <b>từ thuần Hàn</b>, không có gốc Hán, nên đừng cố tìm âm Hán Việt. Người mới học hay gặp nhất:', [
    ('여기','—','ở đây','từ thuần Hàn'),
    ('여보세요','—','a lô (nghe điện thoại)','từ thuần Hàn'),
    ('여름','—','mùa hè','từ thuần Hàn'),
    ('여덟','—','số tám','từ thuần Hàn'),
    ('여러','—','nhiều, các','từ thuần Hàn'),
    ('여우','—','con cáo','từ thuần Hàn'),
  ], '⚠️ Không phải 여 nào cũng là gốc Hán!')], am_list=[('여 NỮ','con gái, phụ nữ','nu-con-gai'),('여 DỮ / DỰ','cho; tham gia','du-tham-gia'),('여 LỮ','đi xa','lu-di-xa'),('여 DƯ','thừa, còn lại','du-thua'),('여 (gốc khác)','dư luận, như, lệ, lự — ít gặp','')],
  meo='참여 là từ hay gặp nhất của gốc này: học 참여 trước, rồi nhớ 여 = “cho / góp vào”. Gặp 여부 (có hay không) thì nhớ như cụm cố định.',
),
'lu-di-xa': dict(
  so=47, am='여', hv='LỮ', ngan='đi xa', app='%E6%97%85',
  intro='Gốc <b>여 (lữ)</b> nghĩa là “đi xa, ở trọ nơi xa”. Gốc này vốn đọc 려, đứng đầu từ đổi thành 여.',
  vidu=('여행', '여 (lữ = đi xa) + 행 (hành = đi)', '→ <b>du lịch</b>'),
  nghia=[
   ('ĐI XA, DU LỊCH', 'Rời nhà đi đến nơi xa.', [
    ('여행','lữ hành','du lịch','여 lữ (đi xa) + 행 hành (đi)'),
    ('여행사','lữ hành xã','công ty du lịch','여행 + 사 xã (công ty)'),
    ('여행지','lữ hành địa','điểm du lịch','여행 + 지 địa (nơi)'),
    ('여행객','lữ hành khách','khách du lịch','여행 + 객 khách'),
    ('해외여행','hải ngoại lữ hành','du lịch nước ngoài','해외 hải ngoại + 여행'),
    ('신혼여행','tân hôn lữ hành','tuần trăng mật','신혼 tân hôn (mới cưới) + 여행'),
    ('여정','lữ trình','hành trình, chuyến đi','여 lữ + 정 trình (đường đi)'),
   ]),
   ('KHÁCH ĐI ĐƯỜNG, Ở TRỌ', 'Người đi xa và những thứ họ dùng.', [
    ('여객','lữ khách','hành khách','여 lữ + 객 khách'),
    ('여객선','lữ khách thuyền','tàu chở khách','여객 + 선 thuyền'),
    ('여객기','lữ khách cơ','máy bay chở khách','여객 + 기 cơ (máy)'),
    ('여권','lữ khoán','HỘ CHIẾU ⚠️','여 lữ + 권 khoán (giấy tờ): giấy để đi xa'),
    ('여관','lữ quán','nhà trọ','여 lữ + 관 quán (nhà)'),
   ]),
  ],
  bay=[('여','KHÁC','ít gặp','Âm 여 còn vài gốc ít gặp. Chỉ cần biết từ, chưa cần học gốc:', [
    ('여론','dư luận','dư luận','여 dư (đông người, khác gốc dư = thừa) + 론 luận'),
    ('여전히','như tiền + 히','vẫn, vẫn như trước','여 như + 전 tiền (trước) + 히'),
    ('결여','khuyết như','thiếu, thiếu sót','결 khuyết (thiếu) + 여 như'),
    ('화려하다','hoa lệ','rực rỡ, lộng lẫy','화 hoa + 려 lệ (đẹp) + 하다'),
    ('여과','lự quá','lọc','여 lự (lọc) + 과 quá (qua)'),
  ], '⚠️ Âm 여 còn vài gốc ít gặp'),
  ('여','','','Rất nhiều từ bắt đầu bằng 여 là <b>từ thuần Hàn</b>, không có gốc Hán, nên đừng cố tìm âm Hán Việt. Người mới học hay gặp nhất:', [
    ('여기','—','ở đây','từ thuần Hàn'),
    ('여보세요','—','a lô (nghe điện thoại)','từ thuần Hàn'),
    ('여름','—','mùa hè','từ thuần Hàn'),
    ('여덟','—','số tám','từ thuần Hàn'),
    ('여러','—','nhiều, các','từ thuần Hàn'),
    ('여우','—','con cáo','từ thuần Hàn'),
  ], '⚠️ Không phải 여 nào cũng là gốc Hán!')], am_list=[('여 NỮ','con gái, phụ nữ','nu-con-gai'),('여 DỮ / DỰ','cho; tham gia','du-tham-gia'),('여 LỮ','đi xa','lu-di-xa'),('여 DƯ','thừa, còn lại','du-thua'),('여 (gốc khác)','dư luận, như, lệ, lự — ít gặp','')],
  meo='Gốc lữ gần như chỉ có trong <b>여행, 여객, 여권</b>: thấy 3 nhóm từ này là biết “đi xa”. Xem thêm gốc <a href="/han-han-theo-goc/hanh/">행 (hành)</a> trong 여행.',
),
'du-thua': dict(
  so=48, am='여', hv='DƯ', ngan='thừa, còn lại', app='%E9%A4%98',
  intro='Gốc <b>여 (dư)</b> nghĩa là “thừa, còn lại”. Tiếng Việt có “dư thừa”, “thặng dư” cùng gốc này.',
  vidu=('여유', '여 (dư = thừa) + 유 (dụ = rộng rãi)', 'thừa thời gian, thừa sức → <b>thong thả, dư dả</b>'),
  nghia=[
   ('THỪA, DƯ RA', 'Có nhiều hơn mức cần.', [
    ('여유','dư dụ','sự thong thả, dư dả','여 dư + 유 dụ (rộng rãi)'),
    ('여유롭다','dư dụ + 롭다','thong thả, ung dung','여유 + 롭다 (đuôi tính từ)'),
    ('여분','dư phần','phần dư, phần dự phòng','여 dư + 분 phần'),
    ('여력','dư lực','sức còn dư','여 dư + 력 lực (sức)'),
    ('여지','dư địa','chỗ trống, khả năng (còn cơ hội)','여 dư + 지 địa (chỗ)'),
   ]),
   ('CÒN LẠI SAU CÙNG', 'Phần còn sót lại sau một việc.', [
    ('여가','dư hạ','thời gian rảnh','여 dư + 가 hạ (rảnh rỗi)'),
    ('여생','dư sinh','quãng đời còn lại','여 dư + 생 sinh (đời sống)'),
    ('잔여','tàn dư','phần còn lại','잔 tàn (sót lại) + 여 dư'),
    ('여파','dư ba','ảnh hưởng còn lại','여 dư + 파 ba (sóng): sóng còn sót lại'),
   ]),
  ],
  bay=[('여','KHÁC','ít gặp','Âm 여 còn vài gốc ít gặp. Chỉ cần biết từ, chưa cần học gốc:', [
    ('여론','dư luận','dư luận','여 dư (đông người, khác gốc dư = thừa) + 론 luận'),
    ('여전히','như tiền + 히','vẫn, vẫn như trước','여 như + 전 tiền (trước) + 히'),
    ('결여','khuyết như','thiếu, thiếu sót','결 khuyết (thiếu) + 여 như'),
    ('화려하다','hoa lệ','rực rỡ, lộng lẫy','화 hoa + 려 lệ (đẹp) + 하다'),
    ('여과','lự quá','lọc','여 lự (lọc) + 과 quá (qua)'),
  ], '⚠️ Âm 여 còn vài gốc ít gặp'),
  ('여','','','Rất nhiều từ bắt đầu bằng 여 là <b>từ thuần Hàn</b>, không có gốc Hán, nên đừng cố tìm âm Hán Việt. Người mới học hay gặp nhất:', [
    ('여기','—','ở đây','từ thuần Hàn'),
    ('여보세요','—','a lô (nghe điện thoại)','từ thuần Hàn'),
    ('여름','—','mùa hè','từ thuần Hàn'),
    ('여덟','—','số tám','từ thuần Hàn'),
    ('여러','—','nhiều, các','từ thuần Hàn'),
    ('여우','—','con cáo','từ thuần Hàn'),
  ], '⚠️ Không phải 여 nào cũng là gốc Hán!')], am_list=[('여 NỮ','con gái, phụ nữ','nu-con-gai'),('여 DỮ / DỰ','cho; tham gia','du-tham-gia'),('여 LỮ','đi xa','lu-di-xa'),('여 DƯ','thừa, còn lại','du-thua'),('여 (gốc khác)','dư luận, như, lệ, lự — ít gặp','')],
  meo='<b>여유</b> và <b>여가</b> là 2 từ hay gặp nhất: thấy nghĩa “rảnh, thong thả, còn thừa” → gốc DƯ.',
),
'su-viec': dict(
  so=49, am='사', hv='SỰ', ngan='việc', app='%E4%BA%8B',
  intro='Gốc <b>사 (sự)</b> nghĩa là “việc”. Tiếng Việt có “sự việc, sự cố, sự thật” cùng gốc này.',
  vidu=('사실', '사 (sự = việc) + 실 (thực = thật)', 'việc có thật → <b>sự thật</b>'),
  nghia=[
   ('VIỆC, CHUYỆN XẢY RA', 'Một việc, một chuyện đã xảy ra.', [
    ('사실','sự thực','sự thật','사 sự + 실 thực (thật)'),
    ('사고','sự cố','tai nạn, sự cố','사 sự + 고 cố (bất ngờ)'),
    ('교통사고','giao thông sự cố','tai nạn giao thông','교통 giao thông + 사고'),
    ('사건','sự kiện','VỤ VIỆC, vụ án ⚠️','사 sự + 건 kiện (vụ)'),
    ('행사','hành sự','SỰ KIỆN, lễ hội ⚠️','행 hành (làm) + 사 sự: việc được tổ chức'),
    ('사례','sự lệ','trường hợp, ví dụ thực tế','사 sự + 례 lệ (ví dụ)'),
    ('사정','sự tình','hoàn cảnh, lý do','사 sự + 정 tình'),
   ]),
   ('CÔNG VIỆC, VIỆC LÀM', 'Việc phải làm hằng ngày, việc làm ăn.', [
    ('사업','sự nghiệp','kinh doanh, dự án','사 sự + 업 nghiệp (nghề)'),
    ('사무실','sự vụ thất','văn phòng','사무 sự vụ (công việc) + 실 thất (phòng)'),
    ('식사','thực sự','bữa ăn, dùng bữa','식 thực (ăn) + 사 sự: việc ăn'),
    ('농사','nông sự','làm nông','농 nông + 사 sự'),
    ('공사','công sự','công trình, xây dựng','공 công (làm) + 사 sự'),
    ('기사','ký sự','bài báo','기 ký (ghi) + 사 sự: ghi lại sự việc'),
    ('인사','nhân sự','chào hỏi; nhân sự','인 nhân (người) + 사 sự'),
   ]),
  ],
  bay=[('사','','','Âm 사 có tới 30 gốc! Không cần học hết. Đây là những từ dễ gặp của các gốc còn lại:', [
    ('감사','cảm tạ','biết ơn, cảm ơn (감사합니다)','감 cảm + 사 tạ (cảm ơn)'),
    ('사과','tạ quá','lời xin lỗi ⚠️','사 tạ + 과 quá (lỗi)'),
    ('역사','lịch sử','lịch sử','역 lịch (trải qua) + 사 sử (sử sách)'),
    ('조사','điều tra','điều tra, khảo sát','조 điều + 사 tra (tra xét)'),
    ('검사','kiểm tra','kiểm tra','검 kiểm + 사 tra'),
    ('이사','di tỉ','chuyển nhà','이 di (dời) + 사 tỉ (dời chỗ)'),
    ('기숙사','ký túc xá','ký túc xá','기숙 ký túc (ở nhờ) + 사 xá (nhà)'),
    ('사월','tứ nguyệt','tháng tư','사 tứ (bốn) + 월 nguyệt (tháng)'),
    ('사촌','tứ thốn','anh chị em họ','사 tứ (bốn) + 촌 thốn (bậc họ hàng)'),
    ('사망','tử vong','qua đời','사 tử (chết) + 망 vong (mất)'),
    ('사생활','tư sinh hoạt','đời tư','사 tư (riêng) + 생활 sinh hoạt'),
    ('봉사','phụng sĩ','tình nguyện, phục vụ','봉 phụng (dâng) + 사 sĩ (làm việc)'),
    ('사자','sư tử','sư tử','사 sư (con sư tử) + 자 tử'),
    ('사탕','sa đường','kẹo','사 sa (cát) + 탕 đường'),
    ('사과','sa quả','quả táo ⚠️ cùng âm nhưng khác gốc với 사과 (lời xin lỗi)','사 sa + 과 quả (trái cây)'),
  ], '⚠️ Âm 사 còn rất nhiều gốc khác'),
  ('사','','','Nhiều từ bắt đầu bằng 사 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('사람','—','người','từ thuần Hàn'),
    ('사랑','—','tình yêu','từ thuần Hàn'),
    ('사다','—','mua','từ thuần Hàn'),
    ('사이','—','giữa, khoảng cách; quan hệ','từ thuần Hàn'),
  ], '⚠️ Không phải 사 nào cũng là gốc Hán!')], am_list=[('사 SỰ','việc','su-viec'),('사 XÃ','công ty, xã hội','xa-cong-ty'),('사 SỬ / SỨ','dùng; sứ giả','su-dung'),('사 TẢ','chép lại, chụp','ta-chep'),('사 SƯ','thầy, người làm nghề','su-thay'),('사 (còn 25 gốc khác)','cảm tạ, lịch sử, điều tra, bốn, chết…','')],
  meo='Thấy 사 mang nghĩa “chuyện, việc” (사실, 사고, 사건) → gốc <b>SỰ</b>. Nhớ bẫy: “sự kiện” tiếng Việt là <b>행사</b>, còn <b>사건</b> là vụ việc (thường là chuyện xấu).',
),
'xa-cong-ty': dict(
  so=50, am='사', hv='XÃ', ngan='công ty, xã hội', app='%E7%A4%BE',
  intro='Gốc <b>사 (xã)</b> nghĩa là “tập thể, nhóm người cùng làm”. Từ đó có <b>công ty</b> và <b>xã hội</b>.',
  vidu=('회사', '회 (hội = họp lại) + 사 (xã = tập thể)', 'nhóm người họp lại cùng làm → <b>công ty</b>'),
  nghia=[
   ('CÔNG TY, CƠ QUAN', 'Nơi nhiều người cùng làm việc.', [
    ('회사','hội xã','công ty','회 hội + 사 xã'),
    ('회사원','hội xã viên','nhân viên công ty','회사 + 원 viên (người)'),
    ('사장','xã trưởng','giám đốc','사 xã + 장 trưởng'),
    ('사원','xã viên','nhân viên','사 xã + 원 viên'),
    ('입사','nhập xã','vào công ty','입 nhập (vào) + 사 xã'),
    ('퇴사','thoái xã','nghỉ việc ở công ty','퇴 thoái (rút ra) + 사 xã'),
    ('여행사','lữ hành xã','công ty du lịch','여행 + 사 xã'),
    ('신문사','tân văn xã','tòa báo','신문 báo + 사 xã'),
    ('방송사','phóng tống xã','đài truyền hình','방송 phát sóng + 사 xã'),
   ]),
   ('XÃ HỘI', 'Cộng đồng con người.', [
    ('사회','xã hội','xã hội','사 xã + 회 hội'),
    ('사회생활','xã hội sinh hoạt','đời sống xã hội, đi làm','사회 + 생활'),
    ('사회인','xã hội nhân','người đã đi làm','사회 + 인 nhân (người)'),
    ('사교','xã giao','giao tiếp xã giao','사 xã + 교 giao'),
   ]),
  ],
  bay=[('사','','','Âm 사 có tới 30 gốc! Không cần học hết. Đây là những từ dễ gặp của các gốc còn lại:', [
    ('감사','cảm tạ','biết ơn, cảm ơn (감사합니다)','감 cảm + 사 tạ (cảm ơn)'),
    ('사과','tạ quá','lời xin lỗi ⚠️','사 tạ + 과 quá (lỗi)'),
    ('역사','lịch sử','lịch sử','역 lịch (trải qua) + 사 sử (sử sách)'),
    ('조사','điều tra','điều tra, khảo sát','조 điều + 사 tra (tra xét)'),
    ('검사','kiểm tra','kiểm tra','검 kiểm + 사 tra'),
    ('이사','di tỉ','chuyển nhà','이 di (dời) + 사 tỉ (dời chỗ)'),
    ('기숙사','ký túc xá','ký túc xá','기숙 ký túc (ở nhờ) + 사 xá (nhà)'),
    ('사월','tứ nguyệt','tháng tư','사 tứ (bốn) + 월 nguyệt (tháng)'),
    ('사촌','tứ thốn','anh chị em họ','사 tứ (bốn) + 촌 thốn (bậc họ hàng)'),
    ('사망','tử vong','qua đời','사 tử (chết) + 망 vong (mất)'),
    ('사생활','tư sinh hoạt','đời tư','사 tư (riêng) + 생활 sinh hoạt'),
    ('봉사','phụng sĩ','tình nguyện, phục vụ','봉 phụng (dâng) + 사 sĩ (làm việc)'),
    ('사자','sư tử','sư tử','사 sư (con sư tử) + 자 tử'),
    ('사탕','sa đường','kẹo','사 sa (cát) + 탕 đường'),
    ('사과','sa quả','quả táo ⚠️ cùng âm nhưng khác gốc với 사과 (lời xin lỗi)','사 sa + 과 quả (trái cây)'),
  ], '⚠️ Âm 사 còn rất nhiều gốc khác'),
  ('사','','','Nhiều từ bắt đầu bằng 사 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('사람','—','người','từ thuần Hàn'),
    ('사랑','—','tình yêu','từ thuần Hàn'),
    ('사다','—','mua','từ thuần Hàn'),
    ('사이','—','giữa, khoảng cách; quan hệ','từ thuần Hàn'),
  ], '⚠️ Không phải 사 nào cũng là gốc Hán!')], am_list=[('사 SỰ','việc','su-viec'),('사 XÃ','công ty, xã hội','xa-cong-ty'),('사 SỬ / SỨ','dùng; sứ giả','su-dung'),('사 TẢ','chép lại, chụp','ta-chep'),('사 SƯ','thầy, người làm nghề','su-thay'),('사 (còn 25 gốc khác)','cảm tạ, lịch sử, điều tra, bốn, chết…','')],
  meo='<b>회사</b> và <b>사회</b> dùng cùng 2 gốc, chỉ đảo chỗ: 회사 = công ty, 사회 = xã hội. Thấy <b>-사</b> ở cuối tên tổ chức (여행사, 신문사) → công ty, cơ quan.',
),
'su-dung': dict(
  so=51, am='사', hv='SỬ / SỨ', ngan='dùng; sứ giả', app='%E4%BD%BF',
  intro='Gốc <b>사 (sử / sứ)</b>: nghĩa gốc là “sai bảo, bắt làm việc”, từ đó thành <b>dùng</b>. Đọc “sứ” thì là <b>người được cử đi</b>.',
  vidu=('사용', '사 (sử = dùng) + 용 (dụng = dùng)', '→ <b>sử dụng</b>'),
  nghia=[
   ('DÙNG (đọc là sử)', 'Đem người, vật ra làm việc.', [
    ('사용','sử dụng','dùng','사 sử + 용 dụng'),
    ('사용자','sử dụng giả','người dùng','사용 + 자 giả (người)'),
    ('사용법','sử dụng pháp','cách dùng','사용 + 법 pháp (cách)'),
    ('사용료','sử dụng liệu','phí sử dụng','사용 + 료 liệu (phí)'),
    ('재사용','tái sử dụng','dùng lại','재 tái (lại) + 사용'),
    ('혹사','khốc sử','bắt làm việc quá sức','혹 khốc (tàn nhẫn) + 사 sử (bắt làm)'),
   ]),
   ('NGƯỜI ĐƯỢC CỬ ĐI (đọc là sứ)', 'Người được giao đi làm một việc thay ai đó.', [
    ('대사','đại sứ','đại sứ ⚠️ trùng âm 대사 (lời thoại)','대 đại (lớn) + 사 sứ'),
    ('대사관','đại sứ quán','đại sứ quán','대사 + 관 quán (tòa nhà)'),
    ('천사','thiên sứ','thiên thần','천 thiên (trời) + 사 sứ: sứ giả của trời'),
    ('사명','sứ mệnh','nhiệm vụ lớn được giao','사 sứ + 명 mệnh (lệnh)'),
   ]),
  ],
  bay=[('사','','','Âm 사 có tới 30 gốc! Không cần học hết. Đây là những từ dễ gặp của các gốc còn lại:', [
    ('감사','cảm tạ','biết ơn, cảm ơn (감사합니다)','감 cảm + 사 tạ (cảm ơn)'),
    ('사과','tạ quá','lời xin lỗi ⚠️','사 tạ + 과 quá (lỗi)'),
    ('역사','lịch sử','lịch sử','역 lịch (trải qua) + 사 sử (sử sách)'),
    ('조사','điều tra','điều tra, khảo sát','조 điều + 사 tra (tra xét)'),
    ('검사','kiểm tra','kiểm tra','검 kiểm + 사 tra'),
    ('이사','di tỉ','chuyển nhà','이 di (dời) + 사 tỉ (dời chỗ)'),
    ('기숙사','ký túc xá','ký túc xá','기숙 ký túc (ở nhờ) + 사 xá (nhà)'),
    ('사월','tứ nguyệt','tháng tư','사 tứ (bốn) + 월 nguyệt (tháng)'),
    ('사촌','tứ thốn','anh chị em họ','사 tứ (bốn) + 촌 thốn (bậc họ hàng)'),
    ('사망','tử vong','qua đời','사 tử (chết) + 망 vong (mất)'),
    ('사생활','tư sinh hoạt','đời tư','사 tư (riêng) + 생활 sinh hoạt'),
    ('봉사','phụng sĩ','tình nguyện, phục vụ','봉 phụng (dâng) + 사 sĩ (làm việc)'),
    ('사자','sư tử','sư tử','사 sư (con sư tử) + 자 tử'),
    ('사탕','sa đường','kẹo','사 sa (cát) + 탕 đường'),
    ('사과','sa quả','quả táo ⚠️ cùng âm nhưng khác gốc với 사과 (lời xin lỗi)','사 sa + 과 quả (trái cây)'),
  ], '⚠️ Âm 사 còn rất nhiều gốc khác'),
  ('사','','','Nhiều từ bắt đầu bằng 사 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('사람','—','người','từ thuần Hàn'),
    ('사랑','—','tình yêu','từ thuần Hàn'),
    ('사다','—','mua','từ thuần Hàn'),
    ('사이','—','giữa, khoảng cách; quan hệ','từ thuần Hàn'),
  ], '⚠️ Không phải 사 nào cũng là gốc Hán!')], am_list=[('사 SỰ','việc','su-viec'),('사 XÃ','công ty, xã hội','xa-cong-ty'),('사 SỬ / SỨ','dùng; sứ giả','su-dung'),('사 TẢ','chép lại, chụp','ta-chep'),('사 SƯ','thầy, người làm nghề','su-thay'),('사 (còn 25 gốc khác)','cảm tạ, lịch sử, điều tra, bốn, chết…','')],
  meo='<b>사용</b> là từ phải học đầu tiên của gốc này. Nhớ: 천사 (thiên thần) = sứ giả của trời.',
),
'ta-chep': dict(
  so=52, am='사', hv='TẢ', ngan='chép lại, chụp', app='%E5%AF%AB',
  intro='Gốc <b>사 (tả)</b> nghĩa là “chép lại, vẽ lại cho giống”. Từ đó có chụp ảnh, sao chép, miêu tả.',
  vidu=('사진', '사 (tả = chép lại) + 진 (chân = thật)', 'chép lại cái thật → <b>ảnh chụp</b>'),
  nghia=[
   ('CHỤP, CHÉP LẠI', 'Làm ra bản giống hệt cái thật.', [
    ('사진','tả chân','ảnh','사 tả + 진 chân (thật)'),
    ('사진관','tả chân quán','tiệm chụp ảnh','사진 + 관 quán'),
    ('사진기','tả chân cơ','máy ảnh','사진 + 기 cơ (máy)'),
    ('복사','phức tả','photocopy, sao chép','복 phức (lặp lại) + 사 tả'),
    ('복사기','phức tả cơ','máy photocopy','복사 + 기 cơ (máy)'),
    ('사본','tả bản','bản sao','사 tả + 본 bản'),
   ]),
   ('TẢ BẰNG LỜI', 'Dùng lời để “vẽ lại” một thứ.', [
    ('묘사','miêu tả','miêu tả','묘 miêu (vẽ) + 사 tả'),
   ]),
  ],
  bay=[('사','','','Âm 사 có tới 30 gốc! Không cần học hết. Đây là những từ dễ gặp của các gốc còn lại:', [
    ('감사','cảm tạ','biết ơn, cảm ơn (감사합니다)','감 cảm + 사 tạ (cảm ơn)'),
    ('사과','tạ quá','lời xin lỗi ⚠️','사 tạ + 과 quá (lỗi)'),
    ('역사','lịch sử','lịch sử','역 lịch (trải qua) + 사 sử (sử sách)'),
    ('조사','điều tra','điều tra, khảo sát','조 điều + 사 tra (tra xét)'),
    ('검사','kiểm tra','kiểm tra','검 kiểm + 사 tra'),
    ('이사','di tỉ','chuyển nhà','이 di (dời) + 사 tỉ (dời chỗ)'),
    ('기숙사','ký túc xá','ký túc xá','기숙 ký túc (ở nhờ) + 사 xá (nhà)'),
    ('사월','tứ nguyệt','tháng tư','사 tứ (bốn) + 월 nguyệt (tháng)'),
    ('사촌','tứ thốn','anh chị em họ','사 tứ (bốn) + 촌 thốn (bậc họ hàng)'),
    ('사망','tử vong','qua đời','사 tử (chết) + 망 vong (mất)'),
    ('사생활','tư sinh hoạt','đời tư','사 tư (riêng) + 생활 sinh hoạt'),
    ('봉사','phụng sĩ','tình nguyện, phục vụ','봉 phụng (dâng) + 사 sĩ (làm việc)'),
    ('사자','sư tử','sư tử','사 sư (con sư tử) + 자 tử'),
    ('사탕','sa đường','kẹo','사 sa (cát) + 탕 đường'),
    ('사과','sa quả','quả táo ⚠️ cùng âm nhưng khác gốc với 사과 (lời xin lỗi)','사 sa + 과 quả (trái cây)'),
  ], '⚠️ Âm 사 còn rất nhiều gốc khác'),
  ('사','','','Nhiều từ bắt đầu bằng 사 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('사람','—','người','từ thuần Hàn'),
    ('사랑','—','tình yêu','từ thuần Hàn'),
    ('사다','—','mua','từ thuần Hàn'),
    ('사이','—','giữa, khoảng cách; quan hệ','từ thuần Hàn'),
  ], '⚠️ Không phải 사 nào cũng là gốc Hán!')], am_list=[('사 SỰ','việc','su-viec'),('사 XÃ','công ty, xã hội','xa-cong-ty'),('사 SỬ / SỨ','dùng; sứ giả','su-dung'),('사 TẢ','chép lại, chụp','ta-chep'),('사 SƯ','thầy, người làm nghề','su-thay'),('사 (còn 25 gốc khác)','cảm tạ, lịch sử, điều tra, bốn, chết…','')],
  meo='Thấy 사 trong từ về ảnh, bản sao (사진, 복사) → gốc <b>TẢ</b>. 사진 là từ người mới học gặp sớm nhất.',
),
'su-thay': dict(
  so=53, am='사', hv='SƯ', ngan='thầy, người làm nghề', app='%E5%B8%AB',
  intro='Gốc <b>사 (sư)</b> nghĩa là “thầy, người giỏi một nghề”. Gốc này thường đứng <b>CUỐI</b> từ chỉ nghề nghiệp.',
  vidu=('의사', '의 (y = chữa bệnh) + 사 (sư = người có nghề)', '→ <b>bác sĩ</b>'),
  nghia=[
   ('THẦY DẠY', 'Người dạy người khác.', [
    ('교사','giáo sư','giáo viên ⚠️ (giáo sư đại học là 교수)','교 giáo (dạy) + 사 sư'),
    ('강사','giảng sư','giảng viên, người dạy','강 giảng + 사 sư'),
    ('목사','mục sư','mục sư','목 mục (chăn dắt) + 사 sư'),
   ]),
   ('NGƯỜI LÀM NGHỀ CHUYÊN MÔN', 'Người có tay nghề được học bài bản.', [
    ('의사','y sư','bác sĩ','의 y (chữa bệnh) + 사 sư'),
    ('간호사','khán hộ sư','y tá','간호 khán hộ (chăm sóc) + 사 sư'),
    ('수의사','thú y sư','bác sĩ thú y','수의 thú y + 사 sư'),
    ('요리사','liệu lý sư','đầu bếp','요리 nấu ăn + 사 sư'),
    ('미용사','mỹ dung sư','thợ làm tóc, làm đẹp','미용 mỹ dung (làm đẹp) + 사 sư'),
    ('사진사','tả chân sư','thợ chụp ảnh','사진 ảnh + 사 sư'),
   ]),
  ],
  bay=[('사','SĨ','người có học, có nghề','Gốc <b>sĩ</b> cũng đứng cuối từ chỉ nghề, nghĩa gần giống <b>sư</b>:', [
    ('변호사','biện hộ sĩ','luật sư','변호 biện hộ (bào chữa) + 사 sĩ'),
    ('박사','bác sĩ','TIẾN SĨ ⚠️ (bác sĩ là 의사)','박 bác (rộng) + 사 sĩ: người học rộng'),
    ('세무사','thuế vụ sĩ','chuyên viên thuế','세무 thuế vụ + 사 sĩ'),
    ('무사','võ sĩ','võ sĩ, kiếm sĩ','무 võ + 사 sĩ'),
  ])] + [('사','','','Âm 사 có tới 30 gốc! Không cần học hết. Đây là những từ dễ gặp của các gốc còn lại:', [
    ('감사','cảm tạ','biết ơn, cảm ơn (감사합니다)','감 cảm + 사 tạ (cảm ơn)'),
    ('사과','tạ quá','lời xin lỗi ⚠️','사 tạ + 과 quá (lỗi)'),
    ('역사','lịch sử','lịch sử','역 lịch (trải qua) + 사 sử (sử sách)'),
    ('조사','điều tra','điều tra, khảo sát','조 điều + 사 tra (tra xét)'),
    ('검사','kiểm tra','kiểm tra','검 kiểm + 사 tra'),
    ('이사','di tỉ','chuyển nhà','이 di (dời) + 사 tỉ (dời chỗ)'),
    ('기숙사','ký túc xá','ký túc xá','기숙 ký túc (ở nhờ) + 사 xá (nhà)'),
    ('사월','tứ nguyệt','tháng tư','사 tứ (bốn) + 월 nguyệt (tháng)'),
    ('사촌','tứ thốn','anh chị em họ','사 tứ (bốn) + 촌 thốn (bậc họ hàng)'),
    ('사망','tử vong','qua đời','사 tử (chết) + 망 vong (mất)'),
    ('사생활','tư sinh hoạt','đời tư','사 tư (riêng) + 생활 sinh hoạt'),
    ('봉사','phụng sĩ','tình nguyện, phục vụ','봉 phụng (dâng) + 사 sĩ (làm việc)'),
    ('사자','sư tử','sư tử','사 sư (con sư tử) + 자 tử'),
    ('사탕','sa đường','kẹo','사 sa (cát) + 탕 đường'),
    ('사과','sa quả','quả táo ⚠️ cùng âm nhưng khác gốc với 사과 (lời xin lỗi)','사 sa + 과 quả (trái cây)'),
  ], '⚠️ Âm 사 còn rất nhiều gốc khác'),
  ('사','','','Nhiều từ bắt đầu bằng 사 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('사람','—','người','từ thuần Hàn'),
    ('사랑','—','tình yêu','từ thuần Hàn'),
    ('사다','—','mua','từ thuần Hàn'),
    ('사이','—','giữa, khoảng cách; quan hệ','từ thuần Hàn'),
  ], '⚠️ Không phải 사 nào cũng là gốc Hán!')], am_list=[('사 SỰ','việc','su-viec'),('사 XÃ','công ty, xã hội','xa-cong-ty'),('사 SỬ / SỨ','dùng; sứ giả','su-dung'),('사 TẢ','chép lại, chụp','ta-chep'),('사 SƯ','thầy, người làm nghề','su-thay'),('사 (còn 25 gốc khác)','cảm tạ, lịch sử, điều tra, bốn, chết…','')],
  meo='Đuôi <b>-사</b> ở cuối từ chỉ người → người làm nghề (의사, 교사, 변호사). Nhớ 2 bẫy: <b>교사</b> = giáo viên (giáo sư đại học là 교수), <b>박사</b> = tiến sĩ (bác sĩ là 의사).',
),
'van': dict(
  so=54, am='운', hv='VẬN', ngan='chuyển, vận', app='%E9%81%8B',
  intro='Gốc <b>운 (vận)</b> nghĩa gốc là “chuyển động, chở đi”. Từ đó có lái xe, điều hành, và cả “vận số” (sự may rủi xoay vần). Âm 운 gần như luôn là gốc này, nên rất dễ học!',
  vidu=('운동', '운 (vận = chuyển động) + 동 (động = động)', 'làm cho cơ thể chuyển động → <b>tập thể dục, thể thao</b>'),
  nghia=[
   ('CHUYỂN ĐỘNG (cơ thể)', 'Làm cho cơ thể vận động.', [
    ('운동','vận động','thể thao, tập thể dục','운 vận + 동 động'),
    ('운동화','vận động ngoa','giày thể thao','운동 + 화 ngoa (giày)'),
    ('운동장','vận động trường','sân vận động, sân trường','운동 + 장 trường (sân, nơi)'),
    ('운동복','vận động phục','quần áo thể thao','운동 + 복 phục (quần áo)'),
    ('운동선수','vận động tuyển thủ','vận động viên','운동 + 선수 tuyển thủ'),
   ]),
   ('CHỞ ĐI, LÁI', 'Đưa người, đồ vật từ chỗ này sang chỗ khác.', [
    ('운전','vận chuyển','LÁI XE ⚠️ (chở hàng là 운송)','운 vận + 전 chuyển (xoay)'),
    ('운전자','vận chuyển giả','người lái xe','운전 + 자 giả (người)'),
    ('운전기사','vận chuyển ký sư','tài xế','운전 + 기사 (người làm kỹ thuật)'),
    ('운행','vận hành','(xe, tàu) chạy theo tuyến','운 vận + 행 hành (đi)'),
    ('운반','vận ban','khuân, chuyển (đồ)','운 vận + 반 ban (dời đi)'),
    ('운송','vận tống','vận chuyển (hàng hóa)','운 vận + 송 tống (gửi đi)'),
   ]),
   ('ĐIỀU HÀNH', 'Làm cho một tổ chức “chạy” được.', [
    ('운영','vận doanh','điều hành, vận hành (cửa hàng, công ty)','운 vận + 영 doanh (kinh doanh)'),
    ('운영자','vận doanh giả','người điều hành, quản lý','운영 + 자 giả (người)'),
   ]),
   ('VẬN SỐ, MAY RỦI', 'Số phận xoay vần lúc may lúc rủi.', [
    ('행운','hạnh vận','may mắn','행 hạnh (may) + 운 vận'),
    ('불운','bất vận','xui xẻo','불 bất (không) + 운 vận'),
    ('운명','vận mệnh','số phận','운 vận + 명 mệnh'),
    ('운세','vận thế','vận hạn, tử vi','운 vận + 세 thế (thế, chiều hướng)'),
   ]),
  ],
  bay=[('운','','','Âm 운 rất hiếm gốc khác. Chỉ cần biết 2 từ:', [
    ('운석','vẫn thạch','thiên thạch','운 vẫn (rơi xuống) + 석 thạch (đá)'),
    ('기운','khí vận','sức lực, khí thế','기 khí + 운 vận'),
   ], '⚠️ Âm 운 gần như chỉ có gốc VẬN'),
   ('운','','','Mấy từ có 운 nhưng <b>không phải gốc Hán</b>, người mới học hay gặp:', [
    ('가운데','—','ở giữa','từ thuần Hàn'),
    ('서운하다','—','buồn, tiếc, hụt hẫng','từ thuần Hàn'),
    ('운다 (울다)','—','khóc (울다 chia thành 운다)','từ thuần Hàn: 운 ở đây là động từ “khóc”'),
    ('가운','—','áo choàng (bác sĩ, tốt nghiệp)','từ tiếng Anh “gown”'),
   ], '⚠️ Không phải 운 nào cũng là gốc Hán!')],
  am_list=[('운 VẬN','chuyển, chở, điều hành, vận số','van'),('운 (gốc khác)','vẫn (rơi), khí vận… rất ít gặp','')],
  meo='Gặp <b>운</b> thì gần như chắc chắn là gốc <b>VẬN</b>. Nghĩ theo 4 hướng: cơ thể chuyển động (운동) · chở, lái (운전) · điều hành (운영) · may rủi (행운). Bẫy: 운전 đọc Hán Việt là “vận chuyển” nhưng nghĩa là <b>lái xe</b>.',
),
'vat': dict(
  so=55, am='물', hv='VẬT', ngan='vật, đồ', app='%E7%89%A9',
  intro='Gốc <b>물 (vật)</b> nghĩa là “vật, đồ, thứ có hình dạng”: đồ dùng, con vật, cây cối, cả nhân vật. Nhưng cẩn thận: <b>물</b> còn là từ thuần Hàn nghĩa là <b>NƯỚC</b>!',
  vidu=('동물', '동 (động = chuyển động) + 물 (vật)', 'vật biết chuyển động → <b>động vật</b>'),
  nghia=[
   ('ĐỒ VẬT, CÔNG TRÌNH', 'Thứ có hình dạng, cầm nắm hoặc nhìn thấy được.', [
    ('물건','vật kiện','đồ vật, hàng hóa','물 vật + 건 kiện (cái)'),
    ('선물','thiện vật','QUÀ TẶNG ⚠️','선 thiện (tốt) + 물 vật'),
    ('물품','vật phẩm','vật phẩm, hàng hóa','물 vật + 품 phẩm'),
    ('분실물','phân thất vật','đồ thất lạc','분실 (làm mất) + 물 vật'),
    ('보물','bảo vật','báu vật','보 bảo (quý) + 물 vật'),
    ('음식물','ẩm thực vật','thức ăn (음식물 쓰레기 = rác thức ăn)','음식 ẩm thực + 물 vật'),
    ('건물','kiến vật','tòa nhà','건 kiến (xây) + 물 vật'),
    ('박물관','bác vật quán','bảo tàng','박 bác (rộng) + 물 vật + 관 quán: nhà chứa nhiều vật'),
   ]),
   ('SINH VẬT (con vật, cây cối)', 'Vật sống.', [
    ('동물','động vật','động vật','동 động + 물 vật'),
    ('식물','thực vật','cây cối, thực vật','식 thực (trồng) + 물 vật'),
    ('생물','sinh vật','sinh vật','생 sinh (sống) + 물 vật'),
    ('동물원','động vật viên','vườn thú','동물 + 원 viên (vườn)'),
    ('애완동물','ái ngoạn động vật','thú cưng','애완 (yêu, nuôi chơi) + 동물'),
   ]),
   ('NHÂN VẬT', 'Con người, khi nói như một “nhân vật”.', [
    ('인물','nhân vật','nhân vật, người (nổi bật)','인 nhân (người) + 물 vật'),
    ('등장인물','đăng trường nhân vật','nhân vật (trong truyện, phim)','등장 (xuất hiện) + 인물'),
   ]),
   ('VẬT CHẤT, GIÁ CẢ', 'Nói chung về vật chất và giá của đồ vật.', [
    ('물질','vật chất','vật chất, chất','물 vật + 질 chất'),
    ('물가','vật giá','giá cả, vật giá ⚠️','물 vật + 가 giá'),
    ('물리','vật lý','vật lý','물 vật + 리 lý'),
   ]),
  ],
  bay=[('물','','','<b>Bẫy lớn nhất:</b> 물 đứng một mình là từ thuần Hàn nghĩa là <b>NƯỚC</b>. Từ có “nước” thì không phải gốc vật:', [
    ('물','—','nước','từ thuần Hàn'),
    ('물고기','—','con cá','물 (nước) + 고기 (thịt): “thịt dưới nước”'),
    ('눈물','—','nước mắt','눈 (mắt) + 물 (nước)'),
    ('바닷물','—','nước biển','바다 (biển) + 물 (nước)'),
    ('물병','— + bình','bình nước','물 (nước, thuần Hàn) + 병 bình (gốc Hán)'),
    ('물가','—','bờ nước, mép nước ⚠️ trùng chữ với 물가 (vật giá)','물 (nước) + 가 (mép, thuần Hàn)'),
   ], '⚠️ Không phải 물 nào cũng là gốc Hán: 물 = NƯỚC!'),
   ('물','VẬT','chớ, đừng','Còn một gốc vật khác (nghĩa “chớ, đừng”), chỉ cần nhớ 1 từ rất hay dùng:', [
    ('물론','vật luận','tất nhiên','물 vật (chớ) + 론 luận (bàn): khỏi phải bàn'),
   ], '⚠️ 물론 = tất nhiên (gốc khác)')],
  am_list=[('물 VẬT','vật, đồ, sinh vật, nhân vật','vat'),('물 VẬT (chớ)','chỉ có 물론 = tất nhiên',''),('물 (thuần Hàn)','NƯỚC — không phải gốc Hán','')],
  meo='Từ có 물 nói về <b>đồ, con vật, cây, người</b> → gốc VẬT (동물, 선물, 건물). Từ nói về <b>nước</b> → thuần Hàn (눈물, 물고기). Mẹo âm: ㅁ đầu thường ứng với “v”: 물 vật · 무 vô · 문 văn · 미 vị.',
),
'kien-viec': dict(
  so=56, am='건', hv='KIỆN', ngan='cái, vụ việc', app='%E4%BB%B6',
  intro='Gốc <b>건 (kiện)</b> nghĩa là “cái, món, vụ việc”. Tiếng Việt có “sự kiện, điều kiện, bưu kiện” cùng gốc này.',
  vidu=('물건', '물 (vật) + 건 (kiện = cái, món)', 'món đồ → <b>đồ vật, hàng hóa</b>'),
  nghia=[
   ('CÁI, MÓN ĐỒ', 'Một món, một thứ cụ thể.', [
    ('물건','vật kiện','đồ vật, hàng hóa','물 vật + 건 kiện'),
    ('인건비','nhân kiện phí','chi phí nhân công','인건 (người làm) + 비 phí'),
   ]),
   ('VỤ VIỆC, VIỆC', 'Một việc, một vụ xảy ra.', [
    ('사건','sự kiện','VỤ VIỆC, vụ án ⚠️ (“sự kiện, lễ hội” là 행사)','사 sự + 건 kiện'),
    ('용건','dụng kiện','việc cần (nói, làm)','용 dụng + 건 kiện'),
    ('안건','án kiện','vấn đề đưa ra bàn (trong cuộc họp)','안 án (đề án) + 건 kiện'),
    ('건수','kiện số','số vụ, số lượng (vụ việc)','건 kiện + 수 số'),
   ]),
   ('ĐIỀU KIỆN', 'Những thứ cần có để một việc xảy ra.', [
    ('조건','điều kiện','điều kiện','조 điều + 건 kiện'),
    ('무조건','vô điều kiện','nhất định, bằng mọi giá','무 vô (không) + 조건'),
    ('여건','dữ kiện','điều kiện, hoàn cảnh','여 dữ (cho sẵn) + 건 kiện'),
    ('요건','yếu kiện','điều kiện cần, yêu cầu','요 yếu (cần) + 건 kiện'),
   ]),
  ],
  bay=[('건','','','Âm 건 còn vài gốc ít gặp. Chỉ cần biết từ:', [
    ('수건','thủ cân','khăn (khăn tay, khăn tắm)','수 thủ (tay) + 건 cân (khăn)'),
    ('관건','quan kiện','then chốt, mấu chốt','관 quan (cửa ải) + 건 kiện (chìa khóa)'),
    ('건반','kiện bàn','phím đàn','건 kiện (phím) + 반 bàn'),
  ], '⚠️ Âm 건 còn vài gốc ít gặp'),
  ('건','','','Mấy từ bắt đầu bằng 건 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('건너다','—','băng qua, đi qua (đường, cầu)','từ thuần Hàn'),
    ('건네다','—','đưa cho, trao','từ thuần Hàn'),
    ('건더기','—','phần cái (trong canh)','từ thuần Hàn'),
  ], '⚠️ Không phải 건 nào cũng là gốc Hán!')], am_list=[('건 KIỆN (việc)','cái, vụ việc, điều kiện','kien-viec'),('건 KIỆN (khỏe)','khỏe mạnh, lành mạnh','kien-khoe'),('건 KIẾN','xây dựng, dựng lên','kien-xay'),('건 CAN','khô','can-kho'),('건 (gốc khác)','cân (khăn), kiện (then chốt, phím đàn)','')],
  meo='Thấy 건 nói về <b>món đồ, vụ việc, điều kiện</b> → gốc KIỆN (cái). Âm 건 có 4 gốc hay gặp: <b>kiện</b> (cái, việc: 물건) · <b>kiện</b> (khỏe: 건강) · <b>kiến</b> (xây: 건물) · <b>can</b> (khô: 건조). Đoán theo nghĩa của cả từ là phân biệt được.',
),
'kien-khoe': dict(
  so=57, am='건', hv='KIỆN', ngan='khỏe mạnh', app='%E5%81%A5',
  intro='Gốc <b>건 (kiện)</b> này nghĩa là “khỏe, mạnh mẽ, vững chắc”. Tiếng Việt có “kiện khang, tráng kiện, kiện toàn”. Cùng đọc kiện nhưng khác gốc 건 (cái, vụ việc).',
  vidu=('건강', '건 (kiện = khỏe) + 강 (khang = yên ổn)', '→ <b>sức khỏe, khỏe mạnh</b>'),
  nghia=[
   ('KHỎE MẠNH', 'Cơ thể khỏe, không bệnh.', [
    ('건강','kiện khang','sức khỏe','건 kiện + 강 khang'),
    ('건강하다','kiện khang + 하다','khỏe mạnh','건강 + 하다'),
    ('건강식품','kiện khang thực phẩm','thực phẩm tốt cho sức khỏe','건강 + 식품 thực phẩm'),
    ('보건','bảo kiện','y tế, giữ gìn sức khỏe','보 bảo (giữ) + 건 kiện'),
    ('보건소','bảo kiện sở','trạm y tế','보건 + 소 sở (nơi)'),
   ]),
   ('LÀNH MẠNH, VỮNG CHẮC', 'Không chỉ cơ thể mà cả lối sống, công việc “khỏe”.', [
    ('건전하다','kiện toàn + 하다','lành mạnh (lối sống, giải trí)','건 kiện + 전 toàn (trọn vẹn)'),
    ('건실하다','kiện thực + 하다','vững vàng, chắc chắn','건 kiện + 실 thực (thật)'),
   ]),
  ],
  bay=[('건','','','Âm 건 còn vài gốc ít gặp. Chỉ cần biết từ:', [
    ('수건','thủ cân','khăn (khăn tay, khăn tắm)','수 thủ (tay) + 건 cân (khăn)'),
    ('관건','quan kiện','then chốt, mấu chốt','관 quan (cửa ải) + 건 kiện (chìa khóa)'),
    ('건반','kiện bàn','phím đàn','건 kiện (phím) + 반 bàn'),
  ], '⚠️ Âm 건 còn vài gốc ít gặp'),
  ('건','','','Mấy từ bắt đầu bằng 건 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('건너다','—','băng qua, đi qua (đường, cầu)','từ thuần Hàn'),
    ('건네다','—','đưa cho, trao','từ thuần Hàn'),
    ('건더기','—','phần cái (trong canh)','từ thuần Hàn'),
  ], '⚠️ Không phải 건 nào cũng là gốc Hán!')], am_list=[('건 KIỆN (việc)','cái, vụ việc, điều kiện','kien-viec'),('건 KIỆN (khỏe)','khỏe mạnh, lành mạnh','kien-khoe'),('건 KIẾN','xây dựng, dựng lên','kien-xay'),('건 CAN','khô','can-kho'),('건 (gốc khác)','cân (khăn), kiện (then chốt, phím đàn)','')],
  meo='Thấy 건 đi với <b>sức khỏe, lành mạnh</b> (건강, 보건소) → gốc KIỆN (khỏe). Âm 건 có 4 gốc hay gặp: <b>kiện</b> (cái, việc: 물건) · <b>kiện</b> (khỏe: 건강) · <b>kiến</b> (xây: 건물) · <b>can</b> (khô: 건조). Đoán theo nghĩa của cả từ là phân biệt được.',
),
'kien-xay': dict(
  so=58, am='건', hv='KIẾN', ngan='xây dựng', app='%E5%BB%BA',
  intro='Gốc <b>건 (kiến)</b> nghĩa là “xây, dựng lên”. Tiếng Việt có “kiến trúc, kiến thiết, kiến nghị” cùng gốc này.',
  vidu=('건물', '건 (kiến = xây) + 물 (vật)', 'vật được xây lên → <b>tòa nhà</b>'),
  nghia=[
   ('XÂY DỰNG', 'Xây nhà, xây công trình.', [
    ('건물','kiến vật','tòa nhà','건 kiến + 물 vật'),
    ('건축','kiến trúc','kiến trúc, xây dựng (nhà cửa)','건 kiến + 축 trúc (xây)'),
    ('건축가','kiến trúc gia','kiến trúc sư','건축 + 가 gia (người chuyên)'),
    ('건설','kiến thiết','xây dựng (đường, cầu, công trình lớn)','건 kiến + 설 thiết (lập)'),
    ('건립','kiến lập','dựng (tượng đài, công trình)','건 kiến + 립 lập (dựng)'),
   ]),
   ('DỰNG LÊN (ý kiến, đất nước)', 'Dựng lên những thứ không phải nhà cửa.', [
    ('건국','kiến quốc','lập nước, dựng nước','건 kiến + 국 quốc (nước)'),
    ('건의','kiến nghị','kiến nghị, đề xuất','건 kiến + 의 nghị (bàn)'),
   ]),
  ],
  bay=[('건','','','Âm 건 còn vài gốc ít gặp. Chỉ cần biết từ:', [
    ('수건','thủ cân','khăn (khăn tay, khăn tắm)','수 thủ (tay) + 건 cân (khăn)'),
    ('관건','quan kiện','then chốt, mấu chốt','관 quan (cửa ải) + 건 kiện (chìa khóa)'),
    ('건반','kiện bàn','phím đàn','건 kiện (phím) + 반 bàn'),
  ], '⚠️ Âm 건 còn vài gốc ít gặp'),
  ('건','','','Mấy từ bắt đầu bằng 건 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('건너다','—','băng qua, đi qua (đường, cầu)','từ thuần Hàn'),
    ('건네다','—','đưa cho, trao','từ thuần Hàn'),
    ('건더기','—','phần cái (trong canh)','từ thuần Hàn'),
  ], '⚠️ Không phải 건 nào cũng là gốc Hán!')], am_list=[('건 KIỆN (việc)','cái, vụ việc, điều kiện','kien-viec'),('건 KIỆN (khỏe)','khỏe mạnh, lành mạnh','kien-khoe'),('건 KIẾN','xây dựng, dựng lên','kien-xay'),('건 CAN','khô','can-kho'),('건 (gốc khác)','cân (khăn), kiện (then chốt, phím đàn)','')],
  meo='Thấy 건 nói về <b>nhà cửa, công trình, đề xuất</b> → gốc KIẾN (xây). Âm 건 có 4 gốc hay gặp: <b>kiện</b> (cái, việc: 물건) · <b>kiện</b> (khỏe: 건강) · <b>kiến</b> (xây: 건물) · <b>can</b> (khô: 건조). Đoán theo nghĩa của cả từ là phân biệt được.',
),
'can-kho': dict(
  so=59, am='건', hv='CAN', ngan='khô', app='%E4%B9%BE',
  intro='Gốc <b>건 (can)</b> nghĩa là “khô, ráo”. Tiếng Việt có “can thủy (cạn nước)”, “can khô” cùng gốc này.',
  vidu=('건조', '건 (can = khô) + 조 (táo = khô hanh)', '→ <b>khô, hanh khô</b>'),
  nghia=[
   ('KHÔ, RÁO', 'Không có nước, đã làm cho khô.', [
    ('건조','can táo','sự khô; sấy khô','건 can + 조 táo (khô hanh)'),
    ('건조하다','can táo + 하다','khô, hanh khô (thời tiết, da)','건조 + 하다'),
    ('건조기','can táo cơ','máy sấy (quần áo)','건조 + 기 cơ (máy)'),
    ('건전지','can điện trì','pin (pin khô)','건 can + 전지 điện trì (pin)'),
    ('건어물','can ngư vật','hải sản khô (mực khô, cá khô)','건 can + 어물 ngư vật (đồ cá)'),
   ]),
  ],
  bay=[('건','','','Âm 건 còn vài gốc ít gặp. Chỉ cần biết từ:', [
    ('수건','thủ cân','khăn (khăn tay, khăn tắm)','수 thủ (tay) + 건 cân (khăn)'),
    ('관건','quan kiện','then chốt, mấu chốt','관 quan (cửa ải) + 건 kiện (chìa khóa)'),
    ('건반','kiện bàn','phím đàn','건 kiện (phím) + 반 bàn'),
  ], '⚠️ Âm 건 còn vài gốc ít gặp'),
  ('건','','','Mấy từ bắt đầu bằng 건 là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('건너다','—','băng qua, đi qua (đường, cầu)','từ thuần Hàn'),
    ('건네다','—','đưa cho, trao','từ thuần Hàn'),
    ('건더기','—','phần cái (trong canh)','từ thuần Hàn'),
  ], '⚠️ Không phải 건 nào cũng là gốc Hán!')], am_list=[('건 KIỆN (việc)','cái, vụ việc, điều kiện','kien-viec'),('건 KIỆN (khỏe)','khỏe mạnh, lành mạnh','kien-khoe'),('건 KIẾN','xây dựng, dựng lên','kien-xay'),('건 CAN','khô','can-kho'),('건 (gốc khác)','cân (khăn), kiện (then chốt, phím đàn)','')],
  meo='Thấy 건 nói về <b>khô, sấy, pin</b> → gốc CAN (khô). Âm 건 có 4 gốc hay gặp: <b>kiện</b> (cái, việc: 물건) · <b>kiện</b> (khỏe: 건강) · <b>kiến</b> (xây: 건물) · <b>can</b> (khô: 건조). Đoán theo nghĩa của cả từ là phân biệt được.',
),
'phat-phat-ra': dict(
  so=60, am='발', hv='PHÁT', ngan='phát ra, nảy ra', app='%E7%99%BC',
  intro='Gốc <b>발 (phát)</b> nghĩa gốc là “bắn ra, phát ra”. Từ đó sinh ra các nghĩa: xảy ra, lên đường, tìm ra, lớn mạnh. Tiếng Việt cũng dùng y như vậy: phát âm, xuất phát, phát minh, phát triển.',
  vidu=('출발', '출 (xuất = ra) + 발 (phát = lên đường)', 'xuất phát → <b>khởi hành</b>'),
  nghia=[
   ('PHÁT RA, ĐƯA RA', 'Đưa một thứ từ trong ra ngoài: tiếng nói, thông tin, giấy tờ, năng lượng.', [
    ('발음','phát âm','phát âm','발 phát + 음 âm (âm thanh)'),
    ('발표','phát biểu','thuyết trình; công bố ⚠️','발 phát + 표 biểu (bày tỏ)'),
    ('발표자','phát biểu giả','người thuyết trình','발표 + 자 giả (người)'),
    ('발언','phát ngôn','phát ngôn, lời phát biểu','발 phát + 언 ngôn (lời)'),
    ('발급','phát cấp','cấp (thẻ, giấy tờ)','발 phát + 급 cấp (cấp cho)'),
    ('발송','phát tống','gửi đi (hàng, thư)','발 phát + 송 tống (gửi)'),
    ('발행','phát hành','phát hành (sách, báo, tiền)','발 phát + 행 hành (đi)'),
    ('발휘','phát huy','phát huy (năng lực)','발 phát + 휘 huy'),
    ('발열','phát nhiệt','phát sốt, tỏa nhiệt','발 phát + 열 nhiệt (nóng)'),
    ('발사','phát xạ','bắn, phóng (tên lửa)','발 phát + 사 xạ (bắn)'),
    ('폭발','bộc phát','nổ, bùng nổ','폭 bộc (nổ) + 발 phát'),
    ('발전소','phát điện sở','nhà máy điện','발 phát + 전 điện + 소 sở (nơi)'),
   ]),
   ('XẢY RA, NẢY SINH', 'Một chuyện hay một căn bệnh “phát ra” tức là xảy ra.', [
    ('발생','phát sinh','sự phát sinh, xảy ra','발 phát + 생 sinh'),
    ('발생하다','phát sinh + 하다','xảy ra, phát sinh','발생 + 하다'),
    ('발병','phát bệnh','phát bệnh','발 phát + 병 bệnh'),
    ('재발','tái phát','tái phát','재 tái (lại) + 발 phát'),
    ('유발','dụ phát','gây ra, dẫn đến','유 dụ (dẫn dụ) + 발 phát'),
   ]),
   ('LÊN ĐƯỜNG, KHỞI HÀNH', 'Bắt đầu đi: xuất phát.', [
    ('출발','xuất phát','xuất phát, khởi hành','출 xuất (ra) + 발 phát'),
    ('출발하다','xuất phát + 하다','xuất phát, khởi hành','출발 + 하다'),
    ('출발지','xuất phát địa','nơi khởi hành','출발 + 지 địa (nơi)'),
    ('출발점','xuất phát điểm','điểm xuất phát','출발 + 점 điểm'),
   ]),
   ('TÌM RA, LÀM RA CÁI MỚI', 'Làm lộ ra một thứ trước đây chưa ai biết hoặc chưa có.', [
    ('발견','phát kiến','phát hiện, tìm thấy ⚠️','발 phát + 견 kiến (thấy)'),
    ('발명','phát minh','phát minh','발 phát + 명 minh (sáng)'),
    ('발명품','phát minh phẩm','đồ phát minh','발명 + 품 phẩm (món đồ)'),
    ('발명가','phát minh gia','nhà phát minh','발명 + 가 gia (chuyên gia)'),
    ('개발','khai phát','phát triển (sản phẩm), khai thác','개 khai (mở) + 발 phát'),
    ('개발자','khai phát giả','nhà phát triển, lập trình viên','개발 + 자 giả (người)'),
    ('발굴','phát quật','khai quật; tìm ra (tài năng)','발 phát + 굴 quật (đào)'),
   ]),
   ('LỚN MẠNH', 'Nảy nở, đi lên: phát triển.', [
    ('발전','phát triển','sự phát triển','발 phát + 전 triển (mở rộng)'),
    ('발전하다','phát triển + 하다','phát triển','발전 + 하다'),
    ('발달','phát đạt','phát triển (kỹ thuật, cơ thể)','발 phát + 달 đạt (đạt tới)'),
    ('발육','phát dục','sự lớn lên của cơ thể','발 phát + 육 dục (nuôi)'),
   ]),
  ],
  bay=[('발','PHÁT','tóc','Cùng đọc <b>발</b>, tiếng Việt cũng đọc “phát” nhưng là một gốc KHÁC: <b>tóc</b>. Học đủ ở trang <a href="/han-han-theo-goc/phat-toc/">gốc 발 (tóc)</a>.', [
    ('이발소','lý phát sở','tiệm cắt tóc nam','이 lý (sửa) + 발 tóc + 소 sở (nơi)'),
    ('가발','giả phát','tóc giả','가 giả + 발 tóc'),
  ]),
  ('발','','','Mấy từ này có âm 발 nhưng thuộc gốc khác nữa. Chỉ cần nhớ từ:', [
    ('활발하다','hoạt bát + 하다','hoạt bát, sôi nổi','활 hoạt + 발 bát'),
    ('선발','tuyển bạt','tuyển chọn','선 tuyển (chọn) + 발 bạt (nhổ, chọn ra)'),
  ], '⚠️ 발 đọc là “bát”, “bạt”'),
  ('발','','','<b>발</b> đứng một mình là “bàn chân”, là <b>từ thuần Hàn</b>, không có gốc Hán:', [
    ('발','—','bàn chân','từ thuần Hàn'),
    ('신발','—','giày dép','từ thuần Hàn'),
    ('맨발','—','chân trần','từ thuần Hàn'),
    ('발가락','—','ngón chân','từ thuần Hàn'),
    ('발목','—','cổ chân','từ thuần Hàn'),
  ], '⚠️ Bẫy lớn nhất: 발 là “bàn chân”')], am_list=AM_BAL,
  meo='Thử đọc cả từ theo Hán Việt: ra “phát…” quen tai (phát âm, phát minh, xuất phát) → gốc PHÁT. Nói về <b>tóc</b> → gốc 발 (tóc). Nói về <b>chân, giày</b> → thuần Hàn. Hai cặp dễ nhầm: <b>발견</b> = tìm thấy thứ đã có sẵn, <b>발명</b> = làm ra thứ chưa từng có.',
),
'phat-toc': dict(
  so=61, am='발', hv='PHÁT', ngan='tóc', app='%E9%AB%AE',
  intro='Gốc <b>발 (phát)</b> này nghĩa là “tóc”. Tiếng Việt cũng đọc “phát” nhưng là gốc khác với “phát” trong phát âm, phát minh.',
  vidu=('이발', '이 (lý = sửa sang) + 발 (phát = tóc)', 'sửa tóc → <b>cắt tóc (nam)</b>'),
  nghia=[
   ('TÓC', 'Cắt tóc, kiểu tóc, màu tóc.', [
    ('이발','lý phát','cắt tóc (nam)','이 lý (sửa sang) + 발 tóc'),
    ('이발소','lý phát sở','tiệm cắt tóc nam','이발 + 소 sở (nơi)'),
    ('이발사','lý phát sư','thợ cắt tóc','이발 + 사 sư (thợ, thầy)'),
    ('가발','giả phát','tóc giả','가 giả + 발 tóc'),
    ('모발','mao phát','tóc (cách nói trang trọng)','모 mao (lông, tóc) + 발 tóc'),
    ('두발','đầu phát','tóc trên đầu','두 đầu + 발 tóc'),
    ('단발머리','đoạn phát + 머리','tóc ngắn (nữ, ngang cằm)','단 đoạn (cắt) + 발 tóc + 머리 (thuần Hàn)'),
    ('장발','trường phát','tóc dài','장 trường (dài) + 발 tóc'),
    ('금발','kim phát','tóc vàng','금 kim (vàng) + 발 tóc'),
    ('백발','bạch phát','tóc bạc','백 bạch (trắng) + 발 tóc'),
    ('삭발','tước phát','cạo trọc đầu','삭 tước (gọt) + 발 tóc'),
   ]),
  ],
  bay=[('발','PHÁT','phát ra, nảy ra','Gốc 발 hay gặp hơn nhiều là <b>phát</b> (phát ra). Học đủ ở trang <a href="/han-han-theo-goc/phat-phat-ra/">gốc 발 (phát ra)</a>.', [
    ('발음','phát âm','phát âm','발 phát ra + 음 âm'),
    ('출발','xuất phát','khởi hành','출 xuất (ra) + 발 phát'),
  ])], am_list=AM_BAL,
  meo='Từ có 발 mà nói về <b>tóc, cắt tóc, màu tóc</b> → gốc 발 (tóc). Đa số từ có 발 <b>đứng cuối</b> (가발, 금발, 백발). Nhưng 신발 (giày) là từ thuần Hàn, không phải tóc!',
),
}

CSS = '''<style>.gk .w{font-size:1.25em;font-weight:700;color:var(--pur,#53468F)}.gk .hv{display:block;font-size:.85em;color:var(--muted,#5f5a78)}
.gk td{vertical-align:top}.gk td:last-child{font-size:.9em;color:var(--muted,#5f5a78)}.gbox{border:2px solid #53468F;border-radius:14px;padding:14px 16px;margin:14px 0;background:#f6f4fc}
.gbox .big{font-size:2.2em;font-weight:800;color:#53468F}</style>'''


def bang(tu):
    r = ''.join(f'<tr><td><span class="w" lang="ko">{E(k)}</span><span class="hv">{E(h)}</span></td><td>{E(n)}</td><td lang="ko">{E(t)}</td></tr>' for k, h, n, t in tu)
    return f'<div class="tw"><table class="gk"><thead><tr><th>Từ</th><th>Nghĩa</th><th>Tách gốc</th></tr></thead><tbody>{r}</tbody></table></div>'


def trang(slug, g):
    n_tu = sum(len(x[2]) for x in g['nghia'])
    path = f'/han-han-theo-goc/{slug}/'
    title = f'Gốc Hán Hàn {g["am"]} ({g["hv"].lower()}): {len(g["nghia"])} nghĩa, {n_tu} từ vựng'
    meta = dict(path=path, nav='hh', title=title + ' | Nari TOPIK',
        h1=f'Gốc {g["am"]} ({g["hv"].lower()}): {len(g["nghia"])} nghĩa và {n_tu} từ vựng Hán Hàn',
        desc=f'Học gốc Hán Hàn {g["am"]} ({g["hv"].lower()} – {g["ngan"]}) cho người mới: gốc là gì, nghĩa là gì, {n_tu} từ chia theo từng nghĩa, tách gốc từng từ và bẫy cùng âm.',
        lead=g['intro'], crumb=[['Trang chủ', '/'], ['Học Hán Hàn', '/hoc-han-han/'], [f'Gốc {g["am"]}', path]])
    vk, vt, vn = g['vidu']
    b = [CSS,
     '<h2>Gốc là gì? Nghĩa là gì?</h2>',
     '<p><b>Gốc</b> là một âm tiết Hán (một chữ Hán) dùng để ghép thành nhiều từ. Giống tiếng Việt: chữ “hành” có trong <i>hành động, du hành, bộ hành</i>.</p>',
     '<p><b>Nghĩa</b> là ý của gốc đó. Một gốc có thể có <b>nhiều nghĩa</b>, nên ta chia từ vựng theo từng nghĩa cho dễ nhớ. '
     'Ngược lại, <b>nhiều gốc khác nhau có thể đọc cùng một âm</b> tiếng Hàn (bẫy cùng âm, xem cuối bài).</p>',
     f'<div class="gbox"><div>Ví dụ tách gốc:</div><div><span class="big" lang="ko">{E(vk)}</span> = <span lang="ko">{vt}</span></div><div>→ {vn}</div></div>',
     *([f'<h2>Âm {g["am"]} có những gốc nào?</h2><p>Tiếng Hàn chỉ có một âm <b lang="ko">{g["am"]}</b>, nhưng tiếng Việt tách được thành nhiều gốc. Trang này học gốc <b>{g["hv"].lower()}</b> ({E(g["ngan"])}).</p><div class="tw"><table class="gk"><thead><tr><th>Gốc</th><th>Nghĩa</th><th>Trang học</th></tr></thead><tbody>'
        + ''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(n)}</td><td>' + (('<b>đang xem</b>' if sl == slug else f'<a href="/han-han-theo-goc/{sl}/">xem gốc này</a>') if sl else 'ở mục bẫy cuối bài') + '</td></tr>' for a, n, sl in g['am_list']) + '</tbody></table></div>'] if g.get('am_list') else []),
     '<p><b>Cách học:</b> nhìn từ → tách từng âm tiết → mỗi âm tiết là một gốc → ghép nghĩa các gốc lại là đoán được nghĩa từ.</p>',
     f'<h2>Gốc {g["am"]} ({g["hv"].lower()}) có {len(g["nghia"])} nghĩa</h2><ol>' + ''.join(f'<li><b>{E(t)}</b>: {len(tu)} từ</li>' for t, _, tu in g['nghia']) + '</ol>']
    for i, (t, gt, tu) in enumerate(g['nghia'], 1):
        b += [f'<h2>Nghĩa {i}: {E(t)}</h2>', f'<p>{E(gt)}</p>', bang(tu)]
    for it in g['bay']:
        a, hv, ng, gt, tu = it[:5]
        head = it[5] if len(it) > 5 else f'⚠️ Bẫy: {a} còn là gốc {hv} ({ng})'
        b += [f'<h2>{head}</h2>', f'<p>{gt}</p>', bang(tu)]
    b += ['<h2>Mẹo nhận biết</h2>', f'<div class="box tip">{g["meo"]}</div>',
          f'<p>👉 Mở thẻ gốc {g["am"]} trong app Nari Hán Hàn (bấm từng âm tiết để xem gốc khác): '
          f'<a href="/han-han/#t=goc&amp;c={g["app"]}">naritopik.com/han-han</a></p>',
          '<p>📱 Nhóm Zalo “Học Hán Hàn miễn phí”: mỗi ngày 1 gốc. Cài app tra cứu: <a href="/hoc-han-han/">hướng dẫn cài app</a>.</p>']
    out = os.path.join(ROOT, 'noi-dung', f'{g["so"]}-goc-{slug}.html')
    open(out, 'w', encoding='utf-8').write('<!--' + json.dumps(meta, ensure_ascii=False) + '-->' + '\n'.join(b) + '\n')
    print(out, n_tu, 'từ')


if __name__ == '__main__':
    for s, g in GOC.items():
        trang(s, g)
