const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const br=await chromium.launch();const jobs=JSON.parse(process.argv[2]);
await Promise.all(jobs.map(async([n,q])=>{const pg=await br.newPage({viewport:{width:400,height:300}});await pg.goto('http://localhost:8791/ship.html?'+q);
await pg.waitForFunction('window.__done',null,{timeout:100000});console.log(n,await pg.evaluate('window.__err||JSON.stringify(__out)'));
const d=await pg.evaluate('window.__png');if(d)fs.writeFileSync(n+'.png',Buffer.from(d.split(',')[1],'base64'))}));await br.close()})()
