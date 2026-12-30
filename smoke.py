from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROME'),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':844});t.set_default_timeout(5500)
 t.on('pageerror',lambda e:print(e,flush=True))
 t.goto('http://127.0.0.1:8777/index.html')
 t.click('.gold')
 for i in range(15):t.locator('main button').first.click()
 t.wait_for_selector('.art img')
 print('live test', t.locator('.art img').get_attribute('alt'),flush=True)
 for i in range(12):
  for j in range(2):
   for h in range(3):
    t.evaluate("""([i,j,h])=>{window.orig=window.orig||rank;rank=()=>{let x=orig(a);x.list.sort((a,b)=>(b[0]===i)-(a[0]===i));x.v=[[10,4,3,4,1,4,5,5],[4,3,4,4,3,4,5,9],[4,4,4,4,5,5,5,5]][h];return x};a=a.slice(0,12).concat(j,1-j,j);render()}""",[i,j,h])
    t.wait_for_selector('.art img')
    key=f'{i+1:02}'+ 'AB'[j]
    assert t.locator('.art img').get_attribute('data-poster')==key
    assert t.locator('.art img').get_attribute('data-badge')==['','hidden-intl','hidden-general'][h]
    if (i,j,h)==(3,1,1):
     with t.expect_download() as dl:t.click('.art a')
     dl.value.save_as('/tmp/sample.png')
 print('72 passed',flush=True)
 t.goto('http://127.0.0.1:8777/editor.html')
 with t.expect_download(timeout=30000) as dl:t.click('#save')
 dl.value.save_as('/tmp/edited.html')
 t.context.set_offline(True)
 for file in ['/tmp/edited.html']+sys.argv[1:]:
  t.goto(Path(file).resolve().as_uri());t.evaluate("()=>{for(let i=0;i<16;i++)document.querySelector('main button').click()}");t.wait_for_selector('.art img');print('offline ok',file,flush=True)
