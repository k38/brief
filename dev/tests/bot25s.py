import asyncio
from playwright.async_api import async_playwright
PICK="""()=>{const {U,F,S}=window.__gal();const r=U.find(u=>u.side==='r'&&!u.gone&&!u.done);if(!r)return null;return [r.x,r.y]}"""
DEST="""()=>{const {U,S,F}=window.__gal();if(!S.R)return null;const u=S.sel;const es=U.filter(e=>!e.gone&&e.side==='e');let best=null;
const pl=es.filter(e=>e.kind==='pomp'||e.kind==='pompL');
for(const k of S.R.keys()){const [x,y]=k.split(',').map(Number);let s;
 const dE=Math.min(...es.map(e=>Math.abs(e.x-x)+Math.abs(e.y-y)));
 if(u.id==='bog'&&!F.mcamp){s=Math.min(...[[0,0],[1,0],[0,1]].map(([cx,cy])=>Math.abs(cx-x)+Math.abs(cy-y)));}
 else if(u.id==='cae'){s=Math.abs(x-3)+Math.abs(y-(F.mcamp?4:6));}
 else if(!F.mcamp){const nf=es.filter(e=>e.kind!=='pomp'&&e.kind!=='pompL'&&e.y>=3);s=nf.length?Math.min(...nf.map(e=>Math.abs(e.x-x)+Math.abs(e.y-y))):Math.abs(y-5);if(s===0)s=99;}
 else if(pl.length){s=Math.min(...pl.map(e=>Math.abs(e.x-x)+Math.abs(e.y-y)));if(s===0)s=99;}
 else{s=dE===0?99:dE;}
 if(!best||s<best.s)best={s,x,y};}return [best.x,best.y]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':390,'height':760})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(500)
    await pg.evaluate("localStorage.setItem('gallia_v1',JSON.stringify({clear:{arar:true,bibracte:true,ariovistus:true,sabis:true,veneti:true,britain:true,thames:true},best:{}}))")
    await pg.reload();await pg.wait_for_timeout(2500)
    await pg.click('#bB');await pg.wait_for_timeout(300);await pg.click('#card button[data-v=b25]')
    box=None
    async def tile(x,y):
      xy=await pg.evaluate(f"()=>{{const g=window.__gal();return g.scr(g.wp({x},{y}))}}")
      await pg.mouse.click(xy[0],xy[1]-4);await pg.wait_for_timeout(450)
    shots=0
    for step in range(1500):
      if await pg.is_visible('#dlg.on'):
        if shots<3 and step>5: await pg.wait_for_timeout(900);await pg.screenshot(path=f'/tmp/ev{shots}.png');shots+=1
        await pg.click('#dlg',position={'x':200,'y':300});await pg.wait_for_timeout(60);continue
      if await pg.is_visible('#res.on'):
        await pg.wait_for_timeout(5000);await pg.screenshot(path='/tmp/res3.png');print('RES',(await pg.inner_text('#rb')).replace('\n',' '),flush=True);await pg.click('#rgo');continue
      if await pg.is_visible('#chap.on'):
        await pg.screenshot(path=f'/tmp/chap{step}.png');await pg.click('#chap');await pg.wait_for_timeout(300);continue
      if await pg.is_visible('#card.on'):
        t=await pg.inner_text('#card')
        if 'はじめる' in t: await pg.click('#card button');await pg.wait_for_timeout(1500);await pg.add_style_tag(content='#dbgB{display:none!important}');continue
        if '第25章　完' in t: print('END25',t.replace('\n',' ')[:200],flush=True);break
        if '序章　完' in t:
          print('PROLOGUE',t.replace('\n',' ')[:160],flush=True);await pg.screenshot(path='/tmp/pend.png');await pg.click('#card button[data-v=next]');await pg.wait_for_timeout(800);continue
        print('END',t.replace('\n',' ')[:200]);await pg.screenshot(path='/tmp/end.png');break
      if step%20==0: await pg.screenshot(path="/tmp/dbg.png")
      st=await pg.evaluate("()=>{const g=window.__gal();return [g.S.phase,g.S.mode,g.S.busy,g.F.turn]}")
      if st[3]!=getattr(main,'lt',None):
        main.lt=st[3];print('T',st[3],await pg.evaluate("()=>window.__gal().U.filter(u=>!u.gone).map(u=>u.id+'@'+u.x+','+u.y+':'+u.hp).join(' ')"),flush=True)
      if st[0]!='p' or st[2]: await pg.wait_for_timeout(400);continue
      if st[1]=='idle':
        r=await pg.evaluate(PICK)
        if not r:
          if await pg.is_enabled('#end'): await pg.click('#end')
          else:
            await pg.wait_for_timeout(500);continue
            print('STUCK',await pg.evaluate("()=>{const g=window.__gal();return [g.S.phase,g.S.mode,g.S.busy,g.F.turn,g.U.filter(u=>u.side==='r').map(u=>u.id+(u.done?'d':'')+(u.gone?'g':'')).join(' ')]}"),errs,flush=True);await pg.screenshot(path='/tmp/stuck.png');break
          continue
        await tile(*r)
        d=await pg.evaluate(DEST)
        if d: await tile(*d)
        if step in (2,30,60,90,130): await pg.screenshot(path=f'/tmp/b{step}.png')
        btns=await pg.eval_on_selector_all('#panel button','b=>b.map(x=>x.dataset.a)')
        if 'feint' in btns:
          await pg.click('#panel button[data-a=feint]');await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/feint.png');continue
        if 'sally' in btns and (await pg.evaluate('()=>window.__gal().F.turn'))>=3:
          await pg.click('#panel button[data-a=sally]');await pg.wait_for_timeout(2500);await pg.screenshot(path='/tmp/sally.png');continue
        if 'rally' in btns and await pg.evaluate('()=>!!window.__gal().F.mcamp'):
          await pg.click('#panel button[data-a=rally]');await pg.wait_for_timeout(2500);continue
        if 'pila' in btns:
          await pg.click('#panel button[data-a=pila]');await pg.wait_for_timeout(200)
          ok=await pg.query_selector('#panel button[data-a=ok]')
          if not ok:
            tg=await pg.evaluate("()=>{const t=window.__gal().S.targets.find(e=>e.shield)||window.__gal().S.targets[0];return [t.x,t.y]}");await tile(*tg)
          await pg.click('#panel button[data-a=ok]');await pg.wait_for_timeout(1800)
        elif 'atk' in btns:
          await pg.click('#panel button[data-a=atk]');await pg.wait_for_timeout(200)
          ok=await pg.query_selector('#panel button[data-a=ok]')
          if not ok:
            tg=await pg.evaluate("()=>{const t=window.__gal().S.targets.sort((a,b)=>a.hp-b.hp)[0];return [t.x,t.y]}");await tile(*tg)
          await pg.click('#panel button[data-a=ok]');await pg.wait_for_timeout(1500)
        elif 'stake' in btns:
          await pg.click('#panel button[data-a=stake]');await pg.wait_for_timeout(1200)
        elif 'wait' in btns:
          await pg.click('#panel button[data-a=wait]');await pg.wait_for_timeout(300)
        else:
          if await pg.is_enabled('#end'): await pg.click('#end')
          else: print('STUCK2',btns,flush=True);await pg.screenshot(path='/tmp/stuck.png');break
      else:
        await pg.wait_for_timeout(300)
    print('errs',errs,await pg.evaluate("()=>{const g=window.__gal();return [g.F,g.U.filter(u=>!u.gone).map(u=>u.id+':'+u.hp)]}"))
    await b.close()
asyncio.run(main())
