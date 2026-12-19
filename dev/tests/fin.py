import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=await b.new_page(viewport={'width':390,'height':760})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(1500);await pg.evaluate("()=>document.querySelector('#title').classList.remove('on')")
    await pg.evaluate("()=>{window.__show('map','gaul50');}");await pg.wait_for_timeout(2500);await pg.evaluate("()=>{window.__show('rubicon');}");await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>{window.__show('map','fin');}")
    t=0
    for ms in [1500,4500,13000]:
      await pg.wait_for_timeout(ms-t);t=ms;await pg.screenshot(path=f'/tmp/fin_{ms}.png')
    print(errs)
asyncio.run(main())
