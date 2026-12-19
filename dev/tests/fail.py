import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=await b.new_page(viewport={'width':390,'height':760})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    for i,(bn,ev) in enumerate([('b20',"window.__win('unrest');0"),('b22',"window.__win('senate');0"),('b21',"window.__lose('カエサルが退いた');0"),('b5',"window.__win('unrest');0")]):
      await pg.goto('http://localhost:8765/test.html?debug=1');await pg.evaluate("localStorage.setItem('gallia_v1',JSON.stringify({clear:{},best:{},seen:{ev:{},pp:{},intro:1},snd:1}))");await pg.reload();await pg.wait_for_timeout(1500)
      await pg.click('#bB');await pg.wait_for_timeout(500);await pg.click(f'button[data-v={bn}]');await pg.wait_for_timeout(3000)
      for k in range(15):
        if await pg.locator('#card.on').count():break
        await pg.mouse.click(200,650);await pg.wait_for_timeout(300)
      await pg.click('#card button');await pg.wait_for_timeout(3500)
      await pg.evaluate(ev);await pg.wait_for_timeout(6000)
      for k in range(25):
        if await pg.locator('#res.on #rgo.on').count():await pg.click('#rgo');await pg.wait_for_timeout(800)
        if await pg.locator('#card.on').count():break
        await pg.mouse.click(200,650);await pg.wait_for_timeout(700)
      await pg.wait_for_timeout(600);await pg.screenshot(path=f'/tmp/fail{i}.png');print(i,flush=True)
    print(errs)
    await b.close()
asyncio.run(main())
