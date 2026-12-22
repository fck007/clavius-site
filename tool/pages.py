import re,io,base64,html as H,json
from PIL import Image
P='/home/claude/pg/shots/'; D='/home/claude/clavius-desk/docs/evidence/desk-brand-01/after/'; G='/home/claude/clavius-growth/docs/evidence/gcom-brand-02/'
def img(path,box=None,w=1200):
    i=Image.open(path).convert('RGB')
    if box: i=i.crop(box)
    if i.width>w: i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    b=io.BytesIO(); i.save(b,'JPEG',quality=74,optimize=True,progressive=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode(),i.width,i.height
APPS=[
('intelligence','Clavius Intelligence','Inteligência e apoio à decisão',
 'Saiba o que foi publicado, quando e onde.',
 'Pesquisa em fontes públicas com a prova junto de cada resultado. Para quem precisa decidir, responder ou relatar com base no que está registrado.',
 [('Fonte preservada','Cada trecho capturado fica guardado com origem, data de observação e identificador próprio.'),('Busca que leva à prova','Da pesquisa ao registro original em um clique.'),('Dossiê pronto para apresentar','Reúna as evidências de um tema em um documento para baixar, com as referências preservadas.')],
 'Assessorias, gabinetes, consultorias, jurídico e comunicação.',
 [(P+'intel-search.png',(0,0,1280,830),'Busca de evidências'),(P+'intel-detail.png',(0,0,1280,720),'Registro com a origem do trecho')],
 'Análise de mudanças ao longo do tempo, radar e perguntas em linguagem natural estão em desenvolvimento.'),
('certame','Clavius Certame','Licitações',
 'Menos edital perdido. Mais proposta com fundamento.',
 'Encontre oportunidades em fontes públicas de compras, acompanhe cada uma até a decisão e calcule antes de participar.',
 [('Radar de oportunidades','Itens do PNCP, Compras.gov.br e Banrisul filtrados pelo perfil da sua empresa.'),('Carteira da equipe','Etapa, responsável, prazo interno e pendências de cada item em um só lugar.'),('Conta antes do lance','Simulação de custos, logística e margem para saber até onde vale ir.'),('Evidência em cada item','Origem e registro da captura acompanham a oportunidade.')],
 'Fornecedores do poder público, distribuidoras e indústrias.',
 [(P+'certame-radar.png',(0,140,1280,1090),'Radar de oportunidades'),(P+'certame-carteira.png',(0,140,1280,915),'Carteira de acompanhamento')],
 'O Certame não dá lances e não substitui a leitura do edital.'),
('desk','Clavius Desk','Atendimento e operações',
 'Atendimento, agenda e pendências no mesmo lugar.',
 'Uma secretária digital para quem vive de atender e agendar. A inteligência artificial organiza e sugere; quem decide é a sua equipe.',
 [('O que precisa de você','A tela do dia separa o que está aguardando cliente, equipe ou decisão.'),('Agenda de verdade','Profissionais, salas e equipamentos no mesmo compromisso, sem sobreposição.'),('Conversa com contexto','Cada atendimento mantém seu histórico e o próximo passo.'),('Controle de acesso','Papéis por usuário e registro do que foi feito.')],
 'Clínicas, estética, prestadores de serviço e equipes com agenda compartilhada.',
 [(D+'brand-1440-light-overview.png',None,'Visão do dia'),(D+'brand-1440-light-agenda.png',None,'Agenda com recursos')],
 'A conexão com WhatsApp ainda não está disponível.'),
('leads','Clavius Leads','Prospecção comercial',
 'Fale com a empresa certa quando ela tem um motivo para ouvir.',
 'Prospecção entre empresas guiada por sinais públicos, como empresa recém-aberta ou município em emergência, no lugar de lista fria.',
 [('O motivo vem primeiro','Cada lead chega com o sinal que o gerou e uma pontuação.'),('Contato público','Busca do contato no que a própria empresa publica.'),('Você aprova antes de sair','O rascunho cita o motivo e só é enviado depois da revisão.'),('Envio com limites','Cota diária, respostas acompanhadas e lista de quem não deve ser contatado.')],
 'Empresas que vendem para outras empresas.',
 [(P+'leads-hoje.png',None,'O que depende de você hoje'),(P+'leads-lista.png',None,'Leads com o motivo de cada um')],
 'Os números exibidos nas telas são de demonstração e não representam resultado esperado.'),
('growth','Clavius Growth','Marketing e crescimento',
 'O marketing da semana decidido em poucos minutos.',
 'Pautas, campanhas e aprovações organizadas por marca, para o conteúdo sair com revisão e sem improviso.',
 [('Prioridades do dia','O que merece atenção aparece primeiro, sem abrir relatórios.'),('Calendário e campanhas','Conteúdo organizado por dia, produto, público e objetivo.'),('Aprovação do texto exato','Cada versão é revisada antes de ser dada como pronta.'),('Marcas separadas','Cada marca com o seu próprio conteúdo.')],
 'Lojas, pequenas empresas e quem cuida de várias marcas.',
 [(G+'1440-light-hoje.png',(0,86,1440,765),'Prioridades do dia'),(G+'1440-light-aprovacoes.png',(0,86,1440,765),'Aprovação de conteúdo')],
 'A publicação automática em redes sociais ainda não está disponível.'),
('governor','Clavius Model Governor','Governança de modelos de IA',
 'Seus aplicativos usam IA sem depender de um único fornecedor.',
 'Uma camada central que escolhe o modelo para cada tarefa, troca quando um falha e controla limites de uso.',
 [('Uma integração','O aplicativo pede a tarefa; o Governor escolhe o modelo.'),('Alternativa automática','Se um fornecedor falha ou atinge o limite, outro assume, quando houver rota configurada.'),('Chaves em um só lugar','Os aplicativos não precisam guardar chaves dos fornecedores.'),('Visão de uso','Sucessos, falhas e tempo de resposta por rota, sem registrar o conteúdo das conversas.')],
 'Empresas com um ou mais sistemas que usam inteligência artificial.',
 [(P+'governor.jpg',None,'Painel de rotas e uso')],
 'Indicado para implantação acompanhada; escopo definido em cada projeto.'),
]
def page(a,idx):
    k,name,cat,head,lead,feats,who,shots,note=a
    s=f'<article class="pv" id="pv-{k}" data-name="{H.escape(name)}" hidden><header class="pv-hero"><a class="pv-back" href="#ecossistema">Voltar às aplicações</a><p class="pv-name">{name} · {cat}</p><h1 class="display" tabindex="-1">{head}</h1><p class="pv-lead">{lead}</p><div class="pv-cta"><button type="button" class="btn" data-ask="cotação">Pedir cotação</button><button type="button" class="btn btn-2" data-ask="compra de acesso">Quero o acesso</button></div></header>'
    for n,(path,box,cap) in enumerate(shots):
        u,w,h=img(path,box)
        s+=f'<figure class="pv-shot"><img src="{u}" width="{w}" height="{h}" alt="{name}: {cap}" loading="lazy"><figcaption>{cap}. Tela do produto em ambiente de demonstração, com dados fictícios.</figcaption></figure>'
        if n==0:
            s+='<section class="pv-feats"><h2>O que ele faz</h2><dl>'+''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t,d in feats)+f'</dl><p class="pv-who"><strong>Para quem:</strong> {who}</p></section>'
    nx=APPS[(idx+1)%len(APPS)]
    s+=f'<section class="pv-end"><h2>Vamos conversar sobre o seu caso?</h2><p>{note} Preço, prazo e disponibilidade são informados na cotação.</p><div class="pv-cta"><button type="button" class="btn" data-ask="cotação">Pedir cotação</button><button type="button" class="btn btn-2" data-ask="demonstração">Ver uma demonstração</button></div><a class="pv-next" href="#/{nx[0]}">Próxima aplicação: {nx[1]}</a></section></article>'
    return s
CSS='''
#app-view{position:relative;z-index:2;padding:calc(var(--top) + 32px) var(--pad) 96px;min-height:100vh}
#app-view[hidden],.pv[hidden],html.pv-on main,html.pv-on .field{display:none!important}
.pv{max-width:1120px;margin:0 auto;animation:pvin .6s var(--ease)}
@keyframes pvin{from{opacity:0;transform:translateY(10px)}}
.pv-back,.pv-next{display:inline-flex;align-items:center;min-height:44px;font-weight:600;font-size:15px}
.pv-hero{padding:8px 0 56px;max-width:820px}
.pv-name{margin:32px 0 14px;font-weight:600;font-size:15px;color:var(--verdigris)}
.pv .display{font-size:clamp(36px,5vw,68px);outline:none}
.pv-lead{margin-top:24px;font-size:clamp(18px,1.5vw,21px);color:var(--graphite);max-width:52ch}
.pv-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.pv .btn{margin:0;border:1px solid var(--obsidian);cursor:pointer;font-family:var(--ui);justify-content:center}
.pv .btn-2{background:transparent;color:var(--ink)}
.pv .btn-2:hover{background:var(--white)}
.pv-shot{margin:0 0 72px}
.pv-shot img{display:block;width:100%;height:auto;border:1px solid var(--border);border-radius:12px;background:var(--white);box-shadow:0 24px 60px -36px rgba(17,20,22,.35)}
.pv-shot figcaption{margin-top:12px;font-size:14px;color:var(--muted)}
.pv h2{font-family:var(--serif);font-weight:400;font-size:clamp(28px,3vw,40px);line-height:1.15;margin:0 0 32px}
.pv-feats{margin-bottom:72px}
.pv-feats dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px 56px;margin:0}
.pv-feats dt{font-weight:700;font-size:17px;padding-top:16px;border-top:1px solid var(--border)}
.pv-feats dd{margin:6px 0 0;color:var(--muted);font-size:16px}
.pv-who{margin-top:40px;color:var(--graphite)}
.pv-end{border-top:1px solid var(--border);padding-top:64px}
.pv-end h2{margin-bottom:12px}
.pv-end p{color:var(--muted);max-width:60ch}
.pv-next{margin-top:48px}
.eco li>a.app .expand{margin-left:4px}
.eco a.app:hover .name{color:var(--verdigris)}
html.pv-on .nav a[aria-current="true"]::after{transform:scaleX(0)}
#ask{border:0;border-radius:14px;padding:28px;width:min(520px,calc(100vw - 32px));color:var(--ink);background:var(--white);box-shadow:0 30px 80px -20px rgba(17,20,22,.45)}
#ask::backdrop{background:rgba(17,20,22,.45)}
#ask h2{font-family:var(--serif);font-weight:400;font-size:26px;margin:0 0 16px;line-height:1.2}
#ask label{display:block;font-size:14px;font-weight:600;margin-top:12px}
#ask input,#ask textarea{display:block;width:100%;box-sizing:border-box;margin-top:6px;padding:11px 12px;border:1px solid #AAB2B4;border-radius:8px;font:400 16px var(--ui)}
#ask .pv-cta{margin-top:20px}
#ask .btn{margin:0;min-height:46px;border:1px solid var(--obsidian);cursor:pointer;font-family:var(--ui)}
#ask .btn-2{background:transparent;color:var(--ink)}
#ask .warn{font-size:14px;color:var(--muted);margin-top:14px}
@media(max-width:760px){.pv-feats dl{grid-template-columns:1fr}.pv-shot{margin-bottom:48px}.pv .pv-cta .btn{width:100%}}
'''
DLG='''<dialog id="ask" aria-labelledby="ask-t"><form method="dialog"><h2 id="ask-t">Falar com a Clavius</h2>
<label>Seu nome<input id="a-nome" autocomplete="name"></label><label>Empresa<input id="a-emp" autocomplete="organization"></label>
<label>Mensagem<textarea id="a-msg" rows="4"></textarea></label>
<div class="pv-cta"><button type="button" class="btn" id="a-send">Enviar por e-mail</button><button type="button" class="btn btn-2" id="a-copy">Copiar mensagem</button><button class="btn btn-2" value="x">Fechar</button></div>
<p class="warn" id="a-note" role="status"></p></form></dialog>'''
JS='''
(()=>{
// CONTATO COMERCIAL: preencher o e-mail e/ou o WhatsApp (só dígitos, com 55 e DDD)
const EMAIL='', WHATSAPP='';
const root=document.documentElement, view=document.getElementById('app-view'), home=document.title;
let current=null, homeY=0;
history.scrollRestoration='manual';
function route(){
  const m=location.hash.match(/^#\\/([a-z]+)/), pv=m&&document.getElementById('pv-'+m[1]);
  const was=current; current=pv||null;
  if(pv&&!was)homeY=scrollY;
  view.querySelectorAll('.pv').forEach(a=>a.hidden=a!==pv);
  view.hidden=!pv; root.classList.toggle('pv-on',!!pv);
  if(pv){document.title=pv.dataset.name+' | Clavius';root.style.scrollBehavior='auto';scrollTo(0,0);root.style.scrollBehavior='';pv.querySelector('h1').focus({preventScroll:true});}
  else{document.title=home;if(was){dispatchEvent(new Event('resize'));const t=location.hash.length>1&&document.getElementById(location.hash.slice(1));requestAnimationFrame(()=>{root.style.scrollBehavior='auto';t?t.scrollIntoView():scrollTo(0,homeY);root.style.scrollBehavior='';dispatchEvent(new Event('scroll'));});}}
}
addEventListener('hashchange',route); route();
const dlg=document.getElementById('ask'), $=id=>document.getElementById(id);
const text=()=>[$('a-msg').value,'',$('a-nome').value,$('a-emp').value].join('\\n').trim();
document.addEventListener('click',e=>{const b=e.target.closest('[data-ask]');if(!b)return;
  const app=current.dataset.name; dlg.dataset.subject=app+': '+b.dataset.ask;
  $('ask-t').textContent=dlg.dataset.subject; $('a-msg').value='Olá! Quero falar sobre '+b.dataset.ask+' do '+app+'.';
  $('a-send').textContent=WHATSAPP?'Enviar pelo WhatsApp':'Enviar por e-mail'; $('a-send').hidden=!(EMAIL||WHATSAPP);
  $('a-note').textContent=(EMAIL||WHATSAPP)?'':'Prévia: o canal comercial da Clavius ainda será informado.';
  dlg.showModal();});
$('a-send').addEventListener('click',()=>{const u=WHATSAPP?'https://wa.me/'+WHATSAPP+'?text='+encodeURIComponent(text()):'mailto:'+EMAIL+'?subject='+encodeURIComponent(dlg.dataset.subject)+'&body='+encodeURIComponent(text());open(u,'_blank','noopener');});
$('a-copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(text());$('a-note').textContent='Mensagem copiada.';}catch{$('a-msg').select();$('a-note').textContent='Selecione o texto e copie.';}});
})();
'''
s=open('/home/claude/b2/clavius-site-branch.html',encoding='utf-8').read()
for a in APPS:
    k,name,cat=a[:3]
    pat=re.compile(r'<details id="produto-%s" class="eco-detail">.*?</details>'%k,re.S)
    s,n=pat.subn(f'<a class="app" id="produto-{k}" href="#/{k}"><span class="name">{name}</span><span class="role">{cat if k!="certame" else "Compras públicas"}</span><svg class="ext" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg></a>',s); assert n==1,k
view='<div id="app-view" hidden>'+''.join(page(a,i) for i,a in enumerate(APPS))+'</div>'
s=s.replace('</style>',CSS+'</style>',1)
s=s.replace('<main id="conteudo">',view+'\n  <main id="conteudo">',1)
s=s.replace('</body>',DLG+'\n<script>'+JS+'</script>\n</body>')
open('/home/claude/pg/out/clavius-tecnologia-site.html','w',encoding='utf-8').write(s); print(len(s)//1024,'KB')
