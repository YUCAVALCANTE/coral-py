"""Gera o texto que o Google lê no index.html e uma página estática por mundo.

O jogo é montado por JavaScript, e uma página que só aparece depois do JS rodar
é quase vazia para os buscadores. Este script escreve, a partir do conteúdo das
lições, o bloco de texto do index.html (entre os marcadores seo:inicio/seo:fim),
os dados estruturados Course e as páginas mundos/<nome>/index.html.

Rode depois de mudar o conteúdo:  python ferramentas/gerar_paginas.py
"""
import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
URL = "https://yucavalcante.com/coral-py/"
TITULO = "Curso de Python grátis e jogando, do zero · Coral.py"
DESCRICAO = ("Curso de Python grátis, do zero e jogando: 16 mundos, {n} lições e {a} missões avançadas, "
             "do print a pandas e árvore de decisão, com Python de verdade no navegador.")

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


def avancado():
    """O nível avançado (a trilha do rio): missões à parte dos mundos, fora do certificado."""
    return json.loads((RAIZ / "conteudo/avancado/indice.json").read_text(encoding="utf-8"))["missoes"]


def bloco_index(ms, n, av):
    itens = "\n".join(
        f'<li><a href="mundos/{m["slug"]}/">Mundo {m["num"]}: {e(m["titulo"]["pt"])}</a>: {e(m["descricao"]["pt"])}</li>'
        for m in ms)
    extra = "\n".join(f'<li><a href="#rio/{m["id"]}">{e(m["titulo"]["pt"])}</a>: {e(m["resumo"]["pt"])}</li>' for m in av)
    etapas = sum(len(m["etapas"]) for m in av)
    return f"""<!-- seo:inicio (gerado por ferramentas/gerar_paginas.py; o jogo troca este bloco ao carregar) -->
<main class="wrap seo" style="padding:32px 16px">
<h1>Curso de Python grátis e jogando, do zero</h1>
<p>O Coral.py é um jogo gratuito e open source para aprender Python do zero, em português e inglês. São 16 mundos e {n} lições curtas, com exercícios de escolher, digitar e montar código, mini desafios com Python de verdade rodando no navegador, revisão espaçada e certificado no fim. Não precisa instalar nada nem criar conta.</p>
<p>É para quem nunca programou e para quem quer chegar à análise de dados: a trilha vai do primeiro <code>print</code> a pandas, gráficos com Matplotlib e Seaborn, Polars, séries temporais e uma árvore de decisão escrita do zero, com dados reais do comércio exterior e de voos no Brasil.</p>
<h2>Os 16 mundos</h2>
<ol>
{itens}
</ol>
<h2>Nível avançado: a trilha do rio</h2>
<p>Depois do curso, {len(av)} missões com casos de trabalho e {etapas} etapas, quase todas de escrever e consertar programas inteiros, com o código conferido por testes de verdade. Cada missão abre quando você termina o mundo ligado a ela, e todas ficam abertas para quem terminou o curso. É um extra: não conta para o certificado.</p>
<ol>
{extra}
</ol>
<p>Carregando a trilha…</p>
</main>
<!-- seo:fim -->"""


# A mesma carga horária que o certificado mostra (CARGA.py em js/certificado.js, no hub Code Fauna).
HORAS_DO_CERTIFICADO = 12


def json_ld(ms, n, av):
    casa = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}
    gratis = {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"}
    minutos = sum(m["minutos"] for m in av)
    dados = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de Python grátis e jogando · Coral.py",
        "description": DESCRICAO.format(n=n, a=len(av)),
        "url": URL,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Do iniciante ao intermediário",
        "teaches": ["Python", "pandas", "análise de dados", "visualização de dados"],
        "image": URL + "img/og.png",
        "provider": casa,
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": gratis,
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS_DO_CERTIFICADO}H"},
        "syllabusSections": [
            {"@type": "Syllabus", "name": f"Mundo {m['num']}: {m['titulo']['pt']}", "description": m["descricao"]["pt"],
             "url": f"{URL}mundos/{m['slug']}/"} for m in ms],
        # o extra é um curso à parte, com a própria duração: ele não conta para o certificado
        "hasPart": {
            "@type": "Course",
            "name": "A trilha do rio · nível avançado do Coral.py",
            "description": f"{len(av)} missões de trabalho em Python depois do curso: testes, arquivos, APIs, pandas e um projeto aberto. Extra opcional, fora do certificado.",
            "url": URL + "#rio",
            "inLanguage": ["pt-BR", "en"],
            "isAccessibleForFree": True,
            "educationalLevel": "Avançado",
            "coursePrerequisites": "Os mundos 1 a 11 do Coral.py, ou o equivalente em Python básico.",
            "provider": casa,
            "offers": gratis,
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{minutos // 60}H{minutos % 60}M"},
            "syllabusSections": [{"@type": "Syllabus", "name": m["titulo"]["pt"], "description": m["resumo"]["pt"], "url": f"{URL}#rio/{m['id']}"} for m in av],
        },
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
        '<a href="../../">Todos os mundos</a>',
        prox and f'<a href="../{prox["slug"]}/">Mundo {prox["num"]}: {e(prox["titulo"]["pt"])} →</a>']))
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": titulo.split(" · ")[0],
          "description": desc, "url": url, "inLanguage": "pt-BR", "isAccessibleForFree": True,
          "learningResourceType": "Lição interativa", "educationalLevel": "Iniciante",
          "isPartOf": {"@type": "Course", "name": "Curso de Python grátis e jogando · Coral.py", "url": URL}}
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://*.goatcounter.com; connect-src 'self' https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'">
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
<script src="/code-fauna/js/medicao.js" defer></script>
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


def main():
    ms = list(mundos())
    n = sum(len(m["licoes"]) for m in ms)
    av = avancado()
    idx = RAIZ / "index.html"
    t = idx.read_text(encoding="utf-8")
    for marca, novo in (("seo", bloco_index(ms, n, av)), ("ld", json_ld(ms, n, av))):
        r = trocar(t, marca, novo)
        if r is None:
            raise SystemExit(f"Marcadores <!-- {marca}:inicio --> / <!-- {marca}:fim --> não encontrados no index.html")
        t = r
    t = re.sub(r"<title>.*?</title>", f"<title>{e(TITULO)}</title>", t)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x.group(1) + e(DESCRICAO.format(n=n, a=len(av))), t)
    idx.write_text(t, encoding="utf-8")
    for m in ms:
        p = RAIZ / "mundos" / m["slug"] / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(pagina_mundo(m, ms), encoding="utf-8")
    print(f"index.html e {len(ms)} páginas de mundo gerados ({n} lições).")
    print("URLs para o sitemap:")
    print(URL)
    for m in ms:
        print(f"{URL}mundos/{m['slug']}/")


if __name__ == "__main__":
    main()
