import re,html as H
exec(open('/home/claude/v3/tool/scenes.py').read())
# textos comerciais da versão anterior
old=open('/home/claude/pg/tool/pages.py').read()
ns={'P':'','D':'','G':''}; exec(old[old.index('APPS=['):old.index('def page(')],ns); APPS=ns['APPS']
B='/home/claude/clavius-brand/precision/assets/'
def logo(k,theme):
    n='model-governor' if k=='governor' else k
    s=open(B+f'clavius-{n}-{theme}.svg').read()
    return re.sub(r'<title>.*?</title>','',s).replace('<svg ','<svg focusable="false" ',1)

def stage(k,name):
    nav,views=SCENES[k]
    side=''.join(f'<span data-nav="{n}">{n}</span>' for n in nav)
    navmap={'certame':['Radar','Carteira','Simulação'],'desk':['Hoje','Agenda','Atendimentos'],'leads':['Leads','Aprovação','Hoje'],'growth':['Hoje','Calendário','Aprovações'],'intelligence':['Busca','Evidência','Dossiê'],'governor':['Rotas','Visão geral','Quotas']}[k]
    vs=''.join(f'<div class="view" data-on="{navmap[i]}">{h}</div>' for i,(_,_,h,_) in enumerate(views))
    fls=''.join(f.replace('class="fl ',f'class="fl f{i} ') for i,(_,_,_,f) in enumerate(views))
    tabs=''.join(f'<button type="button" role="tab" aria-selected="false"><b>{t}</b><span>{c}</span><i></i></button>' for t,c,_,_ in views)
    return f'''<div class="stage" data-k="{k}"><div class="deck" aria-hidden="true"><div class="scaler"><div class="win">
<div class="side">{logo(k,"light")}<nav>{side}</nav><span class="demo">Demonstração</span></div><div class="vp">{vs}</div>
<svg class="cursor" viewBox="0 0 24 24"><path d="M4 2l16 11-7 1.2L9 21z"/></svg></div></div>{fls}</div>
<div class="tabs" role="tablist" aria-label="Partes de {name}">{tabs}</div>
<div class="stage-foot"><p>Cena animada da interface com dados fictícios. A versão em uso pode variar.</p><button type="button" class="pause">Pausar</button></div></div>'''

def page(a,i):
    k,name,cat,h1,lead,feats,who,_,note=a
    nx=APPS[(i+1)%len(APPS)]
    fe=''.join(f'<li class="rv"><h3>{t}</h3><p>{d}</p></li>' for t,d in feats)
    return f'''<article class="pv" id="pv-{k}" data-name="{H.escape(name)}" hidden>
<header class="pv-hero"><a class="pv-back" href="#ecossistema">Voltar às aplicações</a>
<div class="lock" role="img" aria-label="{name}">{logo(k,"light")}</div>
<h1 class="display" tabindex="-1">{h1}</h1><p class="pv-lead">{lead}</p>
<div class="pv-cta"><button type="button" class="btn" data-ask="cotação">Pedir cotação</button><button type="button" class="btn btn-2" data-ask="compra de acesso">Quero o acesso</button></div></header>
{stage(k,name)}
<section class="pv-feats"><h2 class="rv">{"O que muda na rotina"}</h2><ul>{fe}</ul><p class="pv-who rv"><strong>Para quem:</strong> {who}</p></section>
<section class="pv-end"><div class="rv"><h2>Vamos conversar sobre o seu caso?</h2><p>{note.replace("Os números exibidos nas telas","Os números das cenas")} Preço, prazo e disponibilidade são informados na cotação.</p>
<div class="pv-cta"><button type="button" class="btn" data-ask="cotação">Pedir cotação</button><button type="button" class="btn btn-2" data-ask="demonstração">Ver uma demonstração</button></div></div>
<a class="pv-next" href="#/{nx[0]}"><small>Próxima aplicação</small>{nx[1]}</a></section></article>'''

src=open('/home/claude/pg/out/clavius-tecnologia-site.html',encoding='utf-8').read()
# parte da versão anterior: troca as páginas e o estilo delas, mantém home, diálogo e rotas
a=src.index('<div id="app-view" hidden>'); b=src.index('<main id="conteudo">')
src=src[:a]+'<div id="app-view" hidden>'+''.join(page(x,i) for i,x in enumerate(APPS))+'</div>\n  '+src[b:]
a=src.index('\n#app-view{'); b=src.index('.eco li>a.app .expand')
CSS=open('/home/claude/v3/tool/pv.css').read(); JS=open('/home/claude/v3/tool/pv.js').read()
src=src[:a]+'\n'+CSS+'\n'+src[b:]
src=src.replace('</body>','<script>\n'+JS+'\n</script>\n</body>')
assert 'data:image/jpeg' not in src
open('/home/claude/v3/out/clavius-tecnologia-site.html','w',encoding='utf-8').write(src); print(len(src)//1024,'KB')
