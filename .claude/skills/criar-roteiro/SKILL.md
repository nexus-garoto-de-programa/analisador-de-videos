---
name: criar-roteiro
description: Cria um roteiro de vídeo curto num dos formatos validados (metodo/FORMATOS-VALIDADOS.md), com a voz e a identidade do cliente. Use quando o usuário pedir roteiro, script, "faz um vídeo assim sobre X", ou responder com um tema depois de uma análise.
---

# Criar roteiro

A **mecânica** vem de `metodo/FORMATOS-VALIDADOS.md` (o cânone). A **voz** vem do cliente. Nunca o contrário:
não copie tom, velocidade, vocabulário, piadas ou assinatura de quem aparece nos vídeos de referência.

## Entradas
1. **Cliente**: para quem é o roteiro. Leia `clientes/<cliente>/IDENTIDADE.md`. Se a pasta não existir, copie
   `clientes/_modelo/` e pergunte só o essencial (o que vende, público, tom, como grava, marca); grave as respostas
   no arquivo e siga. Se o roteiro for do próprio dono (Nexus), use `metodo/MEU-PERFIL.md` como identidade.
2. **Tema** e **objetivo** (alcance, autoridade, venda…). Se não disse, pergunte.
3. Leia, nesta ordem: `metodo/METODO.md` → **Regras do dono**; `metodo/FORMATOS-VALIDADOS.md` inteiro;
   `metodo/LICOES.md` (lições sobre roteiro).
4. **Formato**: escolha um formato do catálogo (F1–F8) pelo objetivo e pelos recursos do cliente; se o dono indicar
   um vídeo analisado, use o esqueleto daquela análise. Pode combinar ("gancho do F7 + estrutura do F2").

## Como escrever
- **Nunca explique ao público o básico do mercado dele.** Mostre **como a empresa faz** e **o que quem compra ganha**:
  cada etapa termina no ganho do cliente, e um bloco deixa a vantagem competitiva **tátil** (situação concreta +
  imagem que dá para ver). Em serviço de ticket alto, fale a língua de quem decide (risco, tempo do time, decisão).
- **Quando houver vídeo de referência, liste tudo o que ele tem** (gancho, etapas, entregável na tela, equipe,
  outra modalidade, fecho) e confira, item por item, se entrou no roteiro.
- Siga o esqueleto do formato: mesmos blocos, mesma proporção de tempo, mesmo tipo de gancho, ritmo em ondas
  (rajada + plano longo), mesmo tipo de CTA e de "respiro" antes dele.
- Preencha as frases-molde com as palavras do cliente (use os exemplos de fala reais do `IDENTIDADE.md`).
- **3 opções de gancho** de moldes diferentes (seção 3 do cânone), cada uma com fala + visual do frame 1 + texto
  na tela. Recomende uma.
- **Cena a cena com direção completa**: tempo, bloco, **enquadramento**, **movimento de câmera**, **cenário/locação**,
  **transição de entrada**, fala, texto na tela, **b-roll / elemento na tela**, som. Use o vocabulário das seções 4–7
  do cânone.
- A fala tem que caber no tempo **pela velocidade do cliente**, não pela do vídeo de referência.
- Tudo gravável com os recursos do cliente; quando o formato pedir algo que ele não tem (2ª câmera, locação, ator),
  ofereça a versão possível mantendo o princípio.
- Formato sempre 9:16.
- Rode o **checklist "fora da curva"** (seção 13 do cânone) antes de entregar e corrija o que falhar.
- Preencha `templates/roteiro.md` e salve em `roteiros/AAAA-MM-DD-<cliente>-<tema>.md`.

## Prancheta de gravação (sempre junto do roteiro)
Material para o dono, para quem grava e para quem edita (e para imprimir). Tem que ser **fácil de ler**: leitura
linear, uma ideia por bloco, nada de "painel de avião".
- Copie `templates/prancheta.html` para `roteiros/AAAA-MM-DD-<cliente>-<tema>-prancheta.html` e troque **só o bloco
  de dados** no `<script>`: `ROTEIRO`, `PDF`, `REFERENCIA`, `ENQUADRAMENTOS`, `MATERIAIS`, `CENAS`, `GRAVACAO`, `EDICAO`.
  Se precisar de um desenho novo (objeto, plano), acrescente em `DESENHOS`. Troque `--tela` pela cor de destaque do cliente.
- **Ordem fixa das páginas (A4 deitado)**, com a etapa marcada no topo de todas:
  1. **Visão geral** — o roteiro em si (título, duração, pilar, objetivo, formato, cenário, a ideia em uma frase), **os
     enquadramentos** (cada câmera desenhada uma vez, com uma letra A, B, C… que é usada no documento inteiro, como montar
     e em que cenas entra) e a faixa do vídeo inteiro, cena por cena.
  2. **Materiais** — só o simples (o que já existe num escritório ou sai de uma impressora comum; celulares, tripés,
     gravações de tela, b-roll da equipe). Checklist do que precisa existir no dia: objetos, impressos, equipamento, pessoas e
     liberações, figurino; com quantidade e em que cena aparece.
  3. **Cenas** — uma linha por cena, sempre na mesma ordem: nº e tempo → quadro(s) → câmera + o que acontece + fala →
     na tela e som. 4 cenas por página.
  4. **Gravação** — ordem de gravação por montagem de câmera (não na ordem do vídeo), com takes marcáveis.
  5. **Edição** — a intenção (não pode faltar), o padrão visual e o que fica a critério do editor.
- Silhueta anônima (sem rosto, sem microfone). Sempre 9:16. Identidade **Nexus** na estrutura; o destaque do texto na
  tela usa a cor do cliente.
- Gere o PDF (Playwright `page.pdf`, `preferCSSPageSize`) e um PNG ao lado do HTML; confira que o PDF tem uma página por
  folha (sem página em branco nem layout de celular).
- Publique como Artifact **com o botão "Exportar PDF"**: `capabilities: {downloads: true}` e
  `files: {"prancheta.pdf": "<caminho do PDF>"}` (ajuste `PDF.nome`). Toda vez que o PDF mudar, publique de novo com o
  `files`. Ponha os links no topo do roteiro.

## Entregar
- Roteiro novo nasce com status `rascunho`. Quando o dono aprovar, siga a skill `treinar`
  ("Roteiro aprovado"): status `aprovado ⭐`, pull request e merge na `main`.
- Commit e push (`roteiro: <cliente> — <tema>`).
- No chat: formato escolhido e por quê, as 3 opções de gancho e a tabela cena a cena. Pergunte se quer ajustar algo;
  ajustes de gosto sobre roteiros também viram lição (skill `treinar`).

## Documento para o cliente aprovar
A prancheta é interna (equipe e editor). Para o **cliente**, gere à parte o documento de aprovação a partir de
`templates/aprovacao-cliente.html` → `roteiros/AAAA-MM-DD-<cliente>-aprovacao-cliente.{html,pdf}`, em A4 de pé, com a
marca Nexus: capa (o pedido, as telas do vídeo em 5 momentos, a lista de roteiros e a situação de cada um, como
aprovar) → o texto falado palavra por palavra e o que aparece → como vai ser a gravação + o que precisamos de vocês +
perguntas (as pendências ⚠, escritas para o cliente), com a legenda do post junto do texto falado, e no fim
"para aprovar, é só responder pelo WhatsApp". **Nada para preencher** (sem linhas, caixas de marcar ou campo de
assinatura): o documento vai em PDF pelo WhatsApp. Só gere o documento do cliente **depois que o dono aprovar** o roteiro. Sem jargão interno (letras de câmera, nome de formato, vídeo de referência, lições).
Publique com `capabilities: {downloads: true}` e o PDF em `files` para o botão "Baixar PDF".
