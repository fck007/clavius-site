import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-I','-m','http.server','8765','--bind','127.0.0.1','-d','/home/claude/v4/out'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
U='http://127.0.0.1:8765'
try:
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome')
  for vw,vh in ((1366,768),(390,844)):
    g=b.new_page(viewport={'width':vw,'height':vh});err=[]
    g.on('pageerror',lambda e:err.append(str(e)));g.on('response',lambda r:r.status>=400 and err.append(f'{r.status} {r.url}'))
    g.goto(U+'/');g.wait_for_timeout(3000);g.screenshot(path=f'shots/home-{vw}.png')
    for i,y in enumerate((800,1600,2400)):
      g.evaluate(f"scrollTo(0,{y}*innerHeight/768)");g.wait_for_timeout(1500);g.screenshot(path=f'shots/home{i}-{vw}.png')
    print(vw,'home',g.evaluate("[claviusField.info().state.toFixed(2),document.getElementById('field').className,document.documentElement.scrollWidth-innerWidth]"))
    hrefs=g.evaluate("[...document.querySelectorAll('a.app')].map(a=>a.getAttribute('href'))")
    for h in hrefs:
      g.goto(U+h);g.wait_for_timeout(600);g.evaluate("document.querySelector('.deck').scrollIntoView()");g.wait_for_timeout(4500)
      r=g.evaluate("[document.title,document.querySelectorAll('h1').length,document.documentElement.scrollWidth-innerWidth,document.querySelector('.view.on')!=null]")
      g.screenshot(path=f"shots/app{h.strip('/')}-{vw}.png")
      g.locator('[data-ask]').first.click();o=g.evaluate("[document.getElementById('ask').open,document.getElementById('a-send').hidden]");g.keyboard.press('Escape')
      print(vw,h,r,o)
    print(vw,'erros',err);g.close()
  b.close()
finally: srv.terminate()
