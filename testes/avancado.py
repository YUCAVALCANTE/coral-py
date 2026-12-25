"""Confere as missões do nível avançado (a trilha do rio) rodando tudo em Python de verdade, com as mesmas provas do navegador.

- a solução oficial e as outras soluções certas passam em todas as provas (com sementes diferentes);
- o código inicial não passa, e cada engano típico falha com o retorno que foi escrito para ele;
- os exemplos do guia mostram exatamente a saída que está no texto;
- textos em pt e en, dicas em degraus, opções de escolha sem padrão, ids publicados que não podem sumir.

Uso: python testes/avancado.py [a05 a06...] [--atualizar]     (Python 3.12, o mesmo do Pyodide 0.27.2)
"""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.dont_write_bytecode = True
from gerar_avancado import TRECHOS, carregar  # noqa: E402

PUBLICADOS = RAIZ / "conteudo" / "avancado-ids.txt"
SEMENTES = (1, 20261224, 987654321)
RODA = "import sys, resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30)); sys.path.insert(0, sys.argv[1]); import provas; sys.stdout.reconfigure(encoding='utf-8'); print(chr(30) + provas.atender(sys.stdin.read()))"


def lingua(x, lg):
    """Escolhe o idioma nos arquivos de código que mudam de comentário."""
    return {n: (c[lg] if isinstance(c, dict) else c) for n, c in x.items()}


def atender(ex, arquivos, conferir=True, semente=1, lg="pt"):
    pedido = {"arquivos": {**lingua(ex["fixos"], lg), **lingua(arquivos, lg)}, "principal": ex["principal"], "dados": ex["dados"], "entrada": ex["entrada"], "preparo": ex["preparo"],
              "provas": [p["codigo"] for p in ex["provas"]], "conferir": conferir, "semente": semente, "pytest": ex["pytest"]}
    try:
        r = subprocess.run([sys.executable, "-B", "-c", RODA, str(RAIZ / "js" / "rio")], input=json.dumps(pedido), capture_output=True, text=True, timeout=60,
                           env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}, cwd=tempfile.gettempdir())
    except subprocess.TimeoutExpired:
        return {"ok": False, "erro": {"tipo": "Tempo"}, "provas": [], "saida": ""}
    if chr(30) not in r.stdout:
        return {"ok": False, "erro": {"tipo": "Quebrou", "msg": r.stderr[-1500:]}, "provas": [], "saida": ""}
    return json.loads(r.stdout.rsplit(chr(30), 1)[1])


def retorno(r):
    if r["ok"]:
        return "PASSOU"
    ult = r["provas"][-1] if r["provas"] else {}
    e = ult.get("erro") or r.get("erro") or {}
    return " | ".join(filter(None, [ult.get("fb", {}).get("pt"), e.get("tipo"), str(e.get("msg", ""))[-600:], f"veio={ult.get('veio')}" if ult.get("veio") else "", f"esperado={ult.get('esperado')}" if ult.get("esperado") else "", ult.get("chamada")]))


def faltam_idiomas(x, onde, erros):
    if isinstance(x, dict):
        if "pt" in x or "en" in x:
            if not (str(x.get("pt", "")).strip() and str(x.get("en", "")).strip()):
                erros.append(f"{onde}: texto sem pt e en")
            return
        for k, v in x.items():
            faltam_idiomas(v, f"{onde}.{k}", erros)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            faltam_idiomas(v, f"{onde}[{i}]", erros)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    so = [a for a in sys.argv[1:] if not a.startswith("--")]
    todas = carregar()
    ms = [m for m in todas if not so or m["id"] in so]
    erros, tarefas = [], []

    def tarefa(nome, fazer):
        tarefas.append((nome, fazer))

    ids = [e["id"] for m in todas for e in m["etapas"]] + [m["id"] for m in todas]
    if len(set(ids)) != len(ids):
        erros.append(f"ids repetidos: {sorted({i for i in ids if ids.count(i) > 1})}")
    for m in ms:
        faltam_idiomas({k: v for k, v in m.items()}, m["id"], erros)
        if not 3 <= len(m["etapas"]) <= 6:
            erros.append(f"{m['id']}: uma missão tem de 3 a 6 exercícios")
        if m["etapas"][-1]["tipo"] != "codigo" or not m["etapas"][-1]["sozinho"]:
            erros.append(f"{m['id']}: o último exercício é de construir, quase sem ajuda")
        if sum(e["tipo"] == "codigo" for e in m["etapas"]) * 2 <= len(m["etapas"]):
            erros.append(f"{m['id']}: a maioria dos exercícios precisa ser de código")
        for i, b in enumerate(m["guia"]):
            if b["tipo"] == "codigo" and "saida" in b and b["_teste"]["conferir"]:
                def guia(m=m, i=i, b=b, lg="pt"):
                    with tempfile.TemporaryDirectory() as d:
                        for n, c in b["_teste"]["dados"].items():
                            (Path(d) / n).write_text(c, encoding="utf-8")
                        r = subprocess.run([sys.executable, "-B", "-c", b["codigo"] if isinstance(b["codigo"], str) else b["codigo"][lg]], capture_output=True, text=True, cwd=d, timeout=60, env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1", "PYTHONPATH": d})
                    veio = "\n".join(l.rstrip() for l in (r.stdout + (r.stderr.strip().splitlines()[-1] if r.returncode else "")).strip().splitlines())
                    alvo = b["saida"] if isinstance(b["saida"], str) else b["saida"][lg]
                    return None if veio == alvo.strip() else f"{m['id']} guia[{i}] ({lg}): o texto diz\n{alvo}\n--- e o Python mostra\n{veio}"
                for lg in ("pt", "en") if any(isinstance(b[k], dict) for k in ("codigo", "saida")) else ("pt",):
                    tarefa("guia", lambda guia=guia, lg=lg: guia(lg=lg))
        for e in m["etapas"]:
            if e["tipo"] == "escolha":
                op = e["opcoes"]
                if len(op) != 4 or not 0 <= e["certa"] < 4:
                    erros.append(f"{e['id']}: a escolha precisa de 4 opções e uma certa")
                for lg in ("pt", "en"):
                    tam = [len(o["texto"][lg]) for o in op]
                    if tam[e["certa"]] == max(tam) and tam[e["certa"]] > 1.25 * sorted(tam)[-2]:
                        erros.append(f"{e['id']} ({lg}): a certa é bem mais longa que as outras {tam}")
                    if min(tam) * 2 < max(tam):
                        erros.append(f"{e['id']} ({lg}): opções de tamanhos muito diferentes {tam}")
                if any(not o["fb"] for i, o in enumerate(op) if i != e["certa"]):
                    erros.append(f"{e['id']}: toda opção errada precisa de retorno próprio")
                continue
            if len(e["dicas"]) < 2:
                erros.append(f"{e['id']}: pelo menos 2 dicas em degraus")
            if len(e["_erros"]) < 2:
                erros.append(f"{e['id']}: pelo menos 2 enganos típicos no teste")
            for lg in ("pt", "en"):
                for n, c in lingua({**e["base"], **e["solucao"]}, lg).items():
                    longas = [l for l in c.splitlines() if len(l) > 100]
                    if longas and n.endswith(".py"):
                        erros.append(f"{e['id']} {n}: linha com mais de 100 letras")
            for s in SEMENTES:
                def solucao(e=e, s=s):
                    r = atender(e, e["solucao"], semente=s, lg="en" if s == 1 else "pt")
                    return None if r["ok"] else f"{e['id']}: a solução oficial não passa: {retorno(r)}"
                tarefa("solução", solucao)
            for k, o in enumerate(e["_outras"]):
                def outra(e=e, k=k, o=o):
                    r = atender(e, {**e["base"], **o}, semente=7)
                    return None if r["ok"] else f"{e['id']}: a outra solução {k + 1} deveria passar: {retorno(r)}"
                tarefa("outra solução", outra)

            def inicial(e=e):
                return f"{e['id']}: o código inicial já passa" if atender(e, e["base"])["ok"] else None
            tarefa("código inicial", inicial)
            for k, (c, trecho) in enumerate(e["_erros"]):
                def engano(e=e, k=k, c=c, trecho=trecho):
                    r = atender(e, {**e["base"], **c})
                    return None if not r["ok"] and trecho in retorno(r) else f"{e['id']}: o engano {k + 1} devia dizer “{trecho}”, e veio: {retorno(r)}"
                tarefa("engano", engano)
    if not so:
        if sum(n for *_, n in TRECHOS) != len(todas):
            erros.append(f"os trechos somam {sum(n for *_, n in TRECHOS)} missões, mas há {len(todas)}")
        certas = [e["certa"] for m in todas for e in m["etapas"] if e["tipo"] == "escolha"]
        if certas and max(certas.count(i) for i in range(4)) > len(certas) * 0.4:
            erros.append(f"a posição da resposta certa se repete demais: {certas}")
        publicados = PUBLICADOS.read_text(encoding="utf-8").split() if PUBLICADOS.exists() else []
        sumiram = [i for i in publicados if i not in ids]
        if sumiram:
            erros.append(f"ids já publicados sumiram (o progresso usa esses ids): {sumiram}")
        novos = [i for i in ids if i not in publicados]
        if novos and "--atualizar" in sys.argv:
            PUBLICADOS.write_text("\n".join(publicados + novos) + "\n", encoding="utf-8")
        elif novos:
            erros.append(f"{len(novos)} ids novos: rode com --atualizar depois de conferir")
    conta = {}
    with ThreadPoolExecutor(int(os.environ.get("PARTES", "3"))) as ex:
        for (nome, _), r in zip(tarefas, ex.map(lambda x: x[1](), tarefas)):
            conta[nome] = conta.get(nome, 0) + 1
            if r:
                erros.append(r)
    print(f"{len(ms)} missões, {sum(len(m['etapas']) for m in ms)} exercícios. " + ", ".join(f"{v} × {k}" for k, v in conta.items()) + f". {len(erros)} problema(s).")
    for e in erros:
        print("  ✗ " + e)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
