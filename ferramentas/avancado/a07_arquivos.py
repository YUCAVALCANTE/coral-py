from .base import C, N, T, escolha, missao, programa

LEITURAS = '''estacao,data,chuva_mm,obs
Mirante,2026-01-04,12.5,"vento forte, galho no sensor"
Baixada,2026-01-04,,pane
Mirante,2026-01-05,0.0,
Baixada,2026-01-05,31.2,
'''

missao(
    "a07", "arquivo", 8, 45,
    ("Arquivos que não quebram", "Files that do not break"),
    ("with open, csv, json e linhas com defeito", "with open, csv, json and faulty lines"),
    ("""Uma rede de voluntários mede a chuva em 30 pontos da serra. Cada estação manda um CSV por mês, a Defesa Civil quer um JSON com o resumo, e sempre há uma linha com pane no sensor ou com uma vírgula dentro da observação. Quem corta com `split(",")` erra justo na semana do temporal.""",
     """A network of volunteers measures rainfall at 30 points in the hills. Each station sends one CSV a month, Civil Defence wants a JSON summary, and there is always a line with a faulty sensor or a comma inside the remarks. Whoever cuts with `split(",")` gets it wrong precisely in the week of the storm."""),
    [
        T("""Abra arquivos com `with`: ele fecha sozinho no fim do bloco, mesmo se der erro no meio. O modo diz a intenção: `"r"` lê (é o padrão), `"w"` **apaga** e escreve do zero, `"a"` acrescenta no fim. E escreva sempre `encoding="utf-8"`: sem ele, no Python 3.12 o padrão depende do computador, e "São João" vira "SÃ£o JoÃ£o" no Windows.""",
          """Open files with `with`: it closes them by itself at the end of the block, even if an error happens midway. The mode states the intent: `"r"` reads (the default), `"w"` **wipes** and writes from scratch, `"a"` adds to the end. And always write `encoding="utf-8"`: without it, in Python 3.12 the default depends on the computer, and "São João" becomes "SÃ£o JoÃ£o" on Windows."""),
        C('''
            with open("diario.txt", "w", encoding="utf-8") as arquivo:
                arquivo.write("choveu no Mirante\\n")
                arquivo.write("sol na Baixada\\n")

            with open("diario.txt", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    print(repr(linha))
          ''', r"""
            'choveu no Mirante\n'
            'sol na Baixada\n'
          """, ("Percorrer o arquivo lê uma linha por vez, sem carregar tudo. O `\\n` vem junto: tire com `.strip()`.", "Looping over the file reads one line at a time, without loading it all. The `\\n` comes along: remove it with `.strip()`.")),
        T("""CSV parece simples até aparecer uma vírgula dentro de um campo. O módulo `csv` conhece as aspas e as quebras de linha. `DictReader` usa o cabeçalho e entrega um dicionário por linha; **todo valor vem como texto**, e campo vazio vem como `""`. Para gravar, `DictWriter`, com `newline=""` no `open`, como manda a documentação.""",
          """CSV looks simple until a comma shows up inside a field. The `csv` module knows about quotes and line breaks. `DictReader` uses the header and hands you one dictionary per line; **every value comes as text**, and an empty field comes as `""`. To write, `DictWriter`, with `newline=""` in `open`, as the documentation asks."""),
        C('''
            import csv
            import io

            texto = 'ponto,obs\\nMirante,"vento, galho"\\n'
            print(texto.splitlines()[1].split(","))
            for linha in csv.DictReader(io.StringIO(texto)):
                print(linha)
          ''', """
            ['Mirante', '"vento', ' galho"']
            {'ponto': 'Mirante', 'obs': 'vento, galho'}
          """, ("`io.StringIO` finge que um texto é um arquivo: bom para exemplos e testes.", "`io.StringIO` pretends a text is a file: good for examples and tests.")),
        T("""JSON guarda listas e dicionários aninhados. `json.load(arquivo)` lê e `json.dump(dados, arquivo)` grava; com um `s` no fim (`loads`, `dumps`) trabalham com texto. Use `ensure_ascii=False` para manter os acentos legíveis e `indent=2` para gente ler. Tupla volta como lista, e chave de número volta como texto.""",
          """JSON keeps nested lists and dictionaries. `json.load(file)` reads and `json.dump(data, file)` writes; with an `s` at the end (`loads`, `dumps`) they work with text. Use `ensure_ascii=False` to keep accents readable and `indent=2` for people to read. A tuple comes back as a list, and a numeric key comes back as text."""),
        C('''
            import json

            dados = {"estação": "São João", "chuva": (12.5, None), 7: True}
            texto = json.dumps(dados, ensure_ascii=False)
            print(texto)
            print(json.loads(texto))
          ''', """
            {"estação": "São João", "chuva": [12.5, null], "7": true}
            {'estação': 'São João', 'chuva': [12.5, None], '7': True}
          """),
    ],
    [
        programa("a07.1", ("O diário da serra", "The hills diary"),
            ("""Escreva o programa: ele lê `diario.txt`, ignora linhas em branco e grava `chuvas.txt` só com as linhas que contêm a palavra `chuva` (maiúscula ou minúscula), numeradas a partir de 1 na ordem em que aparecem, como `1. Chuva forte no Mirante`. No fim, mostra na tela `2 de 4 linhas falam de chuva`.""",
             """Write the program: it reads `diario.txt`, ignores blank lines and writes `chuvas.txt` with only the lines that contain the word `chuva` ("rain", upper or lower case), numbered from 1 in order of appearance, such as `1. Chuva forte no Mirante`. At the end it prints `2 de 4 linhas falam de chuva` ("2 of 4 lines mention rain")."""),
            '''
            arquivo = open("diario.txt")
            texto = arquivo.read()
            print(texto)
            ''',
            '''
            with open("diario.txt", encoding="utf-8") as arquivo:
                linhas = [linha.strip() for linha in arquivo if linha.strip()]

            chuvas = [linha for linha in linhas if "chuva" in linha.lower()]

            with open("chuvas.txt", "w", encoding="utf-8") as saida:
                for n, linha in enumerate(chuvas, start=1):
                    saida.write(f"{n}. {linha}\\n")

            print(f"{len(chuvas)} de {len(linhas)} linhas falam de chuva")
            ''',
            [(("O diário do exemplo", "The diary in the example"), '''
              d = "Chuva forte no Mirante\\n\\nsol na Baixada\\nneblina às 6h\\nfim da chuva às 18h\\n"
              r = programa({"diario.txt": d})
              a = r.arquivo("chuvas.txt")
              exige(not ("1." in a.split("\\n")[0] and "2." in a.split("\\n")[0]), "As linhas do arquivo saíram grudadas. `write` não pula linha sozinho: acrescente `\\\\n`.", "The lines of the file came out glued together. `write` does not add a line break: append `\\\\n`.", veio=a, esperado="1. Chuva forte no Mirante\\n2. fim da chuva às 18h\\n", bloco=True)
              igual(a.strip().splitlines(), ["1. Chuva forte no Mirante", "2. fim da chuva às 18h"], "chuvas.txt", (["1. fim da chuva às 18h"], "`Chuva` com maiúscula ficou de fora. Compare em minúsculas.", "`Chuva` with a capital was left out. Compare in lower case."), (["2. fim da chuva às 18h"], "Só a última linha ficou no arquivo. Com o `open(..., \\"w\\")` dentro do laço, cada volta apaga a anterior: abra uma vez, antes do `for`.", "Only the last line stayed in the file. With `open(..., \\"w\\")` inside the loop, each round erases the previous one: open it once, before the `for`."), (lambda v: "" in v, "Há linhas vazias entre as frases. A linha lida já termina em `\\\\n`, e você acrescentou outro: limpe com `strip()` antes de gravar.", "There are blank lines between the sentences. The line read already ends in `\\\\n`, and you added another: clean it with `strip()` before writing."), (["1. Chuva forte no Mirante", "4. fim da chuva às 18h"], "A numeração contou todas as linhas do diário. Numere só as que vão para o arquivo.", "The numbering counted every diary line. Number only the ones that go into the file."))
              mostra(r, ["2 de 4 linhas falam de chuva"], (["2 de 5 linhas falam de chuva"], "A linha em branco entrou na conta.", "The blank line was counted."))
              '''),
             (("Diário sem chuva e diário vazio", "A diary with no rain and an empty diary"), '''
              r = programa({"diario.txt": "sol\\n"})
              igual(r.arquivo("chuvas.txt"), "", "chuvas.txt")
              mostra(r, ["0 de 1 linhas falam de chuva"])
              mostra(programa({"diario.txt": ""}), ["0 de 0 linhas falam de chuva"])
              '''),
             (("Rodar de novo não duplica", "Running again does not duplicate"), '''
              r = programa({"diario.txt": "chuva\\n", "chuvas.txt": "1. velho\\n2. velho\\n"})
              igual(r.arquivo("chuvas.txt").strip(), "1. chuva", "chuvas.txt, que já existia", (lambda v: "velho" in v, "O conteúdo da rodada anterior continua lá. O modo `\\"a\\"` acrescenta; `\\"w\\"` começa do zero.", "The content of the previous run is still there. Mode `\\"a\\"` appends; `\\"w\\"` starts from scratch."))
              ''')],
            [("Três partes: ler e limpar as linhas, filtrar, gravar. Cada `open` com o seu `with`.", "Three parts: read and clean the lines, filter, write. Each `open` with its own `with`."),
             ("`[linha.strip() for linha in arquivo if linha.strip()]` já tira as vazias e o `\\n`.", "`[linha.strip() for linha in arquivo if linha.strip()]` already drops the empty ones and the `\\n`."),
             ("Ao gravar: `saida.write(f\"{n}. {linha}\\n\")`, com `enumerate(chuvas, start=1)`.", "When writing: `saida.write(f\"{n}. {linha}\\n\")`, with `enumerate(chuvas, start=1)`.")],
            ("Ler, transformar, gravar em arquivo novo. Nunca grave por cima do original: se o programa parar no meio, você ainda tem de onde recomeçar.",
             "Read, transform, write to a new file. Never write over the original: if the program stops midway, you still have somewhere to start again."),
            dados={"diario.txt": "Chuva forte no Mirante\n\nsol na Baixada\nneblina às 6h\nfim da chuva às 18h\n"},
            outras=['''
            from pathlib import Path
            linhas = [l.strip() for l in Path("diario.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
            chuvas = [l for l in linhas if "chuva" in l.casefold()]
            texto = "".join(f"{n}. {l}\\n" for n, l in enumerate(chuvas, 1))
            Path("chuvas.txt").write_text(texto, encoding="utf-8")
            print(len(chuvas), "de", len(linhas), "linhas falam de chuva")
            '''],
            erros=[('''
            ls = [l.strip() for l in open("diario.txt", encoding="utf-8") if l.strip()]
            c = [l for l in ls if "chuva" in l.lower()]
            with open("chuvas.txt", "w", encoding="utf-8") as f:
                for n, l in enumerate(c, 1): f.write(f"{n}. {l}")
            print(f"{len(c)} de {len(ls)} linhas falam de chuva")
            ''', "grudadas"), ('''
            ls = [l.strip() for l in open("diario.txt", encoding="utf-8") if l.strip()]
            c = [l for l in ls if "chuva" in l]
            with open("chuvas.txt", "w", encoding="utf-8") as f:
                f.write("\\n".join(f"{n}. {l}" for n, l in enumerate(c, 1)) + "\\n")
            print(f"{len(c)} de {len(ls)} linhas falam de chuva")
            ''', "ficou de fora"), ('''
            ls = [l.strip() for l in open("diario.txt", encoding="utf-8") if l.strip()]
            c = [l for l in ls if "chuva" in l.lower()]
            for n, l in enumerate(c, 1):
                with open("chuvas.txt", "w", encoding="utf-8") as f: f.write(f"{n}. {l}\\n")
            print(f"{len(c)} de {len(ls)} linhas falam de chuva")
            ''', "Só a última linha"), ('''
            ls = [l.strip() for l in open("diario.txt", encoding="utf-8") if l.strip()]
            c = [l for l in ls if "chuva" in l.lower()]
            with open("chuvas.txt", "a", encoding="utf-8") as f:
                for n, l in enumerate(c, 1): f.write(f"{n}. {l}\\n")
            print(f"{len(c)} de {len(ls)} linhas falam de chuva")
            ''', "rodada anterior")]),
        programa("a07.2", ("A vírgula dentro do campo", "The comma inside the field"),
            ("""`leituras.csv` tem as colunas `estacao,data,chuva_mm,obs`. Escreva `total_por_estacao(caminho)`, que devolve um dicionário de estação para a soma da chuva, com 1 casa (`round(x, 1)`). Quando `chuva_mm` vier vazio, a leitura não existe: ela não soma, mas a estação aparece mesmo assim, com 0.0 se não tiver outra.\n\nQuem monta a planilha às vezes troca a ordem das colunas: leia cada uma pelo **nome**, e não pela posição.""",
             """`leituras.csv` has the columns `estacao,data,chuva_mm,obs` (station, date, rain, remarks). Write `total_por_estacao(caminho)`, which returns a dictionary from station to total rainfall, with 1 decimal (`round(x, 1)`). When `chuva_mm` is empty, there is no reading: it does not add up, but the station still appears, with 0.0 if it has no other.\n\nWhoever builds the sheet sometimes changes the order of the columns: read each one by its **name**, not by its position."""),
            '''
            def total_por_estacao(caminho):
                totais = {}
                with open(caminho, encoding="utf-8") as arquivo:
                    next(arquivo)
                    for linha in arquivo:
                        estacao, data, chuva, obs = linha.strip().split(",")
                        totais[estacao] = totais.get(estacao, 0) + float(chuva)
                return totais

            print(total_por_estacao("leituras.csv"))
            ''',
            '''
            import csv

            def total_por_estacao(caminho):
                totais = {}
                with open(caminho, encoding="utf-8", newline="") as arquivo:
                    for linha in csv.DictReader(arquivo):
                        estacao = linha["estacao"]
                        chuva = float(linha["chuva_mm"] or 0)
                        totais[estacao] = round(totais.get(estacao, 0.0) + chuva, 1)
                return totais

            print(total_por_estacao("leituras.csv"))
            ''',
            [(("O arquivo do exemplo", "The file in the example"), '''
              P = Programa()
              P.caso("total_por_estacao", ["leituras.csv"], {"Mirante": 12.5, "Baixada": 31.2})
              '''),
             (("Observações com vírgula, aspas e quebra de linha", "Remarks with commas, quotes and line breaks"), '''
              t = 'estacao,data,chuva_mm,obs\\n"Alto, sul",2026-01-04,1.1,"a, b, ""c"""\\n"Alto, sul",2026-01-05,2.2,"duas\\nlinhas"\\n'
              P = Programa(dados={"x.csv": t})
              P.caso("total_por_estacao", ["x.csv"], {"Alto, sul": 3.3}, (lambda v: '"Alto' in v, "O nome da estação tem vírgula, e foi cortado ao meio. Use `csv.DictReader`.", "The station name has a comma, and it was cut in half. Use `csv.DictReader`."))
              '''),
             (("Colunas em outra ordem e estação só com pane", "Columns in another order and a station with only failures"), '''
              t = "obs,chuva_mm,data,estacao\\n,4.5,2026-01-01,A\\npane,,2026-01-01,B\\n"
              P = Programa(dados={"x.csv": t})
              P.caso("total_por_estacao", ["x.csv"], {"A": 4.5, "B": 0.0}, (lambda v: "B" not in v, "A estação B só teve pane, e sumiu do resultado. Quem lê precisa saber que ela existe.", "Station B only had failures, and it vanished from the result. The reader needs to know it exists."))
              P2 = Programa(dados={"v.csv": "estacao,data,chuva_mm,obs\\n"})
              P2.caso("total_por_estacao", ["v.csv"], {})
              ''')],
            [("O erro `too many values to unpack` vem da primeira linha: a observação tem uma vírgula dentro das aspas.", "The error `too many values to unpack` comes from the first line: the remark has a comma inside the quotes."),
             ("`for linha in csv.DictReader(arquivo)` entrega dicionários: `linha[\"estacao\"]`, `linha[\"chuva_mm\"]`.", "`for linha in csv.DictReader(arquivo)` yields dictionaries: `linha[\"estacao\"]`, `linha[\"chuva_mm\"]`."),
             ("Texto vazio é falso, então `float(linha[\"chuva_mm\"] or 0)` resolve o campo vazio.", "Empty text is false, so `float(linha[\"chuva_mm\"] or 0)` handles the empty field.")],
            ("Usar o nome da coluna em vez da posição ainda protege contra a planilha que alguém reorganizou. Cuidado só com o significado: vazio aqui é \"não mediu\", e somar como zero serve para total, mas estragaria uma média.",
             "Using the column name instead of its position also protects you from a sheet someone rearranged. Mind the meaning: empty here is \"not measured\", and adding it as zero works for a total, but it would spoil an average."),
            dados={"leituras.csv": LEITURAS},
            outras=['''
            import csv
            from collections import defaultdict
            def total_por_estacao(caminho):
                somas = defaultdict(float)
                with open(caminho, encoding="utf-8", newline="") as f:
                    for l in csv.DictReader(f):
                        somas[l["estacao"]] += float(l["chuva_mm"]) if l["chuva_mm"] else 0
                return {k: round(v, 1) for k, v in somas.items()}
            '''],
            erros=[('''
            def total_por_estacao(caminho):
                t = {}
                with open(caminho, encoding="utf-8") as f:
                    next(f)
                    for l in f:
                        p = l.strip().split(",")
                        t[p[0]] = round(t.get(p[0], 0.0) + float(p[2] or 0), 1)
                return t
            ''', "parou com um erro"), ('''
            import csv
            def total_por_estacao(caminho):
                t = {}
                with open(caminho, encoding="utf-8", newline="") as f:
                    for l in csv.DictReader(f):
                        if l["chuva_mm"]:
                            t[l["estacao"]] = round(t.get(l["estacao"], 0.0) + float(l["chuva_mm"]), 1)
                return t
            ''', "sumiu do resultado")]),
        programa("a07.3", ("A configuração que pode faltar", "The setting that may be missing"),
            ("""Escreva `carregar(caminho)`: lê um JSON de configuração e devolve um dicionário com os padrões `{"limite_mm": 50, "avisar": []}` **atualizados** pelo que estiver no arquivo.\n\n- se o arquivo não existir, devolve os padrões;\n- se existir e não for JSON válido, levanta `ValueError` com o nome do arquivo na mensagem.\n\nEscreva também `salvar(config, caminho)`, que grava com acentos legíveis e recuo de 2 espaços.""",
             """Write `carregar(caminho)` ("load"): it reads a JSON settings file and returns a dictionary with the defaults `{"limite_mm": 50, "avisar": []}` **updated** with whatever is in the file.\n\n- if the file does not exist, return the defaults;\n- if it exists and is not valid JSON, raise `ValueError` with the file name in the message.\n\nAlso write `salvar(config, caminho)` ("save"), which writes with readable accents and an indent of 2 spaces."""),
            '''
            import json

            PADRAO = {"limite_mm": 50, "avisar": []}

            def carregar(caminho):
                with open(caminho, encoding="utf-8") as arquivo:
                    return json.load(arquivo)

            def salvar(config, caminho):
                ...

            config = carregar("config.json")
            print(config)
            ''',
            '''
            import json

            def carregar(caminho):
                config = {"limite_mm": 50, "avisar": []}
                try:
                    with open(caminho, encoding="utf-8") as arquivo:
                        config.update(json.load(arquivo))
                except FileNotFoundError:
                    pass
                except json.JSONDecodeError as erro:
                    raise ValueError(f"{caminho} não é um JSON válido: {erro}") from erro
                return config

            def salvar(config, caminho):
                with open(caminho, "w", encoding="utf-8") as arquivo:
                    json.dump(config, arquivo, ensure_ascii=False, indent=2)

            config = carregar("config.json")
            print(config)
            ''',
            [(("O arquivo completa os padrões", "The file completes the defaults"), '''
              P = Programa(dados={"config.json": '{"limite_mm": 80}', "b.json": '{"avisar": ["Zé"], "novo": 1}'})
              P.caso("carregar", ["config.json"], {"limite_mm": 80, "avisar": []}, ({"limite_mm": 80}, "O que não está no arquivo sumiu. Comece pelos padrões e atualize com o que foi lido.", "Whatever is not in the file vanished. Start from the defaults and update them with what was read."))
              P.caso("carregar", ["b.json"], {"limite_mm": 50, "avisar": ["Zé"], "novo": 1}, (lambda v: isinstance(v, dict) and v.get("limite_mm") == 80, "O 80 veio do arquivo carregado **antes**: os padrões são um dicionário global, e a primeira chamada mudou os valores dele. Crie os padrões dentro da função.", "The 80 came from the file loaded **before**: the defaults are a global dictionary, and the first call changed it. Create the defaults inside the function."))
              '''),
             (("Sem arquivo, valem os padrões, e novos a cada vez", "With no file, the defaults apply, fresh each time"), '''
              P = Programa()
              a = P.chama("carregar", "nao_existe.json")
              igual(a, {"limite_mm": 50, "avisar": []}, 'carregar("nao_existe.json")')
              a["avisar"].append("x")
              P.caso("carregar", ["nao_existe.json"], {"limite_mm": 50, "avisar": []}, (lambda v: v.get("avisar") == ["x"], "A segunda chamada veio com o que foi colocado na primeira: as duas dividem a mesma lista. Crie os padrões dentro da função.", "The second call came with what was put in the first: both share the same list. Create the defaults inside the function."))
              '''),
             (("JSON quebrado é avisado com o nome do arquivo", "Broken JSON is reported with the file name"), '''
              P = Programa(dados={"config.json": "{}", "torto.json": '{"limite_mm": 80,'})
              e = P.levanta(ValueError, "carregar", "torto.json")
              exige("torto.json" in str(e), "A mensagem não diz qual arquivo está quebrado. O erro do `json` só fala em linha e coluna: levante o seu, com o nome, usando `from erro`.", "The message does not say which file is broken. The `json` error only mentions line and column: raise your own, with the name, using `from erro`.", veio=str(e))
              '''),
             (("Salvar e carregar dá no mesmo", "Saving and loading gives the same"), '''
              P = Programa()
              c = {"limite_mm": 35, "avisar": ["São João", "Conceição"]}
              def f():
                  P.pega("salvar")(c, "novo.json")
                  return open("novo.json", encoding="utf-8").read(), P.pega("carregar")("novo.json")
              t, v = P.dentro(f, "salvar(config, \\"novo.json\\")")
              igual(v, c, 'carregar("novo.json")')
              exige("São João" in t, "Os acentos viraram códigos como `\\\\u00e3`. Use `ensure_ascii=False`.", "The accents became codes such as `\\\\u00e3`. Use `ensure_ascii=False`.", veio=t, bloco=True)
              exige('\\n  "limite_mm": 35' in t, "Falta o recuo de 2 espaços: `indent=2`.", "The indent of 2 spaces is missing: `indent=2`.", veio=t, bloco=True)
              ''')],
            [("São dois erros diferentes com respostas diferentes: `FileNotFoundError` é normal, `json.JSONDecodeError` precisa de aviso.", "Two different errors with different answers: `FileNotFoundError` is normal, `json.JSONDecodeError` needs a warning."),
             ("`config.update(json.load(arquivo))` troca só as chaves que vieram.", "`config.update(json.load(arquivo))` replaces only the keys that came."),
             ("Crie o dicionário de padrões **dentro** da função. Se for global, a lista `avisar` é dividida por todos.", "Create the defaults dictionary **inside** the function. If it is global, the `avisar` list is shared by everyone.")],
            ("`JSONDecodeError` é filha de `ValueError`, então quem captura `ValueError` pega os dois. A sua mensagem acrescenta o que faltava: qual arquivo abrir para consertar.",
             "`JSONDecodeError` is a child of `ValueError`, so whoever catches `ValueError` gets both. Your message adds what was missing: which file to open and fix."),
            dados={"config.json": '{"limite_mm": 80}\n'},
            outras=['''
            import json
            import os
            def carregar(caminho):
                lido = {}
                if os.path.exists(caminho):
                    with open(caminho, encoding="utf-8") as f:
                        texto = f.read()
                    try:
                        lido = json.loads(texto)
                    except ValueError as e:
                        raise ValueError(f"arquivo ruim: {caminho}") from e
                return {"limite_mm": 50, "avisar": [], **lido}
            def salvar(config, caminho):
                with open(caminho, "w", encoding="utf-8") as f:
                    f.write(json.dumps(config, ensure_ascii=False, indent=2))
            '''],
            erros=[('''
            import json
            PADRAO = {"limite_mm": 50, "avisar": []}
            def carregar(caminho):
                try:
                    with open(caminho, encoding="utf-8") as f:
                        return {**PADRAO, **json.load(f)}
                except FileNotFoundError:
                    return PADRAO
            def salvar(config, caminho): pass
            ''', "dividem a mesma lista"), ('''
            import json
            def carregar(caminho):
                try:
                    with open(caminho, encoding="utf-8") as f:
                        return {"limite_mm": 50, "avisar": [], **json.load(f)}
                except FileNotFoundError:
                    return {"limite_mm": 50, "avisar": []}
            def salvar(config, caminho): pass
            ''', "qual arquivo está quebrado"), ('''
            import json
            PADRAO = {"limite_mm": 50, "avisar": []}
            def carregar(caminho):
                with open(caminho, encoding="utf-8") as f:
                    PADRAO.update(json.load(f))
                return PADRAO
            ''', "carregado **antes**"), ('''
            import json
            def carregar(caminho):
                with open(caminho, encoding="utf-8") as f:
                    return json.load(f)
            ''', "Comece pelos padrões")]),
        programa("a07.4", ("Do CSV ao resumo da Defesa Civil", "From the CSV to the Civil Defence summary"),
            ("""O programa inteiro, sem apoio. Lê `leituras.csv` (mesmas colunas) e grava dois arquivos:\n\n- `resumo.json`: um dicionário por estação, em ordem alfabética, com `leituras` (quantas válidas), `total` (1 casa) e `maior` (a maior leitura);\n- `rejeitadas.csv`: cabeçalho `linha,motivo` e uma linha para cada leitura ruim. `linha` é o número do registro, começando em 1 no primeiro depois do cabeçalho. O motivo é `vazia` (campo em branco), `texto` (não é número, inclusive `nan`) ou `negativa`.\n\nEstação sem nenhuma leitura válida fica fora do resumo. O JSON sai com os acentos legíveis. Na tela, mostre `3 válidas, 1 rejeitadas`.""",
             """The whole program, without support. It reads `leituras.csv` (same columns) and writes two files:\n\n- `resumo.json`: one dictionary per station, in alphabetical order, with `leituras` (how many valid readings), `total` (1 decimal) and `maior` (the largest reading);\n- `rejeitadas.csv`: header `linha,motivo` (line, reason) and one line for each bad reading. `linha` is the record number, starting at 1 for the first one after the header. The reason is `vazia` (blank field), `texto` (not a number, `nan` included) or `negativa` (negative).\n\nA station with no valid reading stays out of the summary. The JSON is written with readable accents. On the screen, print `3 válidas, 1 rejeitadas`."""),
            '''
            # leituras.csv  ->  resumo.json + rejeitadas.csv

            ''',
            '''
            import csv
            import json
            import math

            def conferir(texto):
                """Devolve (valor, None) ou (None, motivo)."""
                if not texto.strip():
                    return None, "vazia"
                try:
                    valor = float(texto)
                except ValueError:
                    return None, "texto"
                if math.isnan(valor):  # float("nan") não levanta erro
                    return None, "texto"
                return (None, "negativa") if valor < 0 else (valor, None)

            validas, rejeitadas = {}, []
            with open("leituras.csv", encoding="utf-8", newline="") as arquivo:
                for n, linha in enumerate(csv.DictReader(arquivo), start=1):
                    valor, motivo = conferir(linha["chuva_mm"])
                    if motivo:
                        rejeitadas.append({"linha": n, "motivo": motivo})
                    else:
                        validas.setdefault(linha["estacao"], []).append(valor)

            resumo = {
                estacao: {"leituras": len(v), "total": round(sum(v), 1), "maior": max(v)}
                for estacao, v in sorted(validas.items())
            }
            with open("resumo.json", "w", encoding="utf-8") as arquivo:
                json.dump(resumo, arquivo, ensure_ascii=False, indent=2)

            with open("rejeitadas.csv", "w", encoding="utf-8", newline="") as arquivo:
                tabela = csv.DictWriter(arquivo, fieldnames=["linha", "motivo"])
                tabela.writeheader()
                tabela.writerows(rejeitadas)

            quantas = sum(len(v) for v in validas.values())
            print(f"{quantas} válidas, {len(rejeitadas)} rejeitadas")
            ''',
            [(("O mês do exemplo", "The month in the example"), '''
              r = programa()
              R = json.loads(r.arquivo("resumo.json"))
              igual(R, {"Baixada": {"leituras": 1, "total": 31.2, "maior": 31.2}, "Mirante": {"leituras": 2, "total": 12.5, "maior": 12.5}}, "resumo.json", (lambda v: v.get("Mirante", {}).get("leituras") == 1, "Uma leitura de 0 mm é válida: não choveu, mas alguém mediu. `0.0` é falso num `if`: teste o texto vazio, antes do `float`.", "A reading of 0 mm is valid: it did not rain, but someone measured it. `0.0` is false in an `if`: test for the empty text, before `float`."))
              exige(list(R) == ["Baixada", "Mirante"], "As estações não estão em ordem alfabética no JSON.", "The stations are not in alphabetical order in the JSON.", veio=list(R))
              igual([l.split(",") for l in r.arquivo("rejeitadas.csv").split()], [["linha", "motivo"], ["2", "vazia"]], "rejeitadas.csv", ([["linha", "motivo"], ["3", "vazia"]], "O número está um acima: conte os registros a partir do primeiro depois do cabeçalho.", "The number is one too high: count the records from the first one after the header."), ([["linha", "motivo"], ["1", "vazia"]], "A contagem começou em 0.", "The count started at 0."), ([["2", "vazia"]], "Falta o cabeçalho `linha,motivo`: `writeheader()`.", "The header `linha,motivo` is missing: `writeheader()`."))
              mostra(r, ["3 válidas, 1 rejeitadas"])
              '''),
             (("Texto, negativo e estação só com pane", "Text, negative and a station with only failures"), '''
              t = 'estacao,data,chuva_mm,obs\\nB,d,abc,\\nB,d,-3,"a, b"\\nÁgua Fria,d,0,\\nÁgua Fria,d, ,\\nÁgua Fria,d,7.25,\\nÁgua Fria,d,nan,\\n'
              r = programa({"leituras.csv": t})
              x = r.arquivo("resumo.json")
              igual(json.loads(x), {"Água Fria": {"leituras": 2, "total": round(7.25, 1), "maior": 7.25}}, "resumo.json", (lambda v: v.get("Água Fria", {}).get("leituras") == 3, "O texto `nan` entrou como leitura: `float(\\"nan\\")` não levanta erro. Confira com `math.isnan(valor)`.", "The text `nan` went in as a reading: `float(\\"nan\\")` raises no error. Check it with `math.isnan(valor)`."), (lambda v: "B" in v, "A estação B não tem leitura válida e deveria ficar fora.", "Station B has no valid reading and should stay out."), (lambda v: v.get("Água Fria", {}).get("leituras") == 1, "Uma leitura de 0 mm é válida: não choveu, mas alguém mediu.", "A reading of 0 mm is valid: it did not rain, but someone measured it."))
              exige("Água" in x, "Os acentos do JSON viraram códigos. Use `ensure_ascii=False`.", "The accents in the JSON became codes. Use `ensure_ascii=False`.")
              igual([l.split(",") for l in r.arquivo("rejeitadas.csv").split()], [["linha", "motivo"], ["1", "texto"], ["2", "negativa"], ["4", "vazia"], ["6", "texto"]], "rejeitadas.csv")
              mostra(r, ["2 válidas, 4 rejeitadas"])
              '''),
             (("Arquivo só com o cabeçalho", "A file with only the header"), '''
              r = programa({"leituras.csv": "estacao,data,chuva_mm,obs\\n"})
              igual(json.loads(r.arquivo("resumo.json")), {}, "resumo.json")
              mostra(r, ["0 válidas, 0 rejeitadas"])
              '''),
             (("Um mês sorteado, com 30 estações", "A random month, with 30 stations"), '''
              import io, csv as _csv
              b = io.StringIO(newline=""); w = _csv.writer(b, lineterminator="\\n"); w.writerow(["estacao", "data", "chuva_mm", "obs"])
              v, rej = {}, [["linha", "motivo"]]
              for n in range(1, 301):
                  e = f"E{sorteio.randrange(30):02}"; q = sorteio.choice(["ok"] * 6 + ["vazia", "texto", "negativa"]); x = sorteio.randrange(900) / 10
                  w.writerow([e, "d", {"ok": x, "vazia": "", "texto": "?", "negativa": -1 - x}[q], sorteio.choice(["", "vento, sul"])])
                  if q == "ok": v.setdefault(e, []).append(x)
                  else: rej.append([str(n), q])
              r = programa({"leituras.csv": b.getvalue()})
              igual(json.loads(r.arquivo("resumo.json")), {e: {"leituras": len(l), "total": round(sum(l), 1), "maior": max(l)} for e, l in sorted(v.items())}, "resumo.json")
              igual([l.split(",") for l in r.arquivo("rejeitadas.csv").split()], rej, "rejeitadas.csv")
              ''')],
            [("Uma função pequena que recebe o texto da chuva e devolve o valor **ou** o motivo deixa o resto simples.", "A small function that receives the rain text and returns the value **or** the reason keeps the rest simple."),
             ("Guarde as leituras válidas em listas por estação: `validas.setdefault(estacao, []).append(valor)`. Depois é `len`, `sum` e `max`.", "Keep the valid readings in lists per station: `validas.setdefault(estacao, []).append(valor)`. Then it is `len`, `sum` and `max`."),
             ("Para gravar o CSV: `csv.DictWriter(arquivo, fieldnames=[\"linha\", \"motivo\"])`, `writeheader()` e `writerows(lista)`.", "To write the CSV: `csv.DictWriter(arquivo, fieldnames=[\"linha\", \"motivo\"])`, `writeheader()` and `writerows(list)`.")],
            ("O arquivo de rejeitadas é o que transforma um script em ferramenta: a estação descobre qual linha consertar sem ligar para você.",
             "The file of rejected lines is what turns a script into a tool: the station finds out which line to fix without calling you."),
            sozinho=True, dados={"leituras.csv": LEITURAS},
            outras=['''
            import csv, json
            boas, ruins = {}, [("linha", "motivo")]
            with open("leituras.csv", encoding="utf-8", newline="") as f:
                for n, l in enumerate(csv.DictReader(f), 1):
                    t = l["chuva_mm"].strip()
                    try:
                        v = float(t)
                    except ValueError:
                        ruins.append((n, "texto" if t else "vazia"))
                        continue
                    if v != v:
                        ruins.append((n, "texto"))
                    elif v < 0:
                        ruins.append((n, "negativa"))
                    else:
                        boas.setdefault(l["estacao"], []).append(v)
            r = {}
            for e in sorted(boas):
                r[e] = {"leituras": len(boas[e]), "total": round(sum(boas[e]), 1), "maior": max(boas[e])}
            with open("resumo.json", "w", encoding="utf-8") as f:
                f.write(json.dumps(r, ensure_ascii=False))
            with open("rejeitadas.csv", "w", encoding="utf-8") as f:
                for a, b in ruins:
                    f.write(f"{a},{b}\\n")
            print(sum(map(len, boas.values())), "válidas,", len(ruins) - 1, "rejeitadas")
            '''],
            erros=[('''
            import csv, json
            b, ruins = {}, []
            for n, l in enumerate(csv.DictReader(open("leituras.csv", encoding="utf-8")), 1):
                try: v = float(l["chuva_mm"])
                except ValueError: ruins.append((n, "texto" if l["chuva_mm"].strip() else "vazia")); continue
                if not v or v < 0: ruins.append((n, "negativa")); continue
                b.setdefault(l["estacao"], []).append(v)
            json.dump({e: {"leituras": len(v), "total": round(sum(v), 1), "maior": max(v)} for e, v in sorted(b.items())}, open("resumo.json", "w"))
            ''', "0 mm é válida"), ('''
            import json
            json.dump({}, open("resumo.json", "w"))
            ''', "não bate"), ('''
            print("3 válidas, 1 rejeitadas")
            ''', "não foi criado")]),
    ],
    ("""`json.load` e `read()` carregam o arquivo inteiro na memória. Para arquivos de gigabytes, leia linha por linha (próxima missão). E planilha `.xlsx` não é CSV: abra com `pandas.read_excel` ou com a biblioteca `openpyxl`.""",
     """`json.load` and `read()` load the whole file into memory. For files of several gigabytes, read line by line (next mission). And an `.xlsx` sheet is not a CSV: open it with `pandas.read_excel` or with the `openpyxl` library."""),
    ("""Integrar sistemas, na prática, ainda é muito arquivo indo e vindo. As perguntas que evitam problema: qual a codificação, qual o separador, o que quer dizer campo vazio e para onde vão as linhas recusadas.""",
     """Integrating systems, in practice, still means many files going back and forth. The questions that prevent trouble: which encoding, which separator, what an empty field means and where the refused lines go."""),
    pontes=[("/squirrel-sheet/", ("Quando a planilha resolve sozinha: Squirrel.sheet", "When the spreadsheet is enough: Squirrel.sheet")), ("/bison-sys/", ("Quando arquivos não bastam: bancos de dados no Bison.sys", "When files are not enough: databases in Bison.sys"))],
    fontes=[("https://docs.python.org/3.12/library/csv.html", "docs.python.org · csv"), ("https://docs.python.org/3.12/library/json.html", "docs.python.org · json"), ("https://peps.python.org/pep-0686/", "PEP 686 · UTF-8 como padrão no Python 3.15")])
