from .base import C, N, T, escolha, missao, programa

ENTREGAS = """codigo,produtor,data,produto,kg,preco_kg
E01,P1,05/01/2026,mandioca,"120,5","2,80"
E02,P2,05/01/2026,banana,80,"3,10"
E02,P2,05/01/2026,banana,80,"3,10"
E03,P3,12/02/2026,Banana ,?,"3,00"
E04,P9,13/02/2026,feijão,"45,0","7,90"
E05,P1,31/02/2026,mandioca,60,"2,80"
"""
PRODUTORES = """produtor,nome,comunidade
P1,Dona Lia,Barra
P2,Seu Tonho,Serra
P3,Rita,Barra
"""

# Comparação de tabelas: vira lista de dicionários, com NaN e NaT iguais a None.
PRE = '''
import pandas as pd
def linhas(df, colunas=None):
    exige(isinstance(df, pd.DataFrame), f"O pedido é um DataFrame, e veio `{type(df).__name__}`.", f"The request is a DataFrame, and a `{type(df).__name__}` came back.")
    faltam = [c for c in colunas or [] if c not in df.columns]
    exige(not faltam, f"Faltam estas colunas no resultado: {', '.join(faltam)}.", f"These columns are missing from the result: {', '.join(faltam)}.", veio=list(df.columns))
    def v(x):
        if pd.isna(x): return None
        if isinstance(x, pd.Timestamp): return x.strftime("%Y-%m-%d")
        if hasattr(x, "item"): x = x.item()
        return round(x, 6) if isinstance(x, float) else x
    return [{c: v(l[c]) for c in (colunas or df.columns)} for l in df.to_dict("records")]
'''

missao(
    "a14", "canoas", 11, 55,
    ("pandas com dados do mundo real", "pandas with real-world data"),
    ("tipos, faltantes, repetidos e merge que não mente", "types, missing values, duplicates and a merge that does not lie"),
    ("""Uma cooperativa de agricultores à beira do rio paga cada família pelo que ela entregou. A planilha vem de três celulares: vírgula no lugar do ponto, `?` em peso que ninguém anotou, 31 de fevereiro, a mesma entrega digitada duas vezes. No mês passado um `merge` descuidado dobrou o pagamento de uma comunidade inteira, e o programa não deu erro nenhum.""",
     """A farmers' cooperative by the river pays each family for what it delivered. The spreadsheet comes from three phones: commas instead of decimal points, `?` for weights nobody wrote down, the 31st of February, the same delivery typed twice. Last month a careless `merge` doubled the payment of a whole community, and the program raised no error at all."""),
    [
        T("""No mundo 11 as tabelas chegaram limpas. Na vida real, a primeira pergunta é o **tipo** de cada coluna. Se `kg` tem um único `?`, o pandas lê a coluna inteira como texto, e a soma vira colagem: `'120' + '80'` dá `'12080'`.""",
          """In world 11 the tables arrived clean. In real life, the first question is the **type** of each column. If `kg` has a single `?`, pandas reads the whole column as text, and the sum becomes gluing: `'120' + '80'` gives `'12080'`."""),
        C('''
            import pandas as pd

            kg = pd.Series(["120,5", "80", "?"])
            numeros = pd.to_numeric(kg.str.replace(",", "."), errors="coerce")
            print(numeros.tolist())
            print(numeros.isna().sum(), "sem peso, soma", numeros.sum())
          ''', "[120.5, 80.0, nan]\n1 sem peso, soma 200.5", ("`errors=\"coerce\"` troca o que não é número por `NaN`, o vazio do pandas. Conte os vazios sempre: `sum` pula cada um deles em silêncio.", "`errors=\"coerce\"` replaces whatever is not a number with `NaN`, the pandas blank. Always count the blanks: `sum` silently skips every one of them."), pacotes=["pandas"]),
        T("""Para **mudar** um pedaço da tabela, use `.loc[quais_linhas, coluna] = valor`, num passo só. Em dois passos, `df[df.kg < 0]["kg"] = 0`, você altera uma cópia e o original continua igual.""",
          """To **change** part of a table, use `.loc[which_rows, column] = value`, in a single step. In two steps, `df[df.kg < 0]["kg"] = 0`, you change a copy and the original stays the same."""),
        T("""`merge` junta duas tabelas por uma chave. Ele tem dois perigos: chave **repetida** no cadastro multiplica linhas (e dinheiro), e chave **ausente** some com linhas. Dois parâmetros vigiam isso: `validate="many_to_one"` dá erro se o cadastro tiver chave repetida, e `indicator=True` cria a coluna `_merge`, que diz de onde veio cada linha.""",
          """`merge` joins two tables on a key. It has two dangers: a **repeated** key in the register multiplies rows (and money), and a **missing** key makes rows vanish. Two parameters keep watch: `validate="many_to_one"` raises an error if the register has a repeated key, and `indicator=True` creates the `_merge` column, which says where each row came from."""),
        C('''
            import pandas as pd

            entregas = pd.DataFrame({"produtor": ["P1", "P2"], "kg": [100, 50]})
            cadastro = pd.DataFrame({"produtor": ["P1", "P1"], "nome": ["Lia", "Lia S."]})
            junto = entregas.merge(cadastro, on="produtor", how="left", indicator=True)
            print(junto.to_string(index=False))
            print("total:", junto["kg"].sum())
          ''', "produtor  kg   nome    _merge\n      P1 100    Lia      both\n      P1 100 Lia S.      both\n      P2  50    NaN left_only\ntotal: 250", ("Eram 150 kg e viraram 250, sem erro nenhum. Compare o total antes e depois de todo `merge`.", "It was 150 kg and became 250, with no error at all. Compare the total before and after every `merge`."), pacotes=["pandas"]),
        N("""Aqui roda o pandas 2.2.3. No pandas 3, texto passa a ter um tipo próprio (`str`) em vez de `object`, e a atribuição em dois passos nunca altera o original. Com `.loc` e conversões explícitas, o seu código vale nas duas versões.""",
          """pandas 2.2.3 runs here. In pandas 3, text gets a type of its own (`str`) instead of `object`, and two-step assignment never changes the original. With `.loc` and explicit conversions, your code works in both versions."""),
    ],
    [
        programa("a14.1", ("Cada coluna no seu tipo", "Each column in its type"),
            ("""Escreva `arrumar(df)`, que devolve uma tabela **nova**, sem alterar a recebida:\n\n- `kg` e `preco_kg` viram número (a vírgula é decimal); o que não for número vira vazio;\n- `data`, no formato dia/mês/ano, vira data; a impossível vira vazia (`NaT`);\n- `produto` fica sem espaços nas pontas e em minúsculas.""",
             """Write `arrumar(df)` ("tidy up"), which returns a **new** table, without changing the one it received:\n\n- `kg` and `preco_kg` (price per kg) become numbers (the comma is decimal); whatever is not a number becomes blank;\n- `data` (date), in day/month/year format, becomes a date; an impossible one becomes blank (`NaT`);\n- `produto` (product) loses the spaces at the ends and goes to lowercase."""),
            '''
            import pandas as pd

            def arrumar(df):
                df["kg"] = df["kg"].astype(float)
                return df

            tabela = pd.read_csv("entregas.csv", dtype=str)
            print(arrumar(tabela))
            ''',
            '''
            import pandas as pd

            def numero(coluna):
                return pd.to_numeric(coluna.str.replace(",", "."), errors="coerce")

            def arrumar(df):
                return df.assign(
                    kg=numero(df["kg"]),
                    preco_kg=numero(df["preco_kg"]),
                    data=pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce"),
                    produto=df["produto"].str.strip().str.lower(),
                )

            tabela = pd.read_csv("entregas.csv", dtype=str)
            print(arrumar(tabela))
            ''',
            [(("Números com vírgula e sem número", "Numbers with commas and non-numbers"), '''
              P = Programa(); t = P.chama("arrumar", crua(("120,5", "2,80"), ("80", "3"), ("?", "x"), (None, "0,1")))
              r = linhas(t, ["kg", "preco_kg"])
              igual([x["kg"] for x in r], [120.5, 80.0, None, None], "arrumar(df)['kg']")
              igual([x["preco_kg"] for x in r], [2.8, 3.0, None, .1], "arrumar(df)['preco_kg']")
              exige(pd.api.types.is_numeric_dtype(t["kg"]), "A coluna `kg` ainda não é numérica.", "The `kg` column is still not numeric.", veio=str(t["kg"].dtype), esperado="float64")
              '''),
             (("Datas no formato brasileiro", "Dates in Brazilian format"), '''
              P = Programa(); d = crua(*[("1", "1")] * 4); d["data"] = ["05/01/2026", "13/02/2026", "31/02/2026", "ontem"]
              t = P.chama("arrumar", d)
              igual([x["data"] for x in linhas(t, ["data"])], ["2026-01-05", "2026-02-13", None, None], "arrumar(df)['data']",
                (lambda v: v and v[0] == "2026-05-01", "05/01 virou 1º de maio: o pandas leu mês/dia. Diga o formato, `format=\\"%d/%m/%Y\\"`.", "05/01 became the 1st of May: pandas read month/day. State the format, `format=\\"%d/%m/%Y\\"`."))
              exige(pd.api.types.is_datetime64_any_dtype(t["data"]), "`data` ainda é texto.", "`data` is still text.", veio=str(t["data"].dtype), esperado="datetime64[ns]")
              '''),
             (("Produto com um nome só", "One name for each product"), '''
              P = Programa(); d = crua(*[("1", "1")] * 3); d["produto"] = ["Banana ", " MANDIOCA", "feijão"]
              igual([x["produto"] for x in linhas(P.chama("arrumar", d), ["produto"])], ["banana", "mandioca", "feijão"], "arrumar(df)['produto']")
              '''),
             (("A tabela recebida continua intacta", "The received table stays intact"), '''
              P = Programa(); d = crua(("1,5", "2")); antes = d.copy(deep=True); P.chama("arrumar", d)
              exige(d.equals(antes) and list(d.columns) == list(antes.columns), "`arrumar` alterou a tabela que recebeu. Comece com `df = df.copy()` ou use `df.assign(...)`.", "`arrumar` changed the table it received. Start with `df = df.copy()` or use `df.assign(...)`.")
              ''')],
            [("`coluna.str.replace(\",\", \".\")` troca em todas as linhas, e `pd.to_numeric(..., errors=\"coerce\")` converte.", "`column.str.replace(\",\", \".\")` replaces in every row, and `pd.to_numeric(..., errors=\"coerce\")` converts."),
             ("Datas: `pd.to_datetime(df[\"data\"], format=\"%d/%m/%Y\", errors=\"coerce\")`.", "Dates: `pd.to_datetime(df[\"data\"], format=\"%d/%m/%Y\", errors=\"coerce\")`."),
             ("Para não mexer no original, `df = df.copy()` na primeira linha.", "To leave the original alone, `df = df.copy()` on the first line.")],
            ("Ler tudo como texto (`dtype=str`) e converter você mesmo parece mais trabalho, e é o que impede o pandas de adivinhar errado: `05/01` viraria maio sem aviso.",
             "Reading everything as text (`dtype=str`) and converting it yourself looks like more work, and it is what stops pandas from guessing wrong: `05/01` would become May without warning."),
            dados={"entregas.csv": ENTREGAS}, pacotes=["pandas"], preparo=PRE + '''
def crua(*pares):
    return pd.DataFrame({"codigo": [f"E{i}" for i in range(len(pares))], "produtor": "P1", "data": "05/01/2026", "produto": "banana", "kg": [p[0] for p in pares], "preco_kg": [p[1] for p in pares]}, dtype=object)
''',
            outras=['''
            import pandas as pd

            def arrumar(df):
                df = df.copy()
                for c in ["kg", "preco_kg"]:
                    df[c] = pd.to_numeric(df[c].str.replace(",", ".", regex=False), errors="coerce")
                df["data"] = pd.to_datetime(df["data"], dayfirst=True, errors="coerce", format="%d/%m/%Y")
                df["produto"] = [p.strip().lower() for p in df["produto"]]
                return df
            '''],
            erros=[('''
            import pandas as pd

            def arrumar(df):
                for c in ["kg", "preco_kg"]:
                    df[c] = pd.to_numeric(df[c].str.replace(",", "."), errors="coerce")
                df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce")
                df["produto"] = df["produto"].str.strip().str.lower()
                return df
            ''', "alterou a tabela que recebeu"),
                   ('''
            import pandas as pd

            def arrumar(df):
                df = df.copy()
                for c in ["kg", "preco_kg"]:
                    df[c] = pd.to_numeric(df[c].str.replace(",", "."), errors="coerce")
                df["data"] = pd.to_datetime(df["data"], format="%m/%d/%Y", errors="coerce")
                df["produto"] = df["produto"].str.strip().str.lower()
                return df
            ''', "mês/dia"),
                   ("import pandas as pd\n\ndef arrumar(df):\n    return df.assign(kg=df[\"kg\"].astype(float))\n", "ValueError")]),
        programa("a14.2", ("Repetidas e sem peso", "Duplicated and without weight"),
            ("""Agora as decisões. Escreva `limpar(df)`, que recebe a tabela já com tipos certos e devolve **duas** tabelas, `(boas, descartadas)`:\n\n- `codigo` repetido: fica a **última** ocorrência (a correção vem depois); as outras vão para `descartadas`, com `motivo` igual a `"repetida"`;\n- das que ficaram, `kg` vazio, zero ou negativo vai para `descartadas` com `motivo` `"sem peso"`.\n\nNenhuma linha pode sumir: as boas mais as descartadas dão o total recebido.""",
             """Now the decisions. Write `limpar(df)` ("clean"), which receives the table with the right types and returns **two** tables, `(boas, descartadas)` (good, discarded):\n\n- repeated `codigo`: the **last** occurrence stays (the correction comes later); the others go to `descartadas`, with `motivo` (reason) equal to `"repetida"` (repeated);\n- among those that stayed, a blank, zero or negative `kg` goes to `descartadas` with `motivo` `"sem peso"` (no weight).\n\nNo row may vanish: the good ones plus the discarded ones add up to the total received."""),
            '''
            import pandas as pd

            def limpar(df):
                boas = df.drop_duplicates().dropna()
                return boas, None

            t = pd.DataFrame({"codigo": ["E1", "E2", "E2", "E3"], "kg": [10, 5, 50, None]})
            for parte in limpar(t):
                print(parte)
            ''',
            '''
            import pandas as pd

            def limpar(df):
                df = df.copy()
                df["motivo"] = ""
                df.loc[~(df["kg"] > 0), "motivo"] = "sem peso"
                df.loc[df.duplicated("codigo", keep="last"), "motivo"] = "repetida"
                boa = df["motivo"] == ""
                return df[boa].drop(columns="motivo"), df[~boa]

            t = pd.DataFrame({"codigo": ["E1", "E2", "E2", "E3"], "kg": [10, 5, 50, None]})
            for parte in limpar(t):
                print(parte)
            ''',
            [(("Fica a última de cada código", "The last of each code stays"), '''
              b, d = duas([("E1", 10.), ("E2", 5.), ("E2", 50.), ("E1", 7.), ("E3", 1.)])
              igual([(x["codigo"], x["kg"]) for x in b], [("E2", 50.), ("E1", 7.), ("E3", 1.)], "boas", (lambda v: ("E2", 5.) in v, "Ficou uma versão antiga do código E2. Use `keep=\\"last\\"`, e compare só a coluna `codigo`.", "An old version of code E2 stayed. Use `keep=\\"last\\"`, and compare only the `codigo` column."))
              igual([(x["codigo"], x["kg"], x["motivo"]) for x in d], [("E1", 10., "repetida"), ("E2", 5., "repetida")], "descartadas")
              '''),
             (("Sem peso: vazio, zero e negativo", "No weight: blank, zero and negative"), '''
              b, d = duas([("A", None), ("B", 0.), ("C", -3.), ("D", .5)])
              igual([x["codigo"] for x in b], ["D"], "códigos das boas")
              igual([(x["codigo"], x["motivo"]) for x in d], [(c, "sem peso") for c in "ABC"], "descartadas")
              '''),
             (("A repetição é decidida antes do peso", "Repetition is decided before weight"), '''
              b, d = duas([("A", 10.), ("A", None), ("B", None), ("B", 4.)])
              igual([(x["codigo"], x["kg"]) for x in b], [("B", 4.)], "boas", (lambda v: ("A", 10.) in v, "A última versão de A veio sem peso: a correção apagou o peso de propósito, então A não vale. O seu código tirou os vazios primeiro e ressuscitou a versão antiga.", "The last version of A came without weight: the correction erased the weight on purpose, so A does not count. Your code removed the blanks first and brought the old version back."))
              igual(sorted((x["codigo"], x["motivo"]) for x in d), [("A", "repetida"), ("A", "sem peso"), ("B", "repetida")], "descartadas")
              '''),
             (("Nenhuma linha some, e o original não muda", "No row vanishes, and the original does not change"), '''
              v = [(f"E{sorteio.randrange(25)}", sorteio.choice([None, 0., 3.5, 8., -1., 12.])) for _ in range(60)]
              b, d = duas(v)
              exige(len(b) + len(d) == 60, f"Entraram 60 linhas e saíram {len(b) + len(d)}.", f"60 rows came in and {len(b) + len(d)} went out.")
              exige(len({x["codigo"] for x in b}) == len(b) and all(x["kg"] and x["kg"] > 0 for x in b), "Nas boas ainda há código repetido ou linha sem peso.", "Among the good ones there is still a repeated code or a row without weight.")
              ''')],
            [("`df.duplicated(\"codigo\", keep=\"last\")` marca com `True` todas menos a última de cada código.", "`df.duplicated(\"codigo\", keep=\"last\")` marks with `True` all but the last of each code."),
             ("Uma coluna `motivo` começando vazia, preenchida com `.loc[condição, \"motivo\"] = ...`, separa tudo no fim com uma máscara e o contrário dela, `~`.", "A `motivo` column starting out empty, filled in with `.loc[condition, \"motivo\"] = ...`, splits everything at the end with a mask and its opposite, `~`."),
             ("`~(df[\"kg\"] > 0)` pega vazio, zero e negativo de uma vez: comparação com `NaN` dá sempre `False`.", "`~(df[\"kg\"] > 0)` catches blank, zero and negative at once: comparing with `NaN` always gives `False`.")],
            ("A família que recebeu menos vai perguntar por quê. Com a tabela de descartadas e o motivo, há resposta. `dropna()` solto apaga a linha e também a pergunta.",
             "The family that received less will ask why. With the discarded table and the reason, there is an answer. A loose `dropna()` erases the row and the question too."),
            pacotes=["pandas"], preparo=PRE + '''
def duas(pares):
    P = Programa(); df = pd.DataFrame(pares, columns=["codigo", "kg"]); antes = df.copy(deep=True)
    r = P.chama("limpar", df)
    exige(isinstance(r, tuple) and len(r) == 2, "`limpar` precisa devolver duas tabelas: `return boas, descartadas`.", "`limpar` must return two tables: `return boas, descartadas`.")
    exige(df.equals(antes) and list(df.columns) == ["codigo", "kg"], "`limpar` alterou a tabela que recebeu. Trabalhe numa cópia.", "`limpar` changed the table it received. Work on a copy.")
    return linhas(r[0], ["codigo", "kg"]), linhas(r[1], ["codigo", "kg", "motivo"])
''',
            outras=['''
            import pandas as pd

            def limpar(df):
                rep = df.duplicated(subset=["codigo"], keep="last")
                unicas = df[~rep]
                ruim = unicas["kg"].isna() | (unicas["kg"] <= 0)
                fora = [df[rep].assign(motivo="repetida"), unicas[ruim].assign(motivo="sem peso")]
                return unicas[~ruim], pd.concat([f for f in fora if len(f)] or fora[:1])
            '''],
            erros=[('''
            import pandas as pd

            def limpar(df):
                boas = df[df["kg"] > 0].drop_duplicates("codigo", keep="last")
                fora = df[~df.index.isin(boas.index)].copy()
                fora["motivo"] = "repetida"
                fora.loc[~(fora["kg"] > 0), "motivo"] = "sem peso"
                return boas, fora
            ''', "ressuscitou a versão antiga"),
                   ("def limpar(df):\n    r = df.duplicated(\"codigo\")\n    return df[~r], df[r].assign(motivo=\"repetida\")\n\nimport pandas as pd\n", "versão antiga do código E2")]),
        escolha("a14.3", ("O total que inchou", "The total that swelled"),
            ("""Antes do `merge`, `entregas["kg"].sum()` dava 48.200. Depois de `entregas.merge(cadastro, on="produtor")`, a soma dá 51.900, e nenhuma linha de `entregas` foi criada. O que mais provavelmente aconteceu?""",
             """Before the `merge`, `entregas["kg"].sum()` gave 48,200. After `entregas.merge(cadastro, on="produtor")`, the sum gives 51,900, and no row was created in `entregas`. What most likely happened?"""),
            [("Há produtores sem cadastro, e o pandas completou as linhas deles com a média do peso das outras", "There are producers missing from the register, and pandas filled in their rows with the average weight of the others",
              "O pandas nunca inventa peso. Produtor sem cadastro, num `merge` comum (`inner`), **some**, e o total cairia.", "pandas never makes up a weight. A producer missing from the register, in an ordinary (`inner`) `merge`, **vanishes**, and the total would drop."),
             ("A coluna `kg` existe nas duas tabelas, então o `merge` somou o peso da entrega com o do cadastro", "The `kg` column exists in both tables, so the `merge` added the delivery weight to the register weight",
              "Colunas de mesmo nome não se somam: elas viram `kg_x` e `kg_y`, e `junto[\"kg\"]` daria `KeyError`.", "Columns with the same name are not added: they become `kg_x` and `kg_y`, and `junto[\"kg\"]` would give a `KeyError`."),
             ("O `merge` padrão é `how=\"outer\"`, que guarda as linhas das duas tabelas, inclusive as sem par", "The default `merge` is `how=\"outer\"`, which keeps the rows from both tables, including the unmatched ones",
              "O padrão é `inner`. E mesmo no `outer`, linhas só do cadastro entram com `kg` vazio e não mudam a soma.", "The default is `inner`. And even with `outer`, rows found only in the register come in with a blank `kg` and do not change the sum."),
             ("Há produtores com mais de uma linha no cadastro, e cada entrega deles se repete uma vez por linha", "There are producers with more than one row in the register, and each of their deliveries repeats once per row", "", "")],
            3, ("""É a multiplicação de linhas. `validate="many_to_one"` faria o `merge` parar com `MergeError` no lugar de pagar duas vezes. Conferir a soma antes e depois custa uma linha.""",
                """It is row multiplication. `validate="many_to_one"` would make the `merge` stop with a `MergeError` instead of paying twice. Checking the sum before and after costs one line.""")),
        programa("a14.4", ("Um merge com vigias", "A merge with guards"),
            ("""Escreva `juntar(entregas, produtores)`, que acrescenta `nome` e `comunidade` a cada entrega:\n\n- produtor repetido no cadastro: deixe o pandas levantar `MergeError`, com `validate`;\n- entrega de produtor sem cadastro **continua** na tabela, com `comunidade` igual a `"sem cadastro"`;\n- a coluna `valor` é `kg * preco_kg`;\n- a ordem e o número das entregas não mudam, e a coluna `_merge` não sobra no resultado.""",
             """Write `juntar(entregas, produtores)` ("join"; deliveries, producers), which adds `nome` (name) and `comunidade` (community) to each delivery:\n\n- producer repeated in the register: let pandas raise `MergeError`, with `validate`;\n- a delivery from an unregistered producer **stays** in the table, with `comunidade` equal to `"sem cadastro"` (not registered);\n- the column `valor` (value) is `kg * preco_kg`;\n- the order and number of deliveries do not change, and the `_merge` column is not left in the result."""),
            '''
            import pandas as pd

            def juntar(entregas, produtores):
                return entregas.merge(produtores)

            e = pd.DataFrame({"produtor": ["P2", "P9", "P1"], "kg": [10.0, 5.0, 8.0],
                              "preco_kg": [3.0, 2.0, 2.5]})
            p = pd.DataFrame({"produtor": ["P1", "P2"], "nome": ["Lia", "Tonho"],
                              "comunidade": ["Barra", "Serra"]})
            print(juntar(e, p))
            ''',
            '''
            import pandas as pd

            def juntar(entregas, produtores):
                junto = entregas.merge(produtores, on="produtor", how="left", validate="many_to_one")
                junto["comunidade"] = junto["comunidade"].fillna("sem cadastro")
                junto["valor"] = junto["kg"] * junto["preco_kg"]
                return junto

            e = pd.DataFrame({"produtor": ["P2", "P9", "P1"], "kg": [10.0, 5.0, 8.0],
                              "preco_kg": [3.0, 2.0, 2.5]})
            p = pd.DataFrame({"produtor": ["P1", "P2"], "nome": ["Lia", "Tonho"],
                              "comunidade": ["Barra", "Serra"]})
            print(juntar(e, p))
            ''',
            [(("Junta, calcula e mantém a ordem", "Joins, computes and keeps the order"), '''
              n = sorteio.randrange(6, 12); e = ent([sorteio.choice(["P1", "P2", "P3"]) for _ in range(n)])
              t = linhas(Programa().chama("juntar", e, CAD), ["produtor", "kg", "preco_kg", "nome", "comunidade", "valor"])
              q = {"P1": ("Lia", "Barra"), "P2": ("Tonho", "Serra"), "P3": ("Rita", "Barra")}
              igual([(x["produtor"], x["kg"], x["nome"], x["comunidade"]) for x in t], [(a["produtor"], float(a["kg"]), *q[a["produtor"]]) for a in e.to_dict("records")], "juntar(entregas, produtores)", (lambda v: len(v) >= n, "As entregas saíram de ordem, ou apareceram linhas a mais. `how=\\"outer\\"` reordena pela chave e inclui produtor sem entrega: use `how=\\"left\\"`.", "The deliveries came out of order, or there are extra rows. `how=\\"outer\\"` reorders by the key and includes producers with no delivery: use `how=\\"left\\"`."))
              igual([x["valor"] for x in t], [round(a["kg"] * a["preco_kg"], 6) for a in e.to_dict("records")], "coluna valor")
              '''),
             (("Quem não tem cadastro não some", "Unregistered producers do not vanish"), '''
              t = Programa().chama("juntar", ent(["P2", "P9", "P1"]), CAD)
              r = linhas(t, ["produtor", "comunidade"])
              igual([(x["produtor"], x["comunidade"]) for x in r], [("P2", "Serra"), ("P9", "sem cadastro"), ("P1", "Barra")], "juntar(...)", (lambda v: len(v) == 2, "A entrega de P9 desapareceu, e ninguém foi avisado. Use `how=\\"left\\"`.", "The delivery from P9 disappeared, and nobody was told. Use `how=\\"left\\"`."), (lambda v: ("P9", None) in v, "A entrega de P9 ficou com a comunidade vazia. No `groupby`, linhas com chave vazia somem.", "The delivery from P9 was left with a blank community. In a `groupby`, rows with a blank key vanish."))
              exige("_merge" not in t.columns, "Sobrou a coluna `_merge` no resultado.", "The `_merge` column was left in the result.")
              '''),
             (("Cadastro repetido para tudo", "A repeated register stops everything"), '''
              dup = pd.concat([CAD, CAD.head(1)])
              e = Programa()
              e.levanta(pd.errors.MergeError, "juntar", ent(["P1", "P2"]), dup)
              r = linhas(e.chama("juntar", ent(["P1", "P1", "P1"]), CAD), ["produtor"])
              igual(len(r), 3, "três entregas do mesmo produtor")
              ''')],
            [("`how=\"left\"` guarda todas as entregas, tenham par ou não.", "`how=\"left\"` keeps every delivery, matched or not."),
             ("`validate=\"many_to_one\"`: muitas entregas para um só cadastro. Depois, `.fillna(\"sem cadastro\")` na coluna `comunidade`.", "`validate=\"many_to_one\"`: many deliveries to one register entry. Then `.fillna(\"sem cadastro\")` on the `comunidade` column.")],
            ("O erro é uma boa notícia: ele aparece no seu terminal, e não no extrato de uma família. `validate` funciona como um `assert` que mora dentro do `merge`.",
             "The error is good news: it shows up in your terminal, and not on a family's statement. `validate` works like an `assert` that lives inside the `merge`."),
            pacotes=["pandas"], preparo=PRE + '''
CAD = pd.DataFrame({"produtor": ["P1", "P2", "P3"], "nome": ["Lia", "Tonho", "Rita"], "comunidade": ["Barra", "Serra", "Barra"]})
def ent(ps):
    return pd.DataFrame({"produtor": ps, "kg": [float(sorteio.randrange(5, 90)) for _ in ps], "preco_kg": [sorteio.randrange(20, 80) / 10 for _ in ps]})
''',
            outras=['''
            import pandas as pd

            def juntar(entregas, produtores):
                t = pd.merge(entregas, produtores, how="left", on="produtor", validate="m:1", indicator=True)
                t.loc[t["_merge"] == "left_only", "comunidade"] = "sem cadastro"
                return t.assign(valor=t.kg * t.preco_kg).drop(columns="_merge")
            '''],
            erros=[("import pandas as pd\n\ndef juntar(e, p):\n    t = e.merge(p, on=\"produtor\", validate=\"m:1\")\n    t[\"valor\"] = t.kg * t.preco_kg\n    return t\n", "P9 desapareceu"),
                   ("import pandas as pd\n\ndef juntar(e, p):\n    t = e.merge(p, on=\"produtor\", how=\"left\")\n    t[\"comunidade\"] = t[\"comunidade\"].fillna(\"sem cadastro\")\n    t[\"valor\"] = t.kg * t.preco_kg\n    return t\n", "deveria levantar `MergeError`"),
                   ("import pandas as pd\n\ndef juntar(e, p):\n    t = e.merge(p, on=\"produtor\", how=\"outer\", validate=\"m:1\")\n    t[\"valor\"] = t.kg * t.preco_kg\n    return t\n", "As entregas saíram de ordem"),
                   ("import pandas as pd\n\ndef juntar(e, p):\n    t = e.merge(p, on=\"produtor\", how=\"left\", validate=\"m:1\")\n    t[\"valor\"] = t.kg * t.preco_kg\n    return t\n", "comunidade vazia")]),
        programa("a14.5", ("O pagamento do mês", "The month's payment"),
            ("""Escreva o programa inteiro, de `entregas.csv` e `produtores.csv` até o pagamento. Use as regras dos exercícios anteriores: vírgula decimal, código repetido fica com a **última**, e saem as entregas sem peso, sem preço ou com data impossível. Entrega de produtor sem cadastro vai para a comunidade `sem cadastro`.\n\nGrave `pagamentos.csv` com as colunas `mes,comunidade,entregas,kg,valor`, uma linha por mês (`2026-01`) e comunidade, em ordem de mês e de comunidade, com `kg` e `valor` arredondados em 2 casas. Na tela, mostre a conferência:\n\n`lidas 6, repetidas 1, inválidas 2, pagas 3`\n`total: 940.90`""",
             """Write the whole program, from `entregas.csv` and `produtores.csv` to the payment. Use the rules from the previous exercises: decimal comma, a repeated code keeps the **last**, and deliveries without weight, without price or with an impossible date are out. A delivery from an unregistered producer goes to the community `sem cadastro`.\n\nWrite `pagamentos.csv` with the columns `mes,comunidade,entregas,kg,valor` (month, community, deliveries, kg, value), one row per month (`2026-01`) and community, ordered by month and community, with `kg` and `valor` rounded to 2 places. On the screen, print the check:\n\n`lidas 6, repetidas 1, inválidas 2, pagas 3` (read, repeated, invalid, paid)\n`total: 940.90`"""),
            '''
            import pandas as pd

            ''',
            '''
            import pandas as pd

            def numero(coluna):
                return pd.to_numeric(coluna.str.replace(",", "."), errors="coerce")

            def ler_entregas(caminho):
                df = pd.read_csv(caminho, dtype=str)
                return df.assign(
                    kg=numero(df["kg"]),
                    preco_kg=numero(df["preco_kg"]),
                    data=pd.to_datetime(df["data"], format="%d/%m/%Y", errors="coerce"),
                )

            def pagamentos(boas, produtores):
                junto = boas.merge(produtores, on="produtor", how="left", validate="many_to_one")
                junto["comunidade"] = junto["comunidade"].fillna("sem cadastro")
                junto["valor"] = junto["kg"] * junto["preco_kg"]
                junto["mes"] = junto["data"].dt.strftime("%Y-%m")
                tabela = junto.groupby(["mes", "comunidade"], as_index=False).agg(
                    entregas=("codigo", "count"), kg=("kg", "sum"), valor=("valor", "sum")
                )
                return tabela.round({"kg": 2, "valor": 2})

            def main():
                todas = ler_entregas("entregas.csv")
                unicas = todas.drop_duplicates("codigo", keep="last")
                boa = (unicas["kg"] > 0) & (unicas["preco_kg"] > 0) & unicas["data"].notna()
                boas = unicas[boa]
                tabela = pagamentos(boas, pd.read_csv("produtores.csv", dtype=str))
                tabela.to_csv("pagamentos.csv", index=False)
                print(
                    f"lidas {len(todas)}, repetidas {len(todas) - len(unicas)}, "
                    f"inválidas {len(unicas) - len(boas)}, pagas {len(boas)}"
                )
                print(f"total: {tabela['valor'].sum():.2f}")

            if __name__ == "__main__":
                main()
            ''',
            [(("O arquivo da cooperativa", "The cooperative's file"), '''
              r = programa()
              mostra(r, ["lidas 6, repetidas 1, inválidas 2, pagas 3", "total: 940.90"])
              tabela(r, [("2026-01", "Barra", 1, 120.5, 337.4), ("2026-01", "Serra", 1, 80.0, 248.0), ("2026-02", "sem cadastro", 1, 45.0, 355.5)])
              '''),
             (("Correções, meses e comunidades", "Corrections, months and communities"), '''
              r = pag([("E1", "P1", "10/03/2026", "10", "2,5"), ("E1", "P1", "10/03/2026", "100", "2,5"), ("E2", "P3", "02/03/2026", "1", "1"), ("E3", "P2", "01/12/2025", "3,335", "2"), ("E4", "P2", "05/03/2026", "7", "4"), ("E5", "P1", "06/03/2026", "0", "4"), ("E6", "P2", "06/03/2026", "5", ""), ("E4", "P2", "05/03/2026", "x", "4")])
              mostra(r, ["lidas 8, repetidas 2, inválidas 3, pagas 3", "total: 257.67"], (lambda v: v and "inválidas 2" in v[0], "A última versão de E4 veio sem peso e o seu programa pagou a versão antiga. Tire as repetidas antes das inválidas.", "The last version of E4 came without weight and your program paid the old version. Remove the repeated ones before the invalid ones."))
              tabela(r, [("2025-12", "Serra", 1, 3.34, 6.67), ("2026-03", "Barra", 2, 101.0, 251.0)])
              '''),
             (("Um ano sorteado", "A random year"), '''
              v, esp, ult = [], {}, {}
              for i in range(120):
                  v.append((f"E{sorteio.randrange(90)}", sorteio.choice(["P1", "P2", "P3", "P7"]), f"{sorteio.randrange(1, 32):02d}/{sorteio.randrange(1, 13):02d}/2026", sorteio.choice(["?", "0"] + [f"{sorteio.randrange(1, 200)},{sorteio.randrange(10)}"] * 9), f"{sorteio.randrange(1, 9)},{sorteio.randrange(10)}0"))
              for x in v: ult[x[0]] = x
              from datetime import date
              pagas = 0
              for c, p, d, k, pr in ult.values():
                  try: dia = date(2026, int(d[3:5]), int(d[:2])); kg = float(k.replace(",", ".")); assert kg > 0
                  except (ValueError, AssertionError): continue
                  z = esp.setdefault((f"2026-{dia.month:02d}", {"P1": "Barra", "P3": "Barra", "P2": "Serra"}.get(p, "sem cadastro")), [0, 0, 0]); z[0] += 1; z[1] += kg; z[2] += kg * float(pr.replace(",", ".")); pagas += 1
              r = pag(v)
              exige(r.linhas and r.linhas[0] == f"lidas 120, repetidas {120 - len(ult)}, inválidas {len(ult) - pagas}, pagas {pagas}", "A linha de conferência não bate.", "The checking line does not match.", veio=r.linhas[:1], esperado=f"lidas 120, repetidas {120 - len(ult)}, inválidas {len(ult) - pagas}, pagas {pagas}")
              tabela(r, [(m, c, z[0], z[1], z[2]) for (m, c), z in sorted(esp.items())])
              '''),
             (("Cadastro repetido não paga em dobro", "A repeated register does not pay twice"), '''
              r = rodar(dados={"produtores.csv": "produtor,nome,comunidade\\nP1,Lia,Barra\\nP1,Lia S.,Barra\\nP2,Tonho,Serra\\n"})
              if not r.erro:
                  exige(r.linhas[-1:] == ["total: 940.90"], "Com P1 duas vezes no cadastro, o total mudou e o programa não reclamou. Use `validate=` no `merge`.", "With P1 twice in the register, the total changed and the program did not complain. Use `validate=` in the `merge`.", veio=r.linhas[-1:])
              ''')],
            [("Siga a ordem: ler e converter, tirar repetidas, tirar inválidas, juntar, agrupar, gravar. Conte as linhas entre um passo e o outro.", "Follow the order: read and convert, drop repeated, drop invalid, join, group, write. Count the rows between one step and the next."),
             ("O mês sai com `df[\"data\"].dt.strftime(\"%Y-%m\")`. No `groupby`, `as_index=False` mantém `mes` e `comunidade` como colunas.", "The month comes from `df[\"data\"].dt.strftime(\"%Y-%m\")`. In `groupby`, `as_index=False` keeps `mes` and `comunidade` as columns."),
             ("`.agg(entregas=(\"codigo\", \"count\"), kg=(\"kg\", \"sum\"), valor=(\"valor\", \"sum\"))`, depois `.round(2)` e `.to_csv(\"pagamentos.csv\", index=False)`.", "`.agg(entregas=(\"codigo\", \"count\"), kg=(\"kg\", \"sum\"), valor=(\"valor\", \"sum\"))`, then `.round(2)` and `.to_csv(\"pagamentos.csv\", index=False)`.")],
            ("A linha `lidas 6, repetidas 1, inválidas 2, pagas 3` fecha a conta: 1 + 2 + 3 = 6. Um relatório que mostra o que deixou de fora é um relatório em que se pode confiar.",
             "The line `lidas 6, repetidas 1, inválidas 2, pagas 3` balances: 1 + 2 + 3 = 6. A report that shows what it left out is a report you can trust."),
            sozinho=True, pacotes=["pandas"], dados={"entregas.csv": ENTREGAS, "produtores.csv": PRODUTORES}, preparo=PRE + '''
import csv, io
def pag(v):
    s = io.StringIO(); w = csv.writer(s, lineterminator="\\n"); w.writerow("codigo,produtor,data,produto,kg,preco_kg".split(","))
    w.writerows([c, p, d, "banana", k, pr] for c, p, d, k, pr in v)
    return programa(dados={"entregas.csv": s.getvalue()})
def tabela(r, esperado):
    l = list(csv.reader(io.StringIO(r.arquivo("pagamentos.csv"))))
    igual(l[0] if l else [], ["mes", "comunidade", "entregas", "kg", "valor"], "cabeçalho de pagamentos.csv", (lambda v: v[:1] == [""], "O índice foi gravado como uma coluna sem nome. Use `index=False` no `to_csv`.", "The index was written as a column without a name. Use `index=False` in `to_csv`."))
    veio = [(a, b, int(float(c)), float(d), float(e)) for a, b, c, d, e in l[1:]]
    chaves = [x[:3] for x in veio]
    igual(chaves, [tuple(x[:3]) for x in esperado], "mes, comunidade e entregas em pagamentos.csv", (lambda v: sorted(v) == sorted(tuple(x[:3]) for x in esperado), "As linhas estão certas, mas fora da ordem de mês e comunidade.", "The rows are right, but out of month and community order."))
    for v, e in zip(veio, esperado):
        exige(abs(v[3] - e[3]) <= .011 and abs(v[4] - e[4]) <= .011, "`kg` ou `valor` não bate nesta linha.", "`kg` or `valor` does not match in this row.", veio=v, esperado=e)
        exige(all(round(x, 2) == x for x in v[3:]), "Faltou arredondar `kg` e `valor` em 2 casas.", "`kg` and `valor` were not rounded to 2 places.", veio=v)
''',
            outras=['''
            import pandas as pd
            e = pd.read_csv('entregas.csv', dtype={'codigo': str, 'produtor': str}, decimal=',')
            lidas = len(e)
            e = e.drop_duplicates('codigo', keep='last')
            rep = lidas - len(e)
            for c in ['kg', 'preco_kg']:
                e[c] = pd.to_numeric(e[c].astype(str).str.replace(',', '.'), errors='coerce')
            e['data'] = pd.to_datetime(e['data'], format='%d/%m/%Y', errors='coerce')
            antes = len(e)
            e = e[e.data.notna() & (e.kg > 0) & (e.preco_kg > 0)]
            p = pd.read_csv('produtores.csv', dtype=str)
            e = e.merge(p, how='left', on='produtor', validate='m:1')
            e['comunidade'] = e['comunidade'].fillna('sem cadastro')
            e['mes'] = e.data.dt.to_period('M').astype(str)
            e['valor'] = e.kg * e.preco_kg
            g = e.groupby(['mes', 'comunidade'])
            r = pd.DataFrame({'entregas': g.size(), 'kg': g['kg'].sum().round(2), 'valor': g['valor'].sum().round(2)}).reset_index()
            r.to_csv('pagamentos.csv', index=False)
            print(f'lidas {lidas}, repetidas {rep}, inválidas {antes - len(e)}, pagas {len(e)}')
            print(f'total: {e.valor.sum():.2f}')
            '''],
            erros=[('''
            import pandas as pd

            e = pd.read_csv("entregas.csv", dtype=str)
            n = len(e)
            for c in ["kg", "preco_kg"]:
                e[c] = pd.to_numeric(e[c].str.replace(",", "."), errors="coerce")
            e["data"] = pd.to_datetime(e["data"], format="%d/%m/%Y", errors="coerce")
            u = e.drop_duplicates("codigo", keep="last")
            b = u[(u.kg > 0) & (u.preco_kg > 0) & u.data.notna()]
            t = b.merge(pd.read_csv("produtores.csv"), on="produtor", how="left")
            t["comunidade"] = t["comunidade"].fillna("sem cadastro")
            t["valor"] = t.kg * t.preco_kg
            t["mes"] = t.data.dt.strftime("%Y-%m")
            g = t.groupby(["mes", "comunidade"], as_index=False).agg(entregas=("kg", "count"), kg=("kg", "sum"), valor=("valor", "sum")).round(2)
            g.to_csv("pagamentos.csv", index=False)
            print(f"lidas {n}, repetidas {n - len(u)}, inválidas {len(u) - len(b)}, pagas {len(b)}")
            print(f"total: {g.valor.sum():.2f}")
            ''', "o total mudou e o programa não reclamou"),
                   ('''
            import pandas as pd

            e = pd.read_csv("entregas.csv", dtype=str)
            for c in ["kg", "preco_kg"]:
                e[c] = pd.to_numeric(e[c].str.replace(",", "."), errors="coerce")
            e["data"] = pd.to_datetime(e["data"], format="%d/%m/%Y", errors="coerce")
            u = e[(e.kg > 0) & (e.preco_kg > 0) & e.data.notna()].drop_duplicates("codigo", keep="last")
            t = u.merge(pd.read_csv("produtores.csv"), on="produtor", how="left", validate="m:1")
            t["comunidade"] = t["comunidade"].fillna("sem cadastro")
            t["valor"] = t.kg * t.preco_kg
            t["mes"] = t.data.dt.strftime("%Y-%m")
            g = t.groupby(["mes", "comunidade"]).agg(entregas=("kg", "count"), kg=("kg", "sum"), valor=("valor", "sum")).round(2).reset_index()
            g.to_csv("pagamentos.csv")
            print("lidas 6, repetidas 1, inválidas 2, pagas 3")
            print(f"total: {g.valor.sum():.2f}")
            ''', "índice foi gravado")]),
    ],
    ("""O pandas guarda a tabela inteira na memória. Quando o arquivo passa do tamanho dela, o caminho é o Polars preguiçoso, do mundo 14, ou um banco de dados.""",
     """pandas keeps the whole table in memory. When the file is larger than that, the way out is lazy Polars, from world 14, or a database."""),
    ("""Quem trabalha com dados passa mais tempo aqui do que em gráficos e modelos. O que distingue um bom trabalho são as conferências: quantas linhas entraram, quantas saíram, e por quê.""",
     """People who work with data spend more time here than on charts and models. What sets good work apart is the checking: how many rows came in, how many went out, and why."""),
    pontes=[("/mole-sql/", ("As mesmas junções direto no banco: Mole.sql", "The same joins straight in the database: Mole.sql")), ("/raccoon-ml/", ("Depois de limpar, prever: Raccoon.ml", "After cleaning, predicting: Raccoon.ml"))],
    fontes=[("https://pandas.pydata.org/docs/user_guide/merging.html", "pandas · Merge, join, concatenate"), ("https://pandas.pydata.org/docs/user_guide/missing_data.html", "pandas · Working with missing data"), ("https://pandas.pydata.org/docs/user_guide/copy_on_write.html", "pandas · Copy-on-Write")])
