// Lời mời trong app Nari Hán Hàn (cô 28/11: app miễn phí làm phễu cho khóa học).
// 1) Khung mời ở chỗ có <div id="hhmoi"></div>: nhóm Zalo Hán Hàn + học với cô.
// 2) Lời nhắc nhỏ ở đáy màn hình sau khi mở 12 thẻ gốc (và lần nữa ở 60 thẻ); bấm ✕ là ẩn.
// 3) Chân trang Nari TOPIK (giống naritopik.com) gắn cuối mọi trang app.
// Đổi link ở đây là đổi cả app.
(function(){
const ZALO_NHOM='https://zaloapp.com/qr/g/uumxhxheipk7bblqvj5j?src=qr';
const ZALO_CO='https://zalo.me/0399214554';
const BANG_GIA='https://naritopik.com/bang-gia/';
const css=`.hm{display:grid;gap:10px;margin:18px 0 8px}
.hm .k{border-radius:16px;padding:14px 16px;background:#fff;border:1px solid var(--line,#e3dff0)}
.hm .k.z{background:linear-gradient(135deg,#53468F,#6b5bb5);color:#fff;border:0}
.hm .k b{display:block;font-size:17px;margin-bottom:2px}
.hm .k p{margin:0 0 10px;font-size:14.5px;line-height:1.5}
.hm .k.z p{color:#ece8fa}
.hm .bt{display:flex;flex-wrap:wrap;gap:8px}
.hm a{display:inline-block;text-decoration:none;font-weight:700;font-size:15px;border-radius:12px;padding:8px 16px;border:2px solid #53468F;color:#53468F;background:#fff}
.hm a.m{background:#53468F;color:#fff}
.hm .k.z a{background:#0068ff;border-color:#0068ff;color:#fff}
.hmt{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:60;max-width:520px;margin:0 auto;background:#1f1a36;color:#fff;border-radius:16px;padding:12px 44px 12px 14px;box-shadow:0 10px 30px rgba(0,0,0,.3);font-size:14.5px;line-height:1.5}
.hmt a{color:#fff;font-weight:800;background:#0068ff;border-radius:10px;padding:4px 10px;text-decoration:none;display:inline-block;margin-top:6px}
.hft{background:#1f1a36;color:#cfc9e6;margin-top:40px;padding:34px 0 calc(28px + env(safe-area-inset-bottom));font:400 15px/1.65 'Be Vietnam Pro',system-ui,sans-serif}
.hft .w{max-width:860px;margin:0 auto;padding:0 16px;display:grid;gap:22px;grid-template-columns:2fr 1fr 1fr}
@media(max-width:700px){.hft .w{grid-template-columns:1fr 1fr}.hft .w>div:first-child{grid-column:1/-1}}
.hft a{color:#fff;text-decoration:none}.hft a:hover{text-decoration:underline}
.hft .hlg{background:#EFEAF8;border-radius:12px;padding:8px 12px;display:inline-block}
.hft .hlg img{height:38px;display:block}
.hft p{margin:10px 0 0}
.hft h4{color:#fff;margin:0 0 8px;font-size:13.5px;letter-spacing:.08em;text-transform:uppercase}
.hft ul{list-style:none;margin:0;padding:0}.hft li{margin:4px 0;font-size:14.5px}
.hft .cp{grid-column:1/-1;border-top:1px solid #3a3358;padding-top:14px;font-size:13px;color:#9a93b8}
.hmt button{position:absolute;top:6px;right:6px;border:0;background:transparent;color:#cfc9e6;font-size:20px;cursor:pointer;padding:6px 10px}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const box=`<div class="hm">
<div class="k z"><b>📣 Học mỗi tối cùng nhóm Zalo</b><p>20h mỗi tối: 1 gốc chữ Hán + ảnh tóm tắt + phần học sâu. Thứ 5 đố vui, thứ 7 dịch câu đề thật. Miễn phí.</p><div class="bt"><a href="${ZALO_NHOM}">Vào nhóm Zalo</a></div></div>
<div class="k"><b>🎯 Muốn lên cấp TOPIK II nhanh hơn?</b><p>Cô Ngân dạy chiến thuật từng dạng câu, chấm sửa từng câu bài viết 53–54, lộ trình riêng theo điểm yếu.</p><div class="bt"><a class="m" href="${ZALO_CO}">Học thử với cô</a><a href="${BANG_GIA}">Xem 3 cách học</a></div></div>
</div>`;
const LOGO=(document.querySelector('header img[alt="Nari TOPIK"]')||{}).getAttribute?document.querySelector('header img[alt="Nari TOPIK"]').getAttribute('src'):'https://naritopik.com/assets/nari-topik-ngang.svg';
const NT='https://naritopik.com';
const foot=`<footer class="hft"><div class="w">
<div><a class="hlg" href="${NT}/"><img src="${LOGO}" alt="Nari TOPIK" width="112" height="38"></a>
<p>Hiểu từng câu – Vững từng cấp. Luyện thi TOPIK II cùng cô Ngân: cử nhân Đại học Daegu (Hàn Quốc), gần 10 năm sống và làm biên phiên dịch tại Hàn. Dạy trực tiếp tại Quỳnh Lưu (Nghệ An) và online toàn quốc.</p>
<p>Zalo cô Ngân: <a href="${ZALO_CO}" rel="nofollow">0399 214 554</a></p></div>
<div><h4>Học miễn phí</h4><ul><li><a href="${NT}/hoc-han-han/">App Hán Hàn</a></li><li><a href="${NT}/ngu-phap-topik/">Ngữ pháp TOPIK</a></li><li><a href="${NT}/viet-topik/">Viết 51–54</a></li><li><a href="${NT}/de-thi-topik/cau-truc-de-topik-2/">Cấu trúc đề TOPIK II</a></li></ul></div>
<div><h4>Nari TOPIK</h4><ul><li><a href="${BANG_GIA}">Bảng giá</a></li><li><a href="${ZALO_CO}" rel="nofollow">Học thử với cô</a></li><li><a href="${ZALO_NHOM}">Nhóm Zalo Hán Hàn</a></li></ul></div>
<div class="cp">© ${new Date().getFullYear()} Nari TOPIK · naritopik.com</div>
</div></footer>`;
if(!document.querySelector('.hft'))document.body.insertAdjacentHTML('beforeend',foot);
function fill(){document.querySelectorAll('#hhmoi').forEach(e=>{if(!e.firstChild)e.innerHTML=box})}
fill();
// đếm số thẻ gốc đã mở
const K='hhMoiN',KX='hhMoiX';
const get=k=>{try{return +localStorage.getItem(k)||0}catch(e){return 0}};
const set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
function toast(n){
  if(document.querySelector('.hmt'))return;
  const d=document.createElement('div');d.className='hmt';
  d.innerHTML=`Bạn đã mở <b>${n}</b> gốc chữ 👏 Muốn mỗi tối có 1 gốc mới + đố vui? <br><a href="${ZALO_NHOM}">Vào nhóm Zalo Hán Hàn</a><button aria-label="Đóng">✕</button>`;
  d.querySelector('button').onclick=()=>d.remove();
  document.body.appendChild(d);
}
document.addEventListener('click',e=>{
  if(!e.target.closest('[data-c]'))return;
  const n=get(K)+1;set(K,n);
  const seen=get(KX);
  if((n>=12&&seen<1)||(n>=60&&seen<2)){set(KX,seen+1);setTimeout(()=>toast(n),600)}
},true);
})();
