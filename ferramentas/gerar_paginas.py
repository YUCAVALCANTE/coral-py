"""Gera o texto que o Google lê no index.html e uma página estática por mundo.

O jogo é montado por JavaScript, e uma página que só aparece depois do JS rodar
é quase vazia para os buscadores. Este script escreve, a partir do conteúdo das
lições, o bloco de texto do index.html (entre os marcadores seo:inicio/seo:fim),
os dados estruturados Course, a página da ementa (ementa/index.html) e as
páginas mundos/<nome>/index.html.

Rode depois de mudar o conteúdo:  python ferramentas/gerar_paginas.py
"""
import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
URL = "https://yucavalcante.com/coral-py/"
TITULO = "Curso de Python grátis e jogando, do zero · Coral.py"
DESCRICAO = ("Curso de Python grátis, do zero e jogando: 16 mundos e {n} lições, do print a pandas, "
             "gráficos e árvore de decisão, com Python de verdade no navegador.")

# Como cada mundo aparece na busca ("<tema>: aula grátis com exercícios").
BUSCA = {
    "primeiros-passos": "Primeiros passos em Python",
    "tipos": "Tipos de dados em Python",
    "variaveis": "Variáveis em Python",
    "decisoes": "if e else em Python",
    "listas": "Listas e for em Python",
    "dicionarios": "Dicionários em Python",
    "funcoes": "Funções em Python",
    "erros-e-classes": "try, except e classes em Python",
    "pacotes": "Pacotes e pip em Python",
    "numpy": "NumPy para iniciantes",
    "pandas": "pandas para iniciantes",
    "matplotlib": "Gráficos com Matplotlib",
    "seaborn": "Gráficos com Seaborn",
    "polars": "Polars para iniciantes",
    "series-temporais": "Séries temporais em Python",
    "arvore-de-decisao": "Árvore de decisão em Python",
}

e = html.escape


def mundos():
    indice = json.loads((RAIZ / "conteudo/indice.json").read_text(encoding="utf-8"))
    for i, nome in enumerate(indice["mundos"], 1):
        m = json.loads((RAIZ / "conteudo/mundos" / nome).read_text(encoding="utf-8"))
        m["num"], m["slug"] = i, re.sub(r"^\d+-|\.json$", "", nome)
        yield m


def bloco_index(ms, n):
    itens = "\n".join(
        f'<li><a href="mundos/{m["slug"]}/">Mundo {m["num"]}: {e(m["titulo"]["pt"])}</a>: {e(m["descricao"]["pt"])}</li>'
        for m in ms)
    return f"""<!-- seo:inicio (gerado por ferramentas/gerar_paginas.py; o jogo troca este bloco ao carregar) -->
<main class="wrap seo" style="padding:32px 16px">
<h1>Curso de Python grátis e jogando, do zero</h1>
<p>O Coral.py é um jogo gratuito e open source para aprender Python do zero, em português e inglês. São 16 mundos e {n} lições curtas, com exercícios de escolher, digitar e montar código, mini desafios com Python de verdade rodando no navegador, revisão espaçada e certificado no fim. Não precisa instalar nada nem criar conta.</p>
<p>É para quem nunca programou e para quem quer chegar à análise de dados: a trilha vai do primeiro <code>print</code> a pandas, gráficos com Matplotlib e Seaborn, Polars, séries temporais e uma árvore de decisão escrita do zero, com dados reais do comércio exterior e de voos no Brasil.</p>
<h2>Os 16 mundos</h2>
<p><a href="ementa/">Ver a ementa completa, com todas as lições</a></p>
<ol>
{itens}
</ol>
<p>Carregando a trilha…</p>
</main>
<!-- seo:fim -->"""


def json_ld(ms, n):
    dados = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de Python grátis e jogando · Coral.py",
        "description": DESCRICAO.format(n=n),
        "url": URL,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Iniciante",
        "teaches": ["Python", "pandas", "análise de dados", "visualização de dados"],
        "image": URL + "img/og.png",
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT20H"},
        "syllabusSections": [
            {"@type": "Syllabus", "name": f"Mundo {m['num']}: {m['titulo']['pt']}", "description": m["descricao"]["pt"],
             "url": f"{URL}mundos/{m['slug']}/"} for m in ms],
    }
    return ('<!-- ld:inicio -->\n<script type="application/ld+json">\n'
            + json.dumps(dados, ensure_ascii=False, indent=1) + "\n</script>\n<!-- ld:fim -->")


def trocar(texto, marca, novo):
    padrao = re.compile(rf"<!-- {marca}:inicio.*?<!-- {marca}:fim -->", re.S)
    return padrao.sub(lambda _: novo, texto) if padrao.search(texto) else None


def pagina_mundo(m, ms):
    busca = BUSCA[m["slug"]]
    titulo = f"{busca}: aula grátis com exercícios · Coral.py"
    lics = m["licoes"]
    desc = (f"Aula grátis de {busca[0].lower() + busca[1:]}: {m['descricao']['pt']}. "
            f"{len(lics)} lições com exercícios e Python de verdade no navegador, do zero.")
    url = f"{URL}mundos/{m['slug']}/"
    corpo = []
    for l in lics:
        corpo.append(f"<h2>{e(l['titulo']['pt'])}</h2>")
        for c in l.get("cartoes", []):
            if c.get("titulo"):
                corpo.append(f"<h3>{e(c['titulo']['pt'])}</h3>")
            corpo.append(f"<p>{e(c['texto']['pt'])}</p>")
            if c.get("codigo"):
                corpo.append(f'<pre class="code" tabindex="0"><code>{e(c["codigo"])}</code></pre>')
        corpo.append(f"<p class=\"small\">{len(l['exercicios'])} exercícios nesta lição.</p>")
    if m.get("desafio"):
        d = m["desafio"]
        corpo.append(f"<h2>Desafio: {e(d['titulo']['pt'])}</h2><p>{e(d['enunciado']['pt'])}</p>")
    ant = next((x for x in ms if x["num"] == m["num"] - 1), None)
    prox = next((x for x in ms if x["num"] == m["num"] + 1), None)
    nav = " · ".join(filter(None, [
        ant and f'<a href="../{ant["slug"]}/">← Mundo {ant["num"]}: {e(ant["titulo"]["pt"])}</a>',
        '<a href="../../ementa/">Ementa completa</a>',
        prox and f'<a href="../{prox["slug"]}/">Mundo {prox["num"]}: {e(prox["titulo"]["pt"])} →</a>']))
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": titulo.split(" · ")[0],
          "description": desc, "url": url, "inLanguage": "pt-BR", "isAccessibleForFree": True,
          "learningResourceType": "Lição interativa", "educationalLevel": "Iniciante",
          "isPartOf": {"@type": "Course", "name": "Curso de Python grátis e jogando · Coral.py", "url": URL}}
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Gerado por ferramentas/gerar_paginas.py a partir de conteudo/. Não edite à mão. -->
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#140c28">
<link rel="icon" href="../../img/icone.svg" type="image/svg+xml">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Coral.py">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../css/jogo.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="voltar" href="/code-fauna/" aria-label="Voltar para a Code Fauna"><span aria-hidden="true">&lt;</span><span class="vt" aria-hidden="true"> Code Fauna</span></a><a class="brand" href="../../">Coral.py</a></div></header>
<main class="wrap seo" style="padding:32px 16px 60px">
<p class="small"><a href="../../">Coral.py</a> · Mundo {m['num']} de {len(ms)}</p>
<h1>{e(busca)}</h1>
<p>{e(m['descricao']['pt'][0].upper() + m['descricao']['pt'][1:])}. Esta é a aula do mundo {m['num']} do Coral.py, um curso de Python grátis em forma de jogo: leia as ideias abaixo e depois pratique com exercícios e Python de verdade no navegador, sem instalar nada.</p>
<p><a class="btn" href="../../#mundo-{m['num']}">Jogar este mundo</a></p>
{chr(10).join(corpo)}
<p><a class="btn" href="../../#mundo-{m['num']}">Praticar no jogo</a></p>
<nav class="small" aria-label="Outros mundos">{nav}</nav>
</main>
</body>
</html>
"""


def pagina_ementa(ms, n):
    """ementa/index.html: o curso inteiro numa página, mundo por mundo, com as lições e o desafio."""
    url = f"{URL}ementa/"
    ex = sum(len(l["exercicios"]) for m in ms for l in m["licoes"])
    titulo = "Ementa do curso de Python grátis · Coral.py"
    desc = (f"Ementa completa do Coral.py, curso de Python grátis e jogando: {len(ms)} mundos, {n} lições e {ex} exercícios, "
            "do print a pandas, gráficos, Polars, séries temporais e árvore de decisão.")
    blocos = []
    for m in ms:
        lics = "".join(f"<li>{e(l['titulo']['pt'])}</li>" for l in m["licoes"])
        des = f"<p><strong>Desafio:</strong> {e(m['desafio']['titulo']['pt'])}</p>" if m.get("desafio") else ""
        blocos.append(f"""<section class="ementa-mundo" aria-labelledby="m{m['num']}">
<h2 id="m{m['num']}">Mundo {m['num']}: {e(m['titulo']['pt'])}</h2>
<p>{e(m['descricao']['pt'][0].upper() + m['descricao']['pt'][1:])}.</p>
<ol class="ementa-licoes">{lics}</ol>
{des}<p class="small"><a href="../mundos/{m['slug']}/">Ler a aula de {e(BUSCA[m['slug']][0].lower() + BUSCA[m['slug']][1:])}</a> · <a href="../#mundo-{m['num']}">Jogar este mundo</a></p>
</section>""")
    ld = {"@context": "https://schema.org", "@type": "Course", "name": "Curso de Python grátis e jogando · Coral.py",
          "description": desc, "url": url, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
          "educationalLevel": "Iniciante", "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
          "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['num']}: {m['titulo']['pt']}",
                                "description": m["descricao"]["pt"], "url": f"{URL}mundos/{m['slug']}/"} for m in ms]}
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Gerado por ferramentas/gerar_paginas.py a partir de conteudo/. Não edite à mão. -->
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#140c28">
<link rel="icon" href="../img/icone.svg" type="image/svg+xml">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coral.py">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/jogo.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="voltar" href="/code-fauna/" aria-label="Voltar para a Code Fauna"><span aria-hidden="true">&lt;</span><span class="vt" aria-hidden="true"> Code Fauna</span></a><a class="brand" href="../">Coral.py</a></div></header>
<main class="wrap seo" style="padding:32px 16px 60px">
<p class="small"><a href="../">Coral.py</a> · Ementa</p>
<h1>Ementa do curso de Python grátis</h1>
<p>O Coral.py é um curso de Python gratuito em forma de jogo, em português e inglês. São {len(ms)} mundos, {n} lições e {ex} exercícios de escolher, digitar e montar código, com mini desafios em Python de verdade rodando no navegador, revisão espaçada e certificado com código de validação para quem conclui com uma conta. Não precisa instalar nada.</p>
<p><strong>Para quem é:</strong> quem nunca programou e quem quer chegar à análise de dados. A trilha vai do primeiro <code>print</code> a pandas, gráficos com Matplotlib e Seaborn, Polars, séries temporais e uma árvore de decisão escrita do zero.</p>
<p><a class="btn" href="../">Começar a jogar</a></p>
{chr(10).join(blocos)}
<p><a class="btn" href="../">Começar a jogar</a></p>
</main>
</body>
</html>
"""


def main():
    ms = list(mundos())
    n = sum(len(m["licoes"]) for m in ms)
    idx = RAIZ / "index.html"
    t = idx.read_text(encoding="utf-8")
    for marca, novo in (("seo", bloco_index(ms, n)), ("ld", json_ld(ms, n))):
        r = trocar(t, marca, novo)
        if r is None:
            raise SystemExit(f"Marcadores <!-- {marca}:inicio --> / <!-- {marca}:fim --> não encontrados no index.html")
        t = r
    t = re.sub(r"<title>.*?</title>", f"<title>{e(TITULO)}</title>", t)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x.group(1) + e(DESCRICAO.format(n=n)), t)
    idx.write_text(t, encoding="utf-8")
    for m in ms:
        p = RAIZ / "mundos" / m["slug"] / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(pagina_mundo(m, ms), encoding="utf-8")
    p = RAIZ / "ementa" / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(pagina_ementa(ms, n), encoding="utf-8")
    print(f"index.html, ementa e {len(ms)} páginas de mundo gerados ({n} lições).")
    print("URLs para o sitemap:")
    print(URL)
    print(f"{URL}ementa/")
    for m in ms:
        print(f"{URL}mundos/{m['slug']}/")


if __name__ == "__main__":
    main()
