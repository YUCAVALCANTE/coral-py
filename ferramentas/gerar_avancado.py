"""Gera conteudo/avancado/ a partir das missões escritas em ferramentas/avancado/.

  python ferramentas/gerar_avancado.py              grava os arquivos
  python ferramentas/gerar_avancado.py --conferir   só confere se estão em dia (é o que o CI roda)

Os campos que só o teste usa (`_outras`, `_erros`, `_teste`) ficam na fonte e não vão para o jogo.
"""
import importlib
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.dont_write_bytecode = True
SAIDA = RAIZ / "conteudo" / "avancado"

# As camadas do perfil do solo, da superfície para o fundo: (id, nome, o que se aprende, missões)
CAMADAS = [
    ("raizes", ("Terra de raízes", "Root layer"), ("A linguagem que faltava", "The rest of the language"), 4),
    ("barro", ("Barro vermelho", "Red clay"), ("Código em que se confia", "Code you can trust"), 4),
    ("cascalho", ("Cascalho", "Gravel"), ("Código para outras pessoas", "Code for other people"), 3),
    ("rocha", ("Rocha", "Bedrock"), ("O mundo lá fora: rede e dados", "The world outside: network and data"), 3),
    ("nascente", ("A nascente", "The spring"), ("O projeto aberto", "The open project"), 1),
]


def carregar():
    base = importlib.import_module("avancado.base")
    base.MISSOES.clear()
    for arq in sorted((RAIZ / "ferramentas" / "avancado").glob("a[0-9][0-9]_*.py")):
        nome = f"avancado.{arq.stem}"
        sys.modules.pop(nome, None)
        importlib.import_module(nome)
    return base.MISSOES


def limpar(x):
    if isinstance(x, dict):
        return {k: limpar(v) for k, v in x.items() if not k.startswith("_") and v not in (None, [], {}, "", False)}
    if isinstance(x, list):
        return [limpar(v) for v in x]
    return x


def montar():
    ms = carregar()
    arquivos, indice, i = {}, {"camadas": [], "missoes": []}, 0
    for id_, nome, assunto, n in CAMADAS:
        daqui = ms[i:i + n]
        i += n
        indice["camadas"].append({"id": id_, "nome": dict(zip(("pt", "en"), nome)), "assunto": dict(zip(("pt", "en"), assunto)), "missoes": [m["id"] for m in daqui]})
    for m in ms:
        cods = [e for e in m["etapas"] if e["tipo"] == "codigo"]
        indice["missoes"].append({"id": m["id"], "camara": m["camara"], "mundo": m["mundo"], "minutos": m["minutos"], "titulo": m["titulo"], "resumo": m["resumo"],
                                  "etapas": [e["id"] for e in m["etapas"]], "codigos": len(cods)})
        limpa = limpar(m)
        for bruta, e in zip(m["etapas"], limpa["etapas"]):
            if e["tipo"] == "escolha":
                e["certa"] = bruta["certa"]
        arquivos[f"{m['id']}.json"] = json.dumps(limpa, ensure_ascii=False, indent=1) + "\n"
    arquivos["indice.json"] = json.dumps(indice, ensure_ascii=False, indent=1) + "\n"
    return arquivos


def main():
    arquivos, ruins = montar(), []
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, texto in arquivos.items():
        p = SAIDA / nome
        if "--conferir" in sys.argv:
            if not p.exists() or p.read_text(encoding="utf-8") != texto:
                ruins.append(nome)
        else:
            p.write_text(texto, encoding="utf-8")
    sobra = {p.name for p in SAIDA.glob("*.json")} - set(arquivos)
    if "--conferir" in sys.argv:
        if ruins or sobra:
            print("Fora de dia:", sorted(ruins), "sobrando:", sorted(sobra), "\nRode: python ferramentas/gerar_avancado.py")
            return 1
        print(f"conteudo/avancado/ em dia ({len(arquivos) - 1} missões).")
        return 0
    for nome in sobra:
        (SAIDA / nome).unlink()
    print(f"{len(arquivos) - 1} missões gravadas em conteudo/avancado/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
