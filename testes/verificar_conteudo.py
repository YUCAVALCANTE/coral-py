"""Confere a estrutura do conteúdo antes de publicar.

- todo texto tem português e inglês;
- cada exercício tem o que o seu tipo precisa (a resposta certa existe, há blocos para montar...);
- ids de lições e exercícios são únicos;
- nenhum id já publicado sumiu: o progresso e a revisão das pessoas ficam guardados por id.
  Os ids publicados ficam em conteudo/ids-publicados.txt (rode com --atualizar para acrescentar
  os novos depois de conferir);
- todo gráfico citado num cartão existe no jogo.

Uso: python testes/verificar_conteudo.py [--atualizar]
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONTEUDO = RAIZ / "conteudo"
PUBLICADOS = CONTEUDO / "ids-publicados.txt"
PERGUNTAS_PADRAO = {"out", "tp", "pick", "typ", "gap"}
TIPOS = {"escolha", "digitar", "montar", "lacuna", "python"}


def texto_ok(x):
    return isinstance(x, dict) and str(x.get("pt", "")).strip() and str(x.get("en", "")).strip()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    erros, ids = [], []
    graficos = set(re.findall(r"^ (\w+)\(\)\{", (RAIZ / "js" / "jogo.js").read_text(encoding="utf-8"), re.M))
    indice = json.loads((CONTEUDO / "indice.json").read_text(encoding="utf-8"))["mundos"]
    arquivos = sorted(p.name for p in (CONTEUDO / "mundos").glob("*.json"))
    if sorted(indice) != arquivos:
        erros.append(f"indice.json não lista exatamente os arquivos de conteudo/mundos/: {sorted(set(indice) ^ set(arquivos))}")
    for nome in indice:
        m = json.loads((CONTEUDO / "mundos" / nome).read_text(encoding="utf-8"))
        for campo in ("titulo", "descricao"):
            if not texto_ok(m.get(campo)):
                erros.append(f"{nome}: falta {campo} em pt e en")
        for l in m["licoes"]:
            ids.append(l["id"])
            onde = f'{nome} {l["id"]}'
            if not texto_ok(l.get("titulo")):
                erros.append(f"{onde}: título sem pt e en")
            if not l.get("cartoes"):
                erros.append(f"{onde}: lição sem cartão de explicação")
            for i, c in enumerate(l.get("cartoes", []), 1):
                if not texto_ok(c.get("texto")):
                    erros.append(f"{onde} cartão {i}: texto sem pt e en")
                if c.get("grafico") and c["grafico"] not in graficos:
                    erros.append(f'{onde} cartão {i}: o gráfico "{c["grafico"]}" não existe em js/jogo.js')
            if len(l.get("exercicios", [])) < 3:
                erros.append(f"{onde}: menos de 3 exercícios")
            for e in l.get("exercicios", []):
                ids.append(e.get("id", "?"))
                o = f'{onde} {e.get("id")}'
                if e.get("tipo") not in TIPOS:
                    erros.append(f"{o}: tipo desconhecido {e.get('tipo')!r}")
                    continue
                p = e.get("pergunta")
                if not ((isinstance(p, str) and p in PERGUNTAS_PADRAO) or texto_ok(p)):
                    erros.append(f"{o}: pergunta sem pt e en")
                if not texto_ok(e.get("explicacao")):
                    erros.append(f"{o}: explicação sem pt e en")
                if e["tipo"] == "escolha":
                    op = e.get("opcoes", [])
                    if len(op) < 2 or not isinstance(e.get("certa"), int) or not 0 <= e["certa"] < len(op):
                        erros.append(f"{o}: opções ou resposta certa inválidas")
                    vistos = [json.dumps(x, ensure_ascii=False) for x in op]
                    if len(set(vistos)) != len(vistos):
                        erros.append(f"{o}: opções repetidas")
                elif e["tipo"] == "digitar" and not str(e.get("resposta", "")).strip():
                    erros.append(f"{o}: falta a resposta")
                elif e["tipo"] == "montar" and not e.get("blocos"):
                    erros.append(f"{o}: faltam os blocos")
                elif e["tipo"] == "python":
                    for campo in ("inicial", "solucao", "saida"):
                        if not str(e.get(campo, "")).strip():
                            erros.append(f"{o}: mini desafio sem {campo}")
                elif e["tipo"] == "lacuna":
                    lac = e.get("lacunas", [])
                    if not lac or e.get("codigo", "").count("___") != len(lac):
                        erros.append(f"{o}: o número de ___ no código precisa ser igual ao de lacunas")
        d = m.get("desafio")
        if d:
            ids.append(d.get("id", "?"))
            for campo in ("titulo", "enunciado"):
                if not texto_ok(d.get(campo)):
                    erros.append(f"{nome} desafio: falta {campo} em pt e en")
            for campo in ("inicial", "solucao", "saida"):
                if not str(d.get(campo, "")).strip():
                    erros.append(f"{nome} desafio: falta {campo}")
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    if repetidos:
        erros.append(f"ids repetidos: {repetidos}")
    # O certificado com código exige no banco o mesmo número de lições que o jogo tem.
    sql = PUBLICADOS.parent.parent / "supabase" / "certificado.sql"
    n_licoes = sum(1 for i in ids if "." not in i and not i.startswith("d"))
    if sql.exists():
        m = re.search(r"'done',\s*null,\s*(\d+)\)", sql.read_text(encoding="utf-8"))
        if not m or int(m.group(1)) != n_licoes:
            erros.append(f"supabase/certificado.sql: o mínimo do certificado precisa ser {n_licoes} (o número de lições)")
    publicados = PUBLICADOS.read_text(encoding="utf-8").split() if PUBLICADOS.exists() else []
    sumiram = [i for i in publicados if i not in ids]
    if sumiram:
        erros.append(f"ids já publicados sumiram (o progresso das pessoas usa esses ids; não apague nem renomeie): {sumiram}")
    novos = [i for i in ids if i not in publicados]
    if "--atualizar" in sys.argv and not erros:
        PUBLICADOS.write_text("\n".join(publicados + novos) + "\n", encoding="utf-8")
        print(f"{len(novos)} ids novos registrados em {PUBLICADOS.name}.")
    elif novos:
        print(f"{len(novos)} ids novos ainda não registrados (rode com --atualizar depois de conferir).")
    print(f"{len(indice)} mundos, {sum(1 for i in ids if '.' not in i and not i.startswith('d'))} lições, {sum(1 for i in ids if i.startswith('d'))} desafios, {sum(1 for i in ids if '.' in i)} exercícios. {len(erros)} problema(s).")
    for e in erros:
        print("  ✗ " + e)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
