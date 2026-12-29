from .base import C, N, T, escolha, missao, programa

missao(
    "a08", "formigas", 8, 40,
    ("Uma folha por vez", "One leaf at a time"),
    ("yield, preguiça de propósito e dados que não cabem na memória", "yield, laziness on purpose and data that does not fit in memory"),
    ("""O servidor de um hospital escreve 40 GB de registro por dia, e a sua máquina tem 16 GB de memória. `readlines()` trava tudo. As saúvas resolvem isso há milhões de anos: ninguém carrega a árvore inteira, cada uma leva uma folha, e a fila não para. Um gerador é essa fila.""",
     """A hospital server writes 40 GB of logs a day, and your machine has 16 GB of memory. `readlines()` freezes everything. Leafcutter ants solved this millions of years ago: nobody carries the whole tree, each one takes a leaf, and the line never stops. A generator is that line."""),
    [
        T("""Uma função com `yield` não roda quando você a chama: ela devolve um **gerador**. A cada valor pedido, ela anda até o próximo `yield`, entrega e **congela** ali, com as variáveis guardadas. Quando alguém pede de novo, continua de onde parou.""",
          """A function with `yield` does not run when you call it: it returns a **generator**. For each value requested, it moves on to the next `yield`, hands it over and **freezes** there, with its variables kept. When someone asks again, it goes on from where it stopped."""),
        C('''
            def folhas():
                print("corta a 1ª")
                yield "folha 1"
                print("corta a 2ª")
                yield "folha 2"

            fila = folhas()
            print("nada rodou ainda")
            print(next(fila))
            for folha in fila:
                print(folha)
          ''', """
            nada rodou ainda
            corta a 1ª
            folha 1
            corta a 2ª
            folha 2
          """, ("Só existe uma folha na memória por vez, e a segunda só é cortada quando alguém pede.", "There is only one leaf in memory at a time, and the second is cut only when someone asks.")),
        T("""Geradores se encadeiam: um lê, outro filtra, outro converte, e cada linha atravessa a corrente inteira antes de a próxima entrar. Trocar os colchetes de uma compreensão por parênteses cria um gerador na hora. `sum`, `max`, `any` e o `for` consomem direto.""",
          """Generators chain together: one reads, another filters, another converts, and each line goes through the whole chain before the next one enters. Swapping the square brackets of a comprehension for parentheses creates a generator on the spot. `sum`, `max`, `any` and `for` consume it directly."""),
        C('''
            linhas = ["ok 120", "erro 7", "ok 80"]
            tempos = (int(l.split()[1]) for l in linhas if l.startswith("ok"))
            print(tempos.__class__.__name__)
            print(sum(tempos))
            print(sum(tempos))
          ''', """
            generator
            200
            0
          """, ("A segunda soma deu 0: um gerador se gasta. Depois de percorrido, acabou.", "The second sum gave 0: a generator is used up. Once walked through, it is over.")),
        T("""O módulo `itertools` traz peças prontas: `islice` corta um pedaço de qualquer sequência, até infinita; `chain` emenda várias; `count` conta para sempre. No Python 3.12 chegou `batched`, que entrega grupos de tamanho fixo.""",
          """The `itertools` module brings ready-made parts: `islice` cuts a piece of any sequence, even an infinite one; `chain` joins several; `count` counts forever. Python 3.12 brought `batched`, which hands you groups of a fixed size."""),
        C('''
            from itertools import batched, count, islice

            print(list(islice(count(10, 5), 4)))
            print(list(batched("ABCDE", 2)))
          ''', """
            [10, 15, 20, 25]
            [('A', 'B'), ('C', 'D'), ('E',)]
          """),
    ],
    [
        programa("a08.1", ("Só os erros, conforme chegam", "Only the errors, as they arrive"),
            ("""Escreva o gerador `erros(linhas)`: entrega cada linha que começa com `ERRO`, sem o `\\n` do fim. `linhas` pode ser uma lista, um arquivo aberto ou uma fonte que nunca acaba. Por isso nada de guardar tudo antes de entregar.""",
             """Write the generator `erros(linhas)`: it yields each line that starts with `ERRO`, without the final `\\n`. `linhas` may be a list, an open file or a source that never ends. So do not store everything before handing it over."""),
            '''
            def erros(linhas):
                achados = []
                for linha in linhas:
                    if linha.startswith("ERRO"):
                        achados.append(linha.rstrip("\\n"))
                return achados

            registro = ["OK entrada\\n", "ERRO disco cheio\\n", "ERRO rede\\n"]
            for linha in erros(registro):
                print(linha)
            ''',
            '''
            def erros(linhas):
                for linha in linhas:
                    if linha.startswith("ERRO"):
                        yield linha.rstrip("\\n")

            registro = ["OK entrada\\n", "ERRO disco cheio\\n", "ERRO rede\\n"]
            for linha in erros(registro):
                print(linha)
            ''',
            [(("As linhas certas, sem o fim de linha", "The right lines, without the line break"), '''
              P = Programa()
              v = P.dentro(lambda: list(P.pega("erros")(["OK a\\n", "ERRO b\\n", "aviso: ERRO antigo\\n", "ERRO c"])), 'list(erros([...]))')
              igual(v, ["ERRO b", "ERRO c"], 'list(erros(["OK a\\\\n", "ERRO b\\\\n", "aviso: ERRO antigo\\\\n", "ERRO c"]))', (lambda x: "aviso: ERRO antigo" in x, "`ERRO` no meio da linha não conta: use `startswith`.", "`ERRO` in the middle of the line does not count: use `startswith`."), (lambda x: x and str(x[0]).endswith("\\n"), "O `\\\\n` veio junto.", "The `\\\\n` came along."))
              '''),
             (("Lê só o necessário para entregar o primeiro", "Reads only what it needs to hand over the first"), '''
              P = Programa()
              lidas = []
              def fonte_():
                  for i in range(1000):
                      lidas.append(i)
                      yield f"{'ERRO' if i % 10 == 3 else 'OK'} {i}\\n"
              def f():
                  g = P.pega("erros")(fonte_())
                  exige(hasattr(g, "__next__"), "A função devolveu uma lista pronta. Troque o `append` por `yield` e apague a lista e o `return`.", "The function returned a finished list. Replace `append` with `yield` and delete the list and the `return`.", veio=type(g).__name__, esperado="generator")
                  return next(g)
              igual(P.dentro(f, "next(erros(fonte))"), "ERRO 3", "next(erros(fonte))")
              exige(len(lidas) <= 4, f"Para entregar o primeiro erro bastava ler 4 linhas, e foram lidas {len(lidas)}. Em algum ponto você juntou tudo.", f"Handing over the first error only required reading 4 lines, and {len(lidas)} were read. Somewhere you gathered everything.")
              ''')],
            [("Você não precisa da lista `achados`: entregue cada linha na hora em que a encontrar.", "You do not need the `achados` list: hand each line over the moment you find it."),
             ("Onde estava `achados.append(x)`, escreva `yield x`.", "Where it said `achados.append(x)`, write `yield x`.")],
            ("O código ficou menor e passou a servir para 3 linhas ou para 40 GB. Quem chama não percebe a diferença: o `for` funciona igual.",
             "The code got shorter and now serves 3 lines or 40 GB. The caller does not notice the difference: `for` works the same."),
            outras=['''
            def erros(linhas):
                return (l.rstrip("\\n") for l in linhas if l.startswith("ERRO"))
            '''],
            erros=[('''
            def erros(linhas):
                return [l.rstrip("\\n") for l in linhas if l.startswith("ERRO")]
            ''', "lista pronta"), ('''
            def erros(linhas):
                for l in list(linhas):
                    if l.startswith("ERRO"):
                        yield l.rstrip("\\n")
            ''', "você juntou tudo"), ('''
            def erros(linhas):
                for l in linhas:
                    if "ERRO" in l:
                        yield l.rstrip("\\n")
            ''', "no meio da linha")]),
        programa("a08.2", ("Lotes para o banco", "Batches for the database"),
            ("""O banco de dados aceita no máximo `n` registros por gravação. Escreva o gerador `lotes(itens, n)`, que entrega listas de até `n` itens, na ordem. `itens` pode ser qualquer sequência, até um gerador sem fim, então `len` e fatia não valem. `n` menor que 1 levanta `ValueError`. Não use `itertools.batched`: o exercício é entender o que ele faz.""",
             """The database accepts at most `n` records per write. Write the generator `lotes(itens, n)` ("batches"), which yields lists of up to `n` items, in order. `itens` can be any iterable, even an endless generator, so `len` and slices will not do. `n` below 1 raises `ValueError`. Do not use `itertools.batched`: the exercise is to understand what it does."""),
            '''
            def lotes(itens, n):
                lote = []
                for item in itens:
                    ...

            for lote in lotes(range(7), 3):
                print(lote)
            ''',
            '''
            def lotes(itens, n):
                if n < 1:
                    raise ValueError("o lote precisa ter pelo menos 1 item")
                lote = []
                for item in itens:
                    lote.append(item)
                    if len(lote) == n:
                        yield lote
                        lote = []
                if lote:
                    yield lote

            for lote in lotes(range(7), 3):
                print(lote)
            ''',
            [(("Lotes cheios e a sobra", "Full batches and the leftovers"), '''
              P = Programa()
              for t, n in [(7, 3), (6, 3), (1, 5), (0, 2), (sorteio.randrange(20, 90), sorteio.randrange(1, 9))]:
                  v = P.dentro(lambda: list(P.pega("lotes")(iter(range(t)), n)), f"list(lotes(range({t}), {n}))")
                  igual(v, [list(range(t))[i:i + n] for i in range(0, t, n)], f"list(lotes(range({t}), {n}))",
                        (lambda x: x and x[-1] == [] or x == [[]], "Saiu um lote vazio. Só entregue o último se houver algo nele.", "An empty batch came out. Yield the last one only if there is something in it."),
                        (lambda x: len(x) > 1 and x[0] is x[1], "Todos os lotes são a mesma lista. `lote.clear()` esvazia a que você já entregou: crie outra com `lote = []`.", "All batches are the same list. `lote.clear()` empties the one you already handed over: create another with `lote = []`."),
                        (lambda x: sum(map(len, x)) < t, "Faltam itens: a sobra ficou presa dentro da função. Depois do `for`, entregue o lote que não encheu.", "Items are missing: the leftovers stayed inside the function. After the `for`, yield the batch that did not fill up."))
              exige(not any(isinstance(x, ast.Attribute) and x.attr == "batched" or isinstance(x, ast.ImportFrom) and any(k.name == "batched" for k in x.names) for x in ast.walk(arvore())), "`itertools.batched` resolve, e no trabalho é a escolha certa. Aqui o pedido é escrever o que ele faz por dentro.", "`itertools.batched` works, and at work it is the right choice. Here the request is to write what it does inside.")
              '''),
             (("Uma fonte sem fim", "An endless source"), '''
              P = Programa()
              def f():
                  g = P.pega("lotes")(sem_fim(), 4)
                  return [next(g), next(g)]
              igual(P.dentro(f, "os dois primeiros de lotes(count(), 4)"), [[0, 1, 2, 3], [4, 5, 6, 7]], "os dois primeiros de lotes(count(), 4)")
              '''),
             (("Tamanho sem sentido", "A size that makes no sense"), '''
              P = Programa()
              def f():
                  try: next(iter(P.pega("lotes")([1, 2], 0)))
                  except ValueError: return True
                  except StopIteration: pass
                  return False
              exige(P.dentro(f, "next(lotes([1, 2], 0))"), "`n = 0` deveria levantar `ValueError`.", "`n = 0` should raise `ValueError`.")
              ''')],
            [("É o mesmo molde da balsa: encher, entregar quando estiver cheio, começar outro.", "It is the same pattern as the ferry: fill, hand over when full, start another."),
             ("Dentro do `for`: `lote.append(item)`; se `len(lote) == n`, `yield lote` e `lote = []`.", "Inside the `for`: `lote.append(item)`; if `len(lote) == n`, `yield lote` and `lote = []`."),
             ("Depois do `for`, falta entregar a sobra, se houver.", "After the `for`, the leftovers still have to be yielded, if any.")],
            ("Um detalhe que confunde: como a função é um gerador, o `ValueError` só aparece no primeiro `next`, e não na chamada. Quando isso importa, separe a conferência numa função comum que devolve o gerador.",
             "A confusing detail: since the function is a generator, the `ValueError` only shows up at the first `next`, not at the call. When that matters, put the check in a plain function that returns the generator."),
            outras=['''
            from itertools import islice
            def lotes(itens, n):
                if n < 1:
                    raise ValueError(n)
                fonte = iter(itens)
                while lote := list(islice(fonte, n)):
                    yield lote
            '''],
            erros=[('''
            def lotes(itens, n):
                lote = []
                for i in itens:
                    lote.append(i)
                    if len(lote) == n:
                        yield lote
                        lote = []
            ''', "a sobra ficou presa"), ('''
            def lotes(itens, n):
                lote = []
                for i in itens:
                    lote.append(i)
                    if len(lote) == n:
                        yield lote
                        lote = []
                yield lote
            ''', "lote vazio"), ('''
            def lotes(itens, n):
                itens = list(itens)
                for i in range(0, len(itens), n):
                    yield itens[i:i + n]
            ''', "não tem fim"), ('''
            import itertools
            def lotes(itens, n):
                if n < 1: raise ValueError(n)
                for b in itertools.batched(itens, n): yield list(b)
            ''', "escrever o que ele faz por dentro"), ('''
            def lotes(itens, n):
                lote = []
                for i in itens:
                    lote.append(i)
                    if len(lote) == n:
                        yield lote
                        lote.clear()
                if lote: yield lote
            ''', "a mesma lista")]),
        escolha("a08.3", ("A média que deu erro", "The average that failed"),
            ("""A primeira linha mostra 3. A segunda para o programa com `ZeroDivisionError`. Por quê?""",
             """The first line prints 3. The second stops the program with `ZeroDivisionError`. Why?"""),
            [("`sum` não aceita gerador, só lista, e devolve 0 quando recebe outro tipo de sequência", "`sum` does not accept a generator, only a list, and returns 0 when given another kind of sequence",
              "`sum` aceita qualquer coisa que dê para percorrer. E aqui quem deu zero foi a contagem, não a soma sozinha.", "`sum` accepts anything you can loop over. And here it was the count that gave zero, not the sum alone."),
             ("O gerador foi gasto pela primeira contagem: nas seguintes ele já não tem nada para entregar", "The generator was used up by the first count: in the following ones it has nothing left to hand over", "", ""),
             ("O filtro do gerador é refeito a cada uso, e na segunda vez nenhum valor passou da condição", "The generator's filter is redone at each use, and the second time no value met the condition",
              "Nada é refeito: um gerador anda uma vez só, para a frente. A condição nem chega a ser olhada de novo.", "Nothing is redone: a generator moves only once, forward. The condition is not even looked at again."),
             ("O gerador ficou guardado em `validos` com os valores antigos, de antes de a lista existir", "The generator was stored in `validos` with the old values, from before the list existed",
              "Ele não guarda valores: lê da lista enquanto anda. O problema é que já andou até o fim.", "It does not store values: it reads from the list as it moves. The problem is that it has already reached the end.")],
            1, ("""Para usar os mesmos valores duas vezes, guarde uma lista (`list(...)`) ou calcule soma e contagem num laço só. Se os dados são grandes, a segunda opção é a que cabe na memória.""",
                """To use the same values twice, keep a list (`list(...)`) or compute sum and count in a single loop. If the data is large, the second option is the one that fits in memory."""),
            codigo='''
            validos = (t for t in [120, 0, 80, 95] if t > 0)
            print(sum(1 for _ in validos))
            print(sum(validos) / sum(1 for _ in validos))
            '''),
        programa("a08.4", ("O pico que só se vê de perto", "The peak you only see up close"),
            ("""Um monitor manda a frequência cardíaca sem parar. Uma medida isolada engana; a média das últimas `n` mostra a tendência. Escreva o gerador `media_movel(valores, n)`: a partir da `n`-ésima medida, entrega a média das últimas `n`, com 1 casa. Não pode guardar mais que `n` valores.\n\nDepois escreva `primeiro_alerta(valores, n, limite)`, que devolve a posição (contando de 1) da medida em que a média passou de `limite` pela primeira vez, ou `None` se os dados acabarem. A fonte pode não ter fim.""",
             """A monitor sends the heart rate without stopping. A single reading misleads; the average of the last `n` shows the trend. Write the generator `media_movel(valores, n)` ("moving average"): from the `n`-th reading on, it yields the average of the last `n`, with 1 decimal. It may not store more than `n` values.\n\nThen write `primeiro_alerta(valores, n, limite)` ("first alert"), which returns the position (counting from 1) of the reading at which the average first went above `limite`, or `None` if the data ends. The source may be endless."""),
            '''
            # escreva media_movel(valores, n) e primeiro_alerta(valores, n, limite)

            ''',
            '''
            from collections import deque

            def media_movel(valores, n):
                janela = deque(maxlen=n)
                for valor in valores:
                    janela.append(valor)
                    if len(janela) == n:
                        yield round(sum(janela) / n, 1)

            def primeiro_alerta(valores, n, limite):
                for posicao, media in enumerate(media_movel(valores, n), start=n):
                    if media > limite:
                        return posicao
                return None

            batimentos = [70, 72, 140, 71, 95, 118, 125, 130]
            print(list(media_movel(batimentos, 3)))
            print(primeiro_alerta(batimentos, 3, 110))
            ''',
            [(("As médias do exemplo", "The averages in the example"), '''
              P = Programa()
              b = [70, 72, 140, 71, 95, 118, 125, 130]
              v = P.dentro(lambda: list(P.pega("media_movel")(b, 3)), f"list(media_movel({b}, 3))")
              igual(v, [94.0, 94.3, 102.0, 94.7, 112.7, 124.3], f"list(media_movel({b}, 3))", (lambda x: len(x) == 8, "Saiu uma média para cada medida. As primeiras `n - 1` ainda não têm janela completa.", "There is one average per reading. The first `n - 1` do not have a full window yet."), (lambda x: len(x) == 5, "A primeira média, ou a última, sumiu: 8 medidas com janela de 3 dão 6 médias.", "The first average, or the last, is missing: 8 readings with a window of 3 give 6 averages."))
              for n in (1, 8, 9):
                  v = P.dentro(lambda: list(P.pega("media_movel")(iter(b), n)), f"list(media_movel(..., {n}))")
                  igual(v, [round(sum(b[i:i + n]) / n, 1) for i in range(len(b) - n + 1)], f"list(media_movel({b}, {n}))")
              '''),
             (("Entrega na hora, sem ler adiante", "Hands over on time, without reading ahead"), '''
              P = Programa()
              lidas = []
              def monitor():
                  for i in sem_fim():
                      lidas.append(i); yield i
              def f():
                  g = P.pega("media_movel")(monitor(), 4)
                  return next(g), next(g)
              igual(P.dentro(f, "duas médias de um monitor sem fim"), (1.5, 2.5), "duas médias de um monitor sem fim")
              exige(len(lidas) == 5, f"Bastavam 5 medidas, e foram lidas {len(lidas)}.", f"5 readings were enough, and {len(lidas)} were read.")
              '''),
             (("O alerta na posição certa", "The alert at the right position"), '''
              P = Programa()
              b = [70, 72, 140, 71, 95, 118, 125, 130]
              P.caso("primeiro_alerta", [b, 3, 110], 7, (5, "Essa é a posição na lista de médias. A primeira média só existe na medida `n`: comece a contar dali.", "That is the position in the list of averages. The first average only exists at reading `n`: start counting there."), (6, "A posição está uma antes: a contagem começa em 1.", "The position is one too low: counting starts at 1."), (3, "O 140 isolado não é alerta: olhe a média, e não a medida.", "The lone 140 is not an alert: look at the average, not at the reading."))
              P.caso("primeiro_alerta", [b, 3, 500], None)
              P.caso("primeiro_alerta", [[90, 90], 2, 90], None, (2, "A média ficou **igual** ao limite. O alerta é só quando passa.", "The average is **equal** to the limit. The alert is only when it goes above."))
              '''),
             (("Monitor sem fim, com pico sorteado", "Endless monitor, with a random peak"), '''
              P = Programa()
              k, n = sorteio.randrange(30, 300), sorteio.randrange(2, 9)
              def monitor():
                  return sem_fim(lambda i: 200 if i + 1 >= k else 60)
              f = P.pega("primeiro_alerta")
              lim = 199
              igual(P.dentro(lambda: f(monitor(), n, lim), f"primeiro_alerta(monitor, {n}, {lim})"), k + n - 1, f"primeiro_alerta(monitor, {n}, {lim}), com 200 a partir da medida {k}")
              ''')],
            [("`collections.deque(maxlen=n)` é uma fila que esquece o mais antigo sozinha quando passa de `n`.", "`collections.deque(maxlen=n)` is a queue that forgets the oldest by itself when it goes over `n`."),
             ("Só entregue quando `len(janela) == n`.", "Only yield when `len(janela) == n`."),
             ("No alerta, use a primeira função: `enumerate(media_movel(valores, n), start=n)`.", "For the alert, use the first function: `enumerate(media_movel(valores, n), start=n)`.")],
            ("A segunda função para de ler assim que acha o alerta, sem código extra: a preguiça do gerador faz isso. Com listas, um monitor sem fim nunca daria resposta.",
             "The second function stops reading as soon as it finds the alert, with no extra code: the generator's laziness does that. With lists, an endless monitor would never give an answer."),
            sozinho=True,
            outras=['''
            def media_movel(valores, n):
                janela = []
                for v in valores:
                    janela = (janela + [v])[-n:]
                    if len(janela) == n:
                        yield round(sum(janela) / n, 1)
            def primeiro_alerta(valores, n, limite):
                achados = (i for i, m in enumerate(media_movel(valores, n), n) if m > limite)
                return next(achados, None)
            '''],
            erros=[('''
            def media_movel(valores, n):
                v = list(valores)
                for i in range(len(v) - n + 1):
                    yield round(sum(v[i:i + n]) / n, 1)
            def primeiro_alerta(valores, n, limite): return None
            ''', "não tem fim"), ('''
            def media_movel(valores, n):
                j = []
                for v in valores:
                    j = (j + [v])[-n:]
                    yield round(sum(j) / len(j), 1)
            ''', "uma média para cada medida"), ('''
            def media_movel(valores, n):
                j = []
                for v in valores:
                    j = (j + [v])[-n:]
                    if len(j) == n: yield round(sum(j) / n, 1)
            def primeiro_alerta(valores, n, limite):
                for i, m in enumerate(media_movel(valores, n), 1):
                    if m > limite: return i
            ''', "posição na lista de médias")]),
    ],
    ("""Gerador não tem `len`, não volta atrás e não aceita `g[3]`. Se você precisa ordenar, contar e depois percorrer, a lista é mais simples. E calcular a média da janela somando tudo de novo custa `n` contas por medida; para janelas enormes, guarde a soma e só acrescente e tire as pontas.""",
     """A generator has no `len`, cannot go back and does not accept `g[3]`. If you need to sort, count and then loop, a list is simpler. And computing the window average by adding everything again costs `n` sums per reading; for huge windows, keep the sum and only add and remove the ends."""),
    ("""Quase tudo que lê muito em Python é preguiçoso: arquivos abertos, resultados de banco, respostas de rede em pedaços. Escrever a sua parte como gerador permite encaixar no meio dessas correntes.""",
     """Almost everything that reads a lot in Python is lazy: open files, database results, network responses in chunks. Writing your part as a generator lets it fit in the middle of those chains."""),
    pontes=[("/beaver-flow/", ("Correntes de dados com agenda e repetição: Beaver.flow", "Data pipelines with scheduling and retries: Beaver.flow"))],
    fontes=[("https://docs.python.org/3.12/howto/functional.html#generators", "docs.python.org · Generators"), ("https://docs.python.org/3.12/library/itertools.html", "docs.python.org · itertools")])
