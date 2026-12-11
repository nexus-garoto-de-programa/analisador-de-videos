# Prompt — Central do negócio Nexus

> Base: análise `analises/2026-12-11-DfnhcHgOaEV` (painel "Central do negócio" de @giportugaldesigner).
> Cole o bloco abaixo inteiro no seu hub. Troque o que estiver entre [colchetes] antes de colar.

---

```
Quero que você construa a minha "Central Nexus": um painel único de gestão do meu negócio, que substitui o Notion e funciona como um funcionário que organiza a empresa inteira. Ele vai morar no meu hub [nome/onde fica o hub: ex. "Claude, como app instalado no Mac" / "meu site em Next.js na Vercel" / outro].

## Quem eu sou
- Marca: Nexus. Eu crio conteúdos estratégicos para negócios (empreendedores, profissionais liberais, lojas) e ensino a fazer conteúdos que vendem.
- Fonte única de verdade dos dados: [onde guardar — ex. "banco de dados do próprio app" / "Supabase" / "planilha Google X"]. Os dados precisam continuar lá quando eu fechar e abrir de novo.
- Vocabulário: sempre "conteúdos" / "conteúdos estratégicos". Nunca "vídeo de empresa" ou "vídeo do seu negócio".
- Tudo em português do Brasil, valores em R$, datas dd/mm, semana de segunda a domingo.

## Identidade visual (obrigatório)
- Cores: roxo #7463EA (principal, destaques, botões, barras de progresso), escuro #14121C (texto e cartões de destaque), claro #E8E8E8 (fundo). Neutros: texto secundário #6A6778, linhas #DEDCE6, fundo suave #F3F2F8. Roxo claro #A397F3 sobre fundo escuro.
- Fonte: Plus Jakarta Sans (títulos 800, texto 400–700). JetBrains Mono para datas, etiquetas pequenas e números de apoio.
- Elemento da marca: etiquetas e selos com cantos cortados na diagonal (canto de cima à esquerda e de baixo à direita) — clip-path: polygon(.32em 0, 100% 0, 100% calc(100% - .32em), calc(100% - .32em) 100%, 0 100%, 0 .32em).
- Estilo: limpo, muito espaço em branco, cartões arredondados, um cartão escuro de destaque por tela com o número mais importante.

## Estrutura do menu lateral
Geral: Hoje · Agenda e tarefas · Notas
Clientes e projetos: Clientes · Marcas · Conteúdo · Avulsos · Projetos futuros
Comercial: CRM de contatos · Funil de vendas
Financeiro: Financeiro
Conhecimento: Conhecimentos e estudos · Banco de prompts
Empresa: Tabela de preços · Processos · Banco de mensagens · Configurações
Cada item mostra um contador quando há pendências (ex.: CRM 5, Funil 3).

## O que cada tela faz

1. HOJE (tela inicial)
- Saudação com meu nome e a data + uma linha de resumo: "X tarefas para hoje, Y atrasadas, Z compromissos com cliente até amanhã".
- Botão "+ Nova tarefa".
- 4 cartões: Vendas da semana (com meta e barra "faltam R$ X"), Tarefas atrasadas, Recebido no mês (e quanto falta receber), Conteúdos para postar hoje.
- "Checagem do dia" com botão "Refazer com o Claude": lê tarefas, agenda, e-mails e financeiro e escreve o FOCO DO DIA em até 3 prioridades.
- Três colunas: "Atrasadas e de hoje" · "Prometido ao cliente" · "Avisar clientes". Na última, cada item já vem com a mensagem pronta para eu copiar e mandar (WhatsApp/Direct), no meu tom.
- "E-mails que chegaram": um resumo de uma linha por e-mail com a ação sugerida (→ responder hoje / → marcar como recebido / → já está no CRM).
- "Próximos conteúdos" (hoje e amanhã) e "Cronogramas do mês seguinte" por cliente, com prazo.

2. AGENDA E TAREFAS
- Abas Agenda / Tarefas; visão Dia, Semana e Mês; filtros "Minha agenda" e "Prometido ao cliente".
- Tarefa tem: título, cliente, tipo, data, prazo combinado com o cliente, status (A fazer / Fazendo / Feito) e etiqueta "atrasada" automática.
- Sincronizar com o Google Agenda (criar evento e marcar concluído dos dois lados). Se a integração não estiver ligada, mostre um aviso claro com o botão "Ligar em Configurações" — nunca finja que está sincronizado.

3. CONTEÚDO (um painel por conta: a minha e a de cada cliente)
Abas: Visão geral · Resultados · Radar do nicho · Semana · Stories · Cronograma · Banco de pautas · Produção · Postagem.
- Resultados (30/60/90 dias): visualizações, interações, engajamento, seguidores ganhos, alcance, post campeão, gráfico com uma barra por post e de onde vêm as interações (curtidas, comentários, compartilhamentos, salvamentos). Mostrar "Números do Meta atualizados em dd/mm" e comparação com o período anterior.
- Metas da semana por canal (Instagram principal, Instagram teste, TikTok, YouTube, Shorts): "X de Y postados · faltam Z para planejar".
- Ideias para aprovar: série/pilar, título, primeira frase do roteiro e botões Aprovar · Stand by · Descartar.
- Produção em etapas: Pauta → Roteiro → Gravação → Edição → Aprovação → Aprovado → Programado.
- Radar do nicho: botão "Gerar radar com o Claude" que busca tendências, formatos em alta, datas e referências do nicho da conta; cada cartão traz uma ideia de conteúdo pronta e os botões Fonte · Virar pauta · Stand by · Descartar. "Virar pauta" manda para o Banco de pautas daquela conta.
- Semana: calendário seg–dom com cartões (pilar, título, canal, formato, horário, status) e filtro por rede.

4. CRM DE CONTATOS
- "Todo mundo que chamou nas mensagens, mesmo quem só perguntou o preço."
- Registro rápido: nome ou @ + canal (Instagram, WhatsApp, Site, Indicação) + o que a pessoa pediu.
- Status: Novo · Respondido · Em conversa · Virou oportunidade · Sem interesse. Cartões: contatos da semana, sem resposta, para hoje.
- Botão "Responder" que sugere a resposta usando a Tabela de preços e o Banco de mensagens. "Virou oportunidade" leva para o Funil de vendas.

5. FUNIL DE VENDAS
- Kanban: Oportunidade → Proposta enviada → Negociação → Fechado / Perdido, com valor e próximo passo. Fechado gera cliente e parcelas no Financeiro.

6. CLIENTES e MARCAS
- Ficha do cliente: contato, serviço contratado, valor, dia de pagamento, contas de rede, prazos de cronograma, histórico de entregas e tarefas ligadas.

7. PROJETOS FUTUROS
- Meus infoprodutos, serviços novos e ideias. Visões Galeria e Kanban; etapas Ideia → Idealização → Organização → Ativo → Pausado/Concluído. Cada projeto tem página de texto livre (como o Notion), prioridade e tarefas.

8. BANCO DE PROMPTS
- Pastas por tema, etiquetas, filtro por ferramenta (Claude, Midjourney, etc.), favoritos, busca.
- [Colchetes] marcam o que trocar; um clique copia; contador de "copiado X vezes"; + Novo prompt.

9. TABELA DE PREÇOS
- Categorias editáveis (ex.: Conteúdo estratégico, Consultoria, Edição). Cada serviço: nome, preço, o que inclui, prazo e condições de pagamento.

10. FINANCEIRO
- "O que entrou, o que vai entrar e o que sai. Uma linha por parcela."
- Cartões: recebido no mês × meta, a receber em 30 dias, despesas fixas por mês. Gráfico de recebido por mês (6 meses).
- Abas Recebimentos / Despesas (categoria, tipo mensal/variável, vencimento, situação OK/Verificar, valor).
- Fechamento mensal escrito pelo Claude: entrou, saiu, sobrou, o que puxou o resultado e um ponto de atenção.

11. BANCO DE MENSAGENS e PROCESSOS
- Mensagens-modelo (orçamento, follow-up sem pressão, envio de proposta, cobrança gentil, entrega) com [campos] para trocar.
- Processos: passo a passo de cada serviço, que pode gerar tarefas automaticamente ao fechar um cliente.

12. CONFIGURAÇÕES
- Liga/desliga cada integração (e-mail, Google Agenda, Meta/Instagram) mostrando o status real e a última atualização.
- Metas (semana, mês, por canal), meu nome, nome da empresa.

## Regras
- Nunca invente números: se uma integração não está ligada ou não há dado, mostre vazio com um aviso do que falta conectar.
- Comece com alguns dados de exemplo claramente marcados como "exemplo" e um botão para apagar todos.
- Tudo editável na própria tela (clicar e editar), sem formulários escondidos.
- Funcionar bem no computador e no celular.

## Como quero que você trabalhe
1. Antes de construir, me mostre em uma lista curta: onde vai salvar os dados, quais integrações dá para ligar de verdade no meu hub e quais vão ser manuais no começo.
2. Construa por etapas, nesta ordem: Hoje → Agenda e tarefas → CRM → Financeiro → Conteúdo → o resto. Me mostre cada etapa funcionando antes de seguir.
3. No fim, me diga o que ficou faltando ou foi simplificado.
```

---

## Notas
- O que está no prompt e não aparece no vídeo foi completado por mim: Funil de vendas, Clientes, Processos, Banco de mensagens e Configurações. No vídeo esses itens só aparecem no menu, sem ser abertos.
- No vídeo, a integração com o Google Agenda aparece **desligada** [34s]. Por isso o prompt exige que o app mostre o status real.
