// Hán Hàn: ô âm tiết bấm được + thẻ gốc (tab chuyển giữa các chữ cùng âm Hàn). Cần data.js (window.HH) nạp trước.
(function(){
const H=window.HH, C=H.c, W=H.w, Y=H.y;
const LES=window.HH_LES||{};          // {chữ: số thứ tự trong bài} để tô màu
const IX={};                           // chữ -> danh sách chỉ số từ
W.forEach((w,i)=>[...new Set(w[1])].forEach(c=>(IX[c]=IX[c]||[]).push(i)));
const GD=['ngoài lộ trình','GĐ1','GĐ2','GĐ3','GĐ4'];
const esc=s=>String(s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
function chips(k,h){return '<span class="chs">'+[...k].map((s,i)=>{const c=h[i];const l=LES[c]?' L'+LES[c]:'';
  return C[c]?`<button class="ch${l}" data-c="${c}" data-s="${s}"><b class="ko">${s}</b><i>${c}</i></button>`:`<span class="ch"><b class="ko">${s}</b><i>${c||''}</i></span>`}).join('')+'</span>'}
function badge(t){return t?`<span class="bd ${t}" title="${t===t.toUpperCase()?'':'máy ước lượng'}">${t.toUpperCase()}</span>`:''}
function row(w){return `<div class="wr">${chips(w[0],w[1])}<div><div class="hv">${esc(w[2])}</div>${w[3]?`<div class="ng">${esc(w[3])}</div>`:'<div class="ng no">chưa có nghĩa trong kho từ</div>'}<div class="ct">${w[4]?w[4]+' lần · '+w[5]+' bài đề':''}${w[6]?' · máy xếp, chưa duyệt':''}</div></div>${badge(w[7])}</div>`}
let stk=[], more=0, allt=0;
function syls(c){return C[c][0].split('/')}
function open(c,s,mode){ // mode: 'push' | 'tab' | 'jump'
  if(!C[c])return; s=s||syls(c)[0];
  const top=stk[stk.length-1];
  if(mode==='tab'&&top){stk[stk.length-1]={c,s}}
  else{const j=stk.findIndex(x=>x.c===c); if(j>=0)stk=stk.slice(0,j+1),stk[j].s=s; else stk.push({c,s})}
  more=0; draw();
}
function draw(){
  const {c,s}=stk[stk.length-1], d=C[c], pn=document.getElementById('hhpn');
  const tall=(Y[s]||[c]).slice().sort((a,b)=>C[b][4]-C[a][4]);
  const tabs=allt?tall:tall.filter(x=>x===c||C[x][4]>=5||C[x][3]), hid=tall.length-tabs.length;
  const rs=syls(c), ids=(IX[c]||[]), n=more?ids.length:Math.min(ids.length,12);
  pn.className='pn'+(LES[c]?' L'+LES[c]:'');
  pn.innerHTML=`<div class="pt"><div class="r1">${stk.length>1?`<button class="nb" data-hh="bk">← ${stk[stk.length-2].c}</button>`:''}<div class="path">${stk.map((x,i)=>`<span data-hh="p${i}" class="${i===stk.length-1?'cur':''}">${x.c}</span>`).join('›')}</div><button class="nb x" data-hh="x">Đóng ✕</button></div>
  ${tall.length>1?`<div class="tabs"><span class="tl"><b class="ko" style="font-size:18px">${s}</b> có ${tall.length} gốc:</span>${tabs.map(x=>`<button class="tab${x===c?' on':''}" data-t="${x}"><i>${x}</i>${esc(C[x][1])}</button>`).join('')}${hid?`<button class="tab" data-hh="allt">+${hid} gốc ít gặp</button>`:''}</div>`:''}</div>
  <div class="ph"><div class="zz">${c}</div><div><div class="k1"><span class="ko">${d[0].replace(/\//g,' / ')}</span> · <b>${esc(d[1])}</b></div>
  ${d[2]?`<div class="nn">${esc(d[2])}</div>`:'<div class="nn no">nghĩa gốc chưa soạn: xem âm Hán Việt và các từ bên dưới</div>'}
  <div class="sm">${d[3]?`<span class="inl">Gốc ${d[3]} · ${GD[d[5]]}</span>`:'<span class="inl m">ngoài lộ trình</span>'} · ${d[4]} lượt trong đề</div>
  ${rs.length>1?`<div class="sm">Đọc <b class="ko">${rs.join(' / ')}</b> (âm đầu đổi khi đứng đầu từ)</div>`:''}</div></div>
  <div class="pl">TỪ CÓ GỐC ${c} · ${ids.length} từ (bấm âm tiết để đi tiếp)</div>
  <div class="pw">${ids.slice(0,n).map(i=>row(W[i])).join('')}</div>
  ${ids.length>n?`<button class="mm" data-hh="more">Xem thêm ${ids.length-n} từ</button>`:''}
  ${window.HH_GOTO&&window.HH_GOTO(c)?`<button class="go" data-hh="goto">Đến thẻ ${c} trong bài ↓</button>`:''}
  <div class="lg">A · đọc âm Hán Việt là hiểu · B · gần nghĩa · C · phải học nghĩa riêng. Nhãn viền đứt = máy ước lượng.</div>`;
  pn.scrollTop=0; document.getElementById('hhsh').classList.add('on');
}
function close(){document.getElementById('hhsh').classList.remove('on');stk=[];allt=0}
function mount(){if(document.getElementById('hhsh'))return;const d=document.createElement('div');d.id='hhsh';d.innerHTML='<div class="pn" id="hhpn"></div>';document.body.appendChild(d)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
document.addEventListener('click',e=>{
  const t=e.target.closest('[data-t]'); if(t){open(t.dataset.t,stk[stk.length-1].s,'tab');return}
  const b=e.target.closest('[data-c]'); if(b){e.preventDefault();open(b.dataset.c,b.dataset.s);return}
  const a=e.target.closest('[data-hh]'); const sh=document.getElementById('hhsh');
  if(e.target===sh){close();return}
  if(!a)return; const k=a.dataset.hh;
  if(k==='x')close();
  else if(k==='bk'){stk.pop();more=0;draw()}
  else if(k[0]==='p'){stk=stk.slice(0,+k.slice(1)+1);more=0;draw()}
  else if(k==='more'){more=1;draw()}
  else if(k==='allt'){allt=1;draw()}
  else if(k==='goto'){const c=stk[stk.length-1].c;close();window.HH_GOTO(c,true)}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
window.HHX={chips,row,badge,open,close,IX,GD,esc};
})();
