/* Khung ảnh tự chạy ở trang chủ (cô 16/12: giao diện kiểu EF).
   Nguồn: /data/banner.json (cảnh + quảng cáo, cô tự sửa) + /data/lich-thi-vn.json (lịch đăng ký / ngày thi / ngày có điểm — tự thêm khi tới kỳ).
   Trang tĩnh đã có sẵn 1 ảnh (để Google và máy tắt JS vẫn thấy); script này thay bằng cả dãy. */
(function () {
  var box = document.getElementById('efSlide');
  if (!box) return;
  var track = box.querySelector('.ef-track'), dots = box.querySelector('.ef-dots');

  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  // Ngày hôm nay theo giờ Việt Nam (UTC+7), dạng YYYY-MM-DD
  var today = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10);
  function diff(a, b) { return Math.round((new Date(a) - new Date(b)) / 864e5); } // a - b (ngày)
  function dm(d) { var p = d.split('-'); return +p[2] + '/' + +p[1]; }
  function dmy(d) { var p = d.split('-'); return +p[2] + '/' + +p[1] + '/' + p[0]; }
  var THANG = ['', 'Th1', 'Th2', 'Th3', 'Th4', 'Th5', 'Th6', 'Th7', 'Th8', 'Th9', 'Th10', 'Th11', 'Th12'];

  // ---- Lịch thi: chỉ sinh khi đang có việc cần báo ----
  function lich(vn) {
    var out = [];
    (vn && vn.ky || []).forEach(function (k) {
      var ten = 'TOPIK ' + (k.loai === 'IBT' ? 'IBT ' : '') + 'kỳ ' + k.ky, s = null;
      if (k.dk_tu && k.dk_den && today >= k.dk_tu && today <= k.dk_den) {
        var c = diff(k.dk_den, today);
        s = { w: 0, nhan: '🔔 Đang mở đăng ký', tieu_de: ten + ' đang mở đăng ký', mo_ta: 'Hạn cuối ' + dmy(k.dk_den) + (c ? ' — còn ' + c + ' ngày' : ' — hôm nay là ngày cuối') + '. Thi ngày ' + dmy(k.thi) + ' tại IIG Việt Nam.', nut: 'Xem lịch & cách đăng ký', ngay: k.dk_den, ghi: 'Hạn đăng ký' };
      } else if (k.dk_tu && today < k.dk_tu && diff(k.dk_tu, today) <= 21) {
        s = { w: 1, nhan: '📅 Sắp mở đăng ký', tieu_de: ten + ' mở đăng ký ngày ' + dm(k.dk_tu), mo_ta: 'Còn ' + diff(k.dk_tu, today) + ' ngày. Đăng ký ' + dm(k.dk_tu) + ' – ' + dm(k.dk_den) + ', thi ngày ' + dmy(k.thi) + '.', nut: 'Xem lịch thi', ngay: k.dk_tu, ghi: 'Mở đăng ký' };
      } else if (k.thi && today <= k.thi && diff(k.thi, today) <= 30 && (!k.dk_den || today > k.dk_den)) {
        var n = diff(k.thi, today);
        s = { w: 2, nhan: '✏️ Sắp đến ngày thi', tieu_de: n ? 'Còn ' + n + ' ngày đến ' + ten : 'Hôm nay thi ' + ten + ' — chúc các em làm bài tốt!', mo_ta: 'Ôn lại những dạng câu hay sai và làm một đề thi thử bấm giờ trước ngày thi.', nut: 'Vào phòng thi thử', link: '/luyen-de/#thi-thu', ngay: k.thi, ghi: 'Ngày thi' };
      } else if (k.diem && Math.abs(diff(k.diem, today)) <= 7) {
        var m = diff(k.diem, today);
        s = { w: 3, nhan: '🎓 Điểm thi', tieu_de: m > 0 ? ten + ' có điểm ngày ' + dm(k.diem) : ten + ' đã có điểm', mo_ta: m > 0 ? 'Còn ' + m + ' ngày nữa. Chưa đạt cấp mong muốn? Xem kỳ tiếp theo và lên kế hoạch ôn ngay.' : 'Tra điểm trên trang topik.go.kr. Chưa đạt cấp mong muốn? Xem kỳ tiếp theo và ôn đúng dạng câu hay sai.', nut: 'Xem kỳ thi tiếp theo', ngay: k.diem, ghi: 'Ngày có điểm' };
      }
      if (s) { s.loai = 'lich'; s.link = s.link || '/lich-thi-topik/'; out.push(s); }
    });
    // việc sắp tới trước, việc đã qua (điểm đã có) sau; tối đa 2 ảnh lịch để không lấn ảnh khác
    out.sort(function (a, b) { return a.w - b.w || ((a.ngay < today) - (b.ngay < today)) || (a.ngay < b.ngay ? -1 : 1); });
    return out.slice(0, 2);
  }

  function slide(s, i) {
    var lk = esc(s.link || '#'), txt =
      '<div class="ef-txt">' + (s.nhan ? '<span class="ef-tag">' + esc(s.nhan) + '</span>' : '') +
      '<h2>' + esc(s.tieu_de) + '</h2>' + (s.mo_ta ? '<p>' + esc(s.mo_ta) + '</p>' : '') +
      (s.nut ? '<span class="ef-go">' + esc(s.nut) + ' →</span>' : '') + '</div>';
    var pic = '';
    if (s.loai === 'lich') {
      var p = s.ngay.split('-');
      pic = '<div class="ef-cal" aria-hidden="true"><small>' + esc(s.ghi) + '</small><b>' + +p[2] + '</b><span>' + THANG[+p[1]] + ' · ' + p[0] + '</span></div>';
    } else if (s.anh) {
      pic = '<img class="ef-img' + (s.kieu === 'bia' ? ' bia' : '') + '" src="' + esc(s.anh) + '" alt=""' + (i ? ' loading="lazy"' : '') + '>';
    }
    return '<a class="ef-s ' + (s.loai === 'lich' ? 'lich' : '') + '" href="' + lk + '" style="--bg:' + esc(s.nen || '#53468F') + '" aria-roledescription="slide">' + pic + txt + '</a>';
  }

  function get(u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); }

  Promise.all([get('/data/banner.json'), get('/data/lich-thi-vn.json')]).then(function (r) {
    var cfg = r[0] || {}, list = lich(r[1]);
    (cfg.banner || []).forEach(function (b) {
      if (b.an) return;
      if (b.tu && today < b.tu) return;
      if (b.den && today > b.den) return;
      list.push(b);
    });
    if (list.length < 2) return; // giữ ảnh tĩnh
    track.innerHTML = list.map(slide).join('');
    dots.innerHTML = list.map(function (s, i) { return '<button type="button" aria-label="Ảnh ' + (i + 1) + '"></button>'; }).join('');
    run(list.length, (cfg.giay || 6) * 1000);
  });

  function run(n, ms) {
    var cur = 0, t = null, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var ds = dots.children, ss = track.children;
    function go(i) {
      cur = (i + n) % n;
      track.style.transform = 'translateX(' + (-100 * cur) + '%)';
      for (var k = 0; k < n; k++) { ds[k].classList.toggle('on', k === cur); ss[k].setAttribute('aria-hidden', k !== cur); ss[k].tabIndex = k === cur ? 0 : -1; }
    }
    function play() { stop(); if (!still) t = setInterval(function () { go(cur + 1); }, ms); }
    function stop() { if (t) clearInterval(t); t = null; }
    dots.onclick = function (e) { var b = e.target.closest('button'); if (!b) return; go([].indexOf.call(ds, b)); play(); };
    box.querySelector('.ef-prev').onclick = function () { go(cur - 1); play(); };
    box.querySelector('.ef-next').onclick = function () { go(cur + 1); play(); };
    box.addEventListener('mouseenter', stop); box.addEventListener('mouseleave', play);
    box.addEventListener('focusin', stop); box.addEventListener('focusout', play);
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : play(); });
    // vuốt trên điện thoại
    var x0 = null;
    box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; stop(); }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1)); play();
    });
    box.classList.add('live');
    go(0); play();
  }
})();
