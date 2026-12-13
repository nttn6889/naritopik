const {chromium}=require('playwright');const W=process.env.NARI_PDF_WORK+'/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:1.5});
await p.goto('file://'+W+'tu-vung-moi-truong.html');const n=await p.waitForFunction(()=>window.__done).then(h=>h.jsonValue());await p.waitForTimeout(500);console.log('số trang',n);
const pages=await p.$$('.page');for(let i=0;i<pages.length;i++)await pages[i].screenshot({path:W+'mt-'+(i+1)+'.png'});
await p.pdf({path:W+'Tu-vung-TOPIK-moi-truong-Han-ngu-Nari.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})();
