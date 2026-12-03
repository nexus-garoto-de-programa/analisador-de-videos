import re, markdown, html, json
R = [
 ("2026-12-02-lexitech-por-dentro-da-base-viva", "Por dentro da base viva", "https://claude.ai/artifact/9BBzEHBhcNVrZcYuWDZ7bs"),
 ("2026-12-03-lexitech-nada-consta-tem-validade", "O nada consta tem validade", "https://claude.ai/artifact/Lhqum2vdMUAeWBo3TcjRqz"),
 ("2026-12-03-lexitech-quem-assina-embaixo", "Quem assina embaixo", "https://claude.ai/artifact/RSQLCWxCmpXii1x85P4hMr"),
]
t = open('templates/prancheta.html', encoding='utf-8').read()
i = t.index('const MARCA = ') + len('const MARCA = '); j = t.index('}; //', i) + 1
MARCA = json.loads(re.sub(r'(\w+):', r'"\1":', t[i:j].replace('data:image', 'DATAIMG'), count=0).replace('DATAIMG', 'data:image')) if False else None
logo = re.search(r'logo: "([^"]+)"', t[i:j]).group(1)
simb = re.search(r'simbolo: "([^"]+)"', t[i:j]).group(1)

def meta(md, key):
    m = re.search(r'\*\*' + key + r':\*\* ([^·\n]+)', md); return m.group(1).strip() if m else ""

def falas(md):
    out = []
    sec = md[md.index('## Roteiro cena a cena'):]
    for line in sec.split('\n'):
        if re.match(r'^\| \d+ \|', line):
            cols = [c.strip() for c in line.strip('|').split('|')]
            out.append((cols[2].replace('**',''), cols[4].replace('**','')))
        elif out and not line.startswith('|') and line.strip(): break
    return out

CSS = '''
:root{color-scheme:light;--bg:#e8e8e8;--paper:#fff;--ink:#14121C;--muted:#6A6778;--line:#DEDCE6;--soft:#F3F2F8;--roxo:#7463EA}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:15.5px/1.6 "Plus Jakarta Sans",Arial,sans-serif;margin:0;overflow-x:clip}
.wrap{display:flex;flex-direction:column;align-items:center;gap:22px;padding-block:24px 48px;padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
.toolbar{width:100%;max-width:210mm;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;font-size:13px;color:var(--muted)}
.cta{font:700 14px/1 "Plus Jakarta Sans",Arial;background:var(--roxo);color:#fff;border:0;padding:12px 18px;cursor:pointer;clip-path:polygon(.5em 0,100% 0,100% calc(100% - .5em),calc(100% - .5em) 100%,0 100%,0 .5em)}
.sheet{width:100%;max-width:210mm;background:var(--paper);padding:14mm 15mm;position:relative;box-shadow:0 1px 3px rgba(20,18,28,.12)}
.head{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:20px;font-size:12.5px;color:var(--muted);gap:12px}
.head img{height:22px;display:block}
h1{font-size:clamp(32px,6vw,44px);line-height:1.05;letter-spacing:-.02em;font-weight:800;margin:0 0 10px}
h2{font-size:22px;line-height:1.15;font-weight:800;margin:26px 0 8px;letter-spacing:-.01em}
h3{font-size:16px;font-weight:800;margin:18px 0 6px}
p{margin:0 0 10px}ul,ol{margin:0 0 10px;padding-left:20px}li{margin-bottom:3px}
a{color:var(--roxo)}
.lead{font-size:17px;max-width:62ch}
.muted{color:var(--muted)}
.scroll{overflow-x:auto;margin:8px 0 12px}
table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.45}
th{text-align:left;font-size:12px;color:var(--muted);font-weight:600;border-bottom:1.5px solid var(--ink);padding:6px 8px 6px 0}
td{border-bottom:1px solid var(--line);padding:7px 8px 7px 0;vertical-align:top}
code{font-size:.9em;background:var(--soft);padding:0 4px}
.idx{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0}
.idx a{display:block;text-decoration:none;color:inherit;background:var(--soft);padding:14px;border-top:4px solid var(--roxo)}
.idx b{display:block;font-size:17px;line-height:1.2;margin:4px 0 6px}
.idx span{font-size:13px;color:var(--muted);display:block}
.num{font-size:12.5px;font-weight:800;color:var(--roxo)}
.fala p{font-size:17px;line-height:1.6;margin:0 0 14px}
.fala .bl{display:block;font-size:12.5px;color:var(--muted);font-weight:600}
.facts{font-size:14px;color:var(--muted);margin-bottom:18px}
.facts b{color:var(--ink)}
.r-title{font-size:30px;line-height:1.1;font-weight:800;letter-spacing:-.02em;margin:0 0 6px}
@media screen and (max-width:700px){.sheet{padding:22px 18px}.idx{grid-template-columns:minmax(0,1fr)}}
@media print{@page{size:A4;margin:12mm 0}body{background:#fff;margin:0}.toolbar{display:none!important}.wrap{padding:0;gap:0}.sheet{width:210mm;max-width:none;box-shadow:none;break-before:page;padding-block:0}.sheet:first-of-type{break-before:auto}tr,.fala p{break-inside:avoid}}
'''
def page(title, desc, body, pdfname, pdffile):
    return f'''<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<div class="wrap">
<div class="toolbar" id="toolbar" hidden><span>{desc}</span><span><span id="msg" role="status"></span> <button class="cta" id="exportar" type="button">Baixar PDF</button></span></div>
{body}
</div>
<script>
{{
document.querySelectorAll("img.logo").forEach(i => i.src = "{logo}");
(async () => {{
  const downloads = window.claude?.use ? await window.claude.use("downloads") : null;
  if (!downloads) return;
  const bar = document.getElementById("toolbar"), btn = document.getElementById("exportar"), msg = document.getElementById("msg");
  bar.hidden = false;
  btn.addEventListener("click", async () => {{
    btn.disabled = true; msg.textContent = "Preparando o PDF…";
    try {{ const res = await fetch("{pdffile}"); if (!res.ok) throw {{ code: "unavailable" }};
      await downloads.save({{ filename: "{pdfname}", data: await res.blob() }}); msg.textContent = "PDF salvo."; }}
    catch (e) {{ msg.textContent = e && e.code === "declined" ? "" : "Não deu para baixar por aqui."; }}
    finally {{ btn.disabled = false; }}
  }});
}})();
}}
</script>
'''
HEAD = lambda right: f'<div class="head"><img alt="Nexus" class="logo"><span>{right}</span></div>'

# ---------- completo ----------
idx = ''.join(f'<a href="#r{k+1}"><span class="num">Roteiro {k+1}</span><b>{tit}</b><span>{meta(open(f"roteiros/{f}.md",encoding="utf-8").read(),"Pilar")}</span></a>' for k,(f,tit,u) in enumerate(R))
body = f'''<section class="sheet">{HEAD("Lexitech · uso interno · 3 de dezembro de 2026")}
<h1>Roteiros Lexitech, completos</h1>
<p class="lead">Os 3 roteiros com tudo: a ideia, os ganchos, a tabela cena a cena, o texto, os materiais, a legenda e as pendências. A prancheta de gravação de cada um está no link do topo do roteiro.</p>
<div class="idx">{idx}</div>
<p class="muted">Situação: os 3 em rascunho, aguardando a sua aprovação. O documento do cliente de cada um sai depois dela.</p>
</section>'''
for k,(f,tit,u) in enumerate(R):
    md = open(f'roteiros/{f}.md', encoding='utf-8').read()
    md = re.sub(r'^# .*\n', '', md, count=1)
    md = re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]+\)', r'\1', md)   # links locais viram texto
    md = re.sub(r'^- \[[ x]\] ', '- ', md, flags=re.M)
    L = md.split('\n'); out = []
    for k, l in enumerate(L):
        kind = 'li' if re.match(r'^(\s*[-*] |\d+\. )', l) else 'tb' if l.startswith('|') else 'p' if l.strip() else ''
        prev = out[-1] if out else ''
        pk = 'li' if re.match(r'^(\s*[-*] |\d+\. )', prev) else 'tb' if prev.startswith('|') else 'p' if prev.strip() else ''
        if kind in ('li', 'tb') and pk and pk != kind and not (kind == 'li' and l.startswith(' ')): out.append('')
        out.append(l)
    md = '\n'.join(out)
    h = markdown.markdown(md, extensions=['tables'])
    h = re.sub(r'(https://claude\.ai/artifact/\w+)(?![^<]*</a>)', r'<a href="\1">\1</a>', h)
    h = h.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>')
    body += f'<section class="sheet" id="r{k+1}">{HEAD(f"Roteiro {k+1} de 3")}<span class="num">Roteiro {k+1}</span><p class="r-title">{tit}</p>{h}</section>'
open('roteiros/2026-12-03-lexitech-roteiros-completo.html','w',encoding='utf-8').write(
  page("Roteiros Lexitech completos", "Documento interno com os 3 roteiros completos.", body, "Lexitech - 3 roteiros completos.pdf", "roteiros-completo.pdf"))

# ---------- só o texto ----------
body = f'''<section class="sheet">{HEAD("Lexitech · roteiros · 3 de dezembro de 2026")}
<h1>Roteiros Lexitech</h1>
<p class="lead">O texto de cada vídeo, do jeito que vai ser falado.</p>'''
for k,(f,tit,u) in enumerate(R):
    md = open(f'roteiros/{f}.md', encoding='utf-8').read()
    fl = falas(md)
    ps = ''.join(f'<p><span class="bl">{html.escape(b)}</span>{html.escape(x)}</p>' for b,x in fl)
    body += f'''<h2 style="margin-top:{'22px' if k==0 else '34px'}"><span class="num" style="display:block;font-size:12.5px">Roteiro {k+1}</span>{tit}</h2>
<p class="facts"><b>Pilar:</b> {meta(md,"Pilar")} · <b>Objetivo:</b> {meta(md,"Objetivo")}</p>
<div class="fala">{ps}</div>'''
body += '</section>'
open('roteiros/2026-12-03-lexitech-roteiros-texto.html','w',encoding='utf-8').write(
  page("Roteiros Lexitech texto", "Os 3 roteiros, só o texto falado.", body, "Lexitech - roteiros (texto).pdf", "roteiros-texto.pdf"))
print([len(falas(open(f'roteiros/{f}.md',encoding='utf-8').read())) for f,_,_ in R])
