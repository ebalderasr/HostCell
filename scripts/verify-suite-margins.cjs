/* Compare app and banner gutters with the FlowJo SweetSpot Web reference. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const root=require('node:path').resolve(__dirname,'..');
const base=process.env.HOSTCELL_SUITE_URL||'http://localhost:8765';
const apps=['flowjo-sweetspot-web','CellSplit','PulseGrowth','MolarPrep','DiluteIt','Clonalyzer-2','ysi-processor','Microbial-Kinetics-Lab','BioReact-Lite','Kinetic-Drive','Empower-Cleaner','HostCell/ysi-processor'];
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox'],...(process.env.HOSTCELL_CHROMIUM?{executablePath:process.env.HOSTCELL_CHROMIUM}:{})});
 try{
  const context=await browser.newContext({serviceWorkers:'block'});
  const reference=new Map(),footers=new Map();let cases=0;
  for(const app of apps){
   const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
   await page.goto(base+'/'+app+'/',{waitUntil:'domcontentloaded',timeout:60000});
   for(const width of [320,390,640,900,1440,1920,2560]){
    await page.setViewportSize({width,height:950});
    await page.waitForTimeout(350);
    const m=await page.evaluate(()=>{
     const frame=document.querySelector('body>.hc-app-content');const r=frame.getBoundingClientRect(),s=getComputedStyle(frame);
     const h=document.querySelector('body>.hc-header'),f=document.querySelector('.sig-inner');
     const edge=e=>e.getBoundingClientRect().left+parseFloat(getComputedStyle(e).paddingLeft);
     const viewport=document.documentElement.clientWidth;
     const setup=document.querySelector('#upload-section,#setup-section');
     return{left:r.left+parseFloat(s.paddingLeft),right:viewport-r.right+parseFloat(s.paddingRight),header:edge(h),footer:edge(f),footerHeight:document.querySelector('body>.sig').getBoundingClientRect().height,cite:document.querySelector('[data-sig-cite]').getBoundingClientRect().left,expected:Math.max(20,(viewport-1440)/2),overflow:document.documentElement.scrollWidth>viewport+1,setup:setup?.getBoundingClientRect().left};
    });
    if(app==='flowjo-sweetspot-web'){reference.set(width,m.left);footers.set(width,m);}
    for(const key of ['left','right','header','footer'])assert.ok(Math.abs(m[key]-reference.get(width))<1,`${app} ${width}px ${key}: ${m[key]} versus FlowJo ${reference.get(width)}`);
    assert.ok(Math.abs(m.footerHeight-footers.get(width).footerHeight)<1,app+' footer spacing');
    assert.ok(Math.abs(m.cite-footers.get(width).cite)<1,app+' footer button alignment');
    assert.ok(Math.abs(m.left-m.expected)<1,`${app} gutter formula`);
    if(m.setup!==undefined)assert.ok(Math.abs(m.setup-m.left)<1,`${app} nested setup margin`);
    assert.ok(!m.overflow,`${app} overflow at ${width}px`);cases++;
   }
   assert.deepEqual(errors,[],app+' JavaScript errors');
   // The results view shares the same frame when its setup view is closed.
   if(['Clonalyzer-2','ysi-processor'].includes(app)){
    await page.evaluate(()=>{const setup=document.querySelector('#upload-section,#setup-section');setup.hidden=true;setup.style.display='none';const results=document.getElementById('results-section');results.hidden=false;results.classList.remove('d-none');});
    for(const width of [390,1440,1920]){
     await page.setViewportSize({width,height:950});
     const [a,b]=await page.evaluate(()=>{const f=document.querySelector('.hc-app-content');return[f.getBoundingClientRect().left+parseFloat(getComputedStyle(f).paddingLeft),document.getElementById('results-section').getBoundingClientRect().left]});
     assert.ok(Math.abs(a-b)<1,app+' results gutter');
    }
   }
   if(process.env.HOSTCELL_MARGIN_SCREENSHOTS){await page.setViewportSize({width:1440,height:950});await page.screenshot({path:process.env.HOSTCELL_MARGIN_SCREENSHOTS+'/'+app.replaceAll('/','-')+'.png'});}
   console.log('PASS',app);await page.close();
  }
  // Narrow screens still expose both bars, their menus and language controls.
  for(const app of ['CellSplit','Kinetic-Drive']){
   const page=await context.newPage();await page.goto(base+'/'+app+'/',{waitUntil:'domcontentloaded'});await page.setViewportSize({width:320,height:568});
   const citation=page.locator('[data-sig-cite]');await citation.click();assert.ok(await page.locator('#sig-citation').isVisible());await page.keyboard.press('Escape');
   assert.equal(await page.locator('.sig-language button').count(),app==='CellSplit'?2:1);
   const overlaps=await page.evaluate(()=>{const a=document.querySelector('.sig-social').getBoundingClientRect(),b=document.querySelector('.sig-links').getBoundingClientRect();return a.bottom>b.top;});
   assert.ok(!overlaps,app+' footer author overlaps actions');await page.close();
  }
  console.log(`${cases} app/viewport comparisons passed. Setup, results and both banners match FlowJo gutters.`);
 }finally{await browser.close();}
})();
