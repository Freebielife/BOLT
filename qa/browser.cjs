const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const path=require('node:path');
const fs=require('node:fs');
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 try {
  for(const width of [320,390,800,1280]){
   const context=await browser.newContext({viewport:{width,height:850},permissions:['clipboard-read','clipboard-write']});
   const page=await context.newPage(), errors=[];
   page.on('pageerror',err=>errors.push(err.message));
   await page.route('https://**/*',route=>route.fulfill({status:200,contentType:'application/json',body:fs.readFileSync('data/snapshot.json','utf8')}));
   await page.goto('file://'+path.resolve('index.html'));
   await page.waitForSelector('#rank .rankingRow');
   assert.equal(await page.locator('.hero .tradeActions a').count(),2);
   assert.equal(await page.locator('a[href*="ref_freebie_"]').count(),2);
   const urls=await page.locator('a[href*="ref_freebie_"]').evaluateAll(nodes=>nodes.map(n=>n.href));
   assert.equal(urls[0],urls[1]);assert.ok(urls[0].endsWith('EQD0vdSA_NedR9uvbgN9EikRX-suesDxGeFg69XQMavfLqIw'));
   assert.equal(await page.locator('#discoveredPools details').count(),4);
   assert.equal(await page.locator('#discoveredPools details[open]').count(),0);
   await page.locator('#discoveredPools details summary').first().click();assert.equal(await page.locator('#discoveredPools details[open]').count(),1);
   assert.equal(await page.locator('#rank .rankingRow').count(),10);
   await page.locator('#holdersMore').click();assert.equal(await page.locator('#rank .rankingRow').count(),20);
   await page.locator('#holdersMore').click();assert.equal(await page.locator('#rank .rankingRow').count(),10);
   await page.locator('nav a[href="#burned"]').click();assert.equal(await page.locator('#burnedRows .burnedRow').count(),3);
   assert.equal(await page.locator('#burned h2').textContent(),'Сожжено');
   await page.locator('#en').click();assert.equal(await page.locator('#burned h2').textContent(),'Burned');
   await page.locator('#ru').click();
   const overflow=await page.evaluate(()=>({viewport:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}));assert.ok(overflow.scroll<=overflow.viewport+1,JSON.stringify(overflow));
   assert.ok((await page.locator('#lastPrice').textContent()).includes('TON'));
   assert.ok(Number((await page.locator('#capChange').textContent()).replace('%','').replace(',','.'))<0);
   await page.locator('#currency button').last().click();assert.ok((await page.locator('#lastPrice').textContent()).includes('USD'));
   await page.locator('#refreshData').click();await page.waitForFunction(()=>!document.querySelector('#refreshData').disabled);
   assert.deepEqual(errors,[]);
   console.log('BOLT UI OK',width);
   await context.close();
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
