/* Chọn giao diện điện thoại / máy tính trên điện thoại, cho mọi trang naritopik.com (cô 25/12).
   Lần đầu vào bằng điện thoại: khung nhỏ cuối màn hình để chọn, chọn xong nhớ trên trình duyệt đó ('1' = máy tính, '0' = điện thoại).
   Đổi lại: nút "Về bản điện thoại" / dòng "Xem giao diện máy tính" cuối trang, hoặc link kèm ?may-tinh=1 | 0.
   Đoạn gọi file này do tools/build.py tự chèn vào mọi trang (đổi file thì tăng ?v= ở đó); máy tính không tải file. */
(function(){
  var K='nari-may-tinh', m=/[?&]may-tinh=([01])/.exec(location.search), chon=null;
  try{ if(m) localStorage.setItem(K,m[1]); chon=localStorage.getItem(K); }catch(e){ chon=m?m[1]:'0'; }
  if(window!=window.top||Math.min(screen.width,screen.height)>=600) return;
  function doi(x){ try{localStorage.setItem(K,x)}catch(e){}
    history.replaceState(null,'',location.pathname+location.search.replace(/([?&])may-tinh=[01]&?/,'$1').replace(/[?&]$/,'')+location.hash); location.reload(); }
  function xong(f){ document.readyState=='loading'?document.addEventListener('DOMContentLoaded',f):f(); }
  function them(html,css){ var d=document.createElement('div'); d.className='nari-mt'; d.setAttribute('data-mt',''); d.innerHTML='<style>.nari-mt,.nari-mt *{box-sizing:border-box}.nari-mt button{width:auto;margin:0;cursor:pointer;font-family:inherit}@media print{.nari-mt{display:none!important}}</style>'+html; d.style.cssText='font-family:"Be Vietnam Pro",system-ui,-apple-system,Roboto,sans-serif;'+css; document.body.appendChild(d); return d; }
  if(chon=='1'){
    var v=document.querySelector('meta[name=viewport]');
    if(!v){ v=document.createElement('meta'); v.name='viewport'; document.head.appendChild(v); }
    v.content='width=1280';
    xong(function(){ them('<button type="button" style="border:0;border-radius:99px;padding:14px 26px;background:#24104F;color:#fff;font-weight:700;font-size:25px;line-height:1.2;opacity:.88">📱 Về bản điện thoại</button>',
      'position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:9999').querySelector('button').onclick=function(){doi('0')}; });
    return;
  }
  function dong(){ if(/^\/han-han\//.test(location.pathname)) return; /* app Hán Hàn: không thêm dòng cuối trang */
    them('<button type="button" style="border:0;background:none;color:#6D28D9;font-weight:700;font-size:15px;padding:12px;text-decoration:underline">🖥️ Xem giao diện máy tính</button>','width:100%;text-align:center;padding:10px 16px 90px').querySelector('button').onclick=function(){doi('1')}; }
  xong(function(){
    if(chon=='0') return dong();
    var n='border-radius:14px;padding:14px 6px;font-weight:700;font-size:16px;line-height:1.3;min-height:52px;';
    var d=them('<div role="region" aria-label="Chọn giao diện" style="max-width:480px;margin:0 auto;background:#fff;color:#24104F;border:1.5px solid #C4B5FD;border-radius:20px;padding:16px;box-shadow:0 14px 44px rgba(36,16,79,.35)">'+
      '<div style="font-weight:800;font-size:17px;line-height:1.35">Bạn muốn xem giao diện nào?</div><div style="font-size:14.5px;line-height:1.5;color:#6B5F8A;margin:3px 0 12px">Đổi lại được ở cuối trang.</div>'+
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><button type="button" style="'+n+'border:0;background:#6D28D9;color:#fff">📱 Điện thoại</button><button type="button" style="'+n+'border:1.5px solid #C4B5FD;background:#fff;color:#6D28D9">🖥️ Máy tính</button></div></div>',
      'position:fixed;left:0;right:0;bottom:0;z-index:9999;padding:12px 12px calc(12px + env(safe-area-inset-bottom))'), b=d.querySelectorAll('button');
    b[0].onclick=function(){ try{localStorage.setItem(K,'0')}catch(e){} d.remove(); dong(); };
    b[1].onclick=function(){ doi('1'); };
  });
})();
