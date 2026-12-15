// =====================================================================
//  Dùng chung cho mọi trang: kết nối Supabase, đăng nhập Google, thanh menu
// =====================================================================
import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";
import { CONFIG } from "./config.js?v=5";

export { CONFIG };
// Đổi JS/CSS thì tăng số ?v= ở các trang (app.js?v=, config.js?v=, style.css?v=) để trình duyệt tải bản mới
export const sb = createClient(CONFIG.SUPABASE_URL, CONFIG.SUPABASE_ANON_KEY, {
  auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true },
});

export const $ = (s, el = document) => el.querySelector(s);
export const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export const money = (n) => Number(n || 0).toLocaleString("vi-VN") + "đ";
export const fmtDate = (d) => d ? new Date(d).toLocaleDateString("vi-VN") : "Trọn đời";
export const param = (k) => new URLSearchParams(location.search).get(k);

let _profile = null;

export async function getUser() {
  const { data: { session } } = await sb.auth.getSession();
  return session?.user ?? null;
}

export async function getProfile() {
  if (_profile) return _profile;
  const user = await getUser();
  if (!user) return null;
  const { data } = await sb.from("profiles").select("*").eq("id", user.id).maybeSingle();
  _profile = data;
  return data;
}

// Trình duyệt bên trong app (Zalo, Facebook, Messenger, Instagram, TikTok…): không có sẵn tài khoản Google
// của máy, Google còn hay chặn đăng nhập → hướng dẫn mở bằng Safari / Chrome.
export const inAppBrowser = () => /Zalo|FBAN|FBAV|FB_IAB|Messenger|Instagram|Line\/|TikTok|musical_ly|BytedanceWebview/i.test(navigator.userAgent);

function openInBrowserHint(back) {
  const ios = /iPhone|iPad|iPod/i.test(navigator.userAgent);
  const wrap = document.createElement("div");
  wrap.className = "modal-bg";
  // style viết thẳng vì trang /luyen-de/ không nạp hoc/style.css
  wrap.style.cssText = "position:fixed;inset:0;background:rgba(15,20,35,.55);display:grid;place-items:center;z-index:1000;padding:14px;font-family:'Be Vietnam Pro',system-ui,sans-serif;line-height:1.6";
  wrap.innerHTML = `<div class="modal" style="max-width:440px;background:#fff;color:#1d2433;border-radius:18px;padding:22px;position:relative;max-height:92vh;overflow:auto">
    <button class="close" aria-label="Đóng" style="position:absolute;right:12px;top:8px;border:0;background:none;font-size:1.6rem;cursor:pointer">×</button>
    <h3 style="margin:0 0 8px;padding-right:28px">Mở bằng ${ios ? "Safari" : "Chrome"} để đăng nhập 1 chạm</h3>
    <p>Em đang mở trang trong Zalo / Facebook. Trình duyệt này không có sẵn tài khoản Google của máy nên phải gõ email + mật khẩu, và Google hay chặn đăng nhập ở đây.</p>
    <p><b>Cách làm:</b> bấm nút <b>⋯</b> (hoặc <b>⋮</b>) ở góc trên bên phải → chọn <b>“Mở bằng trình duyệt”</b> / <b>“Mở trong ${ios ? "Safari" : "Chrome"}”</b>.
    Ở đó em chỉ cần chạm vào tài khoản Google có sẵn trong máy.</p>
    <p>Hoặc chép link rồi dán vào ${ios ? "Safari" : "Chrome"}:</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <button class="btn primary" id="cpLink">📋 Chép link</button>
      <button class="btn ghost" id="stayHere">Vẫn đăng nhập ở đây</button>
    </div></div>`;
  document.body.appendChild(wrap);
  const close = () => wrap.remove();
  wrap.querySelector(".close").onclick = close;
  wrap.addEventListener("click", (e) => { if (e.target === wrap) close(); });
  wrap.querySelector("#cpLink").onclick = async (e) => {
    try { await navigator.clipboard.writeText(back); e.target.textContent = "✓ Đã chép — dán vào trình duyệt"; }
    catch { prompt("Chép link này:", back); }
  };
  wrap.querySelector("#stayHere").onclick = () => { close(); login(back, true); };
}

export async function login(next, force = false) {
  // next: trang quay về sau khi đăng nhập (mặc định: trang đang xem, bỏ ?login=1)
  const back = next || location.href.replace(/([?&])login=1&?/, "$1").replace(/[?&]$/, "");
  if (!force && inAppBrowser()) { openInBrowserHint(back); return; }
  await sb.auth.signInWithOAuth({
    provider: "google",
    options: { redirectTo: back, queryParams: { prompt: "select_account" } }, // hiện danh sách tài khoản Google có sẵn để chạm chọn
  });
}

export async function logout() {
  await sb.auth.signOut();
  location.href = "./";
}

// Danh sách khóa còn hạn của học viên: { courseId: expires_at|null }
export async function myAccess() {
  const user = await getUser();
  if (!user) return {};
  const { data } = await sb.from("enrollments").select("course_id, expires_at").eq("user_id", user.id);
  const now = Date.now();
  const map = {};
  (data || []).forEach((e) => {
    if (!e.expires_at || new Date(e.expires_at).getTime() > now) map[e.course_id] = e.expires_at;
  });
  return map;
}

// Tiến độ: bài đã học xong của học viên { lesson_id: {score,total,done_at} }
export async function myProgress() {
  const user = await getUser();
  if (!user) return {};
  const { data } = await sb.from("lesson_progress").select("*").eq("user_id", user.id);
  return Object.fromEntries((data || []).map((r) => [r.lesson_id, r]));
}
export async function saveProgress(lessonId, score = null, total = null) {
  const user = await getUser();
  if (!user) return;
  await sb.from("lesson_progress").upsert({ user_id: user.id, lesson_id: lessonId, score, total, done_at: new Date().toISOString() });
}

// Có quyền học khóa này không (mua riêng hoặc có VIP còn hạn)
export const canLearn = (course, access, profile) =>
  course.price === 0 || course.id in access || "vip" in access || !!profile?.is_admin;

export function toast(msg, ok = true) {
  const t = document.createElement("div");
  t.className = "toast " + (ok ? "ok" : "err");
  t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 3500);
}

// Thanh menu trên cùng + chân trang
export async function renderShell(active = "") {
  document.title = document.title || CONFIG.SITE_NAME;
  const header = document.createElement("header");
  header.className = "topbar";
  header.innerHTML = `
    <a class="brand" href="https://naritopik.com/"><img src="/assets/nari-topik-ngang.svg" alt="Nari TOPIK"></a>
    <nav>
      <a href="hom-nay.html" class="${active === "today" ? "on" : ""}">Hôm nay</a>
      <a href="./" class="${active === "home" ? "on" : ""}">Phần Luyện</a>
      <a href="mua.html" class="${active === "mua" ? "on" : ""}">Gói VIP</a>
      <a href="account.html" class="${active === "account" ? "on" : ""}">Cá nhân</a>
      <span id="adminLink"></span>
    </nav>
    <div id="authBox"></div>`;
  document.body.prepend(header);

  const footer = document.createElement("footer");
  footer.innerHTML = `<a href="https://naritopik.com/">naritopik.com</a> · <a href="/bang-gia/">Bảng giá</a> · © ${new Date().getFullYear()} ${esc(CONFIG.SITE_TAGLINE)} ·
    <a href="${esc(CONFIG.CONTACT.ZALO)}" target="_blank" rel="noopener">Zalo</a> ·
    <a href="${esc(CONFIG.CONTACT.FACEBOOK)}">Về cô</a>`;
  document.body.appendChild(footer);

  const user = await getUser();
  const box = $("#authBox");
  if (!user) {
    box.innerHTML = `<button class="btn google" id="btnLogin">${GOOGLE_ICON} Đăng nhập Google</button>`;
    $("#btnLogin").onclick = () => login();
    // Nút "Đăng nhập" trên naritopik.com dẫn tới /hoc/?login=1 → đăng nhập luôn, xong về trang Hôm nay
    if (param("login") === "1") login(location.origin + "/hoc/hom-nay.html");
    return null;
  }
  const p = await getProfile();
  if (p?.is_banned) {
    document.body.insertAdjacentHTML("afterbegin",
      `<div class="banner err">Tài khoản của bạn đã bị tạm khóa. Vui lòng liên hệ Cô Ngân.</div>`);
  }
  const name = p?.full_name || user.email;
  const avatar = p?.avatar_url || user.user_metadata?.avatar_url;
  box.innerHTML = `
    <div class="user">
      ${avatar ? `<img src="${esc(avatar)}" alt="" referrerpolicy="no-referrer">` : ""}
      <span>${esc(name)}</span>
      <button class="btn ghost sm" id="btnLogout">Đăng xuất</button>
    </div>`;
  $("#btnLogout").onclick = logout;
  if (p?.is_admin) $("#adminLink").innerHTML = `<a href="admin.html" class="${active === "admin" ? "on" : ""}">Quản trị</a>`;
  sb.rpc("touch_last_seen").then(() => {});
  return user;
}

const GOOGLE_ICON = `<svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>`;

// ---------------------------------------------------------------------
//  Hộp thanh toán QR — tự đóng & mở khóa khi SePay báo tiền về
// ---------------------------------------------------------------------
export async function openCheckout(course, onPaid) {
  const user = await getUser();
  if (!user) { if (confirm("Em cần đăng nhập Google để mua gói. Đăng nhập ngay?")) login(); return; }

  const { data: order, error } = await sb.rpc("create_order", { p_course: course.id });
  if (error) { toast(error.message, false); return; }

  const B = CONFIG.BANK;
  const des = (B.PREFIX ? B.PREFIX + " " : "") + order.code;
  const qr = `https://qr.sepay.vn/img?acc=${encodeURIComponent(B.ACCOUNT_NO)}&bank=${encodeURIComponent(B.BANK_CODE)}&amount=${order.amount}&des=${encodeURIComponent(des)}&template=compact`;

  const wrap = document.createElement("div");
  wrap.className = "modal-bg";
  wrap.innerHTML = `
    <div class="modal">
      <button class="close" aria-label="Đóng">×</button>
      <h3>Thanh toán: ${esc(course.title)}</h3>
      <div class="pay">
        <img src="${qr}" alt="Mã QR chuyển khoản" class="qr">
        <div class="pay-info">
          <p>Mở app ngân hàng, <b>quét mã QR</b> — số tiền và nội dung đã điền sẵn.</p>
          <table>
            <tr><td>Ngân hàng</td><td><b>${esc(B.BANK_CODE)}</b></td></tr>
            <tr><td>Số tài khoản</td><td><b>${esc(B.ACCOUNT_NO)}</b> <button class="copy" data-v="${esc(B.ACCOUNT_NO)}">Chép</button></td></tr>
            <tr><td>Chủ tài khoản</td><td>${esc(B.ACCOUNT_NAME)}</td></tr>
            <tr><td>Số tiền</td><td><b class="hl">${money(order.amount)}</b></td></tr>
            <tr><td>Nội dung</td><td><b class="hl">${esc(des)}</b> <button class="copy" data-v="${esc(des)}">Chép</button></td></tr>
          </table>
          <p class="note">⚠️ Nếu tự gõ, ghi <b>đúng nội dung ${esc(des)}</b> (cả chữ ${esc(B.PREFIX || "")}) để hệ thống tự mở.</p>
          <div class="waiting"><span class="spinner"></span> Đang chờ xác nhận chuyển khoản…</div>
        </div>
      </div>
    </div>`;
  document.body.appendChild(wrap);

  let done = false, timer, channel;
  const close = () => { clearInterval(timer); channel && sb.removeChannel(channel); wrap.remove(); };
  wrap.querySelector(".close").onclick = close;
  wrap.addEventListener("click", (e) => { if (e.target === wrap) close(); });
  wrap.querySelectorAll(".copy").forEach((b) => b.onclick = () => {
    navigator.clipboard.writeText(b.dataset.v); b.textContent = "Đã chép";
  });

  const success = () => {
    if (done) return; done = true;
    wrap.querySelector(".pay").innerHTML = `<div class="success">🎉<h3>Thanh toán thành công!</h3><p>Gói đã được kích hoạt. Chúc em học tốt!</p></div>`;
    setTimeout(() => { close(); onPaid && onPaid(); }, 2000);
  };
  const check = async () => {
    const { data } = await sb.from("orders").select("status").eq("id", order.id).single();
    if (data?.status === "paid") success();
  };
  channel = sb.channel("order-" + order.id)
    .on("postgres_changes", { event: "UPDATE", schema: "public", table: "orders", filter: `id=eq.${order.id}` },
      (p) => { if (p.new.status === "paid") success(); })
    .subscribe();
  timer = setInterval(check, 5000); // dự phòng nếu realtime bị chặn
}
