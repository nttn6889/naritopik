// Giấy viết TOPIK II câu 51–54 (bố cục theo phiếu trả lời thật: 원고지 25 ô/dòng,
// 53 = 12 dòng (300 chữ), 54 = 28 dòng (700 chữ), mốc 50 chữ mỗi 2 dòng).
// In 2 mặt: trang 1 = câu 51, 52, 53 · trang 2 = câu 54 (mặt sau).
// Chạy: NARI_PDF_WORK=<thư mục có node_modules @fontsource/...> node giay_viet.js
// → <work>/giay-viet-topik-51-54-nari.pdf + giay-viet-1.png (ảnh bìa cho /tai-lieu/anh/)
const {chromium}=require('playwright');const fs=require('fs');
const W=(process.env.NARI_PDF_WORK||'.')+'/';const NM='file://'+W+'node_modules/@fontsource/';
const COLS=25,CELL=7.05; // mm

function grid(rows,start){ // start = số chữ trước dòng đầu (để đánh mốc)
  let h='<div class="gw"><table class="g">';
  for(let r=0;r<rows;r++){
    const n=start+(r+1)*COLS, mk=(n%50===0)?`<span class="mk">${n}</span>`:'';
    h+=`<tr class="${(r+1)%2===0?'b2':''}">`;
    for(let c=0;c<COLS;c++)h+=`<td class="${(c+1)%5===0&&c<COLS-1?'b5':''}"></td>`;
    h+=`<td class="mc">${mk}</td></tr>`;
  }
  return h+'</table></div>';
}
const top=(t)=>`<div class="hd"><div class="tt"><b>TOPIK II</b> 쓰기 답안지 <i>· Giấy luyện viết ${t}</i></div>
<div class="ip"><span>Họ tên</span><i></i><span>Đề</span><i class="s"></i><span>Ngày</span><i class="s"></i></div></div>
<div class="tk"></div>`;
const foot=(t)=>`<div class="ft"><span>${t}</span><span><b>naritopik.com</b> · Hàn ngữ Nari · Zalo 0399 214 554</span></div>`;

const html=`<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="${NM}be-vietnam-pro/400.css"><link rel="stylesheet" href="${NM}be-vietnam-pro/700.css">
<link rel="stylesheet" href="${NM}noto-sans-kr/400.css"><link rel="stylesheet" href="${NM}noto-sans-kr/700.css">
<style>
@page{size:A4;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:'Be Vietnam Pro','Noto Sans KR',sans-serif;color:#1f2a44;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10mm 11mm 8mm 13mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:flex-end;gap:6mm}
.tt{font-size:13pt;font-family:'Noto Sans KR','Be Vietnam Pro';white-space:nowrap}.tt b{color:#2a5ca8}.tt i{font-style:normal;font-family:'Be Vietnam Pro';font-size:9.5pt;color:#555}
.ip{display:flex;align-items:flex-end;gap:1.5mm;font-size:8pt;color:#555;justify-content:flex-end;white-space:nowrap}
.ip i{display:inline-block;border-bottom:.3mm solid #888;width:30mm;height:4mm}.ip i.s{width:16mm}
.tk{height:3mm;margin:2.5mm 0 3mm;background:repeating-linear-gradient(90deg,#1f2a44 0 2.2mm,transparent 2.2mm 5.4mm)}
.nt{font-size:8pt;text-align:center;font-family:'Noto Sans KR';color:#2a5ca8;margin-bottom:1.5mm}.nt small{display:block;font-family:'Be Vietnam Pro';color:#666;font-size:7pt}
.bx{border:.45mm solid #2a5ca8;border-radius:2mm;overflow:hidden}
.q{display:flex;border-bottom:.35mm solid #2a5ca8}.q:last-child{border-bottom:0}
.q .n{width:9mm;flex:none;background:#dbe6f5;color:#1f2a44;font-weight:700;font-size:10pt;display:flex;align-items:center;justify-content:center;border-right:.35mm solid #2a5ca8}
.q .ls{flex:1}.q .l{height:11.5mm;border-bottom:.25mm solid #2a5ca8;display:flex;align-items:center;padding-left:2mm;font-family:'Noto Sans KR';font-size:10pt;color:#2a5ca8}.q .l:last-child{border-bottom:0}
.q .h{flex:1;padding:1.6mm 2mm;text-align:center;font-family:'Noto Sans KR';font-size:9pt;color:#1f2a44}.q .h small{display:block;font-family:'Be Vietnam Pro';font-size:7pt;color:#666}
.gw{padding:0 0 0 0}
table.g{border-collapse:collapse;table-layout:fixed}
table.g td{width:${CELL}mm;height:${CELL}mm;border:.18mm solid #8fb0dc;padding:0}
table.g td.b5{border-right:.4mm solid #2a5ca8}
table.g tr.b2 td{border-bottom:.4mm solid #2a5ca8}
table.g tr:first-child td{border-top:.45mm solid #2a5ca8}
table.g td:first-child{border-left:.45mm solid #2a5ca8}
table.g td.mc{width:9mm;border:0!important;border-left:.45mm solid #2a5ca8!important;position:relative}
table.g tr:last-child td:not(.mc){border-bottom:.45mm solid #2a5ca8}
.mk{position:absolute;left:1mm;bottom:-1.6mm;font-size:7pt;color:#2a5ca8;font-family:Georgia,serif}
.wrap53{border:.45mm solid #2a5ca8;border-top:0;border-radius:0 0 2mm 2mm;padding:0;overflow:visible}
.cap{font-size:8pt;margin:2mm 0 0;font-family:'Noto Sans KR'}.cap span{font-family:'Be Vietnam Pro';color:#666;font-size:7.5pt}
.ft{margin-top:auto;display:flex;justify-content:space-between;font-size:7.5pt;color:#777;border-top:.2mm solid #ccc;padding-top:1.5mm}.ft b{color:#53468F}
.tip{font-size:7.5pt;color:#555;margin:2mm 0 0;line-height:1.45}
</style></head><body>
<div class="page">${top('câu 51 – 53')}
<div class="nt">주관식 답안은 정해진 답란을 벗어나거나 답란을 바꿔서 쓸 경우 점수를 받을 수 없습니다.<small>Viết ra ngoài ô hoặc viết nhầm ô của câu khác sẽ không được chấm điểm.</small></div>
<div class="bx">
<div class="q"><div class="n">51</div><div class="ls"><div class="l">㉠</div><div class="l">㉡</div></div></div>
<div class="q"><div class="n">52</div><div class="ls"><div class="l">㉠</div><div class="l">㉡</div></div></div>
<div class="q"><div class="n">53</div><div class="h">아래 빈칸에 200자에서 300자 이내로 작문하십시오 (띄어쓰기 포함).<small>Viết vào ô bên dưới, từ 200 đến 300 ký tự (tính cả dấu cách).</small></div></div>
</div>
<div style="margin-top:2mm">${grid(12,0)}</div>
<div class="cap">※ 54번은 뒷면에 작성하십시오. <span>Câu 54 viết ở mặt sau.</span></div>
<div class="tip"><b>Cách viết vào 원고지:</b> mỗi ô 1 âm tiết · dấu cách chiếm 1 ô (đầu đoạn lùi 1 ô) · dấu chấm, phẩy chiếm 1 ô · chữ số và chữ Latinh thường 2 ký tự/ô · dấu câu rơi vào cuối dòng thì viết chung ô cuối, không đưa xuống đầu dòng mới.</div>
${foot('In 2 mặt: mặt trước câu 51–53, mặt sau câu 54.')}</div>
<div class="page">${top('câu 54')}
<div class="bx"><div class="q"><div class="n">54</div><div class="h">아래 빈칸에 600자에서 700자 이내로 작문하십시오 (띄어쓰기 포함).<small>Viết vào ô bên dưới, từ 600 đến 700 ký tự (tính cả dấu cách).</small></div></div></div>
<div style="margin-top:2mm">${grid(28,0)}</div>
${foot('Viết xong nên đếm lại: 53 đạt ≥ 200 ký tự (dòng 8), 54 đạt ≥ 600 ký tự (dòng 24).')}</div>
</body></html>`;
fs.writeFileSync(W+'giay-viet.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:1.5});
await p.goto('file://'+W+'giay-viet.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const pg=await p.$$('.page');for(let i=0;i<pg.length;i++)await pg[i].screenshot({path:W+'giay-viet-'+(i+1)+'.png'});
await p.pdf({path:W+'giay-viet-topik-51-54-nari.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})();
