import { chromium } from '../../../tests/playwright_resolve.mjs';
const base='file:///home/user/alaskaaicarousels/out/2026-12-23/site/';
const b=await chromium.launch();
for (const [name,path,w,h] of [['docket_phone','docket/ferc-cook-inlet-lng-import-terminal/index.html',390,844],['petersburg_phone','docket/petersburg-data-center-moratorium/index.html',390,844],['gas_phone','gas-watch/index.html',390,844],['home_desk','index.html',1440,900]]) {
  const p=await b.newPage({viewport:{width:w,height:h}});
  await p.goto(base+path); await p.waitForTimeout(800);
  await p.screenshot({path:`/home/user/alaskaaicarousels/out/2026-12-23/work/shots/${name}.png`});
  await p.close();
}
await b.close();
