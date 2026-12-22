# Cenas da interface. Cada vista: (rótulo, legenda, html, flutuante)
def A(d): return f'class="a" style="--d:{d}s"'
def kpis(items,d=.1):
    return '<div class="k">'+''.join(f'<div class="kc a" style="--d:{d+i*.08:.2f}s"><small>{l}</small><b data-n="{v}">{v}</b></div>' for i,(l,v) in enumerate(items))+'</div>'
def rows(items,d=.3,sel=0,cur=None):
    o='<ul class="rl">'
    for i,(t,s,chip,tone) in enumerate(items):
        o+=f'<li class="a{" sel" if i==sel else ""}" style="--d:{d+i*.11:.2f}s"{" data-cur" if cur==i else ""}><div><b>{t}</b><small>{s}</small></div><span class="chip {tone}">{chip}</span></li>'
    return o+'</ul>'
def head(t,s,btn=None):
    b=f'<span class="ubtn a" style="--d:.2s">{btn}</span>' if btn else ''
    return f'<div class="uh a" style="--d:0s"><div><h4>{t}</h4><p>{s}</p></div>{b}</div>'
def fl(cls,title,body): return f'<div class="fl {cls}"><small>{title}</small>{body}</div>'

SCENES={}
SCENES['certame']=(['Radar','Carteira','Simulação','Pagômetro','Logística'],[
('Radar','Oportunidades filtradas pelo perfil da empresa',
 head('Radar de oportunidades','Perfil ativo: Alimentos e agregados','Consultar acervo')+kpis([('Candidatos PNCP','18'),('Compras.gov.br','7'),('Banrisul','4')])+
 '<div class="two">'+rows([('Arroz branco tipo 1, pacote 5 kg','PNCP · RS · 1.200 pacotes','Novo','v'),('Leite UHT integral, 1 litro','PNCP · RS · 5.000 litros','Novo','v'),('Água mineral, galão 20 litros','Compras.gov.br · RS','Revisar',''),('Areia fina lavada','Banrisul · lote','Revisar','')],cur=0)+
 '<aside class="pane a" style="--d:.55s"><h5>Arroz branco tipo 1</h5><dl><div><dt>Quantidade</dt><dd>1.200 PCT</dd></div><div><dt>Estimativa unitária</dt><dd>R$ 24,90</dd></div><div><dt>Fonte</dt><dd>PNCP</dd></div><div><dt>Registro da captura</dt><dd class="mono">SHA-256 babefa…972a</dd></div></dl><span class="ubtn prim">Acompanhar</span></aside></div>',
 fl('tr','Adicionado à carteira','<b>Arroz branco tipo 1</b><span>Etapa: Triagem</span>')),
('Carteira','Cada item com etapa, responsável e prazo',
 head('Carteira da equipe','Prazos internos e alterações observadas')+'<div class="kan">'+
 ''.join(f'<section class="a" style="--d:{.15+i*.12:.2f}s"><h6>{n}<i>{len(c)}</i></h6>'+''.join(f'<div class="card{" mv" if (i==1 and j==0) else ""}"><b>{t}</b><small>{s}</small></div>' for j,(t,s) in enumerate(c))+'</section>' for i,(n,c) in enumerate([
 ('Triagem',[('Água mineral 20 L','Prazo 28/12'),('Feijão preto 1 kg','Prazo 30/12')]),('Documentos',[('Leite UHT 1 L','Nova evidência'),('Areia fina','Prazo 29/12')]),('Precificação',[('Arroz tipo 1','Prazo 22/12')]),('Pronto p/ revisar',[('Brita nº 1','Ana · 23/12')])]))+'</div>',
 fl('br','Pendência','<b>Cotar frete até o órgão</b><span>Vence amanhã</span>')),
('Simulação','Quanto precisa custar para valer a pena',
 head('Simulação de decisão comercial','Cenário ilustrativo por unidade')+'<div class="two"><div class="form">'+
 ''.join(f'<label class="a" style="--d:{.15+i*.12:.2f}s">{l}<span>{v}</span></label>' for i,(l,v) in enumerate([('Custo do material','R$ 20,00'),('Tributos','5%'),('Margem desejada','5%')]))+
 '<span class="ubtn prim a" style="--d:.55s" data-cur>Simular</span></div><aside class="pane big a" style="--d:.9s"><small>Preço mínimo ilustrativo</small><strong>R$ <em data-n="22,23">22,23</em></strong><div class="bars"><i style="--w:90%;--d:1.1s"><span>Material 20,00</span></i><i style="--w:28%;--d:1.25s"><span>Tributos 1,11</span></i><i style="--w:28%;--d:1.4s"><span>Margem 1,12</span></i></div><p>Estimativa informada: R$ 24,90</p></aside></div>',
 fl('tr','Folga sobre o piso','<b>R$ 2,67 por unidade</b><span>Antes de frete</span>')),
])
SCENES['desk']=(['Hoje','Agenda','Atendimentos','Tarefas','Rotinas'],[
('Hoje','O que depende da equipe, em uma tela',
 head('Hoje','Compromissos e decisões em um só lugar')+kpis([('Compromissos','12'),('Aguardando cliente','3'),('Precisam de você','2')])+
 rows([('Mariana Costa','Pediu para remarcar a avaliação','Aguardando confirmação',''),('Paulo Almeida','Dúvida sobre o orçamento','Precisa da equipe','w'),('Ricardo Silva','Representante pediu reunião','Precisa da equipe','w'),('Clara Nunes','Retorno confirmado às 15h','Confirmado','v')],sel=1,cur=1),
 fl('tr','Sugestão da secretária','<b>Oferecer quinta, 10h</b><span>Aguarda sua aprovação</span>')),
('Agenda','Profissionais, salas e equipamentos sem sobreposição',
 head('Agenda','Quinta-feira · dia','+ Novo agendamento')+'<div class="cal"><div class="ch0"></div>'+''.join(f'<div class="chd">{n}</div>' for n in ['Profissional 01','Sala 02','Equipamento 03'])+
 ''.join(f'<div class="hr" style="grid-row:{i+2}">{h}</div>' for i,h in enumerate(['08:00','09:00','10:00','11:00','14:00','15:00']))+
 ''.join(f'<div class="ev a {t}" style="grid-column:{c};grid-row:{r} / span {s};--d:{.2+k*.14:.2f}s"><b>{n}</b><small>{x}</small></div>' for k,(c,r,s,n,x,t) in enumerate([(2,2,2,'Mariana Costa','Avaliação','v'),(3,3,1,'Sala reservada','Procedimento',''),(4,3,2,'Equipamento','Sessão',''),(2,4,1,'Paulo Almeida','Retorno','v'),(3,5,2,'Bloqueado','Manutenção','x'),(2,6,2,'Clara Nunes','Retorno','v'),(4,6,1,'Ricardo Silva','Reunião','')]))+'</div>',
 fl('br','Conflito evitado','<b>Sala 02 já ocupada às 10h</b><span>Horário não oferecido</span>')),
('Atendimentos','A inteligência artificial sugere, a equipe decide',
 head('Atendimento','Mariana Costa · conversa de demonstração')+'<div class="chat"><p class="in a" style="--d:.2s">Oi! Consigo passar minha avaliação para quinta?</p><p class="out a" style="--d:.9s">Vou conferir a agenda para você.</p><div class="sug a" style="--d:1.8s"><small>Sugestão para aprovar</small><p class="type">Temos quinta às 10h. Posso reservar esse horário?</p><div><span class="ubtn prim" data-cur>Aprovar</span><span class="ubtn">Ajustar</span></div></div></div>',
 fl('tr','Registro','<b>Aprovado por você</b><span>Fica no histórico</span>')),
])
SCENES['leads']=(['Hoje','Leads','Aprovação','Respostas','Não contatar'],[
('Leads','Cada empresa entra por um motivo',
 head('Leads','O motivo vem antes do contato')+'<div class="sig"><span class="a" style="--d:.1s">Empresa aberta há pouco</span><span class="a" style="--d:.2s">Município em emergência</span></div>'+
 rows([('Cooperativa Modelo do Sul','Município com decreto de emergência','98','v'),('Agro Exemplo Serviços','Aberta há 36 dias','94','v'),('Topografia Fictícia','Aberta há 52 dias','91',''),('Insumos Campo Demo','Município com decreto de emergência','88',''),('Armazéns Modelo','Aberta há 80 dias','81','')],d=.35,cur=0),
 fl('tr','Novo sinal público','<b>Decreto de emergência</b><span>Alegrete · 4 empresas do perfil</span>')),
('Aprovação','Nada sai sem revisão',
 head('Aprovação','Rascunho com o motivo citado')+'<div class="two"><div class="mail a" style="--d:.2s"><small>Para: contato@cooperativa.example</small><h5>Uma conversa rápida</h5><p class="type">Olá! Vimos o decreto de emergência no seu município. Podemos ajudar com a documentação técnica?</p><div><span class="ubtn prim" data-cur>Aprovar envio</span><span class="ubtn">Editar</span></div></div><aside class="pane a" style="--d:.5s"><h5>Por que agora</h5><dl><div><dt>Sinal</dt><dd>Emergência climática</dd></div><div><dt>Pontuação</dt><dd>98</dd></div><div><dt>Contato</dt><dd>Site da empresa</dd></div><div><dt>Lista de não contatar</dt><dd>Não consta</dd></div></dl></aside></div>',
 fl('br','Fila de envio','<b>Na cota de hoje</b><span>8 de 30 · demonstração</span>')),
('Hoje','Respostas e funil acompanhados',
 head('Hoje','Primeiro o que depende de você')+kpis([('Leads','96'),('Com contato','78'),('Enviados','64'),('Respostas','5')])+
 '<div class="funnel">'+''.join(f'<i style="--w:{w}%;--d:{.4+i*.15:.2f}s"><span>{n}</span></i>' for i,(n,w) in enumerate([('Leads com motivo',100),('Contato encontrado',81),('Mensagem enviada',67),('Resposta recebida',26)]))+'</div>',
 fl('tr','Resposta recebida','<b>“Pode me ligar amanhã?”</b><span>Sequência pausada</span>')),
])
SCENES['growth']=(['Hoje','Calendário','Campanhas','Biblioteca','Aprovações'],[
('Hoje','O que merece atenção aparece primeiro',
 head('O que merece sua atenção','Loja demonstração · hoje')+'<div class="two even"><article class="pane a" style="--d:.2s"><small>Prioridade</small><h5>Revisar o post de novidades</h5><p>Texto pronto, aguardando a sua decisão.</p><span class="ubtn prim" data-cur>Ver tarefa</span></article><article class="pane a" style="--d:.34s"><small>Planejamento</small><h5>Definir a pauta da semana</h5><p>Sem preços ou produtos ainda não confirmados.</p><span class="ubtn">Abrir</span></article></div>'+
 rows([('Ideias para vitrine','Carrossel · versão 1','Rascunho',''),('Informativo da loja','Post · versão 1','Aguardando revisão','w'),('Ideia para equipe','Story · versão 1','Rascunho','')],d=.6,sel=-1),
 fl('tr','Aprovações','<b>1 aguardando revisão</b><span>Nada sai sem revisão</span>')),
('Calendário','A semana organizada por marca',
 head('Calendário','Semana de 4 de janeiro','+ Nova pauta')+'<div class="week">'+''.join(f'<section class="a" style="--d:{.1+i*.1:.2f}s"><h6>{d}</h6>'+''.join(f'<div class="card {t}"><small>{k}</small><b>{n}</b></div>' for k,n,t in c)+'</section>' for i,(d,c) in enumerate([('Seg 4',[('Post','Novidades da loja','v')]),('Ter 5',[('Story','Bastidores','')]),('Qua 6',[('Carrossel','Ideias de vitrine',''),('Story','Enquete','')]),('Qui 7',[('Post','Guia de tamanhos','v')]),('Sex 8',[('Story','Fim de semana','')])]))+'</div>',
 fl('br','Campanha','<b>Coleção de verão</b><span>5 peças planejadas</span>')),
('Aprovações','Revisão do texto exato de cada versão',
 head('Aprovações','Confira antes de dar como pronto')+'<div class="two"><div class="mail a" style="--d:.2s"><small>Post · versão 2</small><h5>Informativo da loja</h5><p class="type">Chegaram novidades! Passe na loja para conhecer. Tamanhos e valores confirmados com a equipe.</p></div><aside class="pane a" style="--d:.5s"><h5>O texto pode seguir?</h5><p>A aprovação é interna. Não publica em rede social.</p><span class="ubtn prim" data-cur>Aprovar</span><span class="ubtn">Pedir ajustes</span></aside></div>',
 fl('tr','Versão 2','<b>Aprovada internamente</b><span>Histórico preservado</span>')),
])
SCENES['intelligence']=(['Busca','Evidência','Dossiê'],[
('Busca','Do tema ao trecho publicado',
 head('Encontre a fonte','Busca literal no acervo de demonstração')+'<div class="search a" style="--d:.15s"><span class="type">taxa de transporte</span><span class="ubtn prim">Buscar</span></div>'+
 rows([('“A associação apoia a taxa de transporte.”','exemplo.org/nota-apoio · observado em 05/01','E1','v'),('“A coalizão é contra a taxa de transporte.”','exemplo.org/manifesto · observado em 05/01','E2',''),('“A taxa de transporte volta à pauta.”','exemplo.org/agenda · observado em 06/01','E3','')],d=1.1,cur=0),
 fl('tr','Fontes','<b>3 trechos localizados</b><span>Cada um com origem</span>')),
('Evidência','Cada resultado com a prova junto',
 head('Trecho capturado','Registro preservado')+'<blockquote class="quote a" style="--d:.2s">A associação apoia a <mark>taxa de transporte</mark>.</blockquote><dl class="prov">'+''.join(f'<div class="a" style="--d:{.6+i*.14:.2f}s"><dt>{k}</dt><dd>{v}</dd></div>' for i,(k,v) in enumerate([('Origem','exemplo.org/nota-apoio'),('Observado em','05/01/2026 · 08:00'),('Identificador','<span class="mono">obs-apoio-001</span>'),('Registro do conteúdo','<span class="mono">e573dc7f…8d37</span>')]))+'</dl>',
 fl('br','Integridade','<b>Conteúdo conferido</b><span>Registro inalterado</span>')),
('Dossiê','Evidências reunidas, prontas para apresentar',
 head('Dossiê de evidências','Consulta: taxa de transporte','Baixar documento')+'<div class="doc">'+''.join(f'<div class="a" style="--d:{.2+i*.25:.2f}s"><b>[E{i+1}]</b><p>{t}</p><small>{s}</small></div>' for i,(t,s) in enumerate([('A associação apoia a taxa de transporte.','exemplo.org/nota-apoio'),('A coalizão é contra a taxa de transporte.','exemplo.org/manifesto'),('A taxa de transporte volta à pauta.','exemplo.org/agenda')]))+'</div>',
 fl('tr','Pronto','<b>3 referências incluídas</b><span>Origem preservada</span>')),
])
SCENES['governor']=(['Visão geral','Rotas','Quotas','Aplicativos'],[
('Fallback','Um fornecedor falha, outro assume',
 head('Caminho de uma tarefa','atendimento.resposta')+'<div class="flow"><div class="node a" style="--d:.1s"><small>Aplicativo</small><b>Pede a tarefa</b></div><i class="wire a" style="--d:.4s"></i><div class="node core a" style="--d:.6s"><small>Model Governor</small><b>Escolhe a rota</b></div><div class="prov2"><div class="node bad a" style="--d:1.1s"><small>Fornecedor A</small><b>Tempo esgotado</b></div><div class="node good a" style="--d:2.1s"><small>Fornecedor B</small><b>Respondeu em 950 ms</b></div></div></div><p class="note a" style="--d:2.6s">O aplicativo recebe a resposta sem precisar saber qual fornecedor atendeu.</p>',
 fl('tr','Fallback','<b>Rota alternativa usada</b><span>Sem ação do usuário</span>')),
('Rotas','Sucesso, falhas e tempo de resposta',
 head('Visão geral','Métricas sem conteúdo de conversas')+kpis([('Solicitações','32'),('Respondidas','29'),('Fallbacks','4'),('Aplicativos','1')])+
 '<table class="tb a" style="--d:.45s"><tr><th>Tarefa</th><th>Fornecedor</th><th>Sucesso</th><th>Falhas</th><th>Latência</th></tr><tr data-cur><td>reception.reply</td><td>A</td><td>20</td><td>1</td><td>610 ms</td></tr><tr><td>reception.reply</td><td>B</td><td>9</td><td>2</td><td>950 ms</td></tr></table>',
 fl('br','Última falha','<b>Limite por minuto</b><span>Fornecedor B</span>')),
('Quotas','Limites de uso sob controle',
 head('Limites','Uso de hoje · demonstração')+'<div class="funnel q">'+''.join(f'<i style="--w:{w}%;--d:{.3+i*.2:.2f}s"><span>{n}</span></i>' for i,(n,w) in enumerate([('Fornecedor A · limite diário',62),('Fornecedor B · limite diário',34),('Aplicativo de atendimento · cota',48)]))+'</div><p class="note a" style="--d:1.1s">Os aplicativos não guardam chaves dos fornecedores.</p>',
 fl('tr','Chaves','<b>Em um só lugar</b><span>No Governor</span>')),
])
