import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':390,'height':760})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(2000)
    await pg.evaluate("document.querySelector('#title').classList.remove('on');window.__show('curia');window.__fin()");await pg.wait_for_timeout(1500)
    await pg.add_script_tag(content="(function w(){const u=document.querySelector('#wk u'),b=document.querySelector('#wk .wkgo');if(u&&b&&!b.disabled&&parseFloat(u.style.left)>=82)b.click();requestAnimationFrame(w);})();window.__wd=false;window.__works.curia().then(()=>window.__wd=true);")
    for i in range(40):
      if await pg.locator('.opt[data-v=pillar]').count():break
      await pg.wait_for_timeout(500)
    await pg.screenshot(path='/tmp/wk26_wall.png')
    await pg.click('.opt[data-v=pillar]');await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/wk26_ng.png');await pg.click('#wk button');await pg.wait_for_timeout(500)
    await pg.screenshot(path='/tmp/wk26_q.png');await pg.click('.opt[data-v=ok]');await pg.wait_for_timeout(3500)
    await pg.screenshot(path='/tmp/wk26_q2.png');await pg.click('.opt[data-v=rows]');await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/wk26_ng2.png');await pg.click('#wk button');await pg.wait_for_timeout(500);await pg.click('.opt[data-v=ok]')
    for i in range(60):
      if await pg.locator('#wk .wkgo:has-text("つぎへ")').count():break
      await pg.wait_for_timeout(1000)
    await pg.screenshot(path='/tmp/wk26_end.png')
    await pg.click('#wk .wkgo');await pg.wait_for_timeout(500)
    print('done',await pg.evaluate("window.__wd"),await pg.evaluate("1"),errs)
asyncio.run(main())
