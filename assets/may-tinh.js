/* Xem giao diện máy tính trên điện thoại, cho mọi trang naritopik.com (cô 25/12).
   Bật: mở bất kỳ link nào kèm ?may-tinh=1 · tắt: ?may-tinh=0 hoặc nút "Về bản điện thoại". Nhớ trên trình duyệt đó.
   Đoạn gọi file này do tools/build.py tự chèn vào mọi trang; người chưa bật thì không tải file. */
(function(){
  var K='nari-may-tinh', m=/[?&]may-tinh=([01])/.exec(location.search), bat;
  try{ if(m) m[1]=='1'?localStorage.setItem(K,'1'):localStorage.removeItem(K); }catch(e){}
  try{ bat=m?m[1]=='1':localStorage.getItem(K)=='1'; }catch(e){ bat=m&&m[1]=='1'; }
  if(!bat||window!=window.top||Math.min(screen.width,screen.height)>=1000) return;
  var v=document.querySelector('meta[name=viewport]');
  if(!v){ v=document.createElement('meta'); v.name='viewport'; document.head.appendChild(v); }
  v.content='width=1280';
  document.addEventListener('DOMContentLoaded',function(){
    var b=document.createElement('button'); b.type='button'; b.textContent='📱 Về bản điện thoại';
    b.style.cssText='position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:9999;width:auto;margin:0;border:0;border-radius:99px;padding:14px 26px;background:#24104F;color:#fff;font:700 25px/1.2 system-ui,sans-serif;opacity:.88;cursor:pointer';
    b.onclick=function(){ try{localStorage.removeItem(K)}catch(e){} history.replaceState(null,'',location.pathname+location.search.replace(/([?&])may-tinh=1&?/,'$1').replace(/[?&]$/,'')+location.hash); location.reload(); };
    document.body.appendChild(b);
    var s=document.createElement('style'); s.textContent='@media print{button[data-mt]{display:none!important}}'; b.setAttribute('data-mt',''); document.head.appendChild(s);
  });
})();
