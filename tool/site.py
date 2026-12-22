import re,json,shutil,pathlib,base64,urllib.parse,html as H
ROOT=pathlib.Path(__file__).resolve().parent; OUT=ROOT.parent/'out'
DOM='https://clavius.dpdns.org'; MAIL='contato@clavius.dpdns.org'; DATE='2026-12-22'
src=(ROOT/'base.html').read_text(encoding='utf-8')
css=''.join(re.findall(r'<style>(.*?)</style>',src,re.S))
js=re.findall(r'<script>(.*?)</script>',src,re.S); field,router,pv=js
av=src[src.index('<div id="app-view" hidden>')+len('<div id="app-view" hidden>'):src.index('<main id="conteudo">')]
av=av[:av.rindex('</div>')]
arts={re.search(r'id="pv-(\w+)"',p).group(1):p for p in re.split(r'(?=<article class="pv" )',av) if p.strip()}
header=re.search(r'<a class="skip".*?</header>',src,re.S).group(0)
main=re.search(r'<main id="conteudo">.*?</main>',src,re.S).group(0)
foot=re.search(r'<footer class="foot">.*?</footer>',src,re.S).group(0)
dlg=re.search(r'<dialog id="ask".*?</dialog>',src,re.S).group(0)
canvas=re.search(r'<canvas id="field".*?</canvas>',src).group(0)
icon=re.search(r'<link rel="icon" href="(data:[^"]+)"',src).group(1)
logo=re.search(r'<img src="(data:image/svg\+xml[^"]+)" alt="Clavius"',header).group(1)
def undata(u):
    meta,d=u.split(',',1); return base64.b64decode(d) if meta.endswith(';base64') else urllib.parse.unquote_to_bytes(d)
# slug, título, descrição
META={
'intelligence':('intelligence','Clavius Intelligence: pesquisa em fontes públicas com prova','Saiba o que foi publicado, quando e onde. Pesquisa em fontes públicas com a evidência junto de cada resultado, para decidir e responder com base.'),
'certame':('certame','Clavius Certame: radar de licitações e cálculo de proposta','Encontre licitações em fontes públicas de compras, acompanhe cada oportunidade até a decisão e calcule o preço antes de participar.'),
'desk':('desk','Clavius Desk: atendimento, agenda e secretária digital','Atendimento, agenda e pendências no mesmo lugar. Secretária digital com inteligência artificial para clínicas, estética e prestadores de serviço.'),
'leads':('leads','Clavius Leads: prospecção B2B por sinais públicos','Prospecção entre empresas guiada por sinais públicos, como empresa recém-aberta ou município em emergência, no lugar de lista fria.'),
'growth':('growth','Clavius Growth: calendário e aprovação de marketing','Pautas, campanhas e aprovações de conteúdo organizadas por marca. O marketing da semana decidido em poucos minutos.'),
'governor':('model-governor','Clavius Model Governor: governança de modelos de IA','Camada central que escolhe o modelo de IA para cada tarefa, troca quando um falha e controla limites de uso, sem depender de um fornecedor.'),
}
NAMES={k:re.search(r'data-name="([^"]+)"',a).group(1) for k,a in arts.items()}
def links(t):
    t=re.sub(r'href="#/(\w+)"',lambda m:f'href="/{META[m.group(1)][0]}/"',t)
    return t
ORG={"@type":"Organization","@id":DOM+"/#empresa","name":"Clavius Tecnologia","legalName":"CLAVIUS TECNOLOGIA LTDA","url":DOM+"/","logo":DOM+"/icon-512.png","image":DOM+"/og.png","email":MAIL,"taxID":"52.282.903/0001-06","foundingDate":"2023-09-22","address":{"@type":"PostalAddress","addressLocality":"Uruguaiana","addressRegion":"RS","addressCountry":"BR"},"areaServed":"BR","contactPoint":{"@type":"ContactPoint","email":MAIL,"contactType":"sales","availableLanguage":"pt-BR"},"description":"Empresa brasileira de tecnologia com atuação em software, automação e inteligência aplicada."}
def head(path,title,desc,ld,robots='index,follow,max-image-preview:large'):
    url=DOM+path; e=lambda s:H.escape(s,quote=True)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F6F7F5">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-96.png" sizes="96x96" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Clavius Tecnologia">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{DOM}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Clavius Tecnologia">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False)}</script>
</head>
<body>
'''
footer=foot.replace('CNPJ 52.282.903/0001-06',f'CNPJ 52.282.903/0001-06 · <a href="mailto:{MAIL}">{MAIL}</a>')
def write(p,s):
    f=OUT/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_bytes(s if isinstance(s,bytes) else s.encode())
shutil.rmtree(OUT,ignore_errors=True)
# início
desc='Clavius Tecnologia, de Uruguaiana (RS): software, automação e inteligência aplicada a operações reais. Licitações, atendimento, prospecção, marketing e IA.'
ld=[ORG,{"@type":"WebSite","@id":DOM+"/#site","url":DOM+"/","name":"Clavius Tecnologia","inLanguage":"pt-BR","publisher":{"@id":DOM+"/#empresa"}}]
write('index.html',head('/','Clavius Tecnologia: software, automação e inteligência aplicada',desc,ld)+links(header)+'\n'+canvas+'\n'+links(main)+'\n'+footer+'\n<script src="/assets/home.js"></script>\n</body>\n</html>\n')
# aplicações
h=header.replace('href="#inicio"','href="/"'); h=re.sub(r'href="#(atuacao|ecossistema|registro|empresa)"',r'href="/#\1"',h)
for k,a in arts.items():
    slug,title,d=META[k]; path=f'/{slug}/'
    a=a.replace(' data-name=',' data-name=',1).replace('" hidden>','">',1).replace('href="#ecossistema"','href="/#ecossistema"')
    a=a.replace('<div class="deck" aria-hidden="true">','<div class="deck" aria-hidden="true" data-nosnippet>')
    ld=[ORG,{"@type":"SoftwareApplication","name":NAMES[k],"url":DOM+path,"description":d,"applicationCategory":"BusinessApplication","operatingSystem":"Web","inLanguage":"pt-BR","publisher":{"@id":DOM+"/#empresa"}},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Clavius Tecnologia","item":DOM+"/"},{"@type":"ListItem","position":2,"name":NAMES[k],"item":DOM+path}]}]
    write(f'{slug}/index.html',head(path,title,d,ld)+h+f'\n<main id="conteudo"><div id="app-view">{links(a)}</div></main>\n'+footer+'\n'+dlg+'\n<script src="/assets/app.js"></script>\n</body>\n</html>\n')
# 404
write('404.html',head('/404.html','Página não encontrada | Clavius','O endereço não existe.',[ORG],'noindex')+h+'\n<main id="conteudo"><div id="app-view"><article class="pv"><header class="pv-hero"><h1 class="display">Página não encontrada.</h1><p class="pv-lead">O endereço pode ter mudado.</p><div class="pv-cta"><a class="btn" href="/">Ir para o início</a></div></header></article></div></main>\n'+footer+'\n<script src="/assets/app.js"></script>\n</body>\n</html>\n')
# scripts
menu='''(()=>{
const top=document.getElementById('top'),btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
const set=o=>{btn.setAttribute('aria-expanded',String(o));nav.classList.toggle('open',o);top.classList.toggle('menu',o);btn.querySelector('.menu-label').textContent=o?'Fechar':'Menu';};
btn.addEventListener('click',()=>set(btn.getAttribute('aria-expanded')!=='true'));
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){set(false);btn.focus();}});
matchMedia('(max-width: 900px)').addEventListener('change',()=>set(false));
const s=()=>top.classList.toggle('scrolled',scrollY>8);addEventListener('scroll',s,{passive:true});s();
const y=document.getElementById('ano');if(y)y.textContent=new Date().getFullYear();
})();
'''
contact='''(()=>{
const EMAIL=%s;
const dlg=document.getElementById('ask'),$=id=>document.getElementById(id),pg=document.querySelector('.pv');
if(!dlg)return;
const text=()=>[$('a-msg').value,'',$('a-nome').value,$('a-emp').value].join('\\n').trim();
document.addEventListener('click',e=>{const b=e.target.closest('[data-ask]');if(!b)return;
  const app=pg.dataset.name;dlg.dataset.subject=app+': '+b.dataset.ask;$('ask-t').textContent=dlg.dataset.subject;
  $('a-msg').value='Olá! Quero falar sobre '+b.dataset.ask+' do '+app+'.';$('a-note').textContent='Ou escreva para '+EMAIL;dlg.showModal();});
$('a-send').addEventListener('click',()=>{location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(dlg.dataset.subject)+'&body='+encodeURIComponent(text());});
$('a-copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(text());$('a-note').textContent='Mensagem copiada. Envie para '+EMAIL;}catch{$('a-msg').select();$('a-note').textContent='Selecione o texto e copie.';}});
})();
'''%json.dumps(MAIL)
write('assets/site.css',css+'\n.foot-meta a{color:inherit}\n')
write('assets/home.js',field)
write('assets/app.js',menu+pv+'\n'+contact)
write('CNAME','clavius.dpdns.org\n'); write('.nojekyll','')
write('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n')
urls=['/']+[f'/{META[k][0]}/' for k in arts]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)+'</urlset>\n')
write('favicon.svg',undata(icon))
# imagens a partir do símbolo e do logo oficiais
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    def shot(name,w,h,img,wd):
        g=b.new_page(viewport={'width':w,'height':h}); g.set_content(f'<body style="margin:0;width:{w}px;height:{h}px;display:grid;place-items:center;background:#F6F7F5"><img src="{img}" style="width:{wd}px">'); g.wait_for_timeout(200); write(name,g.screenshot()); g.close()
    for n,s in (('favicon-96.png',96),('apple-touch-icon.png',180),('icon-512.png',512)): shot(n,s,s,icon,int(s*.8))
    shot('og.png',1200,630,logo,620); b.close()
print(*sorted(str(f.relative_to(OUT))+f' {f.stat().st_size//1024}K' for f in OUT.rglob('*') if f.is_file()),sep='\n')
