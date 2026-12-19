import asyncio,json,sys
from playwright.async_api import async_playwright
SAVE={'clear':{},'best':{},'seen':{'ev':{},'pp':{},'intro':1},'snd':1}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e,flush=True))
    await pg.goto('http://localhost:8765/test.html?debug=1')
    await pg.evaluate("s=>localStorage.setItem('gallia_v1',s)",json.dumps(SAVE))
    await pg.reload();await pg.wait_for_timeout(1500)
    await pg.click('#bB');await pg.wait_for_timeout(500)
    await pg.click(f'button[data-v={sys.argv[1]}]');await pg.wait_for_timeout(3000)
    if sys.argv[1].startswith('b'):
      for k in range(12):
        if await pg.locator('#card.on').count():break
        await pg.mouse.click(200,650);await pg.wait_for_timeout(300)
      await pg.click('#card button');await pg.wait_for_timeout(3500)
      await pg.evaluate("window.__win('ok');0");await pg.wait_for_timeout(7000);await pg.click('#rgo',timeout=60000);await pg.wait_for_timeout(2500)
    shots=sys.argv[3].split(',') if len(sys.argv)>3 else []
    last=None
    for i in range(int(sys.argv[2])):
      if await pg.locator('#wk.on').count() or await pg.locator('#card.on').count():print('-- work/card');break
      r=await pg.evaluate("()=>[document.querySelector('#dnm').hidden?'':document.querySelector('#dnm').textContent,document.querySelector('#dtx').textContent,window.__bgm.want,document.body.classList.contains('fb')]")
      if r!=last:print(i,r,flush=True);last=r
      if str(i) in shots:await pg.wait_for_timeout(1200);await pg.screenshot(path=f'/tmp/tx_{sys.argv[1]}_{i}.png')
      await pg.mouse.click(200,650);await pg.wait_for_timeout(200);await pg.mouse.click(200,650);await pg.wait_for_timeout(900)
    await b.close()
asyncio.run(main())
