import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=await b.new_page(viewport={'width':390,'height':760})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(1000)
    await pg.evaluate("d=>localStorage.setItem('gallia_v1',d)",open('/tmp/save.json').read())
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(2000)
    await pg.evaluate("document.querySelector('#title').classList.remove('on');document.querySelector('.recb').click()");await pg.wait_for_timeout(800)
    await pg.click('#rbody .chips button:last-child');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/tmp/chart26.png',full_page=False)
    await pg.evaluate("document.querySelector('#rbody').scrollTop=400");await pg.wait_for_timeout(300)
    await pg.screenshot(path='/tmp/chart26b.png')
    print(errs)
asyncio.run(main())
