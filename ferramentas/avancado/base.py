"""Peças para escrever as missões do nível avançado (a trilha do rio). Cada missão é um arquivo aNN_nome.py nesta pasta.

O que vai para o jogo: guia, enunciados, código inicial, provas, dicas, solução e explicação.
O que só o teste usa (testes/avancado.py): `outras` (outras soluções certas) e `erros` (enganos típicos,
com um pedaço do retorno que cada um precisa receber).
"""
import textwrap

from .comentarios import bilingue

MISSOES = []


def t(par):
    """(pt, en) vira {"pt":..., "en":...}; texto só, igual nos dois idiomas, continua texto."""
    if par is None or isinstance(par, str):
        return par
    pt, en = par
    return {"pt": textwrap.dedent(pt).strip("\n"), "en": textwrap.dedent(en).strip("\n")}


def cod(c):
    """Código: tira o recuo comum e garante uma quebra no fim. Aceita (pt, en) quando os comentários mudam."""
    if isinstance(c, tuple):
        return {"pt": cod(c[0]), "en": cod(c[1])}
    return textwrap.dedent(c).strip("\n") + "\n"


def arqs(a):
    return {"programa.py": cod(a)} if not isinstance(a, dict) else {n: cod(c) for n, c in a.items()}


def nos_dois(a):
    """Os arquivos que o aluno vê, com os comentários em pt e en."""
    return {n: bilingue(c) for n, c in arqs(a).items()}


# ---------- guia ----------
def T(pt, en):
    return {"tipo": "texto", "texto": t((pt, en))}


def C(codigo, saida=None, legenda=None, conferir=True, pacotes=None, dados=None):
    """Trecho para ler. Com `saida`, o teste roda o código e compara com o que está escrito aqui."""
    b = {"tipo": "codigo", "codigo": bilingue(cod(codigo))}
    if saida is not None:
        b["saida"] = textwrap.dedent(saida).strip("\n") if isinstance(saida, str) else {k: textwrap.dedent(v).strip("\n") for k, v in zip(("pt", "en"), saida)}
    if legenda:
        b["legenda"] = t(legenda)
    b["_teste"] = {"conferir": conferir, "pacotes": pacotes or [], "dados": dados or {}}
    return b


def N(pt, en):
    """Nota: a armadilha ou a informação de versão."""
    return {"tipo": "nota", "texto": t((pt, en))}


# ---------- exercícios ----------
def programa(id, titulo, pede, base, solucao, provas, dicas, explica, *, fixos=None, dados=None, entrada=None, preparo="", pacotes=None,
             sozinho=False, pytest=False, principal="programa.py", herda=None, outras=(), erros=()):
    return {"id": id, "tipo": "codigo", "titulo": t(titulo), "pede": t(pede), "base": nos_dois(base), "solucao": nos_dois(solucao), "fixos": nos_dois(fixos) if fixos else {},
            "dados": dados or {}, "entrada": entrada or [], "preparo": cod(preparo) if preparo else "", "provas": [{"nome": t(n), "codigo": cod(c)} for n, c in provas],
            "dicas": [t(d) for d in dicas], "explica": t(explica), "pacotes": pacotes or [], "sozinho": sozinho, "pytest": pytest, "principal": principal, "herda": herda or {},
            "_outras": [arqs(o) for o in outras], "_erros": [(arqs(c), trecho) for c, trecho in erros]}


def escolha(id, titulo, pergunta, opcoes, certa, explica, codigo=None):
    """opcoes: lista de (pt, en, retorno pt, retorno en); o retorno da certa pode ficar vazio."""
    return {"id": id, "tipo": "escolha", "titulo": t(titulo), "pede": t(pergunta), "codigo": cod(codigo) if codigo else None,
            "opcoes": [{"texto": t((a, b)), "fb": t((c, d)) if c else None} for a, b, c, d in opcoes], "certa": certa, "explica": t(explica)}


def missao(id, lugar, mundo, minutos, titulo, resumo, caso, guia, etapas, limites, trabalho, pontes=(), fontes=()):
    """lugar: o desenho do lugar na trilha do rio; mundo: o mundo do curso que abre a missão."""
    MISSOES.append({"id": id, "lugar": lugar, "mundo": mundo, "minutos": minutos, "titulo": t(titulo), "resumo": t(resumo), "caso": t(caso), "guia": guia,
                    "etapas": etapas, "limites": t(limites), "trabalho": t(trabalho), "pontes": [{"url": u, "texto": t(x)} for u, x in pontes],
                    "fontes": [{"url": u, "texto": x} for u, x in fontes]})
