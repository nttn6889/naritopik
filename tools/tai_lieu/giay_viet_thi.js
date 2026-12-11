// Phiếu trả lời TOPIK II 쓰기 — khuôn A4 NGANG như phiếu thi thật.
// Mặt trước: cột trái thông tin thí sinh (성명, 수험번호, 문제지 유형, 결시/감독관 확인) + cột phải câu 51, 52, 53 (25 ô × 12 dòng = 300).
// Mặt sau: câu 54 (25 ô × 28 dòng = 700). In 2 mặt, lật theo CẠNH NGẮN.
// Chạy: NARI_PDF_WORK=<thư mục có node_modules @fontsource/...> node giay_viet_thi.js
const {chromium}=require('playwright');const fs=require('fs');
const W=(process.env.NARI_PDF_WORK||'.')+'/';const NM='file://'+W+'node_modules/@fontsource/';
const C='#2b8fc4', CL='#9fcbe6', BG='#e3f1fa';

function grid(rows,ch,cw,cls){let h=`<table class="g ${cls||''}">`;
  for(let r=0;r<rows;r++){const n=(r+1)*25;h+=`<tr class="${(r+1)%4===0&&r<rows-1?'b4':''}" style="height:${ch}mm">`;
    for(let c=0;c<25;c++)h+=`<td class="${(c+1)%5===0&&c<24?'b5':''}" style="width:${cw}mm"></td>`;
    h+=`<td class="mc">${n%50===0?`<span>${n}</span>`:''}</td></tr>`}return h+'</table>'}
const marks=(n)=>`<div class="tm">${'<i></i>'.repeat(n)}</div>`;
const corners='<b class="cr a">+</b><b class="cr b">+</b><b class="cr c">+</b><b class="cr d">+</b>';
function sbd(){let h='<table class="sb"><tr class="hdr"><td colspan="13">수 &nbsp; 험 &nbsp; 번 &nbsp; 호</td></tr><tr class="wr">';
  for(let c=0;c<13;c++)h+=`<td>${c===6?'8':''}</td>`;h+='</tr>';
  for(let d=0;d<10;d++){h+='<tr>';for(let c=0;c<13;c++)h+=c===6?`<td class="mid">${d===8?'<i class="on"></i>':''}</td>`:`<td><i>${d}</i></td>`;h+='</tr>'}
  return h+'</table>'}

const css=`@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}body{margin:0;font-family:'Noto Sans KR','Be Vietnam Pro',sans-serif;color:${C};-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:210mm;position:relative;page-break-after:always;overflow:hidden;padding:15mm 12mm 9mm 13mm}
.cr{position:absolute;font-weight:400;color:#222;font-size:14pt;line-height:1}.cr.a{left:5mm;top:3mm}.cr.b{right:5mm;top:3mm}.cr.c{left:5mm;bottom:3mm}.cr.d{right:5mm;bottom:3mm}
.tm{position:absolute;left:18mm;right:18mm;top:8mm;display:flex;justify-content:space-between}.tm i{width:1.6mm;height:3.6mm;background:#111}
.vb{position:absolute;right:8mm;top:15mm;bottom:28mm;width:3mm;border:.3mm solid ${C};background:${BG}}
.vm{position:absolute;right:7.5mm;bottom:12mm;display:flex;flex-direction:column;gap:1.6mm}.vm i{width:2.2mm;height:3.4mm;background:#111}
.lm{position:absolute;left:5mm;bottom:14mm;width:2.2mm;height:3.4mm;background:#111}
.wrap{display:flex;gap:4mm;height:100%}
.left{width:80mm;flex:none;display:flex;flex-direction:column;gap:2.4mm}
.sep{width:3.5mm;flex:none;border:.3mm solid ${C};background:${BG};margin:0 1mm}
.ti{text-align:center;font-weight:700;line-height:1.25}.ti .l1{font-size:12.5pt}.ti .l1 u{display:inline-block;width:10mm;border-bottom:.3mm solid ${C};text-decoration:none}.ti .l2{font-size:13pt}.ti .l3{font-size:11pt}.ti .l3 b{font-size:20pt;margin-right:3mm}
.bx{border:.35mm solid ${C};border-radius:1.6mm;overflow:hidden}
table{border-collapse:collapse}
.nm{width:100%;font-size:7.5pt}.nm td{border:.25mm solid ${C};height:9.5mm;text-align:center;line-height:1.15}.nm td.k{width:11mm;background:${BG}}.nm td.k2{width:14mm;background:${BG}}.nm small{font-size:6pt}
.sb{width:100%;table-layout:fixed}.sb td{border-left:.25mm solid ${C};text-align:center;height:6.4mm;padding:0}.sb td:first-child{border-left:0}
.sb tr.hdr td{background:${BG};height:6mm;font-size:10pt;border-bottom:.25mm solid ${C};letter-spacing:1mm}
.sb tr.wr td{height:7mm;border-bottom:.6mm double ${C};font-size:9pt;color:#333}
.sb i{display:inline-block;width:3.6mm;height:4.6mm;border:.25mm solid ${C};border-radius:50%;font-style:normal;font-size:5.6pt;line-height:4.2mm}
.sb i.on{background:#111;border-color:#111;width:2.6mm}
.ty{font-size:7.5pt}.ty .h{background:${BG};text-align:center;font-size:8.5pt;padding:.6mm;border-bottom:.25mm solid ${C}}.ty .r{display:flex;justify-content:space-between;padding:.4mm 6mm .4mm 14mm}.ty .r+.r{border-top:.25mm dashed ${C}}
.ov{display:inline-block;width:2.6mm;height:3.4mm;border:.25mm solid ${C};border-radius:50%;vertical-align:middle}
.cf{display:flex;font-size:7.3pt;align-items:stretch}.cf>div{display:flex;align-items:center;justify-content:center;text-align:center;padding:1mm;line-height:1.25}.cf .a{width:15mm;background:${BG};border-right:.25mm solid ${C}}.cf .b{flex:1;border-right:.25mm solid ${C}}.cf .c{width:20mm}
.right{flex:1;display:flex;flex-direction:column;margin-right:9mm}
.right>.bx{margin-right:7mm}
.nt{text-align:center;font-size:8.6pt;line-height:1.35;margin-bottom:2.4mm}
.q{display:flex;border-bottom:.3mm solid ${C}}.q:last-child{border-bottom:0}
.q .n{width:8mm;flex:none;background:${BG};display:flex;align-items:center;justify-content:center;font-size:9pt;border-right:.3mm solid ${C}}
.q .ls{flex:1}.q .l{height:8.6mm;border-bottom:.25mm solid ${C};padding:1.2mm 2mm;font-size:8pt}.q .l:last-child{border-bottom:0}
.q .h{flex:1;text-align:center;font-size:8.8pt;padding:1mm;line-height:1.25}.q .h small{display:block;font-size:6pt}
table.g{table-layout:fixed;margin-top:-.3mm}
table.g td{border-left:.15mm dashed ${CL};border-right:.15mm dashed ${CL};border-top:.2mm solid ${CL};border-bottom:.2mm solid ${CL};padding:0}
table.g td.b5{border-right:.3mm solid ${C}}
table.g tr.b4 td{border-bottom:.3mm solid ${C}}
table.g td.mc{width:7mm;border:0!important;border-left:.35mm solid ${C}!important;position:relative}
table.g tr td:first-child{border-left:.35mm solid ${C}}
table.g tr:first-child td:not(.mc){border-top:.35mm solid ${C}}
table.g tr:last-child td:not(.mc){border-bottom:.35mm solid ${C}}
table.g td.mc span{position:absolute;left:1mm;bottom:-1.4mm;font-size:6.3pt;font-family:Georgia,serif}
.gbox{position:relative}.wm{position:absolute;left:0;right:7mm;top:50%;transform:translateY(-50%);text-align:center;font:700 74pt/1 Arial,sans-serif;color:#bfe0f3;opacity:.55;pointer-events:none}
.foot{margin-top:2mm;font-size:8.6pt;font-weight:700}.foot span{font-weight:400;font-size:7.6pt}
.src{position:absolute;right:13mm;bottom:3.5mm;font:7pt 'Be Vietnam Pro';color:#888}
.p2 .right{margin-right:9mm}`;

const front=`<div class="page">${corners}${marks(40)}<div class="vb"></div><div class="vm"><i></i><i></i><i></i><i></i></div><div class="lm"></div>
<div class="wrap"><div class="left">
<div class="ti"><div class="l1">제 <u></u> 회 한국어능력시험</div><div class="l2">TOPIK Ⅱ</div><div class="l3"><b>1</b>교시 (쓰기)</div></div>
<div class="bx"><table class="nm"><tr><td class="k" rowspan="2">성 명<br><small>(Name)</small></td><td class="k2">한 국 어<br><small>(Korean)</small></td><td></td></tr><tr><td class="k2">영 &nbsp;&nbsp; 어<br><small>(English)</small></td><td></td></tr></table></div>
<div class="bx">${sbd()}</div>
<div class="bx ty"><div class="h">문제지 유형 (Type)</div><div class="r"><span>홀수형 (Odd number type)</span><span class="ov"></span></div><div class="r"><span>짝수형 (Even number type)</span><span class="ov"></span></div></div>
<div class="bx cf"><div class="a">※결 시<br>확인란</div><div class="b">결시자의 영어 성명 및<br>수험번호 기재 후 표기</div><div class="c"><span class="ov"></span></div></div>
<div style="flex:1"></div>
<div class="bx cf"><div class="a">※감독관<br>확 인</div><div class="b">본인 및 수험번호 표기가<br>정확한지 확인</div><div class="c">(인)</div></div>
</div><div class="sep"></div>
<div class="right">
<div class="nt">주관식 답안은 정해진 답란을 벗어나거나 답란을 바꿔서 쓸 경우 점수를 받을 수 없습니다.<br>(Answers written outside the box or in the wrong box will not be graded.)</div>
<div class="bx" style="border-radius:1.6mm 1.6mm 0 0">
<div class="q"><div class="n">51</div><div class="ls"><div class="l">㉠</div><div class="l">㉡</div></div></div>
<div class="q"><div class="n">52</div><div class="ls"><div class="l">㉠</div><div class="l">㉡</div></div></div>
<div class="q"><div class="n">53</div><div class="h">아래 빈칸에 200자에서 300자 이내로 작문하십시오 (띄어쓰기 포함).<small>(Please write your answer below; your answer must be between 200 and 300 letters including spaces.)</small></div></div>
</div>
<div class="gbox"><div class="wm">53</div>${grid(12,8.55,6.5)}</div>
<div class="foot">※ 54번은 뒷면에 작성하십시오. <span>(Please write your answer for question number 54 at the back.)</span></div>
</div></div><div class="src">Phiếu luyện tập · naritopik.com</div></div>`;

const back=`<div class="page p2">${corners}${marks(40)}<div class="vm"><i></i><i></i><i></i><i></i></div>
<div class="right" style="margin-left:0">
<div class="bx"><div class="q"><div class="n">54</div><div class="h">아래 빈칸에 600자에서 700자 이내로 작문하십시오 (띄어쓰기 포함).<small>(Please write your answer below; your answer must be between 600 and 700 letters including spaces.)</small></div></div></div>
<div class="gbox"><div class="wm" style="font-size:110pt">54</div>${grid(28,5.75,10.2)}</div>
</div><div class="src">Phiếu luyện tập · naritopik.com</div></div>`;

fs.writeFileSync(W+'phieu-thi.html',`<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="${NM}be-vietnam-pro/400.css"><link rel="stylesheet" href="${NM}noto-sans-kr/400.css"><link rel="stylesheet" href="${NM}noto-sans-kr/700.css">
<style>${css}</style></head><body>${front}${back}</body></html>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1123,height:794},deviceScaleFactor:1.5});
await p.goto('file://'+W+'phieu-thi.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const pg=await p.$$('.page');for(let i=0;i<pg.length;i++){await pg[i].screenshot({path:W+'phieu-thi-'+(i+1)+'.png'});
  const o=await pg[i].evaluate(e=>[...e.querySelectorAll('*')].filter(x=>{const r=x.getBoundingClientRect(),q=e.getBoundingClientRect();return r.bottom>q.bottom+1||r.right>q.right+1}).length);console.log('trang',i+1,'tràn',o)}
await p.pdf({path:W+'phieu-tra-loi-topik-viet-nari.pdf',width:'297mm',height:'210mm',printBackground:true,preferCSSPageSize:true});await b.close()})();
