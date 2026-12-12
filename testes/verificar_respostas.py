"""Roda em Python de verdade o código de cada exercício e confere a resposta marcada.

Vale para os exercícios "O que aparece na tela?" (escolha) e "Digite o que aparece" (digitar):
o código roda num processo separado, a saída é comparada com a resposta certa e com as
erradas (uma opção errada que também bate com a saída deixaria a pergunta ambígua).

Exercícios cujo código depende de algo de fora (um arquivo, um DataFrame criado antes)
ficam como "não verificável" e não reprovam. Numa lacuna, o campo "preparo" pode criar
esse contexto (só o teste usa; o jogo não mostra), e aí ela passa a ser conferida. Se a resposta certa for "Dá erro", o código
precisa dar erro de verdade.

Uso: python testes/verificar_respostas.py      (sai com código 1 se algo estiver errado)
"""
import json
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MUNDOS = RAIZ / "conteudo" / "mundos"

# O que o jogo supõe que já está carregado quando mostra um trecho de código.
PREAMBULO = """
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
def gini(y):
    p = np.bincount(y) / len(y)
    return 1 - np.sum(p ** 2)
"""
ERRO = {"pt": "Dá erro", "en": "Error"}
NADA = {"pt": "Nada", "en": "Nothing"}


def rodar(codigo):
    r = subprocess.run([sys.executable, "-I", "-c", PREAMBULO + "\n" + codigo],
                       capture_output=True, text=True, timeout=60,
                       env={**os.environ, "PYTHONIOENCODING": "utf-8", "MPLBACKEND": "Agg"})
    erro = r.stderr.strip().splitlines()[-1] if r.returncode else ""
    return r.stdout, erro


def norm(s):
    """Compara como a tela mostra: mantém as quebras de linha, ignora espaços nas pontas."""
    return "\n".join(l.rstrip() for l in str(s).replace("\r", "").strip().splitlines())


def norm_digitado(s):
    """Igual ao jogo: espaços repetidos viram um e aspas nas pontas são ignoradas."""
    t = " ".join(str(s).split())
    return t[1:-1] if len(t) > 1 and t[0] == t[-1] and t[0] in "'\"" else t


def e_erro(o):
    return isinstance(o, dict) and o.get("pt", "").startswith("Dá erro")


def texto_opcao(o):
    return o if isinstance(o, str) else None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    falhas, nao_verif, ok = [], [], 0
    for arq in sorted(MUNDOS.glob("*.json")):
        mundo = json.loads(arq.read_text(encoding="utf-8"))
        for licao in mundo["licoes"]:
            for ex in licao["exercicios"]:
                saida_esperada = ex["pergunta"] in ("out", "typ") and "codigo" in ex
                if not saida_esperada:
                    continue
                out, erro = rodar(ex["codigo"])
                if ex["tipo"] == "digitar":
                    certa, erradas = ex["resposta"], []
                else:
                    certa = ex["opcoes"][ex["certa"]]
                    erradas = [o for i, o in enumerate(ex["opcoes"]) if i != ex["certa"]]
                onde = f'{arq.name} {ex["id"]}'
                if e_erro(certa):
                    if erro and not erro.startswith(("NameError", "ModuleNotFoundError", "FileNotFoundError")):
                        ok += 1
                    elif erro:
                        nao_verif.append(f"{onde}: depende de contexto ({erro})")
                    else:
                        falhas.append(f"{onde}: a resposta é 'Dá erro', mas o código rodou e mostrou {out!r}")
                    continue
                if erro:
                    if erro.startswith(("NameError", "ModuleNotFoundError", "FileNotFoundError")):
                        nao_verif.append(f"{onde}: depende de contexto ({erro})")
                    else:
                        falhas.append(f"{onde}: o código deu erro ({erro}), mas a resposta certa é {certa!r}")
                    continue
                real = norm(out)
                if ex["tipo"] == "digitar":
                    bate = norm_digitado(certa) == norm_digitado(real)
                else:
                    bate = (real == "") if certa == NADA else norm(certa) == real
                if not bate:
                    falhas.append(f"{onde}: marcada {certa!r}, mas o Python mostra {norm(out)!r}")
                    continue
                amb = [o for o in erradas if texto_opcao(o) is not None and norm(o) == real]
                if amb:
                    falhas.append(f"{onde}: a opção errada {amb[0]!r} também é a saída real")
                    continue
                ok += 1
        for ex in (e for l in mundo["licoes"] for e in l["exercicios"] if e["tipo"] == "lacuna"):
            onde = f'{arq.name} {ex["id"]}'
            codigo = ex["codigo"]
            for v in ex["lacunas"]:
                codigo = codigo.replace("___", v, 1)
            # "preparo": o que o trecho supõe que já existe (um DataFrame, uma série). Só o teste usa.
            out, erro = rodar(ex.get("preparo", "") + "\n" + codigo)
            if erro and erro.startswith(("NameError", "ModuleNotFoundError")):
                nao_verif.append(f"{onde}: lacuna depende de contexto ({erro})")
            elif erro:
                falhas.append(f"{onde}: com as lacunas certas o código dá erro ({erro})")
            elif "saida" in ex and norm(out) != norm(ex["saida"]):
                falhas.append(f"{onde}: com as lacunas certas sai {norm(out)!r}, esperado {ex['saida']!r}")
            else:
                ok += 1
        # mini desafios dentro das lições: a solução precisa dar a saída esperada, e o código inicial não
        for ex in (e for l in mundo["licoes"] for e in l["exercicios"] if e["tipo"] == "python"):
            onde = f'{arq.name} {ex["id"]}'
            out, erro = rodar(ex["solucao"])
            if erro or norm(out) != norm(ex["saida"]):
                falhas.append(f"{onde}: a solução mostra {norm(out)!r} {erro} em vez de {ex['saida']!r}")
            else:
                ok += 1
            out0, _ = rodar(ex["inicial"])
            if norm(out0) == norm(ex["saida"]):
                falhas.append(f"{onde}: o código inicial já resolve o mini desafio")
        d = mundo.get("desafio")
        if d:
            onde = f'{arq.name} desafio {d["id"]}'
            out, erro = rodar(d["solucao"])
            if erro or norm(out) != norm(d["saida"]):
                falhas.append(f"{onde}: a solução mostra {norm(out)!r} {erro} em vez de {d['saida']!r}")
            else:
                ok += 1
            out0, _ = rodar(d["inicial"])
            if norm(out0) == norm(d["saida"]):
                falhas.append(f"{onde}: o código inicial já resolve o desafio")
    print(f"{ok} respostas conferidas rodando o código, {len(nao_verif)} não verificáveis, {len(falhas)} com problema.")
    for f in nao_verif:
        print("  · " + f)
    for f in falhas:
        print("  ✗ " + f)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
