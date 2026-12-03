import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {readFileSync} from 'node:fs';
const server=spawn('python3',['-m','http.server','8765','--directory','_site'],{stdio:'ignore'});let browser;
try{
 for(let j=0;j<30;j++){try{if((await fetch('http://127.0.0.1:8765/')).ok)break}catch{}await new Promise(r=>setTimeout(r,200))}
 const data=JSON.parse(readFileSync('_site/index.json','utf8')),sample=data.find(i=>i.type==='Prompt'&&i.copy&&i.title.includes('Morning work dashboard')&&i.platforms.includes('ChatGPT'))||data.find(i=>i.type==='Prompt'&&i.copy);
 browser=await chromium.launch();const context=await browser.newContext({permissions:['clipboard-read','clipboard-write'],acceptDownloads:true});const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8765/');await page.locator('.resource').first().waitFor();assert.match(await page.locator('#count').textContent(),/\d+ of \d+ resources/);
 await page.locator('#query').fill(sample.title);await page.locator('#platform').selectOption(sample.platforms[0]);await page.locator('#type').selectOption('Prompt');await page.locator('#topic').selectOption(sample.topics[0]);
 assert.ok(await page.locator('.resource').count()>0);
 await page.reload();await page.locator('.resource').first().waitFor();assert.equal(await page.locator('#query').inputValue(),sample.title);assert.equal(await page.locator('#platform').inputValue(),sample.platforms[0]);
 await page.locator('.resource').filter({has:page.getByRole('button',{name:sample.title,exact:true})}).getByRole('button',{name:'View resource'}).click();assert.equal(await page.locator('dialog').evaluate(e=>e.open),true);
 await page.locator('dialog').getByRole('button',{name:'Copy prompt'}).click();assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),sample.copy);
 const downloadPromise=page.waitForEvent('download');await page.getByRole('button',{name:'Download Markdown'}).click();assert.match((await downloadPromise).suggestedFilename(),/\.md$/);
 await page.keyboard.press('Escape');assert.equal(await page.locator('dialog').evaluate(e=>e.open),false);
 await page.locator('#reset').click();assert.equal(await page.locator('#query').inputValue(),'');await page.locator('#sort').selectOption('az');if(data.length>24){await page.locator('#more').click();assert.ok(await page.locator('.resource').count()>24)}
 await page.locator('#query').fill('zzzzzz-no-resource');assert.equal(await page.locator('#empty').isVisible(),true);
 await page.locator('#reset').click();await page.locator('#theme').click();assert.ok(await page.locator('html').getAttribute('data-theme'));await page.setViewportSize({width:390,height:844});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert.deepEqual(errors,[]);
 console.log('Browser tests passed: search, combined facets, URL, detail, copy, download, reset, sort, pagination, theme, mobile.');
}finally{if(browser)await browser.close();server.kill()}