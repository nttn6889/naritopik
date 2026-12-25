// Luyện TOPIK (cô 5/12) — menu trái cố định 4 phần: Luyện đề · Thi thử · Từ vựng · Hán Hàn.
// #<phần> = trang chủ phần đó (giới thiệu | học thử) · #<phần>/<bài> = trang làm bài · #<kỳ>-<nghe|doc>-<câu> = câu Luyện đề (link cũ vẫn chạy).
// Dữ liệu: data/ (tools/luyen_de_web.py) · thi-thu/ tu-vung/ han-han/ (tools/luyen_web_them.py) — cả hai script ở kho nari-giaoan.
let A = null;
try { A = await import("/hoc/app.js?v=7"); } catch (e) {}
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const $ = (i) => document.getElementById(i);
const login = (n) => A ? A.login(n) : (location.href = "/hoc/?login=1");
const N = "①②③④", FREE = 3, UPG = "/nang-cap/";
const md = (s) => esc(s || "").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
const blank = (s) => esc(s || "").replace(/\(\s{2,}\)/g, '<span class="blank">(&nbsp;&nbsp;&nbsp;&nbsp;)</span>').replace(/__(.+?)__/g, "<u>$1</u>").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
const say = (s) => `<button type="button" class="say" data-say="${esc(s)}" aria-label="Nghe phát âm">🔊</button>`;
const nb = (i) => `<i class="nb">${i + 1}</i>`;
const tranh = (o) => o.every((x) => /^(Tranh|Biểu đồ|Hình) ?[①-④]?$/.test(x));
const shuf = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const KEY = { "luyen-de": "nari-ld", "thi-thu": "nari-tt", "tu-vung": "nari-tv", "han-han": "nari-hh" };
const P = (s) => JSON.parse(localStorage.getItem(KEY[s]) || "{}");
const save = (s, id, v) => { const o = P(s); o[id] = v; localStorage.setItem(KEY[s], JSON.stringify(o)); };
const SEC = { "luyen-de": "Luyện đề", "thi-thu": "Thi thử", "tu-vung": "Từ vựng", "han-han": "Hán Hàn" };
const SRC = { "luyen-de": "data/index.json", "thi-thu": "thi-thu/index.json", "tu-vung": "tu-vung/index.json", "han-han": "han-han/index.json" };
const IDX = {};
const idx = async (s) => IDX[s] || (IDX[s] = await (await fetch("/luyen-de/" + SRC[s])).json());
const getj = async (p) => (await fetch("/luyen-de/" + p)).json();
let USER = null, PROFILE = null, ACCESS = {}, R = { s: "luyen-de", id: null }, KY = 0, TIMER = null;
const vip = () => "vip" in ACCESS || !!PROFILE?.is_admin;

// chiều cao đầu trang → menu trái dính ngay dưới
const setH = () => $("ld").style.setProperty("--hh", (document.querySelector("header.top")?.offsetHeight || 100) + "px");
setH(); addEventListener("resize", setH);

// ---------- từng phần: tên bài, miễn phí, link ----------
const ldTen = (x) => "Câu " + x.cau[0] + (x.cau.length > 1 ? "–" + x.cau[x.cau.length - 1] : "");
const ldDang = (x) => x.mota.replace(/\s*\(câu [^)]*\)\s*$/, "");
const PH = { nghe: "Nghe 듣기", doc: "Đọc 읽기" };
const ttTen = (x) => `Kỳ ${x.ky} · ${x.phan === "nghe" ? "Nghe" : "Đọc"}`;
const tvTen = (x) => `Tầng ${x.tang} · Nhóm ${x.so}`;
const hhTen = (x) => `${x.ch} ${x.am} · ${x.hv}`;
function free(s, x) {
  const L = IDX[s] || [];
  if (s === "luyen-de") return L.filter((y) => y.ky === x.ky && y.phan === x.phan).indexOf(x) < FREE;
  if (s === "thi-thu") return x.ky === L[0].ky;
  return L.indexOf(x) < FREE;
}
const open = (s, x) => free(s, x) || vip();
const href = (s, x) => s === "luyen-de" ? "#" + x.id : `#${s}/${x.id}`;
const ten = (s, x) => ({ "luyen-de": ldTen, "thi-thu": ttTen, "tu-vung": tvTen, "han-han": hhTen }[s])(x);
const tag = (s, x) => free(s, x) ? '<span class="fr">Miễn phí</span>' : open(s, x) ? "" : '<span class="lk">🔒</span>';
function st(s, x) {
  const d = P(s)[x.id];
  if (s === "thi-thu") return d ? `<span class="st ok" title="Điểm lần gần nhất">✓</span>` : '<span class="st"></span>';
  return `<span class="st ${d ? (d.ok ? "ok" : "sai") : ""}">${d ? (d.ok ? "✓" : "!") : ""}</span>`;
}
const item = (s, x, label) => `<a class="it${R.s === s && R.id === x.id ? " on" : ""}" href="${href(s, x)}">${st(s, x)}${label}${tag(s, x)}</a>`;

// ---------- menu trái ----------
async function drawSub() {
  document.querySelectorAll(".ld .sec").forEach((a) => a.classList.toggle("on", a.dataset.s === R.s));
  document.querySelectorAll(".ld .sub").forEach((d) => { d.hidden = d.id !== "sub-" + R.s; });
  const s = R.s, L = await idx(s), box = $("sub-" + s);
  let h = `<a class="home${R.id ? "" : " on"}" href="#${s}">⌂ Giới thiệu ${SEC[s]}</a>`;
  if (s === "luyen-de") {
    const kys = [...new Set(L.map((x) => x.ky))];
    if (!KY) KY = kys[0];
    h += `<div class="kys">${kys.map((k) => `<button type="button" data-k="${k}" class="${k === KY ? "on" : ""}">Kỳ ${k}</button>`).join("")}</div>`;
    const cur = L.find((x) => x.id === R.id);
    for (const p of ["nghe", "doc"]) {
      const xs = L.filter((x) => x.ky === KY && x.phan === p);
      if (!xs.length) continue;
      const D = P(s), xong = xs.filter((x) => D[x.id]).length;
      h += `<details ${!cur || cur.phan === p ? "open" : ""}><summary>${p === "nghe" ? "Nghe" : "Đọc"} <span class="kr">${p === "nghe" ? "듣기" : "읽기"}</span><span class="dem">${xong}/${xs.length}</span></summary>`;
      let g = "";
      for (const x of xs) {
        const dg = ldDang(x), r = x.mota.match(/\(câu ([^)]*)\)/);
        if (dg !== g) { g = dg; h += `<div class="dg">${r ? "Câu " + esc(r[1]) + " · " : ""}${esc(dg)}</div>`; }
        h += item(s, x, ldTen(x));
      }
      h += "</details>";
    }
  } else if (s === "thi-thu") {
    for (const k of [...new Set(L.map((x) => x.ky))]) {
      h += `<div class="dg">TOPIK II 제${k}회</div>`;
      for (const x of L.filter((y) => y.ky === k)) { const d = P(s)[x.id]; h += item(s, x, `${x.phan === "nghe" ? "Nghe" : "Đọc"} · ${x.phut}′${d ? ` <b style="margin-left:auto;color:var(--ok);font-size:13px">${d.d}đ</b>` : ""}`); }
    }
  } else if (s === "tu-vung") {
    const cur = L.find((x) => x.id === R.id);
    for (const t of [1, 2, 3, 4]) {
      const xs = L.filter((x) => x.tang === t), D = P(s);
      h += `<details ${(!cur && t === 1) || cur?.tang === t ? "open" : ""}><summary>Tầng ${t}<span class="dem">${xs.filter((x) => D[x.id]?.ok).length}/${xs.length}</span></summary><div class="dg">${esc(xs[0].mota)}</div>`;
      h += xs.map((x) => item(s, x, `Nhóm ${x.so} · <span class="ko">${esc(x.dau)}</span>`)).join("") + "</details>";
    }
  } else {
    const ci = L.findIndex((x) => x.id === R.id);
    for (let i = 0; i < L.length; i += 10) {
      const xs = L.slice(i, i + 10), D = P(s);
      h += `<details ${(ci < 0 && i === 0) || (ci >= i && ci < i + 10) ? "open" : ""}><summary>Gốc ${i + 1}–${i + xs.length}<span class="dem">${xs.filter((x) => D[x.id]?.ok).length}/${xs.length}</span></summary>`;
      h += xs.map((x) => item(s, x, `<span class="hz">${esc(x.ch)}</span>${esc(x.am)} · ${esc(x.hv)}`)).join("") + "</details>";
    }
  }
  box.innerHTML = h;
}
function drawAcc() {
  let up;
  if (PROFILE?.is_admin) up = `<a class="upg co" href="${UPG}"><b>✓ QUẢN TRỊ</b><small>Mở toàn bộ bài · xem trang gói</small></a>`;
  else if ("vip" in ACCESS) {
    const het = ACCESS.vip, con = het ? Math.max(0, Math.ceil((new Date(het) - Date.now()) / 864e5)) : null;
    up = `<a class="upg co" href="${UPG}"><b>★ NARI LUYỆN · ĐANG HOẠT ĐỘNG</b><small>${het ? "Còn " + con + " ngày · đến " + new Date(het).toLocaleDateString("vi-VN") + " · Gia hạn" : "Không giới hạn"}</small></a>`;
  } else up = `<a class="upg" href="${UPG}"><b>★ Mở gói khóa học</b><small>Học hết Luyện đề, Thi thử, Từ vựng, Hán Hàn. Đang học thử bài miễn phí.</small></a>`;
  if (!USER) {
    $("sbacc").innerHTML = up + `<button class="gg" type="button" id="gg"><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>Đăng nhập Google</button>`;
    $("gg").onclick = () => login(location.href);
    return;
  }
  const name = PROFILE?.full_name || USER.user_metadata?.full_name || USER.email;
  const av = PROFILE?.avatar_url || USER.user_metadata?.avatar_url;
  $("sbacc").innerHTML = up + `<div class="me">${av ? `<img src="${esc(av)}" alt="" referrerpolicy="no-referrer">` : '<span class="av">👤</span>'}<div><b>${esc(name)}</b><small>${esc(USER.email || "")}</small></div><button type="button" id="out">Thoát</button></div>`;
  $("out").onclick = () => A && A.logout();
}

// ---------- điều hướng ----------
function parse() {
  const h = decodeURIComponent(location.hash.slice(1));
  if (!h) return { s: "luyen-de", id: null };
  if (/^\d+-(nghe|doc)-/.test(h)) return { s: "luyen-de", id: h };
  const [s, id] = h.split("/");
  return SEC[s] ? { s, id: id || null } : { s: "luyen-de", id: null };
}
function bar(s, x) {
  const L = IDX[s], i = x ? L.indexOf(x) : -1;
  for (const b of ["truoc", "tiep"]) $(b).hidden = !x;
  $("bot").hidden = !x || s === "thi-thu";
  if (!x) return;
  const prev = L[i - 1], next = L[i + 1];
  for (const b of ["truoc", "truoc2"]) { $(b).disabled = !prev; $(b).dataset.go = prev ? href(s, prev) : ""; }
  for (const b of ["tiep", "tiep2"]) { $(b).disabled = !next; $(b).dataset.go = next ? href(s, next) : ""; $(b).textContent = next ? ten(s, next) + " ›" : "Hết phần này"; }
}
async function route() {
  clearInterval(TIMER); TIMER = null;
  R = parse();
  const s = R.s, L = await idx(s);
  const x = R.id ? L.find((y) => y.id === R.id) : null;
  if (R.id && !x) { R.id = null; }
  if (s === "luyen-de" && x) KY = x.ky;
  $("ld").classList.remove("mo");
  await drawSub();
  bar(s, x);
  const TS = { "luyen-de": () => `Kỳ ${x.ky} · ${PH[x.phan]}`, "thi-thu": () => "TOPIK II 제" + x.ky + "회", "tu-vung": () => "Từ vựng cốt lõi", "han-han": () => "Gốc chữ Hán " + (L.indexOf(x) + 1) + "/" + L.length };
  const TB = { "luyen-de": () => ldTen(x) + " · " + ldDang(x), "thi-thu": () => ttTen(x) + " · " + x.n + " câu · " + x.phut + " phút", "tu-vung": () => tvTen(x) + " · " + x.n + " từ", "han-han": () => `${x.ch} (${x.hv}) · ${x.nghia}` };
  $("tenS").textContent = x ? SEC[s] + " · " + TS[s]() : "Luyện TOPIK";
  $("tenB").textContent = x ? TB[s]() : SEC[s];
  if (!x) return home(s);
  if (!open(s, x)) return lock(s, x);
  $("view").innerHTML = '<p class="note">Đang tải bài…</p>';
  if (s === "luyen-de") await ldGo(x);
  else if (s === "thi-thu") await ttGo(x);
  else await wlGo(s, x);
  scrollTo({ top: 0 });
}
function lock(s, x) {
  $("view").innerHTML = `<div class="vo"><div class="khoa"><div style="font-size:42px">🔒</div><h3>${esc(ten(s, x))} nằm trong gói Nari Luyện</h3>
   <p>${s === "thi-thu" ? "Đề kỳ " + IDX[s][0].ky + " làm miễn phí." : "Mỗi phần mở sẵn " + FREE + " bài đầu để học thử."} Mở gói để học hết ${SEC[s]} và các phần còn lại, bài mới thêm hằng tuần.</p>
   <div class="acts" style="justify-content:center">${USER ? "" : '<button class="nv" type="button" id="lg">Đăng nhập</button>'}<a class="nv go" href="${UPG}">Mở gói khóa học</a></div></div></div>`;
  if ($("lg")) $("lg").onclick = () => login(location.href);
}

// ---------- trang chủ từng phần: giới thiệu | học thử ----------
let TRY = null;
function tryCard(o) {
  TRY = o;
  return `<div class="try"><div class="try-h"><b>${o.label}</b><span>HỌC THỬ</span></div><p class="cr">${o.cr}</p>
   <div class="qq ko">${o.qq}</div><ol class="ops">${o.opts.map((t, i) => `<li><button type="button" class="op" data-ti="${i}">${nb(i)}<span class="tx ko">${esc(t)}</span></button></li>`).join("")}</ol>
   <div id="tgx"></div><div class="ft"><span>${o.foot}</span><a href="${o.more}">${o.moreT} →</a></div>
   <div class="float"><b>${o.fb}</b>${o.fs}</div></div>`;
}
function tryPick(i) {
  const o = TRY; if (!o) return;
  document.querySelectorAll(".try .op").forEach((b, j) => { b.classList.toggle("ok", j === o.a); b.classList.toggle("sai", j === i && i !== o.a); });
  $("tgx").innerHTML = `<div class="gx">${i === o.a ? "<b>✔ Chính xác!</b> " : `<b>✘ Chưa đúng.</b> ${o.why ? md(o.why[i]) + "<br>" : ""}<b>Đáp án ${N[o.a]}.</b> `}${o.why ? md(o.why[o.a]) : ""}${o.dich ? `<br><span class="note">Dịch: ${esc(o.dich)}</span>` : ""}</div>`;
}
const pct = (a, b) => b ? Math.round(a * 100 / b) : 0;
async function home(s) {
  const L = await idx(s), first = L[0], D = P(s);
  let H = {}, cards = "";
  if (s === "luyen-de") {
    H = { eb: "Luyện đề TOPIK II · Đề thật", h1: "Ôn TOPIK II bằng <em>chính câu đề thật.</em>", sl: "Hiểu từng câu – Vững từng cấp.",
      ds: "Làm từng câu đề thi thật, làm xong xem ngay từ vựng, ngữ pháp, tách cụm dịch câu và vì sao từng đáp án đúng hoặc sai. Bấm câu tiếp để học liền mạch.",
      tk: ["Giải thích bằng tiếng Việt", "Học theo câu đề thật", "3 câu đầu mỗi phần miễn phí"],
      try: { label: "NARI TOPIK · CÂU ĐỀ THẬT", cr: "읽기 · ĐỌC HIỂU / NGỮ PHÁP CÂU 1–2 · 제102회", qq: "이 동네로 이사를 (&nbsp;&nbsp;&nbsp;&nbsp;) 일 년이 됐다.",
        opts: ["온 지", "올 때", "오거나", "오다가"], a: 0, dich: "Chuyển đến khu phố này đã được một năm.",
        why: ["**-(으)ㄴ 지 + thời gian + 되다** = “từ khi … đã được …” → chuyển đến đây đã được một năm.", "**-(으)ㄹ 때** = “khi …”, không đi với “đã được một năm”.", "**-거나** = “hoặc”, dùng để liệt kê lựa chọn.", "**-다가** = “đang … thì …”, chuyển sang việc khác giữa chừng."],
        foot: "Từ vựng · Ngữ pháp · Tách cụm · Giải thích", more: href(s, first), moreT: "Học đủ một câu", fb: "Học sâu hơn mỗi ngày", fs: "Không chỉ chọn đáp án mà còn hiểu vì sao." } };
    const g = [];
    for (const x of L) { const k = x.ky + "-" + x.phan; if (!g.find((y) => y.k === k)) g.push({ k, x, xs: L.filter((y) => y.ky === x.ky && y.phan === x.phan) }); }
    cards = `<div class="blk"><h2>Các bộ câu đã soạn</h2><p>Mỗi bộ là các câu của một kỳ thi, xếp theo dạng câu. Câu mới được thêm hằng tuần.</p><div class="cards">` +
      g.map((y) => { const xong = y.xs.filter((x) => D[x.id]).length; return `<a class="card" href="${href(s, y.x)}"><small>TOPIK II 제${y.x.ky}회</small><b>${PH[y.x.phan]}</b><span>${y.xs.length} câu đã soạn · đã làm ${xong}</span><div class="pg2"><i style="width:${pct(xong, y.xs.length)}%"></i></div></a>`; }).join("") + "</div></div>";
    H.steps = [["Học từ trước", "Mở thẻ Từ vựng, Ngữ pháp của câu, che nghĩa để tự kiểm tra."], ["Làm câu đề", "Chọn đáp án ngay trên trang đề gốc, có file nghe cho câu Nghe."], ["Hiểu vì sao", "Xem tách cụm, bản dịch và giải thích từng lựa chọn rồi bấm câu tiếp."]];
  } else if (s === "thi-thu") {
    H = { eb: "Thi thử TOPIK II · Phòng thi online", h1: "Thi thử như <em>ngày thi thật.</em>", sl: "Đồng hồ đếm ngược – Chấm điểm ngay.",
      ds: `Đề TOPIK II chính thức các kỳ ${[...new Set(L.map((x) => x.ky))].join(", ")}: Nghe 50 câu (60 phút, có file nghe) và Đọc 50 câu (70 phút). Tô phiếu trả lời ngay trên trang, nộp bài là biết điểm, xem lại câu sai kèm kịch bản và bản dịch.`,
      tk: ["Đề chính thức", "Có đồng hồ, phiếu tô", `Kỳ ${first.ky} làm miễn phí`],
      try: { label: "PHÒNG THI · 제102회 읽기", cr: "CÂU 2 / 50 · ⏱ 69:41 CÒN LẠI", qq: "가을이 되면서 나뭇잎 색이 점점 붉게 (&nbsp;&nbsp;&nbsp;&nbsp;).",
        opts: ["변해 간다", "변할 뻔했다", "변한 척했다", "변하면 된다"], a: 0, dich: "Vào thu, màu lá cây dần dần chuyển sang đỏ.",
        why: ["**-아/어 가다**: thay đổi tiếp diễn dần dần, hợp với **점점** (dần dần).", "**-(으)ㄹ 뻔하다** = “suýt nữa thì …” (việc không xảy ra).", "**-(으)ㄴ 척하다** = “giả vờ …”, lá cây không giả vờ được.", "**-(으)면 되다** = “chỉ cần … là được”."],
        foot: "50 câu · chấm điểm · xem lại câu sai", more: href(s, first), moreT: "Vào phòng thi", fb: "Biết điểm ngay", fs: "Nộp bài là có điểm và danh sách câu sai." } };
    cards = `<div class="blk"><h2>Chọn đề thi</h2><p>Mỗi kỳ gồm 2 bài: Nghe và Đọc. Làm xong được lưu điểm trên máy này.</p><div class="cards">` +
      L.map((x) => { const d = D[x.id]; return `<a class="card" href="${href(s, x)}"><small>TOPIK II 제${x.ky}회${free(s, x) ? '<span class="tag fr">Miễn phí</span>' : open(s, x) ? "" : '<span class="tag lk">🔒 Gói</span>'}</small><b>${PH[x.phan]}</b><span>${x.n} câu · ${x.phut} phút${d ? ` · lần trước <b style="display:inline;color:var(--ok)">${d.d} điểm</b>` : ""}</span></a>`; }).join("") + "</div></div>";
    H.steps = [["Chọn đề, bấm bắt đầu", "Đồng hồ chạy như phòng thi: Nghe 60 phút, Đọc 70 phút."], ["Tô phiếu trả lời", "Chọn đáp án ngay dưới câu, phiếu bên phải cho biết câu nào còn trống."], ["Nộp bài, xem câu sai", "Biết điểm ngay, lọc câu sai, câu Nghe có kịch bản và bản dịch."]];
  } else if (s === "tu-vung") {
    const G = await getj("tu-vung/" + first.id + ".json"), w = G.w;
    const tong = L.reduce((a, x) => a + x.n, 0);
    H = { eb: "Từ vựng cốt lõi · Thống kê từ 20 đề thật", h1: "Học <em>những từ đề thi hay ra nhất.</em>", sl: "Ít mà trúng – học đến đâu nhớ đến đó.",
      ds: `${tong.toLocaleString("vi-VN")} từ xếp theo số đề thật có xuất hiện: Tầng 1 gặp ở ≥ 15/20 đề, đến Tầng 4 gặp ở 5–6 đề. Mỗi nhóm khoảng 20 từ, có câu ví dụ trích từ đề, thẻ ghi nhớ và bài kiểm tra nhanh.`,
      tk: ["Câu ví dụ trích đề thật", "Thẻ ghi nhớ + kiểm tra", "3 nhóm đầu miễn phí"],
      try: { label: "TỪ VỰNG · TẦNG 1", cr: "TỪ GẶP Ở ≥ 15/20 ĐỀ · CHỌN NGHĨA ĐÚNG", qq: `${esc(w[0][0])}<small>${blank(w[0][2])}</small>`,
        opts: [w[0][1], w[1][1], w[2][1], w[3][1]], a: 0, why: null, dich: "",
        foot: `Nhóm 1 · ${w.length} từ`, more: href(s, first), moreT: "Học cả nhóm", fb: "Ít mà trúng", fs: "Từ nào nhiều đề có thì học trước." } };
    cards = `<div class="blk"><h2>4 tầng từ vựng</h2><p>Học từ Tầng 1 xuống. Làm bài kiểm tra đạt từ 80% là xong một nhóm.</p><div class="cards">` +
      [1, 2, 3, 4].map((t) => { const xs = L.filter((x) => x.tang === t), xong = xs.filter((x) => D[x.id]?.ok).length; return `<a class="card" href="${href(s, xs.find((x) => !D[x.id]?.ok) || xs[0])}"><small>Tầng ${t}</small><b>${esc(xs[0].mota)}</b><span>${xs.length} nhóm · ${xs.reduce((a, x) => a + x.n, 0)} từ · xong ${xong}</span><div class="pg2"><i style="width:${pct(xong, xs.length)}%"></i></div></a>`; }).join("") + "</div></div>";
    H.steps = [["Đọc từ và câu ví dụ", "Mỗi từ có nghĩa và một câu trích từ đề thật, bấm 🔊 để nghe."], ["Lật thẻ ghi nhớ", "Tự nhớ nghĩa rồi lật thẻ, đánh dấu từ đã nhớ / chưa nhớ."], ["Kiểm tra nhanh", "Chọn nghĩa đúng, đạt từ 80% là xong nhóm."]];
  } else {
    const G = await getj("han-han/" + first.id + ".json"), w = G.w;
    const t = w.find((x) => x[0] === "노인") || w[3], ds4 = shuf(w.filter((x) => x !== t)).slice(0, 3);
    const opts = shuf([t, ...ds4]);
    H = { eb: "Từ Hán Hàn · 4.963 từ trong đề thật", h1: "Biết 1 gốc chữ Hán, <em>đoán được cả chục từ.</em>", sl: "Lợi thế lớn nhất của người Việt.",
      ds: `${L.length} gốc chữ Hán hay gặp nhất trong đề TOPIK II, mỗi gốc kèm các từ chứa nó: âm Hàn, chữ Hán, âm Hán Việt và nghĩa. Nhìn âm Hán Việt là đoán được nghĩa.`,
      tk: ["Âm Hán Việt từng từ", "Thẻ ghi nhớ + đoán nghĩa", "3 gốc đầu miễn phí"],
      try: { label: "HÁN HÀN · GỐC 人", cr: `人 = ${esc(G.am)} · ${esc(G.hv)} (${esc(G.nghia)})`, qq: `${esc(t[0])} <small>${esc(t[1])} · ${esc(t[2])} — nghĩa là gì?</small>`,
        opts: opts.map((x) => x[3]), a: opts.indexOf(t), why: null, dich: "",
        foot: `${G.tong} từ chứa 人 trong đề`, more: href(s, first), moreT: "Học gốc 人", fb: "Nhìn Hán Việt, đoán nghĩa", fs: "老人 = lão nhân = người già." } };
    cards = `<div class="blk"><h2>${L.length} gốc chữ Hán</h2><p>Xếp theo số từ trong đề thật, gốc gặp nhiều nhất ở đầu.</p><div class="chips">` +
      L.map((x) => `<a class="chip${D[x.id]?.ok ? " xong" : ""}" href="${href(s, x)}"><span class="hz">${esc(x.ch)}</span>${esc(x.hv)}${open(s, x) ? "" : " 🔒"}</a>`).join("") + "</div></div>";
    H.steps = [["Học gốc chữ", "Mỗi gốc có âm Hàn, âm Hán Việt và nghĩa gốc."], ["Xem các từ chứa gốc", "Đọc âm Hán Việt của cả từ để tự suy ra nghĩa."], ["Đoán nghĩa", "Lật thẻ, làm bài đoán nghĩa, đạt từ 80% là xong gốc."]];
  }
  $("view").innerHTML = `<div class="hero"><div><span class="eb">${H.eb}</span><h1>${H.h1}</h1><p class="sl">${H.sl}</p><p class="ds">${H.ds}</p>
    <div class="cta"><a class="b1" href="${href(s, first)}">Bắt đầu học →</a><a class="b2" href="${UPG}">Mở gói khóa học</a></div>
    <ul class="tk">${H.tk.map((t) => `<li>${t}</li>`).join("")}</ul></div>${tryCard(H.try)}</div>
    ${cards}<div class="blk"><h2>Học thế nào?</h2><div class="steps">${H.steps.map(([b, t]) => `<div class="step"><b>${b}</b>${t}</div>`).join("")}</div></div>`;
}

// ---------- Luyện đề: đề gốc | 4 thẻ ----------
let DATA = null, TAB = "tv";
async function ldGo(x) {
  $("view").innerHTML = '<div class="vo" id="vo"></div>';
  DATA = await getj(`data/${x.id}.json`);
  TAB = "tv"; drawVo();
}
function drawVo() {
  const D = DATA, nghe = D.phan === "nghe", one = D.qs.length === 1, a = D.cau[0], b = D.cau[D.cau.length - 1];
  let t = `<div class="pg-h"><span>Đề gốc · <b>TOPIK II 제${D.ky}회</b></span><span>${nghe ? "듣기" : "읽기"} · ${a === b ? a : a + "~" + b}번</span></div>`;
  if (D.group) t += `<p class="hd ko">※ ${blank(D.group.replace(/^\[[^\]]*\]\s*/, ""))}</p>`;
  if (D.audio) t += `<audio controls preload="none" src="/luyen-de/${D.audio}"></audio>`;
  if (D.image) t += `<figure class="anh"><img src="/luyen-de/${D.image}" alt="Ảnh câu ${a} đề TOPIK II kỳ ${D.ky}"></figure>`;
  if (D.passage) t += `<div class="bai ko">${blank(D.passage)}</div>`;
  D.qs.forEach((q, qi) => {
    if (q.stem && one && !D.passage && /\(\s{2,}\)/.test(q.stem)) t += `<p class="de ko">${blank(q.stem)}</p>`;
    else if (q.stem) t += `<p class="qs ko">${one ? "" : q.n + ". "}${blank(q.stem)}</p>`;
    const tr = tranh(q.opts), mx = Math.max(...q.opts.map((o) => o.length));
    t += `<div class="cau" data-q="${qi}"><ol class="ops ${tr ? "o4 tr" : mx <= 4 ? "o4" : ""}">` + q.opts.map((o, i) =>
      `<li><button type="button" class="op" data-i="${i}"${tr ? ` aria-label="Tranh ${i + 1}"` : ""}>${nb(i)}<span class="tx">${tr ? "" : `<span class="ko">${esc(o)}</span>`}${q.ov[i] && !tr ? `<span class="vi">${esc(q.ov[i])}</span>` : ""}</span></button></li>`).join("") + `</ol><p class="kq" hidden></p></div>`;
  });
  t += `<div class="acts"><button type="button" class="bn" id="xem">Xem đáp án</button><button type="button" class="bn" id="lam">Làm lại</button></div>
   <p class="nguon">Câu đề trích từ đề thi TOPIK II do Viện Giáo dục Quốc tế Quốc gia Hàn Quốc (NIIED) công bố, dùng để học tập. Từ vựng, ngữ pháp, dịch và giải thích do Nari TOPIK soạn.</p>`;
  $("vo").innerHTML = `<div class="pg" id="trai">${t}</div><div class="pg" id="phai"><div class="pg-h"><span>Trang học · <b>${ldTen(D)}</b></span><span>Nari TOPIK</span></div><div class="tabs" id="tabs"></div><div id="pane"></div></div>`;
  drawPane();
}
const answered = () => !!$("trai")?.classList.contains("xong");
function mark(box, i) {
  const q = DATA.qs[+box.dataset.q];
  box.querySelectorAll(".op").forEach((o, j) => { o.classList.toggle("ok", j === q.a); o.classList.toggle("sai", j === i && i !== q.a); });
  const kq = box.querySelector(".kq"); kq.hidden = false;
  kq.className = "kq " + (i === q.a ? "ok" : "sai");
  kq.textContent = i === q.a ? "✔ Chính xác!" : `✘ Chưa đúng. Đáp án là ${N[q.a]}.`;
  box.dataset.c = i;
}
function finish() {
  $("trai").classList.add("xong");
  const boxes = [...document.querySelectorAll("#trai .cau")];
  if (boxes.every((b) => b.dataset.c !== undefined)) {
    const ok = boxes.every((b) => +b.dataset.c === DATA.qs[+b.dataset.q].a), d = P("luyen-de")[DATA.id];
    if (!d || d.ok !== ok) { save("luyen-de", DATA.id, { ok, t: Date.now() }); drawSub(); }
    if (TAB === "tv") TAB = "gt";
  }
  drawPane();
}
function drawPane() {
  const D = DATA, nghe = D.phan === "nghe";
  const T = [["tv", "Từ vựng"], ["np", "Ngữ pháp"], ["tc", "Tách cụm · dịch"], ["gt", "Giải thích"]];
  $("tabs").innerHTML = T.map(([k, v]) => `<button type="button" data-t="${k}" class="${k === TAB ? "on" : ""}">${v}</button>`).join("");
  let h = "";
  const rows = (ws) => ws.map((w) => `<tr><td class="w">${esc(w[0])}${say(w[0])}</td><td class="l">${esc(w[1])}</td><td class="m">${esc(w[2])}</td><td class="g">${md(w[3] || "")}</td></tr>`).join("");
  const cho = `<div class="cho"><b>Làm câu này trước đã</b>Chọn đáp án ở trang đề, phần này sẽ mở ra. Muốn xem ngay thì <button type="button" class="bn" id="mo">Mở luôn</button></div>`;
  if (TAB === "tv") {
    h = `<p class="note">${D.tv.length + D.tv2.length} từ. Học từ trước rồi làm câu đề. Bấm “Che nghĩa” để tự kiểm tra, chạm ô để xem lại.</p><div class="acts" style="margin:0 0 6px"><button type="button" class="bn" id="che">Che nghĩa</button></div>
      <h3>${nghe ? "Từ trong bài nghe" : "Từ trong đề"}</h3><table><tbody>${rows(D.tv)}</tbody></table>`;
    if (D.tv2.length) h += `<h3>Từ trong câu hỏi và 4 lựa chọn</h3><table><tbody>${rows(D.tv2)}</tbody></table>`;
  }
  if (TAB === "np") h = D.np.map((g) => `<div class="np"><h4 class="ko">${esc(g.p)}</h4><p><b>Nghĩa:</b> ${md(g.m)}</p>${g.f ? `<p><b>Trong bài:</b> <span class="ko">${esc(g.f)}</span></p>` : ""}${g.c ? `<p><b>Cấu tạo:</b> ${md(g.c)}</p>` : ""}${(g.ex || []).length ? "<ul>" + g.ex.map((e) => `<li><span class="ko">${esc(e[0])}</span>${say(e[0])}<br><span class="note">${esc(e[1])}</span></li>`).join("") + "</ul>" : ""}${g.l ? `<p class="luuy"><b>Lưu ý:</b> ${md(g.l)}</p>` : ""}</div>`).join("");
  if (TAB === "tc") {
    if (!answered()) h = cho;
    else {
      if (nghe && D.k?.length) {
        const side = {};
        h += "<h3>Hội thoại</h3>" + D.k.map(([ai, k, v, dap]) => { const s = side[ai] || (side[ai] = Object.keys(side).length ? "r" : "l"); return `<div class="bb ${s}${dap ? " dap" : ""}"><span class="ai">${esc(ai)}${dap ? " · câu cần chọn" : ""}</span><p class="ko">${esc(k)}${say(k)}</p><p class="vi">${esc(v)}</p></div>`; }).join("");
        h += "<h3>Tách cụm từng câu</h3>";
      }
      h += D.tc.map((s) => `<div class="tcb"><h4>${esc(s.ai || s.h || "")}</h4><p class="goc ko">${s.c.map((c, i) => `<span class="c${i % 6}">${esc(c[0])}</span>`).join(" ")}</p><table><tbody>${s.c.map((c, i) => `<tr><td class="w"><span class="c${i % 6}" style="padding:2px 6px;border-radius:6px">${esc(c[0])}</span></td><td class="l">${esc(c[1])}</td><td>${esc(c[2])}</td></tr>`).join("")}</tbody></table><p class="dich">${esc(s.vi)}</p>${s.tip ? `<p class="tip">💡 ${md(s.tip)}</p>` : ""}</div>`).join("");
      D.qs.forEach((q) => { if (tranh(q.opts) || !q.ov.some(Boolean)) return;
        h += `<h3>Dịch câu hỏi và 4 lựa chọn${D.qs.length > 1 ? " · câu " + q.n : ""}</h3>${q.qv ? `<p class="note">${esc(q.qv)}</p>` : ""}<table><tbody>${q.opts.map((o, i) => `<tr class="${i === q.a ? "dung" : ""}"><td>${N[i]}</td><td class="ko">${esc(o)}</td><td>${esc(q.ov[i])}</td></tr>`).join("")}</tbody></table>`; });
    }
  }
  if (TAB === "gt") {
    if (!answered()) h = cho;
    else {
      const G = D.gt || {};
      h = `<p><b>Đáp án:</b> ${D.qs.map((q) => (D.qs.length > 1 ? "Câu " + q.n + ": " : "") + N[q.a] + ' <span class="ko">' + (tranh(q.opts) ? "" : esc(q.opts[q.a])) + "</span>").join(" · ")}</p>`;
      if (G.y) h += `<p class="note">${md(G.y)}</p>`;
      if (G.b) h += "<h3>Cách làm từng bước</h3><ol>" + G.b.map((x) => `<li style="margin-bottom:8px"><b>${esc(x[0])}.</b> ${md(x[1])}</li>`).join("") + "</ol>";
      if (G.sig) h += `<h3>Dấu hiệu nhận biết</h3><table><tbody>${G.sig.map((x) => `<tr><td class="w">${esc(x[0])}</td><td>${md(x[1])}</td><td>${md(x[2])}</td></tr>`).join("")}</tbody></table>`;
      if (G.ho) h += `<h3>Hô ứng</h3><table><tbody>${G.ho.map((x) => `<tr><td class="w">${esc(x[0])}</td><td>${md(x[1])}</td></tr>`).join("")}</tbody></table>`;
      D.qs.forEach((q) => { const w = (G.why || {})[q.n]; if (!w) return;
        h += `<h3>${D.qs.length > 1 ? "Câu " + q.n + ": v" : "V"}ì sao đúng, vì sao sai</h3><table><tbody>${q.opts.map((o, i) => `<tr class="${i === q.a ? "dung" : ""}"><td>${N[i]}</td><td class="ko" style="min-width:90px">${tranh(q.opts) ? "" : esc(o)}</td><td>${md(w[i])}</td></tr>`).join("")}</tbody></table>`; });
      if (G.meo) h += `<div class="meo"><b>💡 Mẹo:</b> ${md(G.meo)}</div>`;
      if (G.bay) h += `<div class="bay"><b>⚠ Bẫy:</b> ${md(G.bay)}</div>`;
      if (G.hoi) h += "<h3>Hỏi – đáp</h3>" + G.hoi.map((x) => `<p><b>❓ ${esc(x[0])}</b><br>${md(x[1])}</p>`).join("");
    }
  }
  $("pane").innerHTML = h;
}

// ---------- Thi thử: phòng thi có đồng hồ + phiếu tô ----------
let TT = null;
const RUN = (id) => "nari-tt-run-" + id;
const mmss = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
const cham = (q) => q.a !== null && q.a !== undefined && !q.kcb;
async function ttGo(x) {
  const D = await getj(`thi-thu/${x.id}.json`);
  const run = JSON.parse(localStorage.getItem(RUN(x.id)) || "null"), last = P("thi-thu")[x.id];
  TT = { D, x, ans: run?.ans || {}, start: run?.start || 0, sub: false, sai: false };
  if (run) return ttStart(true);
  $("view").innerHTML = `<div class="intro"><span class="eb">Phòng thi · TOPIK II 제${x.ky}회</span><h2 style="margin-top:14px">${PH[x.phan]} · ${x.n} câu · ${x.phut} phút</h2>
    <ul><li>Bấm “Bắt đầu làm bài”, đồng hồ đếm ngược ${x.phut} phút. Hết giờ tự nộp bài.</li>
    <li>Chọn đáp án ngay dưới mỗi câu; thanh đồng hồ cho biết đã làm bao nhiêu câu (trên máy tính có phiếu trả lời bên phải, bấm số để nhảy tới câu).</li>
    ${x.phan === "nghe" ? "<li>Mỗi câu (hoặc cặp câu) có file nghe riêng. Ngày thi thật chỉ nghe một lần — hãy tự giữ luật đó.</li>" : ""}
    <li>Mỗi câu 2 điểm. ${x.n - x.cham ? `${x.n - x.cham} câu không công bố đoạn văn (bản quyền) nên không tính điểm.` : ""}</li>
    <li>Nộp bài xong xem đáp án, lọc câu sai${x.phan === "nghe" ? ", đọc kịch bản và bản dịch" : ""}.</li></ul>
    ${last ? `<p class="note">Lần trước: <b>${last.d} điểm</b> (đúng ${last.dung}/${last.cham} câu) · ${new Date(last.t).toLocaleDateString("vi-VN")}</p>` : ""}
    <div class="acts"><button type="button" class="nv go" id="ttbd">▶ Bắt đầu làm bài</button>${last?.ans ? '<button type="button" class="nv" id="ttxl">Xem lại bài lần trước</button>' : ""}</div>
    <p class="nguon">Đề thi TOPIK II do Viện Giáo dục Quốc tế Quốc gia Hàn Quốc (NIIED) công bố, dùng để học tập. Bản dịch kịch bản do Nari TOPIK soạn.</p></div>`;
}
function ttStart(resume) {
  if (!resume) { TT.ans = {}; TT.start = Date.now(); TT.sub = false; ttKeep(); }
  ttDraw();
  const tick = () => {
    const left = Math.max(0, TT.x.phut * 60 - Math.floor((Date.now() - TT.start) / 1000));
    const c = $("clock"); if (c) { c.textContent = mmss(left); c.classList.toggle("gap", left < 300); }
    if (!left) ttSubmit(true);
  };
  tick(); TIMER = setInterval(tick, 1000);
}
const ttKeep = () => localStorage.setItem(RUN(TT.x.id), JSON.stringify({ ans: TT.ans, start: TT.start }));
function ttDraw() {
  const { D, ans, sub } = TT;
  let h = "", aud = "";
  if (sub) {
    const r = TT.kq;
    h += `<div class="kqb"><div class="d">${r.d}<small>/${r.cham * 2}</small></div><p>Đúng <b>${r.dung}/${r.cham}</b> câu được chấm${r.cham < D.qs.length ? ` (${D.qs.length - r.cham} câu không công bố đoạn văn không tính)` : ""}.<br>Quy đổi thang 100: <b>${Math.round(r.dung * 100 / r.cham)}</b> điểm.</p>
      <div class="acts" style="margin:0"><button type="button" class="nv" id="ttsai">${TT.sai ? "Hiện tất cả câu" : "Chỉ xem câu sai"}</button><button type="button" class="nv" id="ttlai">Làm lại đề này</button></div></div>`;
  }
  h += `<div class="tt${TT.sai ? " cl-sai" : ""}"><div class="ttp">`;
  for (const q of D.qs) {
    if (q.group) h += `<div class="gr ko">${blank(q.group.replace(/\s*\(각 ?\d점\)/, ""))}</div>`;
    const c = ans[q.n], ok = sub && cham(q) && c === q.a;
    h += `<div class="ttq${ok || (sub && !cham(q)) ? " dung" : ""}" id="q${q.n}">`;
    if (q.audio && q.audio !== aud) { aud = q.audio; h += `<audio controls preload="none" src="/luyen-de/thi-thu/${q.audio}"></audio>`; }
    if (q.kcb) h += `<p class="kcb">Đoạn văn của câu này không được công bố (bản quyền) — câu không tính điểm.</p>`;
    else if (q.passage) h += `<div class="bai ko">${blank(q.passage)}</div>`;
    if (q.image) h += `<figure class="anh"><img loading="lazy" src="/luyen-de/thi-thu/${q.image}" alt="Hình câu ${q.n}"></figure>`;
    h += `<div class="qs"><span class="so">${q.n}</span><span class="ko">${blank(q.stem || "")}</span></div>`;
    const tr = tranh(q.opts), mx = Math.max(...q.opts.map((o) => o.length));
    h += `<ol class="ops ${tr ? "o4 tr" : mx <= 6 ? "o4" : mx > 16 ? "l1" : ""}">` + q.opts.map((o, i) => {
      let k = c === i ? " chon" : "";
      if (sub && cham(q)) k = i === q.a ? " ok" : c === i ? " sai" : "";
      return `<li><button type="button" class="op${k}" data-n="${q.n}" data-i="${i}"${sub ? " disabled" : ""}${tr ? ` aria-label="Tranh ${i + 1}"` : ""}>${nb(i)}<span class="tx">${tr ? "" : `<span class="ko">${esc(o)}</span>`}${sub && q.ov?.[i] && !tr ? `<span class="vi" style="display:block">${esc(q.ov[i])}</span>` : ""}</span></button></li>`; }).join("") + "</ol>";
    if (sub) {
      if (cham(q)) h += `<p class="kq ${c === q.a ? "ok" : "sai"}">${c === q.a ? "✔ Đúng" : c === undefined ? `Bỏ trống · đáp án ${N[q.a]}` : `✘ Sai · đáp án ${N[q.a]}`}</p>`;
      if (q.qv) h += `<p class="note">Câu hỏi: ${esc(q.qv)}</p>`;
      if (q.k?.length) h += `<details class="kb"><summary>📜 Kịch bản + dịch</summary>${q.k.map(([ai, k, v]) => `<p><b>${esc(ai)}:</b> <span class="ko">${esc(k)}</span><br><span class="note">${esc(v)}</span></p>`).join("")}</details>`;
      else if (q.f) h += `<p class="note">Kịch bản ở câu ${q.f}.</p>`;
    }
    h += "</div>";
  }
  const done = Object.keys(ans).length;
  h += `<p class="nguon">Đề thi TOPIK II do Viện Giáo dục Quốc tế Quốc gia Hàn Quốc (NIIED) công bố, dùng để học tập.</p></div><aside class="omr">`;
  h += sub ? `<p class="clock">${TT.kq.d}đ</p><p class="lb">Đã nộp bài</p>` : `<p class="clock" id="clock">--:--</p><p class="lb">Thời gian còn lại · đã làm <b id="dalam">${done}</b>/${D.qs.length}</p>`;
  h += `<div class="bub">${D.qs.map((q) => { const c = ans[q.n]; let k = c !== undefined ? "co" : ""; if (sub) k = !cham(q) ? "kc" : c === q.a ? "ok" : "sai"; return `<button type="button" class="${k}" data-j="${q.n}">${q.n}</button>`; }).join("")}</div>`;
  h += sub ? `<button type="button" class="nv go" id="ttlai2">Làm lại đề này</button>` : `<button type="button" class="nv go" id="ttnop">Nộp bài</button><button type="button" class="nv" id="tthuy">Hủy, làm lại từ đầu</button>`;
  h += "</aside></div>";
  $("view").innerHTML = h;
}
function ttPick(n, i) {
  if (TT.sub) return;
  TT.ans[n] = i; ttKeep();
  document.querySelectorAll(`#q${n} .op`).forEach((b) => b.classList.toggle("chon", +b.dataset.i === i));
  const bb = document.querySelector(`.bub [data-j="${n}"]`); if (bb) bb.className = "co";
  $("dalam").textContent = Object.keys(TT.ans).length;
}
function ttSubmit(auto) {
  const { D, ans } = TT, trong = D.qs.length - Object.keys(ans).length;
  if (!auto && trong && !confirm(`Còn ${trong} câu chưa chọn. Nộp bài luôn?`)) return;
  clearInterval(TIMER); TIMER = null;
  const ch = D.qs.filter(cham), dung = ch.filter((q) => ans[q.n] === q.a).length;
  TT.kq = { dung, cham: ch.length, d: dung * 2 };
  TT.sub = true;
  save("thi-thu", TT.x.id, { d: dung * 2, dung, cham: ch.length, t: Date.now(), ans });
  localStorage.removeItem(RUN(TT.x.id));
  ttDraw(); drawSub(); scrollTo({ top: 0, behavior: "smooth" });
  if (auto) alert("Hết giờ! Bài đã được nộp tự động.");
}

// ---------- Từ vựng · Hán Hàn: danh sách từ | thẻ ghi nhớ + kiểm tra ----------
let WL = null;
async function wlGo(s, x) {
  const G = await getj(`${s}/${x.id}.json`);
  const rows = s === "tu-vung" ? G.w.map((w) => ({ ko: w[0], vi: w[1], ex: w[2] })) : G.w.map((w) => ({ ko: w[0], hj: w[1], hv: w[2], vi: w[3] }));
  WL = { s, x, G, rows, tab: "fc", fc: { deck: rows.map((_, i) => i), i: 0, nho: new Set(), chua: new Set() }, qz: null };
  let t = `<div class="pg-h"><span>${s === "tu-vung" ? `Từ vựng · <b>Tầng ${x.tang}</b>` : `Hán Hàn · <b>Gốc ${IDX[s].indexOf(x) + 1}</b>`}</span><span>${rows.length} từ</span></div>`;
  if (s === "han-han") t += `<div class="gocx"><div class="big">${esc(G.ch)}</div><div><b>${esc(G.am)} · ${esc(G.hv)}</b><span>Nghĩa gốc: ${esc(G.nghia)}</span><span>${G.tong} từ trong đề thật có chữ này · dưới đây là ${rows.length} từ hay gặp nhất</span></div></div>`;
  else t += `<p class="note">Nhóm ${x.so} · từ ${esc(x.mota)}. Câu ví dụ trích từ đề thi thật; từ cần học được gạch chân.</p>`;
  t += `<div class="acts" style="margin:0 0 8px"><button type="button" class="bn" id="che">Che nghĩa</button></div><table><tbody>` +
    rows.map((r) => s === "tu-vung"
      ? `<tr><td class="w">${esc(r.ko)}${say(r.ko)}</td><td class="m">${esc(r.vi)}${r.ex ? `<span class="ex">${blank(r.ex)}</span>` : ""}</td></tr>`
      : `<tr><td class="w">${esc(r.ko)}${say(r.ko)}</td><td class="hj">${esc(r.hj)}</td><td class="hv">${esc(r.hv)}</td><td class="m">${esc(r.vi)}</td></tr>`).join("") + "</tbody></table>";
  t += `<p class="nguon">${s === "tu-vung" ? "Danh sách từ do Nari TOPIK thống kê từ 20 đề TOPIK II chính thức; câu ví dụ trích đề (NIIED công bố), dùng để học tập." : "Dữ liệu từ app Nari Hán Hàn: từ Hán Hàn thống kê trong đề TOPIK II chính thức, âm Hán Việt và nghĩa do Nari TOPIK soạn."}</p>`;
  $("view").innerHTML = `<div class="vo"><div class="pg" id="trai">${t}</div><div class="pg" id="phai"><div class="pg-h"><span>Ôn tập · <b>${esc(ten(s, x))}</b></span><span>Nari TOPIK</span></div><div class="tabs" id="tabs"></div><div id="pane"></div></div></div>`;
  wlPane();
}
function wlPane() {
  const W = WL;
  $("tabs").innerHTML = [["fc", "Thẻ ghi nhớ"], ["qz", "Kiểm tra"]].map(([k, v]) => `<button type="button" data-w="${k}" class="${k === W.tab ? "on" : ""}">${v}</button>`).join("");
  let h = "";
  if (W.tab === "fc") {
    const F = W.fc;
    if (F.i >= F.deck.length) {
      h = `<div class="done"><div class="d">${F.nho.size}/${W.rows.length}</div><p>từ đã nhớ</p><div class="acts" style="justify-content:center">${F.chua.size ? `<button type="button" class="nv" id="fcon">Ôn lại ${F.chua.size} từ chưa nhớ</button>` : ""}<button type="button" class="nv go" id="fcqz">Làm bài kiểm tra →</button></div></div>`;
    } else {
      const r = W.rows[F.deck[F.i]];
      h = `<p class="fc-dem">Thẻ ${F.i + 1}/${F.deck.length} · đã nhớ ${F.nho.size}</p><div class="fc" id="fc"><div class="fc-in"><div class="fc-f"><div class="w">${esc(r.ko)}</div>${r.hj ? `<div class="h">${esc(r.hj)}</div>` : ""}<small class="hint">Chạm để lật thẻ</small></div>
        <div class="fc-b"><div class="m">${esc(r.vi)}</div>${r.hv ? `<div class="h">${esc(r.hv)}</div>` : ""}${r.ex ? `<span class="ex" style="margin-top:10px">${blank(r.ex)}</span>` : ""}</div></div></div>
        <div class="fc-nav"><button type="button" class="nv" id="fcsay">🔊 Nghe</button><button type="button" class="nv" id="fcchua">✗ Chưa nhớ</button><button type="button" class="nv go" id="fcnho">✓ Đã nhớ</button></div>`;
    }
  } else {
    if (!W.qz) {
      const pool = W.rows.filter((r) => r.vi);
      W.qz = { list: shuf(pool).slice(0, Math.min(10, pool.length)).map((r) => { const o = shuf([r, ...shuf(pool.filter((y) => y.vi !== r.vi)).slice(0, 3)]); return { r, o: o.map((y) => y.vi), a: o.indexOf(r) }; }), i: 0, ok: 0, c: null };
    }
    const Q = W.qz;
    if (Q.i >= Q.list.length) {
      const p = pct(Q.ok, Q.list.length), pass = p >= 80;
      const old = P(W.s)[W.x.id];
      if (!Q.saved) { Q.saved = 1; if (!old || p >= (old.d || 0)) save(W.s, W.x.id, { ok: pass || !!old?.ok, d: p, t: Date.now() }); drawSub(); }
      const L = IDX[W.s], nx = L[L.indexOf(W.x) + 1];
      h = `<div class="done"><div class="d">${Q.ok}/${Q.list.length}</div><p>${pass ? "🎉 Đạt! Nhóm này đã xong." : "Chưa đạt 80% — ôn lại thẻ rồi làm lại nhé."}</p><div class="acts" style="justify-content:center"><button type="button" class="nv" id="qzlai">Làm lại</button>${nx ? `<a class="nv go" href="${href(W.s, nx)}">${esc(ten(W.s, nx))} ›</a>` : ""}</div></div>`;
    } else {
      const q = Q.list[Q.i];
      h = `<div class="qz"><p class="fc-dem">Câu ${Q.i + 1}/${Q.list.length} · đúng ${Q.ok}</p><div class="qw">${esc(q.r.ko)}</div><p class="qh">${q.r.hj ? esc(q.r.hj) + (Q.c !== null ? " · " + esc(q.r.hv) : "") : "Chọn nghĩa đúng"}</p>
        <ol class="ops">${q.o.map((v, i) => `<li><button type="button" class="op${Q.c === null ? "" : i === q.a ? " ok" : i === Q.c ? " sai" : ""}" data-q="${i}"${Q.c === null ? "" : " disabled"}>${nb(i)}<span class="tx">${esc(v)}</span></button></li>`).join("")}</ol>
        ${Q.c !== null ? `${q.r.ex ? `<span class="ex" style="margin:10px 0">${blank(q.r.ex)}</span>` : ""}<div class="acts"><button type="button" class="nv go" id="qznx">Câu tiếp ›</button></div>` : ""}</div>`;
    }
  }
  $("pane").innerHTML = h;
}
const speak = (s) => { if (!window.speechSynthesis) return; const u = new SpeechSynthesisUtterance(s); u.lang = "ko-KR"; u.rate = .9; speechSynthesis.cancel(); speechSynthesis.speak(u); };

// ---------- sự kiện ----------
document.addEventListener("click", (e) => {
  const t = e.target;
  const ky = t.closest(".kys button"); if (ky) { KY = +ky.dataset.k; const x = IDX["luyen-de"].find((y) => y.ky === KY); location.hash = x.id; return; }
  const to = t.closest(".try .op"); if (to) return tryPick(+to.dataset.ti);
  const s = t.closest(".say"); if (s) return speak(s.dataset.say);
  const go = t.closest("#truoc,#tiep,#truoc2,#tiep2"); if (go) { if (go.dataset.go) location.hash = go.dataset.go.slice(1); return; }
  if (t.id === "mbtn") return $("ld").classList.add("mo");
  if (t.id === "fade") return $("ld").classList.remove("mo");
  if (t.id === "che") { document.querySelectorAll("#trai table, #pane table").forEach((x) => x.classList.toggle("che")); t.textContent = t.textContent === "Che nghĩa" ? "Hiện nghĩa" : "Che nghĩa"; return; }
  const m = t.closest(".che td.m"); if (m) return m.classList.toggle("hien");
  // Luyện đề
  const op = t.closest("#trai .cau .op"); if (op) { mark(op.closest(".cau"), +op.dataset.i); return finish(); }
  if (t.id === "xem") { document.querySelectorAll("#trai .cau").forEach((b) => mark(b, DATA.qs[+b.dataset.q].a)); $("trai").classList.add("xong"); return drawPane(); }
  if (t.id === "lam") return drawVo();
  if (t.id === "mo") { $("trai").classList.add("xong"); return drawPane(); }
  const tb = t.closest("#tabs button[data-t]"); if (tb) { TAB = tb.dataset.t; return drawPane(); }
  // Thi thử
  if (t.id === "ttbd") return ttStart(false);
  if (t.id === "ttxl") { const l = P("thi-thu")[TT.x.id]; TT.ans = l.ans; TT.kq = { d: l.d, dung: l.dung, cham: l.cham }; TT.sub = true; return ttDraw(); }
  const tq = t.closest(".ttq .op"); if (tq) return ttPick(+tq.dataset.n, +tq.dataset.i);
  const bj = t.closest(".bub button"); if (bj) return document.getElementById("q" + bj.dataset.j)?.scrollIntoView({ behavior: "smooth" });
  if (t.id === "ttnop") return ttSubmit(false);
  if (t.id === "tthuy") { if (confirm("Xóa các câu đã chọn và làm lại từ đầu?")) { clearInterval(TIMER); localStorage.removeItem(RUN(TT.x.id)); ttStart(false); } return; }
  if (t.id === "ttlai" || t.id === "ttlai2") { TT.sai = false; ttStart(false); return scrollTo({ top: 0 }); }
  if (t.id === "ttsai") { TT.sai = !TT.sai; return ttDraw(); }
  // Từ vựng · Hán Hàn
  const wb = t.closest("#tabs button[data-w]"); if (wb) { WL.tab = wb.dataset.w; return wlPane(); }
  if (t.closest("#fc")) return $("fc").classList.toggle("lat");
  if (t.id === "fcsay") { const F = WL.fc; return speak(WL.rows[F.deck[F.i]].ko); }
  if (t.id === "fcnho" || t.id === "fcchua") { const F = WL.fc, k = F.deck[F.i]; if (t.id === "fcnho") { F.nho.add(k); F.chua.delete(k); } else { F.chua.add(k); F.nho.delete(k); } F.i++; return wlPane(); }
  if (t.id === "fcon") { const F = WL.fc; F.deck = [...F.chua]; F.i = 0; return wlPane(); }
  if (t.id === "fcqz") { WL.tab = "qz"; return wlPane(); }
  const qo = t.closest(".qz .op"); if (qo && WL.qz.c === null) { const Q = WL.qz; Q.c = +qo.dataset.q; if (Q.c === Q.list[Q.i].a) Q.ok++; speak(Q.list[Q.i].r.ko); return wlPane(); }
  if (t.id === "qznx") { const Q = WL.qz; Q.i++; Q.c = null; return wlPane(); }
  if (t.id === "qzlai") { WL.qz = null; return wlPane(); }
});
addEventListener("hashchange", route);

(async () => {
  try { if (A) { USER = await A.getUser(); if (USER) [PROFILE, ACCESS] = await Promise.all([A.getProfile(), A.myAccess()]); } } catch (e) {}
  drawAcc();
  await route();
})();
