"""Sinh site tĩnh naritopik.com (tầng miễn phí, cho Google đọc).
- Bài viết tay: noi-dung/*.html, dòng đầu là chú thích JSON {"path", "title", "desc", "h1"?, "lead"?, "crumb"?, "type": page|article, "nav"?}.
- Trang ngữ pháp câu 1–2 / 3–4 sinh từ data/ngu-phap.json (lấy bằng tools/lay_du_lieu.py).
- Ghi ra thư mục gốc repo (GitHub Pages) + sitemap.xml, robots.txt.
Chạy: python3 tools/build.py"""
import json, os, re, sys, html, unicodedata, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://naritopik.com'
ZALO = 'https://zalo.me/0399214554'
TODAY = datetime.date.today().isoformat()
PAGES = []  # (path, lastmod) cho sitemap
LASTMOD = os.path.join(ROOT, 'data', 'sitemap-ngay.json')  # {path: [mã băm nội dung, ngày đổi gần nhất]}
try:
    OLD = json.load(open(LASTMOD))
except (OSError, ValueError):
    OLD = {}
HASH = {}  # path -> mã băm bản chưa gắn ngày (bài viết có dòng "Cập nhật")
NGAY = '@@NGAY@@'


def sha(b):
    import hashlib
    return hashlib.sha1(b if isinstance(b, bytes) else b.encode()).hexdigest()[:12]

NAV = [('/ngu-phap-topik/', 'Ngữ pháp', 'np'), ('/viet-topik/', 'Viết 51–54', 'viet'),
       ('/de-thi-topik/', 'Đề thi', 'de'), ('/lich-thi-topik/', 'Lịch thi', 'lt'), ('/bang-gia/', 'Bảng giá', 'gia'),
       ('/hoc-han-han/', 'Học Hán Hàn', 'hh'), ('/ve-co/', 'Về cô', 'co')]
# Cô 5/12: menu gọn kiểu trang bán tự học — kiến thức miễn phí gom vào 1 mục thả xuống
NAV_FREE = [('/ngu-phap-tieng-han/', 'Ngữ pháp tiếng Hàn 1A–4B', 'npth', '273 mẫu theo giáo trình, có ví dụ và bản dịch'),
            ('/ngu-phap-topik/', 'Ngữ pháp câu 1–4', 'np', 'Bảng mẫu theo nhóm, có ví dụ đề thật'),
            ('/viet-topik/', 'Viết 51–54', 'viet', 'Dấu hiệu ô trống, cách tìm ý'),
            ('/de-thi-topik/', 'Đề thi & cấu trúc đề', 'de', 'Mỗi dạng hỏi gì, bao nhiêu điểm'),
            ('/lich-thi-topik/', 'Lịch thi TOPIK', 'lt', 'Ngày thi, ngày đăng ký tại Việt Nam'),
            ('/hoc-han-han/', 'App từ vựng Hán Hàn', 'hh', '4.963 từ Hán Hàn trong đề thật')]
NAV_TU = [('/cach-hoc/#dang-cau', 'Theo dạng câu', 'Nghe 1–20 · Đọc 1–20, từ lấy từ câu đề thật'),
          ('/cach-hoc/#chu-de', 'Theo chủ đề', '12 nơi chốn hay gặp trong đề Nghe')]
NAV_KHOA = [('/nang-cap/', 'Gói Nari VIP', 'goi', 'Mở hết Luyện đề, Thi thử, Từ vựng, Hán Hàn'),
            ('/khoa-hoc/bieu-do/', 'Khóa Biểu đồ', 'kbd', 'Nghe 3 · Đọc 10 · Viết 53, 5 buổi'),
            ('/bang-gia/hoc-theo-tiet/', 'Học với cô theo tiết', 'htt', 'Zoom 40 phút một tiết, 1:1 hoặc nhóm')]
NAV_LUYEN_TOPIK = [('/luyen-de/#luyen-de', 'Luyện đề', 'ld', 'Từng câu đề thật: từ vựng, ngữ pháp, giải thích'),
                   ('/luyen-de/#thi-thu', 'Thi thử', 'ld', 'Đề chính thức, đồng hồ, chấm điểm ngay'),
                   ('/luyen-de/#tu-vung', 'Từ vựng', 'ld', 'Từ cốt lõi theo số đề thật có xuất hiện'),
                   ('/luyen-de/#han-han', 'Hán Hàn', 'ld', 'Học theo gốc chữ Hán, âm Hán Việt')]
NAV_PP = [('/cach-hoc/#cach-hoc', 'Cách học ở Nari', 'ch', 'Vì sao học theo từng câu đề thật')] + NAV_FREE
NAV_GT = [('/ve-co/', 'Về cô Ngân', 'co', 'Người soạn bài và dạy lớp Nari'),
          ('/cach-hoc/#cach-hoc', 'Cách học ở Nari', 'ch', 'Vì sao học theo từng câu đề thật')]
NAV_MAIN = [('/bang-gia/', 'Bảng giá', 'gia'), ('/ve-co/', 'Về cô', 'co')]


# Đầu trang (cô 2/12: trang chủ công khai → logo + menu to, trau chuốt). LOGO_CU giữ để mã băm “ngày cập nhật” không đổi chỉ vì đầu trang.
LOGO_CU = '<a class="logo" href="/" aria-label="Nari TOPIK – trang chủ"><img src="/assets/nari-topik-ngang.svg" alt="Nari TOPIK" width="124" height="42"></a>'
LOGO_V1 = ('<a class="logo" href="/" aria-label="Nari TOPIK – trang chủ">'
        '<img class="logo-bt" src="/assets/nari-topik-bieu-tuong.svg" alt="" width="54" height="54">'
        '<span class="logo-chu"><b>Nari <i>TOPIK</i></b><small>Hiểu từng câu – Vững từng cấp</small></span></a>'
        '<script>(function(){var h=document.currentScript.parentNode.parentNode;function g(){h.classList.toggle(\'gon\',scrollY>60)}addEventListener(\'scroll\',g,{passive:true});g()})()</script>')


LOGO_V2 = ('<a class="logo" href="/" aria-label="Nari TOPIK – trang chủ">'
        '<img class="logo-bt" src="/assets/nari-topik-bieu-tuong.svg" alt="" width="72" height="72">'
        '<span class="logo-chu"><b>Nari <i>TOPIK</i></b><small>Hiểu từng câu – Vững từng cấp</small></span></a>')


# Cô 2/12: dùng đúng logo ngang chính thức (biểu tượng + Nari TOPIK + slogan) to như trang học liệu (cao 92px)
LOGO = ('<a class="logo" href="/" aria-label="Nari TOPIK – trang chủ">'
        '<img class="logo-ngang" src="/assets/nari-topik-ngang.svg" alt="Nari TOPIK – Hiểu từng câu, Vững từng cấp" width="272" height="92"></a>')
CSS_CU, CSS = '/assets/site.css"', '/assets/site.css?v=7"'  # ?v= để trình duyệt tải CSS mới


# Cô 5/12: tập trung bán tự luyện → menu có "Nari Luyện", nút chính dẫn vào /hoc/, nút Đăng nhập trên mọi trang
# (đọc phiên Supabase trong localStorage cùng tên miền: đã đăng nhập thì hiện tên + "Học tiếp").
CTA_CU = f'<a class="cta" href="{ZALO}" rel="nofollow">Học thử với cô</a>'
NAV_LUYEN = '<a class="luyen" href="/hoc/">Nari Luyện</a>'
CTA = '<a class="cta" href="/hoc/">★ Nari Luyện</a>'
ACC_V1 = ('<a class="acc" id="acc" href="/hoc/?login=1" rel="nofollow"><span class="av">👤</span><span class="nm">Đăng nhập</span></a>'
       '<script>(function(){try{var s=JSON.parse(localStorage.getItem("sb-gkkzygwaarwsulvewjiu-auth-token")||"null"),u=s&&s.user;'
       'if(!u)return;var a=document.getElementById("acc"),m=u.user_metadata||{},n=(m.full_name||m.name||u.email||"").split(" ").pop();'
       'a.href="/hoc/hom-nay.html";a.querySelector(".nm").textContent=n+" · Học tiếp";'
       'if(m.avatar_url){a.querySelector(".av").innerHTML=\'<img src="\'+m.avatar_url+\'" alt="" referrerpolicy="no-referrer">\'}}catch(e){}})()</script>')
# Tên gọi: Google có thể ghi tên kiểu Tây ("Thuy Ngan Nguyen") → nếu chữ cuối là họ thì lấy chữ ngay trước nó.
ACC = ('<a class="acc" id="acc" href="/hoc/?login=1" rel="nofollow"><span class="av">👤</span><span class="nm">Đăng nhập</span></a>'
       '<script>(function(){try{var s=JSON.parse(localStorage.getItem("sb-gkkzygwaarwsulvewjiu-auth-token")||"null"),u=s&&s.user;'
       'if(!u)return;var a=document.getElementById("acc"),m=u.user_metadata||{},w=(m.full_name||m.name||(u.email||"").split("@")[0]).trim().split(/\\s+/),'
       'H=/^(nguy[eễ]n|tr[aầ]n|l[eê]|ph[aạ]m|ho[aà]ng|hu[yỳ]nh|v[uũ]|v[oõ]|[dđ][aặ]ng|b[uù]i|[dđ][oỗ]|h[oồ]|ng[oô]|d[uư][oơ]ng|l[yý]|[dđ]inh|tr[uư][oơ]ng|phan|mai|t[oô])$/i,'
       'n=w.length>1&&H.test(w[w.length-1])?w[w.length-2]:w[w.length-1];'
       'a.href="/luyen-de/";a.querySelector(".nm").textContent=n+" · Học tiếp";'
       'if(m.avatar_url){a.querySelector(".av").innerHTML=\'<img src="\'+m.avatar_url+\'" alt="" referrerpolicy="no-referrer">\'}}catch(e){}})()</script>')
HEAD_CSS = ('<style>.top nav a.luyen{color:var(--pur)}.top nav a.luyen::before{content:"★ ";color:var(--gold)}'
            '.top .acc{display:flex;align-items:center;gap:8px;text-decoration:none;color:var(--ink);font-weight:700;font-size:15px;'
            'border:1.5px solid var(--line);border-radius:999px;padding:6px 14px 6px 6px;white-space:nowrap;margin-left:12px;background:#fff}'
            '.top .acc{order:3}.top .acc:hover{border-color:var(--pur);color:var(--pur)}.top .acc .av{width:30px;height:30px;border-radius:50%;background:var(--pur-l);'
            'display:grid;place-items:center;overflow:hidden;font-size:15px}.top .acc .av img{width:100%;height:100%;object-fit:cover}'
            '.top .logo{flex-shrink:0}@media(min-width:1181px) and (max-width:1780px){.top .logo img{height:80px}.top nav a{padding:9px 8px;font-size:15.5px}.top nav a.cta{padding:11px 14px;margin-left:6px;font-size:15.5px}.top .acc{margin-left:8px;font-size:14.5px}}'
            '@media(max-width:1180px){.top .acc{order:0;margin-left:auto}.top .acc~.menu-btn{margin-left:8px}}'
            '@media(max-width:560px){.top .acc .nm{max-width:92px;overflow:hidden;text-overflow:ellipsis}.top .acc{font-size:13.5px;padding:4px 10px 4px 4px}}'
            '.top .dd{position:relative}.top .dd-b{white-space:nowrap;font:inherit;font-weight:700;font-size:16.5px;color:var(--ink);background:none;border:0;padding:10px 14px;border-radius:12px;cursor:pointer}'
            '.top .dd-b:hover,.top .dd-b.on,.top .dd.open .dd-b{background:var(--pur-l);color:var(--pur)}'
            '.top .dd-m{display:none;position:absolute;top:100%;left:0;min-width:300px;background:#fff;border:1px solid var(--line);border-radius:16px;'
            'box-shadow:0 18px 40px rgba(61,51,112,.16);padding:8px;z-index:30}'
            '.top .dd:hover .dd-m,.top .dd:focus-within .dd-m,.top .dd.open .dd-m{display:block}'
            '.top .dd-m a{display:block;padding:10px 12px;border-radius:10px;font-size:15.5px}.top .dd-m a small{display:block;font-weight:400;color:var(--muted);font-size:13px;margin-top:2px}'
            '.top .dd-m a.on::after{display:none}'
            '@media(min-width:1181px) and (max-width:1780px){.top .dd-b{font-size:15.5px;padding:9px 10px}}'
            '@media(max-width:1180px){.top .dd-b{display:none}.top .dd-m{display:block;position:static;box-shadow:none;border:0;padding:0;min-width:0}'
            '.top .dd-m a small{display:none}}</style>')


def ma_cu(t):
    """Các mã băm theo đầu trang cũ — trang chỉ đổi đầu trang thì vẫn giữ ngày cập nhật cũ. Đổi LOGO thì thêm bản trước vào danh sách."""
    out = {sha(t.replace(ACC, x)) for x in (ACC_V1,)}  # đầu trang 5/12 bản 1
    t = t.replace(HEAD_CSS, '').replace(ACC, '').replace(NAV_LUYEN, '').replace(CTA, CTA_CU)
    out |= {sha(t)}
    t = t.replace(CSS, CSS_CU)
    return out | {sha(t.replace(LOGO, x)) for x in (LOGO_CU, LOGO_V1, LOGO_V2)}


def sha_nd(t):
    """Mã băm chỉ của phần nội dung: bỏ đầu trang, chân trang, CSS đầu trang, link CSS — đổi menu/giao diện không làm đổi ngày cập nhật (cô 5/12)."""
    t = re.sub(r'<section class="goi3".*?</section>', lambda _: UPSELL_CU, t, flags=re.S)  # khung gói cuối bài
    t = re.sub(r'<header class="top">.*?</header>', '', t, flags=re.S)
    t = re.sub(r'<footer>.*?</footer>', '', t, flags=re.S)
    t = re.sub(r'<style>\.top [^<]*</style>', '', t)
    t = re.sub(r'<link rel="stylesheet" href="/assets/site\.css[^"]*">', '', t)
    return sha(t)


def esc(s):
    return html.escape(s, quote=True)


def slug(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def layout(path, title, desc, body, nav='', ld=None, typ='website'):
    url = SITE + path
    # Cô 6/12: menu chuẩn Khóa học · Luyện đề · Thi thử · Tài liệu · Giới thiệu · Đăng nhập (bỏ Bảng giá, bỏ nút Nari Luyện)
    def dd(label, items, on=False):
        return (f'<div class="dd"><button class="dd-b{" on" if on else ""}" type="button" aria-haspopup="true" '
                f'onclick="this.parentNode.classList.toggle(\'open\')">{label} <span aria-hidden="true">▾</span></button><div class="dd-m">'
                + ''.join(f'<a href="{h}"{" class=on" if k == nav else ""}><b>{t}</b><small>{d}</small></a>' for h, t, k, d in items) + '</div></div>')
    # Cô 5/12 (bản 2): menu Trang chủ · Luyện TOPIK ▾ · Phương pháp ▾ · Khóa học ▾ · Về Nari. Luyện TOPIK = trang /luyen-de/ có menu trái cố định 4 phần.
    navh = f'<a href="/"{" class=on" if path == "/" else ""}>Trang chủ</a>'
    navh += dd('Luyện TOPIK', NAV_LUYEN_TOPIK, nav == 'ld')
    navh += dd('Phương pháp', NAV_PP, nav in {x[2] for x in NAV_PP})
    navh += dd('Khóa học', NAV_KHOA, nav in {x[2] for x in NAV_KHOA} or nav == 'gia')
    navh += f'<a href="/tai-lieu/"{" class=on" if nav == "tl" else ""}>Tài liệu PDF</a>'  # cô 11/12: để thẳng trên menu, dễ tìm lại
    navh += f'<a href="/ve-co/"{" class=on" if nav == "co" else ""}>Về Nari</a>'
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    full = title if 'Nari TOPIK' in title else f'{title} | Nari TOPIK'
    return f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{typ}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/assets/og.jpg"><meta property="og:site_name" content="Nari TOPIK"><meta property="og:locale" content="vi_VN">
<link rel="icon" href="/assets/favicon-64.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&family=Noto+Sans+KR:wght@400;700&display=swap">
<link rel="stylesheet" href="{CSS[:-1]}">
{lds}{HEAD_CSS}
</head><body>
<header class="top"><div class="wrap">
{LOGO}{ACC}
<button class="menu-btn" aria-label="Mở menu" onclick="this.nextElementSibling.classList.toggle('open')">☰</button>
<nav>{navh}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><span class="logo"><img src="/assets/nari-topik-ngang.svg" alt="Nari TOPIK" width="118" height="40"></span>
<p>Hiểu từng câu – Vững từng cấp. Luyện thi TOPIK II cùng cô Ngân: cử nhân Đại học Daegu (Hàn Quốc), gần 10 năm sống và làm biên phiên dịch tại Hàn.
Dạy trực tiếp tại Quỳnh Lưu (Nghệ An) và online toàn quốc.</p>
<p>Zalo cô Ngân: <a href="{ZALO}" rel="nofollow">0399 214 554</a></p></div>
<div><h4>Học miễn phí</h4><ul>
<li><a href="/tai-lieu/">Tải tài liệu PDF</a></li><li><a href="/hoc-han-han/">App từ vựng Hán Hàn</a></li><li><a href="/ngu-phap-tieng-han/">Ngữ pháp tiếng Hàn 1A–4B</a></li><li><a href="/ngu-phap-topik/cau-1-2/">Ngữ pháp câu 1–2</a></li><li><a href="/ngu-phap-topik/cau-3-4/">Ngữ pháp tương đồng câu 3–4</a></li>
<li><a href="/viet-topik/cau-51/">Cách viết câu 51</a></li><li><a href="/viet-topik/cau-52/">Cách viết câu 52</a></li>
<li><a href="/de-thi-topik/cau-truc-de-topik-2/">Cấu trúc đề TOPIK II</a></li><li><a href="/lich-thi-topik/">Lịch thi TOPIK</a></li></ul></div>
<div><h4>Nari TOPIK</h4><ul><li><a href="/bang-gia/">Gói học</a></li><li><a href="/ve-co/">Về cô Ngân</a></li><li><a href="/viet-topik/">Viết 51–54</a></li><li><a href="/de-thi-topik/">Đề thi TOPIK</a></li>
<li><a href="/bang-gia/hoc-theo-tiet/">Học theo tiết 40 phút</a></li><li><a href="https://hoc.naritopik.com/hoc-cung-co/">Học cùng cô</a></li><li><a href="/luyen-de/#thi-thu">Phòng thi thử</a></li><li><a href="/nang-cap/">Gói Nari VIP</a></li></ul></div>
</div>
<div class="copy">© {datetime.date.today().year} Nari TOPIK · naritopik.com</div>
</div></footer>
<a class="zalo-fab" href="{ZALO}" rel="nofollow">💬 Zalo cô</a>
</body></html>
'''


def write(path, text, lastmod=None):  # None = tự tính theo nội dung (build_sitemap)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(text)
    PAGES.append((path, lastmod))


def crumbs(items):
    """items: [(tên, path)] — phần tử cuối là trang hiện tại."""
    h = ' › '.join(f'<a href="{p}">{esc(t)}</a>' if i < len(items) - 1 else esc(t) for i, (t, p) in enumerate(items))
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
          'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t, 'item': SITE + p} for i, (t, p) in enumerate(items)]}
    return f'<div class="crumb">{h}</div>', ld


def article_ld(path, title, desc):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': desc,
            'inLanguage': 'vi', 'mainEntityOfPage': SITE + path, 'image': SITE + '/assets/og.jpg',
            'author': {'@type': 'Person', 'name': 'Cô Ngân – Nari TOPIK', 'url': '/ve-co/'},
            'publisher': {'@type': 'Organization', 'name': 'Nari TOPIK', 'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/favicon-64.png'}},
            'dateModified': NGAY}


# Cô 27/12: khung cuối bài = 3 cột gói Nari Open · Nari VIP · Nari One (tên gói cô chốt). UPSELL_CU giữ để ngày cập nhật của bài không đổi.
UPSELL_CU = f'''<div class="upsell"><h2>Biết rồi, giờ luyện cho quen tay</h2>
<p>Trang này là phần <b>kiến thức miễn phí</b>. Muốn làm đề có chấm điểm và giải thích từng đáp án sai thì dùng <b>VIP tự học</b>.
Muốn được cô dạy chiến thuật từng dạng và sửa bài viết thì <b>học với cô</b> (đã gồm VIP).</p>
<div class="btns"><a class="btn gold" href="/bang-gia/">Xem 3 cách học</a><a class="btn ghost" href="{ZALO}" rel="nofollow">Nhắn Zalo cô</a></div></div>'''
VUONG = '<svg viewBox="0 0 48 40" aria-hidden="true"><path d="M7 33 3 11l11 8L24 5l10 14 11-8-4 22z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/></svg>'


def goi_the(ma, cao, ten, tieu, gia, ys, href, nut, them=''):
    return (f'<div class="goi {ma}"><img src="/assets/goi/{ma}.webp" width="520" height="{cao}" alt="" loading="lazy"><div class="goi-k">'
            f'<div class="goi-t">{"" if ma == "open" else VUONG}<span>Nari <i>{ten}</i></span></div><h3>{tieu}</h3><p class="goi-g">{gia}</p>'
            f'<ul>{"".join(f"<li>{y}</li>" for y in ys)}</ul><a class="goi-n" href="{href}"{them}>{nut}<b aria-hidden="true">›</b></a></div></div>')


UPSELL = ('<section class="goi3" aria-label="Ba gói học của Nari TOPIK"><p class="goi-h">Chọn cách học hợp với em</p><div class="goi-c">'
          + goi_the('open', 200, 'Open', 'Học kiến thức miễn phí', '<b>0đ</b>',
                    ['Ngữ pháp 1A–4B và câu 1–4', 'Từ Hán Hàn, viết 51–54', 'Đọc thơ, truyện tiếng Hàn', 'Làm thử câu đề có giải thích'], '/luyen-de/', 'Bắt đầu học ngay')
          + goi_the('vip', 215, 'VIP', 'Luyện đề chuyên sâu', '<s>99.000đ</s> <b>33.000đ</b>/tháng',
                    ['Giải thích từng câu đề', 'Thi thử, chấm điểm ngay', 'Từ vựng, Hán Hàn có kiểm tra', 'Lọc câu sai, xem tiến độ'], '/nang-cap/', 'Khám phá ngay')
          + goi_the('one', 236, 'One', 'Cô kèm riêng từ xa', '<s>499.000đ</s> <b>199.000đ</b>/tháng',
                    ['Lộ trình riêng cho từng em', 'Cô chữa 2 bài viết mỗi tuần', 'Gọi điều chỉnh 2 lần/tháng', 'Đã gồm Nari VIP'], ZALO, 'Đăng ký ngay', ' rel="nofollow"')
          + '</div><p class="goi-s"><a href="/bang-gia/">Xem chi tiết 3 gói</a></p></section>')


def toc(body):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if len(hs) < 3:
        return ''
    return '<nav class="toc"><b>Nội dung bài</b><ol>' + ''.join(
        f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in hs) + '</ol></nav>'


def ids_h2(body):
    """Gắn id cho <h2> chưa có id."""
    return re.sub(r'<h2>(.*?)</h2>', lambda m: f'<h2 id="{slug(re.sub("<[^>]+>", "", m.group(1)))[:60]}">{m.group(1)}</h2>', body)


def article(path, title, desc, inner, crumb_items, nav, lead='', h1=None, related='', ld=()):
    inner = ids_h2(inner)
    cr, cld = crumbs(crumb_items)
    body = f'''<div class="wrap narrow"><article>{cr}
<h1>{h1 or esc(title)}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}
<div class="meta"><span>✍️ Cô Ngân · Nari TOPIK</span><span>Cập nhật {NGAY}VN</span></div>
{toc(inner)}{inner}{UPSELL}{related}</article></div>'''
    # Ngày cập nhật = ngày nội dung bài đổi lần cuối (không phải ngày build)
    t = layout(path, title, desc, body, nav, [article_ld(path, title, desc), cld, *ld], 'article')
    h = sha_nd(t)
    d = OLD[path][1] if path in OLD and OLD[path][0] in {h, sha(t)} | ma_cu(t) else TODAY
    HASH[path] = h
    vn = datetime.date.fromisoformat(d).strftime('%d/%m/%Y')
    write(path, t.replace(NGAY + 'VN', vn).replace(NGAY, d), d)


# ---------- bài viết tay ----------
def build_noi_dung():
    d = os.path.join(ROOT, 'noi-dung')
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html'):
            continue
        t = open(os.path.join(d, f)).read()
        m = re.match(r'\s*<!--(.*?)-->', t, re.S)
        meta = json.loads(m.group(1))
        inner = t[m.end():]
        if meta.get('type') == 'page':
            write(meta['path'], layout(meta['path'], meta['title'], meta['desc'], inner, meta.get('nav', ''), meta.get('ld')))
        else:
            article(meta['path'], meta['title'], meta['desc'], inner, [tuple(x) for x in meta['crumb']], meta.get('nav', ''),
                    meta.get('lead', ''), meta.get('h1'), meta.get('related', ''), meta.get('ld') or [])


# ---------- ngữ pháp ----------
def ex_html(w):
    ko = esc(w['ex']).replace('__', '\x00')
    parts = ko.split('\x00')
    ko = ''.join(p if i % 2 == 0 else f'<u>{p}</u>' for i, p in enumerate(parts))
    vi = re.sub(r'\[(.*?)\]', r'<b>\1</b>', esc(w['v']))
    if not w['ex']:
        return ''
    return f'<div class="ex"><span class="ko" lang="ko">{ko}</span>{f"<span class=vi>{vi}</span>" if vi else ""}</div>'


LBL = {'T': 'Thay thế được cho nhau', 'C': 'Thay được có điều kiện', 'L': 'Mỗi mẫu một nghĩa – không thay cho nhau'}
KIND = {'12': ('cau-1-2', 'Ngữ pháp TOPIK II câu 1–2', 'câu 1–2', 'điền ngữ pháp vào chỗ trống'),
        '34': ('cau-3-4', 'Ngữ pháp tương đồng TOPIK II câu 3–4', 'câu 3–4', 'chọn ngữ pháp đồng nghĩa với phần gạch chân')}


def grp_name(g):
    return re.sub(r'^Nhóm \d+ · ', '', g['vi'])


def grp_block(g, h='h2', link=None):
    pats = ''.join(f'''<div class="pat"><h3 lang="ko">{esc(w["p"])}</h3><p class="m">{esc(w["m"])}</p>{ex_html(w)}</div>''' for w in g['w'])
    note = ''
    if g.get('gn'):
        k, t = g['gn']
        note = f'<div class="box info"><span class="lbl {k}">{LBL[k]}</span><p>{esc(t)}</p></div>'
    title = f'<a href="{link}">{esc(grp_name(g))}</a>' if link else esc(grp_name(g))
    if not h:
        return note + pats
    return f'<{h} id="{slug(grp_name(g))}">{title} <span class="ko" style="color:var(--muted);font-weight:400">{esc(g["ko"])}</span></{h}>{note}{pats}'


def build_ngu_phap():
    data = json.load(open(os.path.join(ROOT, 'data/ngu-phap.json')))
    hub_cards = []
    for k, (sl, name, cau, dang) in KIND.items():
        groups = data[k]
        base = f'/ngu-phap-topik/{sl}/'
        npat = sum(len(g['w']) for g in groups)
        # trang từng nhóm
        for i, g in enumerate(groups):
            gp = base + slug(grp_name(g)) + '/'
            title = f'{grp_name(g)}: {" · ".join(w["p"] for w in g["w"][:4])} – {name}'
            desc = f'{len(g["w"])} mẫu ngữ pháp nhóm “{grp_name(g)}” hay ra ở TOPIK II {cau}: nghĩa tiếng Việt, câu ví dụ có dịch, mẫu nào thay được cho nhau.'
            nav_pn = ''
            if i > 0:
                nav_pn += f'<a class="btn" href="{base + slug(grp_name(groups[i-1])) + "/"}">‹ {esc(grp_name(groups[i-1]))}</a>'
            if i < len(groups) - 1:
                nav_pn += f'<a class="btn" href="{base + slug(grp_name(groups[i+1])) + "/"}">{esc(grp_name(groups[i+1]))} ›</a>'
            inner = (f'<p>Đây là nhóm <b>{esc(grp_name(g))}</b> trong bảng {npat} mẫu ngữ pháp TOPIK II {cau} ({dang}). '
                     f'Mỗi mẫu có nghĩa tiếng Việt và một câu ví dụ, chữ tô vàng là phần ngữ pháp.</p>'
                     + grp_block(g, None) + f'<div class="btns" style="justify-content:space-between;margin:24px 0">{nav_pn}</div>'
                     + f'<p><a href="{base}">← Xem cả bảng {npat} mẫu {cau}</a></p>')
            article(gp, title, desc, inner,
                    [('Trang chủ', '/'), ('Ngữ pháp TOPIK', '/ngu-phap-topik/'), (name, base), (grp_name(g), gp)], 'np',
                    h1=f'{esc(grp_name(g))} <span class="ko" style="font-weight:600;color:var(--muted);font-size:.7em">{esc(g["ko"])}</span>')
        # trang tổng của dạng
        lst = ''.join(f'<li><a href="#{slug(grp_name(g))}">{esc(grp_name(g))}</a> <span style="color:var(--muted)">({len(g["w"])} mẫu)</span></li>' for g in groups)
        if k == '12':
            intro = ('<p>Câu 1–2 của đề Đọc TOPIK II cho một câu có chỗ trống ( ), em chọn ngữ pháp đúng trong 4 lựa chọn. '
                     'Mỗi câu 2 điểm, chỉ nên mất khoảng 30 giây. Ngữ pháp hay ra xoay quanh nối câu (thời gian, mục đích, điều kiện, nhượng bộ, lý do) '
                     'và đuôi câu (phỏng đoán, kinh nghiệm, trạng thái).</p>'
                     '<div class="box tip"><p><b>Cách làm nhanh:</b> đọc vế sau trước (thì, kiểu câu, có phủ định không), gọi tên quan hệ giữa hai vế bằng tiếng Việt '
                     '(“để”, “nếu”, “dù”, “vì”…), rồi mới nhìn 4 lựa chọn. Bảng dưới xếp theo đúng các quan hệ đó.</p></div>')
        else:
            intro = ('<p>Câu 3–4 của đề Đọc TOPIK II gạch chân một ngữ pháp, em chọn lựa chọn <b>có nghĩa giống nhất</b>. '
                     'Đề thật hay ra các cặp như <span class="mau">-고자 = -기 위해</span>, <span class="mau">-는 바람에 = -는 탓에</span>, '
                     '<span class="mau">-아/어 봤자 = -아/어도 소용없다</span>. Học theo nhóm đồng nghĩa dưới đây thì gặp mẫu nào cũng nhận ra “anh em” của nó.</p>'
                     '<div class="box tip"><p><b>Mẹo:</b> mỗi nhóm có nhãn cho biết các mẫu <b>thay được cho nhau</b> hay chỉ thay được trong một số trường hợp. '
                     'Đáp án đúng của câu 3–4 luôn nằm trong cùng một nhóm với phần gạch chân.</p></div>')
        pdf = f'/tai-lieu/ngu-phap-topik-{sl}-nari.pdf'
        intro += (f'<div class="box"><p>📄 <b>Bản PDF để in:</b> cả bảng {npat} mẫu kèm lưu ý và câu làm thử, khổ A4. '
                  f'<a href="{pdf}" download>Tải PDF miễn phí</a> · <a href="/tai-lieu/">Xem các tài liệu khác</a></p></div>')
        inner = (intro + f'<div class="toc"><b>{len(groups)} nhóm · {npat} mẫu</b><ol>{lst}</ol></div>'
                 + ''.join(grp_block(g, 'h2', base + slug(grp_name(g)) + '/') for g in groups))
        desc = f'Bảng {npat} mẫu ngữ pháp TOPIK II {cau} chia {len(groups)} nhóm, có nghĩa tiếng Việt, câu ví dụ có dịch và mẫu nào thay được cho nhau. Miễn phí.'
        article(base, f'{name}: {npat} mẫu theo nhóm (có ví dụ, dịch)', desc, inner,
                [('Trang chủ', '/'), ('Ngữ pháp TOPIK', '/ngu-phap-topik/'), (name, base)], 'np',
                lead=f'{npat} mẫu chia {len(groups)} nhóm theo chức năng, rút từ đề thật và đề luyện TOPIK II.', h1=esc(name))
        hub_cards.append(f'<a class="card" href="{base}"><div class="ic">📘</div><h3>{name}</h3><p>{npat} mẫu · {len(groups)} nhóm · nghĩa tiếng Việt + ví dụ có dịch</p><span class="more">Xem bảng ›</span></a>')
    inner = ('<p>Ngữ pháp chiếm 4 câu đầu đề Đọc (8 điểm) nhưng cũng là nền để đọc hiểu cả bài và viết câu 51–54. '
             'Hai bảng dưới đây gom các mẫu hay ra theo đúng dạng câu hỏi của đề.</p>'
             f'<div class="grid">{"".join(hub_cards)}</div>')
    article('/ngu-phap-topik/', 'Ngữ pháp TOPIK II theo dạng câu', 'Ngữ pháp TOPIK II câu 1–2 và câu 3–4 (tương đồng) xếp theo nhóm, có nghĩa tiếng Việt và câu ví dụ có dịch.',
            inner, [('Trang chủ', '/'), ('Ngữ pháp TOPIK', '/ngu-phap-topik/')], 'np')


# ---------- lịch thi (data/lich-thi.json do tools/lich_thi.py lấy từ topik.go.kr) ----------
THU = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
LT_CSS = '''<style>.lt-ke{background:var(--soft);border:1px solid var(--line);border-left:5px solid var(--pur);border-radius:12px;padding:12px 16px;margin:0 0 18px;font-size:16.5px}
.lt-t{display:inline-block;border-radius:6px;padding:1px 8px;font-size:13px;font-weight:700;white-space:nowrap}
.lt-t.mo{background:#e5f6ec;color:#16723d}.lt-t.sap{background:#fff1c9;color:#5a4405}.lt-t.qua,.lt-t.dong{background:#eee;color:#666}
tr.qua td{opacity:.6}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}</style>'''
# Trạng thái tính lại trên máy người xem (trang chỉ build khi lịch đổi)
LT_JS = '''<script>(function(){var h=new Date().toISOString().slice(0,10);document.querySelectorAll('tr[data-thi]').forEach(function(r){var t=r.dataset,s=r.querySelector('.lt-t');if(!s)return;
var c,x;if(t.thi<h){c='qua';x='Đã thi';r.classList.add('qua')}else if(t.tu<=h&&h<=t.den){c='mo';x='Đang mở đăng ký'}else if(h<t.tu){c='sap';x='Sắp mở đăng ký'}else{c='dong';x='Đã đóng đăng ký'}s.className='lt-t '+c;s.textContent=x})})();</script>'''


def ngay_vn(s, thu=True):
    if not s:
        return '—'
    d = datetime.date.fromisoformat(s)
    return (f'{THU[d.weekday()]}, ' if thu else '') + d.strftime('%d/%m/%Y')

TM_CSS = '''<style>.tm{border:2px solid #d9412b;border-radius:14px;overflow:hidden;margin:0 0 20px;background:var(--bg,#fff)}
.tm-h{background:#d9412b;color:#fff;font-weight:800;padding:8px 14px;font-size:15px;letter-spacing:.3px;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.tm-h a{color:#fff}.tm ul{list-style:none;margin:0;padding:0}.tm li{padding:10px 14px;border-top:1px solid var(--line,#eee);font-size:15.5px;line-height:1.5}.tm li:first-child{border-top:0}
.tm-b{display:inline-block;border-radius:6px;padding:0 7px;font-size:12.5px;font-weight:800;margin-right:6px;white-space:nowrap}
.tm-b.mo{background:#d9412b;color:#fff}.tm-b.sap{background:#fff1c9;color:#5a4405}.tm-b.moi{background:#1f9d55;color:#fff}
.tm-c{color:#d9412b;font-weight:700;white-space:nowrap}.tm-n{color:var(--muted,#666);font-size:14px}.tm-x{padding:10px 14px;color:var(--muted,#666)}
.tm.gon{margin:14px auto 0;max-width:1100px}.tm.gon li{font-size:15px}</style>'''
TM_JS = '''<script>(function(){var h=new Date();h.setHours(0,0,0,0);var H=h.toISOString?new Date(h.getTime()-h.getTimezoneOffset()*6e4).toISOString().slice(0,10):'';
function n(a,b){return Math.round((new Date(b)-new Date(a))/864e5)}
document.querySelectorAll('.tm').forEach(function(t){var con=0;t.querySelectorAll('li[data-den]').forEach(function(l){var d=l.dataset,b=l.querySelector('.tm-b'),c=l.querySelector('.tm-c');
if(d.den<H){l.style.display='none';return}con++;
if(d.tu<=H){b.className='tm-b mo';b.textContent='ĐANG MỞ ĐĂNG KÝ';c.textContent=(n(H,d.den)?'còn '+(n(H,d.den)+1)+' ngày':'hôm nay là ngày cuối')}
else{b.className='tm-b sap';b.textContent='SẮP MỞ ĐĂNG KÝ';c.textContent='còn '+n(H,d.tu)+' ngày nữa mở'}
var m=l.querySelector('.tm-b.moi');if(m&&d.them&&n(d.them,H)>14)m.remove()});
var x=t.querySelector('.tm-x');if(x)x.style.display=con?'none':''})})();</script>'''


def tin_moi(gon=False):
    """Ô “Tin mới”: các kỳ đang / sắp mở đăng ký (Việt Nam trước, Hàn Quốc sau). Trạng thái + đếm ngày tính lại bằng JS."""
    f, fv = os.path.join(ROOT, 'data', 'lich-thi.json'), os.path.join(ROOT, 'data', 'lich-thi-vn.json')
    if not os.path.exists(f):
        return ''
    kr = json.load(open(f, encoding='utf-8'))['ky']
    vn = json.load(open(fv, encoding='utf-8'))['ky'] if os.path.exists(fv) else []
    hom = datetime.date.today().isoformat()
    TEN = {'PBT': 'TOPIK giấy kỳ', 'IBT': 'TOPIK IBT kỳ', 'NOI': 'TOPIK Nói kỳ'}
    vn_co = {(x['loai'], x['ky']) for x in vn}
    it = []
    for noi, l in (('vn', vn), ('kr', kr)):
        for x in l:
            if not x.get('dk_den') or x['dk_den'] < hom or (gon and noi == 'kr' and x['loai'] == 'NOI'):
                continue
            moi = x.get('them') and (datetime.date.fromisoformat(hom) - datetime.date.fromisoformat(x['them'])).days <= 14
            dang = x['dk_tu'] <= hom
            c = (f'còn {(datetime.date.fromisoformat(x["dk_den"]) - datetime.date.fromisoformat(hom)).days + 1} ngày' if dang
                 else f'còn {(datetime.date.fromisoformat(x["dk_tu"]) - datetime.date.fromisoformat(hom)).days} ngày nữa mở')
            noi_t = '🇻🇳 Tại Việt Nam (IIG)' if noi == 'vn' else '🇰🇷 Tại Hàn Quốc'
            ghi = ''
            if noi == 'kr' and x['loai'] != 'NOI' and (x['loai'], x['ky']) not in vn_co:
                ghi = ' <span class="tm-n">· IIG Việt Nam chưa công bố lịch đăng ký kỳ này</span>'
            link = f' · <a href="{x["link"]}" rel="nofollow noopener">thông báo IIG</a>' if noi == 'vn' and x.get('link') else ''
            it.append((x['dk_tu'], noi,
                f'<li data-tu="{x["dk_tu"]}" data-den="{x["dk_den"]}" data-them="{x.get("them") or ""}">'
                f'{"<span class=\"tm-b moi\">MỚI</span>" if moi else ""}<span class="tm-b {"mo" if dang else "sap"}">{"ĐANG MỞ ĐĂNG KÝ" if dang else "SẮP MỞ ĐĂNG KÝ"}</span>'
                f'<span class="tm-c">{c}</span><br><b>{TEN[x["loai"]]} {x["ky"]}</b> · {noi_t}: đăng ký <b>{ngay_vn(x["dk_tu"], False)} → {ngay_vn(x["dk_den"], False)}</b>'
                f' · thi {ngay_vn(x["thi"])}{link}{ghi}</li>'))
    it.sort(key=lambda t: (t[0], t[1] != 'vn'))
    if gon:
        it = it[:3]
    xem = '<a href="/lich-thi-topik/">Xem cả lịch ›</a>' if gon else '<span>Cập nhật tự động</span>'
    return (TM_CSS + f'<div class="tm{" gon" if gon else ""}"><div class="tm-h"><span>📢 TIN MỚI · LỊCH ĐĂNG KÝ THI TOPIK</span>{xem}</div><ul>'
            + ''.join(t[2] for t in it) + '</ul><div class="tm-x"' + (' style="display:none"' if it else '')
            + '>Hiện chưa có kỳ nào đang hoặc sắp mở đăng ký. Có lịch mới, ô này tự cập nhật.</div></div>' + TM_JS)



def build_lich_thi():
    f = os.path.join(ROOT, 'data', 'lich-thi.json')
    if not os.path.exists(f):
        return
    j = json.load(open(f, encoding='utf-8'))
    ds = [x for x in j['ky'] if x.get('thi')]
    hom = datetime.date.today().isoformat()
    nam = sorted({x['thi'][:4] for x in ds})
    nam_s = f'{nam[0]}–{nam[-1]}' if len(nam) > 1 else nam[0]
    cn = datetime.date.fromisoformat(j['cap_nhat']).strftime('%d/%m/%Y')
    fv = os.path.join(ROOT, 'data', 'lich-thi-vn.json')
    vn = json.load(open(fv, encoding='utf-8')) if os.path.exists(fv) else None

    def tt(x):
        if x['thi'] < hom:
            c, t = 'qua', 'Đã thi'
        elif x['dk_tu'] <= hom <= x['dk_den']:
            c, t = 'mo', 'Đang mở đăng ký'
        elif hom < x['dk_tu']:
            c, t = 'sap', 'Sắp mở đăng ký'
        else:
            c, t = 'dong', 'Đã đóng đăng ký'
        return f'<span class="lt-t {c}">{t}</span>'

    def bang(loai, ten, ds=ds, dk='Đăng ký (tại Hàn Quốc)'):
        l = sorted([x for x in ds if x['loai'] == loai], key=lambda x: x['thi'])
        if not l:
            return ''
        rows = ''.join(
            f'<tr data-tu="{x["dk_tu"]}" data-den="{x["dk_den"]}" data-thi="{x["thi"]}"{" class=qua" if x["thi"] < hom else ""}>'
            f'<td class="n">Kỳ {x["ky"]}</td><td><b>{ngay_vn(x["thi"])}</b></td>'
            f'<td>{ngay_vn(x["dk_tu"], False)} → {ngay_vn(x["dk_den"], False)}</td>'
            f'<td>{ngay_vn(x["diem"], False)}{" · " + x["diem_gio"] if x.get("diem_gio") else ""}</td><td>{tt(x)}</td></tr>' for x in l)
        return (f'<div class="tw"><table><caption class="sr">{esc(ten)}</caption><thead><tr><th>Kỳ</th><th>Ngày thi</th>'
                f'<th>{dk}</th><th>Công bố điểm</th><th>Trạng thái</th></tr></thead><tbody>{rows}</tbody></table></div>')

    vn_h = ''
    if vn:
        vcn = datetime.date.fromisoformat(vn['cap_nhat']).strftime('%d/%m/%Y')
        gio = ''.join(f'<li><b>{"TOPIK giấy" if k == "PBT" else "TOPIK IBT"}:</b> ' + ' · '.join(esc(x) for x in v) + '</li>'
                      for k, v in vn['gio_thi'].items())
        vnam = sorted({x['thi'][:4] for x in vn['ky']})
        vn_h = (f'<h2>Lịch thi TOPIK tại Việt Nam {vnam[0]}' + (f'–{vnam[-1]}' if len(vnam) > 1 else '') + '</h2>'
                f'<p>Ở Việt Nam, đơn vị tổ chức thi TOPIK là <b>{esc(vn["don_vi"])}</b>. Bảng dưới là các kỳ IIG đã công bố '
                f'(cập nhật {vcn}), ngày đăng ký là ngày nhận hồ sơ tại Việt Nam.</p>'
                + bang('PBT', 'Lịch thi TOPIK giấy tại Việt Nam', vn['ky'], 'Đăng ký tại Việt Nam').replace('<th>Kỳ</th>', '<th>TOPIK giấy</th>')
                + bang('IBT', 'Lịch thi TOPIK IBT tại Việt Nam', vn['ky'], 'Đăng ký tại Việt Nam').replace('<th>Kỳ</th>', '<th>TOPIK IBT</th>')
                + f'<h3>Giờ thi tại Việt Nam</h3><ul>{gio}</ul>'
                f'<p style="font-size:14px;color:var(--muted)">Nguồn: <a href="{vn["nguon"]}" rel="nofollow noopener">lịch thi tiếng Hàn của IIG Việt Nam</a>.</p>')
    dem = {k: len([x for x in ds if x['loai'] == k and x['thi'][:4] == nam[0]]) for k in ('PBT', 'IBT', 'NOI')}

    faq = [
        (f'Năm {nam[0]} có mấy kỳ thi TOPIK?',
         f'Theo lịch của topik.go.kr, năm {nam[0]} có {dem["PBT"]} kỳ TOPIK thi giấy (PBT), {dem["IBT"]} kỳ TOPIK trên máy tính (IBT) '
         f'và {dem["NOI"]} kỳ thi Nói chính thức. Ở nước ngoài không phải kỳ nào cũng có điểm thi, nên em xem thông báo của nơi thi gần mình.'),
        ('Ngày đăng ký thi TOPIK ở Việt Nam có giống ở Hàn Quốc không?',
         'Không. Ngày thi ở Việt Nam trùng với Hàn Quốc, nhưng ngày đăng ký do IIG Việt Nam công bố riêng, thường sớm hơn ở Hàn '
         '(năm 2026 có kỳ sớm hơn gần 4 tuần) và có giới hạn chỗ. Em xem bảng “Lịch thi TOPIK tại Việt Nam” ở đầu trang.'),
        ('Mấy giờ thì có điểm TOPIK?',
         'Điểm công bố trên topik.go.kr (mục 성적확인) lúc 15:00 giờ Hàn Quốc, tức 13:00 giờ Việt Nam, vào ngày công bố điểm ghi trong bảng.'),
        ('Kết quả TOPIK có giá trị bao lâu?', 'Kết quả TOPIK có giá trị 2 năm kể từ ngày công bố điểm.'),
        ('TOPIK IBT khác TOPIK giấy thế nào?',
         'TOPIK IBT làm bài trên máy tính tại điểm thi, có lịch riêng và thường có điểm sớm hơn TOPIK giấy. '
         'Cả hai đều thi Nghe, Viết, Đọc nhưng cách làm bài và số câu có khác, em xem kỹ hướng dẫn của kỳ mình đăng ký.'),
    ]
    faq_h = ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in faq)
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}

    inner = (LT_CSS + vn_h
             + f'<h2>Lịch thi TOPIK giấy (PBT) {nam_s} tại Hàn Quốc</h2>'
             + '<p>TOPIK giấy là kỳ thi phổ biến nhất, thi cả TOPIK I và TOPIK II trong cùng ngày. Giờ công bố điểm là giờ Hàn Quốc.</p>'
             + bang('PBT', 'Lịch thi TOPIK giấy')
             + f'<h2>Lịch thi TOPIK IBT (trên máy tính) {nam_s} tại Hàn Quốc</h2>' + bang('IBT', 'Lịch thi TOPIK IBT')
             + f'<h2>Lịch thi TOPIK Nói {nam_s}</h2>' + bang('NOI', 'Lịch thi TOPIK Nói')
             + '''<h2>Đăng ký thi TOPIK ở Việt Nam cần lưu ý gì</h2>
<ul><li>Đăng ký ở Việt Nam theo lịch của <b>IIG Việt Nam</b>, thường <b>sớm hơn</b> ở Hàn Quốc và hết chỗ nhanh. Ngày đăng ký trong hai bảng “tại Hàn Quốc” chỉ để tham khảo.</li>
<li>Không phải kỳ nào cũng tổ chức ở Việt Nam (năm 2026, IIG không tổ chức kỳ 104 và IBT 11). Em chọn kỳ thi trong bảng Việt Nam.</li>
<li>Ngày thi ở châu Mỹ có thể sớm hơn một ngày vì lệch múi giờ; ở châu Á (gồm Việt Nam) thi cùng ngày với Hàn Quốc.</li>
<li>Điểm công bố lúc 15:00 giờ Hàn Quốc (13:00 giờ Việt Nam) trên topik.go.kr.</li></ul>
<p>Đã chọn được kỳ thi? Em lên kế hoạch ôn theo <a href="/de-thi-topik/cau-truc-de-topik-2/">cấu trúc đề TOPIK II</a>, ôn ngữ pháp
<a href="/ngu-phap-topik/cau-1-2/">câu 1–2</a>, <a href="/ngu-phap-topik/cau-3-4/">câu 3–4</a> và cách viết <a href="/viet-topik/cau-51/">câu 51</a>.</p>'''
             + '<h2>Câu hỏi thường gặp về lịch thi TOPIK</h2>' + faq_h
             + f'''<p style="font-size:14px;color:var(--muted)">Nguồn: bảng lịch thi chính thức trên <a href="https://www.topik.go.kr/TWGUID/TWGUID0020.do" rel="nofollow noopener">topik.go.kr</a>
(국립국제교육원). Trang này tự cập nhật theo nguồn, lần lấy gần nhất {cn}. Trước khi nộp hồ sơ, em kiểm tra lại thông báo của nơi thi.</p>''' + LT_JS)

    title = f'Lịch thi TOPIK {nam_s} tại Việt Nam: ngày thi, đăng ký, có điểm'
    desc = (f'Lịch thi TOPIK {nam_s} tại Việt Nam (IIG) và Hàn Quốc: TOPIK giấy, TOPIK IBT, TOPIK Nói. '
            f'Ngày thi, thời gian đăng ký, giờ thi, ngày công bố điểm.')
    path = '/lich-thi-topik/'
    inner = ids_h2(inner)
    cr, cld = crumbs([('Trang chủ', '/'), ('Lịch thi TOPIK', path)])
    body = f'''<div class="wrap narrow"><article>{cr}
<h1>Lịch thi TOPIK {nam_s}</h1><p class="lead">Ngày thi, thời gian đăng ký, giờ thi và ngày công bố điểm của các kỳ TOPIK tại Việt Nam (theo IIG Việt Nam) và tại Hàn Quốc (theo topik.go.kr).</p>
{tin_moi()}
<div class="meta"><span>✍️ Cô Ngân · Nari TOPIK</span><span>Cập nhật {cn}</span></div>
{toc(inner)}{inner}{UPSELL}</article></div>'''
    ald = article_ld(path, title, desc)
    ald['dateModified'] = j['cap_nhat']  # thay chỗ NGAY
    write(path, layout(path, title, desc, body, 'lt', [ald, cld, faq_ld], 'article'), j['cap_nhat'])


# Khung chọn giao diện điện thoại / máy tính (cô 25/12): chèn vào MỌI trang, kể cả trang chép từ kho khác. Chi tiết: assets/may-tinh.js
MAY_TINH_V1 = ('<script>try{if(/[?&]may-tinh=/.test(location.search)||localStorage.getItem("nari-may-tinh"))'
            'document.write(\'<script src="/assets/may-tinh.js"><\\/script>\')}catch(e){}</script>')
# Đang xem bản máy tính → tải ngay để đặt khung trước khi vẽ; điện thoại khác → tải sau (khung chọn, dòng đổi cuối trang); máy tính → không tải
MAY_TINH = ('<script>try{(function(u){if(/[?&]may-tinh=1/.test(location.search)||(!/[?&]may-tinh=/.test(location.search)&&localStorage.getItem("nari-may-tinh")=="1"))'
            'document.write(\'<script src="\'+u+\'"><\\/script>\');else if(Math.min(screen.width,screen.height)<600){var s=document.createElement("script");s.src=u;'
            'document.head.appendChild(s)}})("/assets/may-tinh.js?v=2")}catch(e){}</script>')
# Đếm lượt truy cập (cô 27/12): cũng chèn vào mọi trang. Đổi đoạn này thì giữ bản cũ để gỡ như MAY_TINH_V1
LUOT_XEM = '<script defer src="/assets/luot-xem.js?v=1"></script>'


def chen_may_tinh():
    n = 0
    for d, subs, files in os.walk(ROOT):
        subs[:] = [x for x in subs if not x.startswith('.') and x not in ('tools', 'data', 'noi-dung', 'node_modules')]
        for f in files:
            if not f.endswith('.html'):
                continue
            q = os.path.join(d, f)
            t = open(q, encoding='utf-8', newline='').read().replace(MAY_TINH_V1, '')
            them = ''.join(x for x in (MAY_TINH, LUOT_XEM) if x not in t)
            if not them or 'http-equiv="refresh"' in t:
                continue
            m = re.search(r'<meta[^>]*name=["\']?viewport[^>]*>', t, re.I)
            if m:
                open(q, 'w', encoding='utf-8', newline='').write(t[:m.end()] + them + t[m.end():])
                n += 1
    return n


# Trang tĩnh không do build sinh (vd. chép từ kho nari-giaoan bằng tools/han_han/chep_naritopik.sh):
# tự quét mọi index.html còn lại, bỏ trang noindex / trang chuyển hướng / 404 — thêm thư mục mới là tự vào sitemap.
def static_pages():
    done = {p for p, _ in PAGES}
    out = []
    for d, subs, files in os.walk(ROOT):
        subs[:] = sorted(x for x in subs if not x.startswith('.') and x not in ('tools', 'data', 'assets', 'noi-dung'))
        if 'index.html' not in files:
            continue
        path = '/' + os.path.relpath(d, ROOT).replace(os.sep, '/').strip('./') + '/'
        path = '/' if path == '//' else path
        t = open(os.path.join(d, 'index.html'), encoding='utf-8', errors='ignore').read(20000).lower()
        if path in done or 'noindex' in t or 'http-equiv="refresh"' in t:
            continue
        out.append(path)
    return out


def build_sitemap():
    """lastmod = ngày nội dung trang đổi lần cuối (so mã băm), không phải ngày build — Google chỉ tin lastmod khi nó đúng."""
    for p in static_pages():
        PAGES.append((p, None))
    old = OLD
    new, rows = {}, []
    for p, m in sorted(set(PAGES)):
        f = os.path.join(ROOT, p.strip('/'), 'index.html') if p != '/' else os.path.join(ROOT, 'index.html')
        raw = open(f, 'rb').read().replace(MAY_TINH.encode(), b'').replace(MAY_TINH_V1.encode(), b'').replace(LUOT_XEM.encode(), b'')  # công tắc máy tính không tính là đổi nội dung
        txt = raw.decode('utf-8', 'replace')
        h = HASH.get(p) or sha_nd(txt)
        d = m or (old[p][1] if p in old and old[p][0] in {h, sha(raw)} | ma_cu(txt) else TODAY)
        new[p] = [h, d]
        rows.append(f'<url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod></url>')
    json.dump(new, open(LASTMOD, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{"".join(rows)}</urlset>\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')


if __name__ == '__main__':
    import han_han_bai
    han_han_bai.main()  # bài /tu-vung-han-han-topik/ sinh từ han-han/data.js
    build_noi_dung()
    build_ngu_phap()
    import ngu_phap_seoul
    ngu_phap_seoul.build(sys.modules['__main__'])  # /ngu-phap-tieng-han/
    build_lich_thi()
    chen_may_tinh()
    build_sitemap()
    print(len(PAGES), 'trang')
