import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e,flush=True))
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(1500);await pg.evaluate("()=>document.querySelector('#title').classList.remove('on')")
    for a in sys.argv[1:]:
      nm,v,w=a.split(',')
      await pg.evaluate(f"()=>{{window.__show('{nm}'{(',\''+v+'\'') if v else ''});window.__fin();}}")
      await pg.wait_for_timeout(int(w))
      await pg.screenshot(path=f'/tmp/s_{nm}_{v}.png')
    await b.close()
asyncio.run(main())
