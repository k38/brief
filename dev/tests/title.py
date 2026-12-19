import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=await b.new_page(viewport={'width':390,'height':760})
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(3500);await pg.screenshot(path='/tmp/title.png')
asyncio.run(main())
