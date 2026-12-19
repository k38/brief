import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':390,'height':760},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(2500)
    await pg.click('#bB');await pg.wait_for_timeout(400)
    vs=await pg.evaluate("[...document.querySelectorAll('#card button[data-v]')].map(b=>b.dataset.v+':'+b.innerText.replace(/\\n/g,' '))")
    print(vs)
    for v in sys.argv[1:]:
      await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(2000)
      await pg.click('#bB');await pg.wait_for_timeout(300);await pg.click(f'#card button[data-v={v}]')
      for step in range(400):
        if await pg.is_visible('#dlg.on'): await pg.click('#dlg',position={'x':200,'y':300});await pg.wait_for_timeout(50);continue
        if await pg.is_visible('#chap.on'): await pg.click('#chap');await pg.wait_for_timeout(200);continue
        if await pg.is_visible('#card.on'):
          t=await pg.inner_text('#card')
          if 'はじめる' in t: await pg.click('#card button');await pg.wait_for_timeout(2500);break
          await pg.click('#card button');await pg.wait_for_timeout(300);continue
        await pg.wait_for_timeout(200)
      await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/tmp/u_{v}.png')
    print(errs)
asyncio.run(main())
