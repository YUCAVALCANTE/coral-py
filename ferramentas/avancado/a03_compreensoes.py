from .base import C, N, T, escolha, missao, programa

missao(
    "a03", "sementes", 7, 35,
    ("Compreensões e ordem", "Comprehensions and order"),
    ("listas, dicionários e sorted(key=) numa linha que se lê", "lists, dictionaries and sorted(key=) in a line you can read"),
    ("""Uma cooperativa vende sementes de árvores nativas em 40 feiras. A planilha de vendas vira uma lista de dicionários, e toda segunda a coordenação pergunta a mesma coisa de um jeito novo: o que vendeu mais, o que está acabando, quem são os cinco primeiros. Laços de seis linhas resolvem. Você vai aprender a dizer o mesmo em uma.""",
     """A cooperative sells native tree seeds at 40 markets. The sales sheet becomes a list of dictionaries, and every Monday the coordinators ask the same thing in a new way: what sold most, what is running out, who are the top five. Six-line loops solve it. You will learn to say the same in one."""),
    [
        T("""Uma **compreensão** monta uma lista descrevendo o resultado: o que entra, de onde vem e, se quiser, com qual condição. Leia na ordem `for`, `if`, valor. As duas versões abaixo fazem a mesma coisa.""",
          """A **comprehension** builds a list by describing the result: what goes in, where it comes from and, if you like, under which condition. Read it in the order `for`, `if`, value. The two versions below do the same thing."""),
        C('''
            vendas = [("ipê", 40), ("jatobá", 3), ("cedro", 18)]

            nomes = []
            for nome, qtd in vendas:
                if qtd >= 10:
                    nomes.append(nome.upper())
            print(nomes)

            print([nome.upper() for nome, qtd in vendas if qtd >= 10])
          ''', """
            ['IPÊ', 'CEDRO']
            ['IPÊ', 'CEDRO']
          """),
        T("""Com chaves, sai um dicionário (`{chave: valor for ...}`) ou um set (`{valor for ...}`). O `if` do **fim** escolhe quem entra. Um `if ... else` antes do `for` é outra coisa: ele decide **qual valor** colocar, e todos entram.""",
          """With braces you get a dictionary (`{key: value for ...}`) or a set (`{value for ...}`). The `if` at the **end** chooses who goes in. An `if ... else` before the `for` is something else: it decides **which value** to put, and everyone goes in."""),
        C('''
            estoque = {"ipê": 40, "jatobá": 3, "cedro": 18}
            print({nome: qtd * 2 for nome, qtd in estoque.items() if qtd < 20})
            print(["baixo" if qtd < 5 else "ok" for qtd in estoque.values()])
          ''', """
            {'jatobá': 6, 'cedro': 36}
            ['ok', 'baixo', 'ok']
          """),
        T("""`sorted` devolve uma lista nova e ordenada. O parâmetro `key` recebe uma **função** que diz por qual valor ordenar cada item. `lambda venda: venda[1]` é uma função sem nome, de uma expressão só, boa para esse uso.\n\nPara desempatar, a chave pode ser uma tupla: o Python compara o primeiro valor e só olha o segundo se houver empate. E para misturar "maior primeiro" com "ordem alfabética", troque o sinal do número.""",
          """`sorted` returns a new sorted list. The `key` parameter receives a **function** that says which value to sort each item by. `lambda venda: venda[1]` is a function with no name and a single expression, good for this use.\n\nTo break ties, the key can be a tuple: Python compares the first value and looks at the second only if there is a tie. And to mix "largest first" with "alphabetical", flip the sign of the number."""),
        C('''
            vendas = [("ipê", 18), ("jatobá", 3), ("cedro", 18)]
            print(sorted(vendas, key=lambda v: v[1]))
            print(sorted(vendas, key=lambda v: (-v[1], v[0])))
            print(max(vendas, key=lambda v: v[1]))
          ''', """
            [('jatobá', 3), ('ipê', 18), ('cedro', 18)]
            [('cedro', 18), ('ipê', 18), ('jatobá', 3)]
            ('ipê', 18)
          """, ("Na primeira linha, ipê e cedro empatam e ficam na ordem em que estavam: a ordenação do Python é estável.", "In the first line, ipê and cedro tie and stay in the order they were in: Python's sort is stable.")),
        N("""`lista.sort()` ordena a própria lista e devolve `None`. Escrever `lista = lista.sort()` apaga a sua lista. Na dúvida, use `sorted`.""",
          """`list.sort()` sorts the list itself and returns `None`. Writing `items = items.sort()` wipes your list. When in doubt, use `sorted`."""),
    ],
    [
        programa("a03.1", ("De laço para compreensão", "From loop to comprehension"),
            ("""Cada venda é um dicionário com `especie`, `quantidade` e `preco`. Escreva duas funções, cada uma com uma compreensão:\n\n- `acabando(vendas, minimo)`: lista com o nome das espécies com quantidade **menor** que `minimo`;\n- `faturamento(vendas)`: dicionário de espécie para `quantidade * preco`, arredondado com `round(x, 2)`.""",
             """Each sale is a dictionary with `especie` (species), `quantidade` (quantity) and `preco` (price). Write two functions, each with one comprehension:\n\n- `acabando(vendas, minimo)` ("running out"): list with the names of the species whose quantity is **less** than `minimo`;\n- `faturamento(vendas)` ("revenue"): dictionary from species to `quantidade * preco`, rounded with `round(x, 2)`."""),
            '''
            def acabando(vendas, minimo):
                return []

            def faturamento(vendas):
                return {}

            vendas = [
                {"especie": "ipê", "quantidade": 40, "preco": 2.5},
                {"especie": "jatobá", "quantidade": 3, "preco": 4.0},
                {"especie": "cedro", "quantidade": 18, "preco": 3.15},
            ]
            print(acabando(vendas, 20))
            print(faturamento(vendas))
            ''',
            '''
            def acabando(vendas, minimo):
                return [v["especie"] for v in vendas if v["quantidade"] < minimo]

            def faturamento(vendas):
                return {v["especie"]: round(v["quantidade"] * v["preco"], 2) for v in vendas}

            vendas = [
                {"especie": "ipê", "quantidade": 40, "preco": 2.5},
                {"especie": "jatobá", "quantidade": 3, "preco": 4.0},
                {"especie": "cedro", "quantidade": 18, "preco": 3.15},
            ]
            print(acabando(vendas, 20))
            print(faturamento(vendas))
            ''',
            [(("Quem está acabando", "What is running out"), '''
              P = Programa()
              vs = [{"especie": "ipê", "quantidade": 40, "preco": 2.5}, {"especie": "jatobá", "quantidade": 3, "preco": 4.0}, {"especie": "cedro", "quantidade": 18, "preco": 3.15}]
              P.caso("acabando", [vs, 20], ["jatobá", "cedro"],
                     (lambda v: isinstance(v, list) and v and isinstance(v[0], dict), "Vieram os registros inteiros. O pedido é só o nome: `v[\\"especie\\"]` antes do `for`.", "Whole records came back. The request is only the name: `v[\\"especie\\"]` before the `for`."),
                     (lambda v: isinstance(v, set), "Com chaves sai um set, sem ordem. Para lista, use colchetes.", "Braces give you a set, with no order. For a list, use square brackets."))
              P.caso("acabando", [vs, 3], [], (["jatobá"], "Quantidade **igual** ao mínimo não entra: o pedido é menor que.", "A quantity **equal** to the minimum does not count: the request is less than."))
              P.caso("acabando", [[], 10], [])
              '''),
             (("O faturamento por espécie", "Revenue by species"), '''
              P = Programa()
              for _ in range(10):
                  vs = [{"especie": e, "quantidade": sorteio.randrange(50), "preco": sorteio.randrange(1001, 9000, 2) / 1000} for e in sorteio.sample(["ipê", "cedro", "jatobá", "angico", "peroba"], 3)]
                  P.caso("faturamento", [vs], {v["especie"]: round(v["quantidade"] * v["preco"], 2) for v in vs},
                         (lambda x: isinstance(x, dict) and any(len(str(n).split(".")[-1]) > 2 for n in x.values()), "Faltou arredondar para 2 casas com `round(x, 2)`.", "It still has to be rounded to 2 decimals with `round(x, 2)`."))
              '''),
             (("Uma compreensão em cada função", "One comprehension in each function"), '''
              for f in arvore().body:
                  if isinstance(f, ast.FunctionDef) and f.name in ("acabando", "faturamento"):
                      exige(any(isinstance(n, (ast.ListComp, ast.DictComp, ast.GeneratorExp)) for n in ast.walk(f)), f"`{f.name}` já dá o resultado certo, com um laço. O treino agora é escrever a mesma conta como compreensão: o que vai dentro do `append` passa para antes do `for`.", f"`{f.name}` already gives the right result, with a loop. The practice now is writing the same thing as a comprehension: what goes inside `append` moves to before the `for`.")
              ''')],
            [("Leia o pedido em voz alta: \"o nome, para cada venda, se a quantidade for menor\". A compreensão tem a mesma ordem.", "Read the request aloud: \"the name, for each sale, if the quantity is less\". The comprehension has the same order."),
             ("`[v[\"especie\"] for v in vendas if ...]` para a primeira.", "`[v[\"especie\"] for v in vendas if ...]` for the first one."),
             ("Para o dicionário, `{chave: valor for v in vendas}`, com a conta dentro de `round`.", "For the dictionary, `{key: value for v in vendas}`, with the computation inside `round`.")],
            ("Quando a compreensão cabe numa linha e você consegue lê-la em voz alta, ela é mais clara que o laço. Se precisar de dois `for` e dois `if`, volte ao laço.",
             "When the comprehension fits on one line and you can read it aloud, it is clearer than the loop. If it needs two `for` and two `if`, go back to the loop."),
            outras=['''
            def acabando(vendas, minimo):
                return list(v["especie"] for v in vendas if v["quantidade"] < minimo)
            def faturamento(vendas):
                return dict((v["especie"], round(v["quantidade"] * v["preco"], 2)) for v in vendas)
            '''],
            erros=[('''
            def acabando(vendas, minimo):
                return [v for v in vendas if v["quantidade"] < minimo]
            def faturamento(vendas): return {}
            ''', "registros inteiros"), ('''
            def acabando(vendas, minimo):
                return [v["especie"] for v in vendas if v["quantidade"] <= minimo]
            def faturamento(vendas): return {}
            ''', "**igual** ao mínimo"), ('''
            def acabando(vendas, minimo):
                return [v["especie"] for v in vendas if v["quantidade"] < minimo]
            def faturamento(vendas):
                return {v["especie"]: v["quantidade"] * v["preco"] for v in vendas}
            ''', "arredondar"), ('''
            def acabando(vendas, minimo):
                r = []
                for v in vendas:
                    if v["quantidade"] < minimo:
                        r.append(v["especie"])
                return r
            def faturamento(vendas):
                return {v["especie"]: round(v["quantidade"] * v["preco"], 2) for v in vendas}
            ''', "`acabando` já dá o resultado certo, com um laço")]),
        programa("a03.2", ("Dois critérios de uma vez", "Two criteria at once"),
            ("""A coordenação quer a lista de espécies da **mais** vendida para a menos vendida e, no empate, em ordem alfabética. Escreva `classificar(vendas)`, que recebe uma lista de tuplas `(especie, quantidade)` e devolve a lista ordenada, sem mexer na original.""",
             """The coordinators want the species from **most** to least sold and, when tied, in alphabetical order. Write `classificar(vendas)` ("rank"), which receives a list of tuples `(species, quantity)` and returns the sorted list, without touching the original."""),
            '''
            def classificar(vendas):
                return sorted(vendas, reverse=True)

            print(classificar([("ipê", 18), ("jatobá", 3), ("cedro", 18), ("angico", 40)]))
            ''',
            '''
            def classificar(vendas):
                return sorted(vendas, key=lambda venda: (-venda[1], venda[0]))

            print(classificar([("ipê", 18), ("jatobá", 3), ("cedro", 18), ("angico", 40)]))
            ''',
            [(("Mais vendida primeiro", "Best seller first"), '''
              P = Programa()
              l = [("ipê", 18), ("jatobá", 3), ("cedro", 18), ("angico", 40)]
              P.caso("classificar", [l], [("angico", 40), ("cedro", 18), ("ipê", 18), ("jatobá", 3)],
                     ([("angico", 40), ("ipê", 18), ("cedro", 18), ("jatobá", 3)], "As quantidades estão certas, mas o empate entre cedro e ipê ficou fora da ordem alfabética.", "The quantities are right, but the tie between cedro and ipê is not in alphabetical order."),
                     (sorted(l, reverse=True), "A lista foi ordenada pelo nome, de trás para a frente. Diga ao `sorted` por qual valor ordenar, com `key`.", "The list was sorted by name, backwards. Tell `sorted` which value to sort by, with `key`."),
                     (sorted(l, key=lambda v: (v[1], v[0])), "Saiu da menos vendida para a mais vendida.", "It came out from least to best seller."))
              '''),
             (("A lista original fica como estava", "The original list stays as it was"), '''
              P = Programa()
              l = [("b", 1), ("a", 2)]
              P.chama("classificar", l)
              exige(l == [("b", 1), ("a", 2)], "A função mudou a lista de quem chamou. `lista.sort()` ordena no lugar; `sorted(lista)` devolve outra.", "The function changed the caller's list. `list.sort()` sorts in place; `sorted(list)` returns another one.", veio=l)
              '''),
             (("Listas sorteadas, com muitos empates", "Random lists, with many ties"), '''
              P = Programa()
              for _ in range(20):
                  l = [(n, sorteio.randrange(4)) for n in sorteio.sample("abcdefghijklmnop", 10)]
                  P.caso("classificar", [l], sorted(l, key=lambda v: (-v[1], v[0])))
              ''')],
            [("`reverse=True` inverte tudo, inclusive o desempate. Aqui só um dos critérios é ao contrário.", "`reverse=True` flips everything, including the tie-break. Here only one of the criteria is reversed."),
             ("A chave pode ser uma tupla: `key=lambda venda: (primeiro_critério, segundo_critério)`.", "The key can be a tuple: `key=lambda venda: (first_criterion, second_criterion)`."),
             ("Para o maior número vir primeiro numa ordem crescente, use o número com sinal trocado: `-venda[1]`.", "For the largest number to come first in ascending order, use the number with its sign flipped: `-venda[1]`.")],
            ("O sinal trocado só serve para números. Com dois textos em sentidos opostos, ordene duas vezes: primeiro pelo critério de desempate, depois pelo principal. Funciona porque a ordenação é estável.",
             "Flipping the sign only works for numbers. With two texts in opposite directions, sort twice: first by the tie-break, then by the main criterion. It works because the sort is stable."),
            outras=['''
            def classificar(vendas):
                por_nome = sorted(vendas)
                return sorted(por_nome, key=lambda v: v[1], reverse=True)
            '''],
            erros=[('''
            def classificar(vendas):
                return sorted(vendas, key=lambda v: v[1], reverse=True)
            ''', "empate entre cedro e ipê"), ('''
            def classificar(vendas):
                vendas.sort(key=lambda v: (-v[1], v[0]))
                return vendas
            ''', "mudou a lista de quem chamou"), ('''
            def classificar(vendas):
                return vendas.sort(key=lambda v: (-v[1], v[0]))
            ''', "None")]),
        escolha("a03.3", ("Vale a pena espremer?", "Is it worth squeezing?"),
            ("""Um colega trocou um laço de oito linhas por esta compreensão. Ela funciona. Na revisão, o que você diz?""",
             """A colleague replaced an eight-line loop with this comprehension. It works. In the review, what do you say?"""),
            [("Aprovar como está: compreensões são sempre mais rápidas que laços, e a velocidade pesa mais que o resto", "Approve as it is: comprehensions are always faster than loops, and speed outweighs everything else",
              "O ganho de tempo costuma ser pequeno, e aqui o custo está em outro lugar: quem for mexer nisso vai demorar para entender.", "The time gained is usually small, and here the cost lies elsewhere: whoever has to change this will take a while to understand it."),
             ("Pedir que vire uma lista de `lambda`, porque função sem nome deixa a linha mais curta e mais direta", "Ask to turn it into a list of `lambda`, because unnamed functions make the line shorter and more direct",
              "`lambda` esconde ainda mais a intenção. O que falta aqui são nomes, e ela não tem nome nenhum.", "`lambda` hides the intent even more. What is missing here are names, and it has none."),
             ("Pedir para separar em passos com nome, porque há dois laços, duas condições e um efeito escondido", "Ask to split it into named steps, because there are two loops, two conditions and a hidden effect", "", ""),
             ("Pedir para apagar o `if`, porque uma compreensão com mais de uma condição não roda em Python 3", "Ask to delete the `if`, because a comprehension with more than one condition does not run in Python 3",
              "Roda, sim: dá para ter vários `for` e vários `if`. Poder não quer dizer que convém.", "It does run: you can have several `for` and several `if`. Being able to does not mean you should.")],
            2, ("""Note o `log.append(...)`: ele devolve `None`, e o `or` usa isso para gravar enquanto filtra. Compreensão serve para montar um valor; se ela muda outra coisa no caminho, quem lê é enganado. Laço com nomes bons vence.""",
                """Notice `log.append(...)`: it returns `None`, and the `or` uses that to record while filtering. A comprehension is for building a value; if it changes something else on the way, the reader is misled. A loop with good names wins."""),
            codigo='''
            r = [log.append(v) or v["q"] * p for f in feiras
                 for v, p in zip(f["v"], f["p"])
                 if v["q"] > 0 if log.append or p]
            '''),
        programa("a03.4", ("Os primeiros da semana", "The top of the week"),
            ("""Escreva `ranking(vendas, quantos)`. As vendas chegam soltas, com a mesma espécie em várias feiras: `[{"especie": "ipê", "quantidade": 4}, ...]`. Some por espécie, ordene da maior soma para a menor (empate em ordem alfabética) e devolva os `quantos` primeiros como textos numerados: `["1º ipê: 9", "2º cedro: 5"]`.\n\nEspécie com soma zero não aparece.""",
             """Write `ranking(vendas, quantos)`. Sales arrive loose, with the same species at several markets: `[{"especie": "ipê", "quantidade": 4}, ...]`. Add up by species, sort from the largest sum to the smallest (ties in alphabetical order) and return the first `quantos` ("how many") as numbered texts: `["1º ipê: 9", "2º cedro: 5"]`.\n\nA species whose sum is zero does not appear."""),
            '''
            # escreva ranking(vendas, quantos)

            ''',
            '''
            def ranking(vendas, quantos):
                somas = {}
                for v in vendas:
                    somas[v["especie"]] = somas.get(v["especie"], 0) + v["quantidade"]
                pares = [(nome, total) for nome, total in somas.items() if total > 0]
                pares.sort(key=lambda par: (-par[1], par[0]))
                primeiros = enumerate(pares[:quantos], start=1)
                return [f"{n}º {nome}: {total}" for n, (nome, total) in primeiros]

            semana = [
                {"especie": "ipê", "quantidade": 4},
                {"especie": "cedro", "quantidade": 5},
                {"especie": "ipê", "quantidade": 5},
                {"especie": "peroba", "quantidade": 0},
            ]
            print(ranking(semana, 2))
            ''',
            [(("A semana do exemplo", "The week in the example"), '''
              P = Programa()
              s = [{"especie": e, "quantidade": q} for e, q in [("ipê", 4), ("cedro", 5), ("ipê", 5), ("peroba", 0)]]
              P.caso("ranking", [s, 2], ["1º ipê: 9", "2º cedro: 5"], (lambda v: isinstance(v, list) and any("ipê: 5" in str(x) or "ipê: 4" in str(x) for x in v), "A mesma espécie aparece em várias feiras, e as quantidades precisam ser somadas antes de ordenar.", "The same species shows up at several markets, and the quantities must be added before sorting."))
              P.caso("ranking", [s, 10], ["1º ipê: 9", "2º cedro: 5"], (lambda v: len(v) == 3, "Peroba vendeu zero e não deveria aparecer.", "Peroba sold zero and should not appear."))
              '''),
             (("Empate, lista vazia e zero lugares", "Ties, empty list and zero places"), '''
              P = Programa()
              P.caso("ranking", [[{"especie": e, "quantidade": 2} for e in "cab"], 3], ["1º a: 2", "2º b: 2", "3º c: 2"], (lambda v: isinstance(v, list) and len(v) == 3, "As três empataram, e a ordem alfabética não foi respeitada. `most_common` e `reverse=True` deixam o empate na ordem de chegada: ordene por `(-total, nome)`.", "All three are tied, and the alphabetical order was not respected. `most_common` and `reverse=True` leave ties in order of arrival: sort by `(-total, name)`."))
              P.caso("ranking", [[], 5], [])
              P.caso("ranking", [[{"especie": "a", "quantidade": 1}], 0], [])
              '''),
             (("40 feiras sorteadas", "40 random markets"), '''
              P = Programa()
              s = [{"especie": sorteio.choice(["ipê", "cedro", "jatobá", "angico", "peroba", "canela"]), "quantidade": sorteio.randrange(6)} for _ in range(40)]
              t = {}
              for v in s: t[v["especie"]] = t.get(v["especie"], 0) + v["quantidade"]
              o = sorted(((n, q) for n, q in t.items() if q), key=lambda x: (-x[1], x[0]))
              for k in (1, 3, 6):
                  P.caso("ranking", [s, k], [f"{i}º {n}: {q}" for i, (n, q) in enumerate(o[:k], 1)])
              ''')],
            [("São quatro passos: somar num dicionário, tirar os zeros, ordenar com dois critérios, escrever os textos.", "There are four steps: add up in a dictionary, drop the zeros, sort with two criteria, write the texts."),
             ("`somas.items()` entrega pares `(nome, total)`, prontos para o `sorted` do exercício 2.", "`somas.items()` hands you `(name, total)` pairs, ready for the `sorted` of exercise 2."),
             ("A fatia `[:quantos]` pega os primeiros, e `enumerate(..., start=1)` numera.", "The slice `[:quantos]` takes the first ones, and `enumerate(..., start=1)` numbers them.")],
            ("Juntar, filtrar, ordenar e apresentar: é um relatório inteiro. O módulo `collections` tem o `Counter`, que faz a primeira parte pronta; você vai usá-lo na missão das bicicletas.",
             "Group, filter, sort and present: that is a whole report. The `collections` module has `Counter`, which does the first part ready-made; you will use it in the bicycle mission."),
            sozinho=True,
            outras=['''
            def ranking(vendas, quantos):
                nomes = {v["especie"] for v in vendas}
                tot = {n: sum(v["quantidade"] for v in vendas if v["especie"] == n) for n in nomes}
                ordem = sorted((n for n in nomes if tot[n]), key=lambda n: (-tot[n], n))
                return [f"{i + 1}º {n}: {tot[n]}" for i, n in enumerate(ordem[:quantos])]
            '''],
            erros=[('''
            def ranking(vendas, quantos):
                o = sorted(vendas, key=lambda v: (-v["quantidade"], v["especie"]))
                return [f"{i}º {v['especie']}: {v['quantidade']}" for i, v in enumerate(o[:quantos], 1)]
            ''', "somadas antes"), ('''
            def ranking(vendas, quantos):
                t = {}
                for v in vendas: t[v["especie"]] = t.get(v["especie"], 0) + v["quantidade"]
                o = sorted(t.items(), key=lambda x: (-x[1], x[0]))
                return [f"{i}º {n}: {q}" for i, (n, q) in enumerate(o[:quantos], 1)]
            ''', "Peroba vendeu zero"), ('''
            def ranking(vendas, quantos):
                t = {}
                for v in vendas: t[v["especie"]] = t.get(v["especie"], 0) + v["quantidade"]
                o = sorted(t.items(), key=lambda x: x[1], reverse=True)
                return [f"{i}º {n}: {q}" for i, (n, q) in enumerate(o[:quantos], 1) if q]
            ''', "As três empataram")]),
    ],
    ("""A compreensão guarda a lista inteira na memória. Para dados que não cabem, troque os colchetes por parênteses e tenha um gerador, assunto da missão das formigas. E `sorted` com acentos segue a ordem do código das letras: `"ipê"` vem depois de `"ipx"`. Para ordem de dicionário, limpe os acentos na chave ou use o módulo `locale`.""",
     """A comprehension keeps the whole list in memory. For data that does not fit, swap the square brackets for parentheses and you get a generator, the subject of the ants mission. And `sorted` with accents follows the character code order: `"ipê"` comes after `"ipx"`. For dictionary order, strip the accents in the key or use the `locale` module."""),
    ("""Quase todo relatório interno começa com \"os N maiores\". O detalhe que derruba gente experiente é o empate sem regra: na segunda a lista sai numa ordem, na terça em outra, e alguém pergunta o que mudou.""",
     """Almost every internal report starts with "the top N". The detail that trips up experienced people is a tie with no rule: on Monday the list comes out in one order, on Tuesday in another, and someone asks what changed."""),
    pontes=[("/mole-sql/", ("A mesma pergunta com GROUP BY e ORDER BY: Mole.sql", "The same question with GROUP BY and ORDER BY: Mole.sql"))],
    fontes=[("https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions", "docs.python.org · List Comprehensions"), ("https://docs.python.org/3.12/howto/sorting.html", "docs.python.org · Sorting Techniques")])
