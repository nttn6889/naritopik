/* Đếm lượt truy cập naritopik.com, báo cáo ở /hoc/admin.html → Tổng quan. tools/build.py tự chèn vào mọi trang (đổi file thì tăng ?v= ở đó).
   Chỉ gửi: mã ngẫu nhiên của trình duyệt, trang, nguồn vào, loại máy, số giây xem. Không gửi email / tên.
   Máy đã mở trang Quản trị thì không đếm (localStorage nari-khong-dem). Hàm nhận: tools/supabase/luot-xem.sql. */
(function(){
  var URL_='https://gkkzygwaarwsulvewjiu.supabase.co/rest/v1/rpc/ghi_luot_xem', KEY='sb_publishable_0bRx5GxNtMNcO47T5Z9bXQ_0HA2s6P_';
  var L=location, ua=navigator.userAgent, khach;
  if(!/^(www\.)?naritopik\.com$/.test(L.hostname)||window!=window.top||navigator.webdriver||/bot|crawl|spider|headless|lighthouse/i.test(ua)||/admin\.html$/.test(L.pathname)) return;
  function ma(){ return crypto.randomUUID?crypto.randomUUID():'10000000-1000-4000-8000-100000000000'.replace(/[018]/g,function(c){return (c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>c/4).toString(16)}); }
  try{ if(localStorage.getItem('nari-khong-dem')) return; khach=localStorage.getItem('nari-khach'); if(!khach) localStorage.setItem('nari-khach',khach=ma()); }catch(e){ khach=ma(); }
  function trang(){
    var p=L.pathname.replace(/index\.html$/,''), q=/[?&](id|tuan)=([\w-]+)/.exec(L.search), h=/^#(luyen-de|thi-thu|tu-vung|han-han)(\/|$)/.exec(L.hash);
    if(p=='/luyen-de/') return p+'#'+(h?h[1]:'luyen-de');
    return p+(q?'?'+q[1]+'='+q[2]:'');
  }
  function nguon(){
    var r=document.referrer, h='', u=/[?&]utm_source=([\w.-]+)/.exec(L.search);
    try{ h=r?new URL(r).hostname:''; }catch(e){}
    if(/(^|\.)naritopik\.com$/.test(h)) return h.replace(/^www\./,'')=='naritopik.com'?'noi-bo':h;
    if(u) return u[1].toLowerCase();
    if(/Zalo/i.test(ua)||/zalo/.test(h)) return 'Zalo';
    if(/FBAN|FBAV|FB_IAB|Messenger/i.test(ua)||/facebook|messenger/.test(h)||/[?&]fbclid=/.test(L.search)) return 'Facebook';
    if(/TikTok|musical_ly|Bytedance/i.test(ua)||/tiktok/.test(h)) return 'TikTok';
    if(/(^|\.)google\./.test(h)) return 'Google';
    if(/youtu/.test(h)) return 'YouTube';
    return h||'truc-tiep';
  }
  var may=/iPad|Tablet/i.test(ua)||(/Android/i.test(ua)&&!/Mobile/i.test(ua))?'Máy tính bảng':/Mobi|iPhone|Android/i.test(ua)?'Điện thoại':'Máy tính';
  var id,t,ng=nguon(),tong,moc,daGui;
  function gui(giay){
    fetch(URL_,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json',apikey:KEY},
      body:JSON.stringify({p_id:id,p_khach:khach,p_trang:t,p_ten:document.title.slice(0,160),p_nguon:ng,p_may:may,p_giay:giay})}).catch(function(){});
  }
  function giay(){ return Math.round((tong+(moc?Date.now()-moc:0))/1000); }
  function mo(){ id=ma(); t=trang(); tong=0; daGui=0; moc=document.hidden?0:Date.now(); gui(0); }
  function luu(){ var g=giay(); if(g>daGui){ daGui=g; gui(g); } }
  function an(){ if(moc){ tong+=Date.now()-moc; moc=0; } luu(); }
  function bat(){
    mo();
    setInterval(function(){ if(moc&&giay()-daGui>=(daGui<60?15:60)) luu(); },5000); // phòng trình duyệt bỏ lần gửi lúc rời trang
    document.addEventListener('visibilitychange',function(){ if(document.hidden) an(); else moc=Date.now(); });
    addEventListener('pagehide',an);
    addEventListener('pageshow',function(e){ if(e.persisted&&!moc) moc=Date.now(); });
    addEventListener('hashchange',function(){ if(trang()!=t){ luu(); ng='noi-bo'; mo(); } }); // /luyen-de/ đổi phần không tải lại trang
  }
  document.readyState=='loading'?document.addEventListener('DOMContentLoaded',bat):bat();
})();
