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

## Prancheta de enquadramento (sempre junto do roteiro)
Material para o dono, o videomaker e o editor (e para imprimir).
- Copie `templates/prancheta.html` para `roteiros/AAAA-MM-DD-<cliente>-<tema>-prancheta.html` e troque só os dados
  `ROTEIRO`, `REFERENCIA` (link do vídeo de referência do formato, clicável no topo da folha 1 e na folha de gravação
  e edição), `CENAS`, `FOLHAS` e `FECHAMENTO` no `<script>`.
- **Folhas A4 deitadas**, uma por faixa de tempo (~3 folhas para ~30 s): à esquerda, de 1 a 4 quadros
  dos ângulos daquela faixa (9:16, grade 3×3, linha dos olhos, onde entra o texto, interface do Instagram);
  à direita, as falas da faixa com tempo, ângulo e uma linha discreta de "tela" e "som".
- Identidade **Nexus** (`marca/MARCA.md`): o modelo já vem com cores, fonte, logo e símbolo; não troque.
  O destaque das legendas no vídeo é o roxo da marca.
- O boneco é uma **silhueta anônima** (sem rosto, sem microfone, sem detalhes). Formato sempre 9:16.
- Última folha: "Ordem de gravação" (videomaker) e "Para o editor": "A intenção (não pode faltar)" e
  "Fica a seu critério". O dono confia na criatividade do editor: oriente a intenção, não trave.
- Gere o PDF (Playwright `page.pdf`, `preferCSSPageSize`) e um PNG das folhas ao lado do HTML.
- Publique a página como Artifact **com o botão "Exportar PDF"**: `capabilities: {downloads: true}` e
  `files: {"prancheta.pdf": "<caminho do PDF>"}` (ajuste `PDF.nome` no script). Toda vez que o PDF mudar,
  publique de novo com o `files`. Ponha os links no topo do roteiro.

## Entregar
- Roteiro novo nasce com status `rascunho`. Quando o dono aprovar, siga a skill `treinar`
  ("Roteiro aprovado"): status `aprovado ⭐`, pull request e merge na `main`.
- Commit e push (`roteiro: <cliente> — <tema>`).
- No chat: formato escolhido e por quê, as 3 opções de gancho e a tabela cena a cena. Pergunte se quer ajustar algo;
  ajustes de gosto sobre roteiros também viram lição (skill `treinar`).
