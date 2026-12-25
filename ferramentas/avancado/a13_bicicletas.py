from .base import C, N, T, escolha, missao, programa

VIAGENS = """bici,origem,destino,saida,chegada
12,Praça,Estação,2026-03-02T07:05,2026-03-02T07:19
31,Praça,Mercado,2026-03-02T07:40,2026-03-02T07:52
12,Estação,Praça,2026-03-02T08:10,2026-03-02T08:31
44,Mercado,Estação,2026-03-02T08:15,2026-03-02T08:27
31,Mercado,Praça,2026-03-02T23:50,2026-03-03T00:08
"""

missao(
    "a13", "bicicletario", 9, 45,
    ("Dados sem instalar nada", "Data without installing anything"),
    ("Counter, defaultdict, datetime e statistics", "Counter, defaultdict, datetime and statistics"),
    ("""As bicicletas compartilhadas de uma cidade somem da Praça todo dia às 8 h. A prefeitura tem um arquivo com cada viagem e um servidor antigo, onde não se pode instalar o pandas. A biblioteca que já vem com o Python responde: de onde saem, para onde vão, quanto demoram e a que horas o ponto fica vazio.""",
     """A city's shared bikes vanish from Praça (the square) every day at 8 am. City hall has a file with every trip and an old server where pandas cannot be installed. The library that already comes with Python answers it: where they leave from, where they go, how long they take and at what time the dock runs empty."""),
    [
        T("""Você já contou coisas com um dicionário e `if chave in d`. O módulo `collections` faz isso em uma palavra. `Counter` conta; `defaultdict(list)` cria a lista vazia sozinho na primeira vez que a chave aparece.""",
          """You have counted things with a dictionary and `if key in d`. The `collections` module does it in one word. `Counter` counts; `defaultdict(list)` creates the empty list by itself the first time a key shows up."""),
        C('''
            from collections import Counter, defaultdict

            origens = ["Praça", "Mercado", "Praça", "Estação", "Praça"]
            print(Counter(origens).most_common(1))

            minutos = defaultdict(list)
            for ponto, m in [("Praça", 14), ("Mercado", 12), ("Praça", 21)]:
                minutos[ponto].append(m)
            print(dict(minutos))
          ''', "[('Praça', 3)]\n{'Praça': [14, 21], 'Mercado': [12]}"),
        T("""Hora guardada como texto não se subtrai. `datetime.fromisoformat` transforma `2026-03-02T23:50` numa data de verdade, e a diferença entre duas é um `timedelta`. A virada da meia-noite, o fim do mês e o ano bissexto já vêm resolvidos.""",
          """A time stored as text cannot be subtracted. `datetime.fromisoformat` turns `2026-03-02T23:50` into a real date, and the difference between two of them is a `timedelta`. Midnight, the end of the month and leap years are already handled."""),
        C('''
            from datetime import datetime

            saida = datetime.fromisoformat("2026-03-02T23:50")
            chegada = datetime.fromisoformat("2026-03-03T00:08")
            demorou = chegada - saida
            print(demorou.total_seconds() / 60)
            print(saida.hour, saida.weekday())
          ''', "18.0\n23 0", ("`weekday()` conta a partir de zero, na segunda-feira. Cuidado com `.seconds`: ele ignora os dias inteiros; use `total_seconds()`.", "`weekday()` counts from zero, on Monday. Beware of `.seconds`: it ignores whole days; use `total_seconds()`.")),
        N("""`statistics.quantiles(dados, n=10)` corta os dados em 10 partes e devolve os 9 cortes: o último é o percentil 90. No Python 3.12, que roda aqui, ele exige pelo menos dois valores e levanta `StatisticsError` com um só; desde o 3.13, aceita um.""",
          """`statistics.quantiles(data, n=10)` cuts the data into 10 parts and returns the 9 cut points: the last one is the 90th percentile. In Python 3.12, which runs here, it needs at least two values and raises `StatisticsError` with only one; since 3.13, it accepts one."""),
    ],
    [
        programa("a13.1", ("Os pontos mais procurados", "The busiest docks"),
            ("""Escreva `ranking(viagens, n)`. `viagens` é uma lista de pares `(origem, destino)`. Cada viagem usa um lugar na origem **e** um no destino, então os dois contam. Devolva os `n` pontos mais usados como lista de `(ponto, vezes)`, do maior para o menor; no empate, em ordem alfabética.""",
             """Write `ranking(viagens, n)`. `viagens` (trips) is a list of `(origin, destination)` pairs. Each trip uses a slot at the origin **and** one at the destination, so both count. Return the `n` busiest docks as a list of `(dock, times)`, from largest to smallest; ties in alphabetical order."""),
            '''
            from collections import Counter

            def ranking(viagens, n):
                return Counter(viagens).most_common(n)

            print(ranking([("Praça", "Estação"), ("Mercado", "Praça")], 2))
            ''',
            '''
            from collections import Counter

            def ranking(viagens, n):
                conta = Counter()
                for origem, destino in viagens:
                    conta[origem] += 1
                    conta[destino] += 1
                return sorted(conta.items(), key=lambda par: (-par[1], par[0]))[:n]

            print(ranking([("Praça", "Estação"), ("Mercado", "Praça")], 2))
            ''',
            [(("Conta origem e destino", "Counts origin and destination"), '''
              P = Programa()
              P.caso("ranking", [[("Praça", "Estação"), ("Mercado", "Praça"), ("Praça", "Mercado")], 2], [("Praça", 3), ("Mercado", 2)],
                (lambda v: bool(v) and isinstance(v[0][0], tuple), "Você contou os pares inteiros. Some a origem e o destino, um de cada vez.", "You counted whole pairs. Add the origin and the destination, one at a time."), ([("Praça", 2), ("Mercado", 1)], "Só as origens foram contadas. A chegada também ocupa um lugar: some o destino.", "Only the origins were counted. The arrival also takes a slot: add the destination."))
              '''),
             (("Empate em ordem alfabética", "Ties in alphabetical order"), '''
              P = Programa()
              v = [("Zoo", "Ilha"), ("Bosque", "Zoo"), ("Bosque", "Ilha"), ("Ar", "Zoo")]
              P.caso("ranking", [v, 4], [("Zoo", 3), ("Bosque", 2), ("Ilha", 2), ("Ar", 1)], (lambda r: sorted(r) == sorted([("Zoo", 3), ("Bosque", 2), ("Ilha", 2), ("Ar", 1)]), "As contas estão certas, mas o empate não saiu em ordem alfabética. `most_common` deixa o empate na ordem em que os nomes apareceram.", "The counts are right, but the tie is not in alphabetical order. `most_common` leaves ties in the order the names appeared."))
              P.caso("ranking", [v, 2], [("Zoo", 3), ("Bosque", 2)], (lambda r: r and r[0] == ("Zoo", 3), "Corte os `n` primeiros só depois de ordenar tudo, senão o empate decide errado quem fica.", "Take the first `n` only after sorting everything, otherwise the tie decides wrongly who stays."))
              '''),
             (("Vazio, n grande e muitos dados", "Empty, large n and lots of data"), '''
              P = Programa()
              P.caso("ranking", [[], 3], [])
              P.caso("ranking", [[("A", "A")], 9], [("A", 2)])
              v = [(sorteio.choice("ABCDEFG"), sorteio.choice("ABCDEFG")) for _ in range(300)]
              c = {}
              for o, d in v:
                  c[o] = c.get(o, 0) + 1; c[d] = c.get(d, 0) + 1
              P.caso("ranking", [v, 5], sorted(c.items(), key=lambda p: (-p[1], p[0]))[:5])
              ''')],
            [("Percorra as viagens desempacotando `origem, destino` e some 1 em cada um dentro do `Counter`.", "Go through the trips unpacking `origem, destino` and add 1 to each inside the `Counter`."),
             ("Para dois critérios, ordene `conta.items()` com `key=lambda par: (-par[1], par[0])` e corte com `[:n]`.", "For two criteria, sort `conta.items()` with `key=lambda par: (-par[1], par[0])` and cut with `[:n]`.")],
            ("`Counter(viagens)` também funciona, mas responde outra pergunta: quais **trajetos** são mais comuns. Antes de contar, diga em voz alta o que é uma unidade.",
             "`Counter(viagens)` works too, but it answers another question: which **routes** are most common. Before counting, say out loud what one unit is."),
            outras=["from collections import Counter\nfrom itertools import chain\n\ndef ranking(viagens, n):\n    c = Counter(chain.from_iterable(viagens))\n    return sorted(sorted(c.items()), key=lambda p: p[1], reverse=True)[:n]\n"],
            erros=[("from collections import Counter\n\ndef ranking(viagens, n):\n    return Counter(viagens).most_common(n)\n", "pares inteiros"),
                   ("from collections import Counter\n\ndef ranking(viagens, n):\n    return Counter(p for v in viagens for p in v).most_common(n)\n", "ordem alfabética")]),
        programa("a13.2", ("Quanto tempo, a que horas", "How long, at what time"),
            ("""Escreva duas funções sobre horários em texto, como `2026-03-02T23:50`:\n\n- `minutos(saida, chegada)`: a duração em minutos, número inteiro;\n- `por_hora(saidas)`: uma lista de 24 números, com quantas saídas houve em cada hora do dia, de 0 a 23.""",
             """Write two functions about times stored as text, such as `2026-03-02T23:50`:\n\n- `minutos(saida, chegada)` ("minutes"; departure, arrival): the duration in minutes, a whole number;\n- `por_hora(saidas)` ("by hour"): a list of 24 numbers, with how many departures there were in each hour of the day, from 0 to 23."""),
            '''
            from datetime import datetime

            def minutos(saida, chegada):
                h1, m1 = saida[11:].split(":")
                h2, m2 = chegada[11:].split(":")
                return (int(h2) - int(h1)) * 60 + int(m2) - int(m1)

            def por_hora(saidas):
                ...

            print(minutos("2026-03-02T23:50", "2026-03-03T00:08"))
            ''',
            '''
            from datetime import datetime

            def minutos(saida, chegada):
                inicio = datetime.fromisoformat(saida)
                fim = datetime.fromisoformat(chegada)
                return int((fim - inicio).total_seconds() // 60)

            def por_hora(saidas):
                horas = [0] * 24
                for texto in saidas:
                    horas[datetime.fromisoformat(texto).hour] += 1
                return horas

            print(minutos("2026-03-02T23:50", "2026-03-03T00:08"))
            ''',
            [(("Duração no mesmo dia e na virada", "Duration within a day and past midnight"), '''
              P = Programa()
              P.caso("minutos", ["2026-03-02T07:05", "2026-03-02T07:19"], 14)
              P.caso("minutos", ["2026-03-02T23:50", "2026-03-03T00:08"], 18, (-1422, "Deu negativo: a conta com horas e minutos soltos não sabe que o dia virou. Subtraia datas inteiras.", "It came out negative: the calculation with loose hours and minutes does not know the day changed. Subtract whole dates."))
              v = P.chama("minutos", "2026-03-02T07:05", "2026-03-02T07:19")
              exige(isinstance(v, int), "A conta está certa, mas veio com casas decimais, e o pedido é um número inteiro. `//` ainda devolve `float` quando um dos lados é `float`: passe por `int(...)`.", "The calculation is right, but it came with decimals, and the request is a whole number. `//` still returns a `float` when one of the sides is a `float`: pass it through `int(...)`.", chamada="minutos('2026-03-02T07:05', '2026-03-02T07:19')", veio=v, esperado=14)
              '''),
             (("Mais de um dia e fim de mês", "More than a day and month end"), '''
              P = Programa()
              P.caso("minutos", ["2026-03-02T10:00", "2026-03-04T10:30"], 2910, (30, "Sumiram dois dias inteiros. `.seconds` só tem o pedaço do último dia; use `total_seconds()`.", "Two whole days disappeared. `.seconds` only holds the last day's part; use `total_seconds()`."))
              P.caso("minutos", ["2028-02-28T23:30", "2028-03-01T00:30"], 1500)
              P.caso("minutos", ["2026-12-31T23:59", "2027-01-01T00:00"], 1)
              '''),
             (("As 24 horas do dia", "The 24 hours of the day"), '''
              P = Programa()
              h = [sorteio.randrange(24) for _ in range(60)] + [0, 23]
              P.caso("por_hora", [[f"2026-03-{1 + i % 28:02d}T{x:02d}:15" for i, x in enumerate(h)]], [h.count(i) for i in range(24)], (lambda v: isinstance(v, dict), "O pedido é uma lista com 24 posições, inclusive as horas sem nenhuma saída.", "The request is a list with 24 positions, including the hours with no departures."), (lambda v: isinstance(v, list) and len(v) != 24, "A lista não tem 24 posições. As horas sem saída aparecem com 0.", "The list does not have 24 positions. Hours without departures show as 0."))
              P.caso("por_hora", [[]], [0] * 24)
              ''')],
            [("`datetime.fromisoformat(texto)` lê o formato inteiro, com a data.", "`datetime.fromisoformat(text)` reads the whole format, date included."),
             ("`int((fim - inicio).total_seconds() // 60)` dá os minutos inteiros. Para as horas, comece com `[0] * 24` e use `.hour` como posição.", "`int((fim - inicio).total_seconds() // 60)` gives the whole minutes. For the hours, start with `[0] * 24` and use `.hour` as the position.")],
            ("Hora vazia também é dado: um gráfico que pula as 3 da manhã engana. Por isso a lista já nasce com 24 zeros.",
             "An empty hour is data too: a chart that skips 3 am misleads. That is why the list is born with 24 zeros."),
            outras=["from datetime import datetime as dt, timedelta\nfrom collections import Counter\n\ndef minutos(saida, chegada):\n    return (dt.fromisoformat(chegada) - dt.fromisoformat(saida)) // timedelta(minutes=1)\n\ndef por_hora(saidas):\n    c = Counter(int(s[11:13]) for s in saidas)\n    return [c[h] for h in range(24)]\n"],
            erros=[("from datetime import datetime\n\ndef minutos(a, b):\n    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).seconds // 60\n\ndef por_hora(s):\n    return []\n", "Sumiram dois dias"),
                   ("def minutos(saida, chegada):\n    h1, m1 = saida[11:].split(\":\")\n    h2, m2 = chegada[11:].split(\":\")\n    return (int(h2) - int(h1)) * 60 + int(m2) - int(m1)\n\ndef por_hora(s):\n    return []\n", "Deu negativo"),
                   ("from datetime import datetime\n\ndef minutos(a, b):\n    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() // 60\n\ndef por_hora(s):\n    return []\n", "o pedido é um número inteiro"),
                   ("from datetime import datetime\nfrom collections import Counter\n\ndef minutos(a, b):\n    return int((datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() // 60)\n\ndef por_hora(s):\n    return dict(Counter(datetime.fromisoformat(x).hour for x in s))\n", "lista com 24 posições")]),
        escolha("a13.3", ("Que horas são, e onde?", "What time is it, and where?"),
            ("""O aplicativo vai funcionar também em Manaus, uma hora atrás de Brasília. O painel precisa ordenar as viagens das duas cidades e saber quais aconteceram ao mesmo tempo. Como guardar o horário de cada saída?""",
             """The app will also work in Manaus, one hour behind Brasília. The panel needs to sort the trips of both cities and know which ones happened at the same time. How should each departure time be stored?"""),
            [("Com o fuso junto, em UTC, `datetime.now(timezone.utc)`, e converter para a hora local só ao mostrar", "With its time zone, in UTC, `datetime.now(timezone.utc)`, and convert to local time only when showing it", "", ""),
             ("Com `datetime.now()`, que já traz a hora certa do computador ou do celular em que o programa roda", "With `datetime.now()`, which already brings the right time of the computer or phone the program runs on",
              "Essa hora vem sem fuso: 8:00 de Manaus e 8:00 de Brasília ficam iguais, embora haja uma hora entre elas.", "That time comes without a zone: 8:00 in Manaus and 8:00 in Brasília look equal, although there is an hour between them."),
             ("Como texto no formato `08:15 02/03/2026`, que todo mundo lê sem precisar converter para nada", "As text in the format `08:15 02/03/2026`, which everyone can read without converting anything",
              "Texto com a hora na frente nem ordena direito: `09:00` de janeiro viria depois de `08:00` de dezembro.", "Text with the time first does not even sort properly: `09:00` in January would come after `08:00` in December."),
             ("Com a hora de Brasília para as duas cidades, somando `timedelta(hours=1)` às viagens de Manaus", "With Brasília time for both cities, adding `timedelta(hours=1)` to the Manaus trips",
              "Funciona até a próxima cidade ou a próxima mudança de horário de verão. A conta de fuso é do `zoneinfo`, e não sua.", "It works until the next city or the next daylight-saving change. Time zone arithmetic belongs to `zoneinfo`, not to you.")],
            0, ("""Um `datetime` sem fuso se chama ingênuo (*naive*), e o Python se recusa a comparar um deles com outro que tem fuso: `TypeError: can't compare offset-naive and offset-aware datetimes`. Para mostrar a hora local, `.astimezone(ZoneInfo("America/Manaus"))`, do módulo `zoneinfo`.""",
                """A `datetime` without a zone is called *naive*, and Python refuses to compare one of those with another that has a zone: `TypeError: can't compare offset-naive and offset-aware datetimes`. To show local time, `.astimezone(ZoneInfo("America/Manaus"))`, from the `zoneinfo` module.""")),
        programa("a13.4", ("A viagem típica de cada ponto", "The typical trip from each dock"),
            ("""Escreva `resumo(viagens)`. Cada viagem é `(origem, minutos)`. Viagens com menos de 2 minutos são devoluções por defeito e ficam fora. Devolva um dicionário `{origem: {"viagens": n, "mediana": m, "p90": p}}`:\n\n- `mediana` com `statistics.median`;\n- `p90` com `statistics.quantiles(valores, n=10, method="inclusive")`, o último corte; com uma viagem só, o próprio valor.\n\nPonto em que todas as viagens foram descartadas não aparece.""",
             """Write `resumo(viagens)` ("summary"). Each trip is `(origin, minutes)`. Trips under 2 minutes are bikes returned because of a fault and are left out. Return a dictionary `{origin: {"viagens": n, "mediana": m, "p90": p}}` (trips, median, 90th percentile):\n\n- `mediana` with `statistics.median`;\n- `p90` with `statistics.quantiles(values, n=10, method="inclusive")`, the last cut point; with a single trip, the value itself.\n\nA dock whose trips were all discarded does not appear."""),
            '''
            import statistics
            from collections import defaultdict

            def resumo(viagens):
                ...

            print(resumo([("Praça", 10), ("Praça", 14), ("Praça", 90), ("Praça", 1), ("Cais", 8)]))
            ''',
            '''
            import statistics
            from collections import defaultdict

            def p90(valores):
                if len(valores) == 1:
                    return valores[0]
                return statistics.quantiles(valores, n=10, method="inclusive")[-1]

            def resumo(viagens):
                por_ponto = defaultdict(list)
                for origem, minutos in viagens:
                    if minutos >= 2:
                        por_ponto[origem].append(minutos)
                return {
                    origem: {"viagens": len(v), "mediana": statistics.median(v), "p90": p90(v)}
                    for origem, v in por_ponto.items()
                }

            print(resumo([("Praça", 10), ("Praça", 14), ("Praça", 90), ("Praça", 1), ("Cais", 8)]))
            ''',
            [(("Mediana, p90 e contagem", "Median, p90 and count"), '''
              import statistics as st
              P = Programa()
              for _ in range(3):
                  v = [sorteio.randrange(3, 60) for _ in range(sorteio.randrange(5, 30))]
                  P.caso("resumo", [[("Praça", x) for x in v]], {"Praça": {"viagens": len(v), "mediana": st.median(v), "p90": st.quantiles(v, n=10, method="inclusive")[-1]}},
                    (lambda r: isinstance(r, dict) and "Praça" in r and abs(r["Praça"].get("p90", 0) - st.quantiles(v, n=10)[-1]) < 1e-9, "O p90 saiu sem `method=\\"inclusive\\"`. O padrão supõe que os dados são uma amostra e pode dar um valor maior que o maior da lista.", "The p90 came out without `method=\\"inclusive\\"`. The default assumes the data is a sample and may give a value larger than the largest in the list."))
              '''),
             (("Descarta as devoluções", "Discards the returns"), '''
              P = Programa()
              P.caso("resumo", [[("A", 1), ("A", 0), ("B", 2), ("B", 1), ("B", 4)]], {"B": {"viagens": 2, "mediana": 3.0, "p90": 3.8}},
                (lambda r: isinstance(r, dict) and "A" in r, "O ponto A só teve devoluções e não deveria aparecer.", "Dock A only had returns and should not appear."),
                (lambda r: isinstance(r, dict) and r.get("B", {}).get("viagens") == 1, "Uma viagem de exatamente 2 minutos conta: só ficam fora as de **menos** de 2.", "A trip of exactly 2 minutes counts: only those **under** 2 are left out."))
              '''),
             (("Uma viagem só, e nenhuma", "A single trip, and none"), 'P = Programa()\nP.caso("resumo", [[("Cais", 8)]], {"Cais": {"viagens": 1, "mediana": 8, "p90": 8}})\nP.caso("resumo", [[]], {})')],
            [("Primeiro separe: `por_ponto = defaultdict(list)` e, para cada viagem de 2 minutos ou mais, `por_ponto[origem].append(minutos)`.", "Group first: `por_ponto = defaultdict(list)` and, for each trip of 2 minutes or more, `por_ponto[origem].append(minutos)`."),
             ("Depois monte o dicionário com uma compreensão sobre `por_ponto.items()`. O p90 merece uma função própria, por causa do caso com um valor.", "Then build the dictionary with a comprehension over `por_ponto.items()`. The p90 deserves its own function, because of the single-value case.")],
            ("O exemplo tem uma viagem de 90 minutos entre 10 e 14. A média iria para 38, um tempo que ninguém fez; a mediana fica em 14. E o p90 responde o que o planejamento pergunta: quanto demora quase todo mundo, no máximo.",
             "The example has a 90-minute trip among 10 and 14. The mean would go to 38, a time nobody took; the median stays at 14. And the p90 answers what planning asks: how long does almost everyone take, at most."),
            outras=["import statistics as st\n\ndef resumo(viagens):\n    boas = [(o, m) for o, m in viagens if m >= 2]\n    saida = {}\n    for ponto in {o for o, _ in boas}:\n        v = sorted(m for o, m in boas if o == ponto)\n        p = v[0] if len(v) == 1 else st.quantiles(v, n=10, method=\"inclusive\")[8]\n        saida[ponto] = dict(viagens=len(v), mediana=st.median(v), p90=p)\n    return saida\n"],
            erros=[("import statistics\nfrom collections import defaultdict\n\ndef resumo(viagens):\n    d = defaultdict(list)\n    for o, m in viagens:\n        if m >= 2:\n            d[o].append(m)\n    return {o: {\"viagens\": len(v), \"mediana\": statistics.median(v), \"p90\": statistics.quantiles(v, n=10, method=\"inclusive\")[-1]} for o, v in d.items()}\n", "StatisticsError"),
                   ("import statistics\nfrom collections import defaultdict\n\ndef resumo(viagens):\n    d = defaultdict(list)\n    for o, m in viagens:\n        if m > 2:\n            d[o].append(m)\n    return {o: {\"viagens\": len(v), \"mediana\": statistics.median(v), \"p90\": v[0] if len(v) == 1 else statistics.quantiles(v, n=10, method=\"inclusive\")[-1]} for o, v in d.items()}\n", "exatamente 2 minutos"),
                   ("import statistics\nfrom collections import defaultdict\n\ndef resumo(viagens):\n    d = defaultdict(list)\n    for o, m in viagens:\n        if m >= 2:\n            d[o].append(m)\n    return {o: {\"viagens\": len(v), \"mediana\": statistics.median(v), \"p90\": v[0] if len(v) == 1 else statistics.quantiles(v, n=10)[-1]} for o, v in d.items()}\n", "method=\"inclusive\"")]),
        programa("a13.5", ("A que horas a Praça fica vazia?", "At what time does the square run empty?"),
            ("""Escreva o programa inteiro. `viagens.csv` tem as viagens (`bici,origem,destino,saida,chegada`), fora de ordem. `pontos.json` diz quantas bicicletas havia em cada ponto no começo: `{"Praça": 2, "Cais": 5}`. Cada saída tira uma do ponto de origem no horário `saida`; cada chegada põe uma no destino no horário `chegada`. No mesmo minuto, **chegadas vêm antes de saídas**. Ponto fora do JSON começa com 0.\n\nMostre uma linha por ponto, em ordem alfabética, com o que sobrou no fim e o primeiro momento em que ficou com 0 ou menos **depois de um movimento**:\n\n`Cais: 4 no fim, nunca vazio`\n`Praça: 1 no fim, vazio em 02/03 07:40`""",
             """Write the whole program. `viagens.csv` has the trips (`bici,origem,destino,saida,chegada`: bike, origin, destination, departure, arrival), out of order. `pontos.json` says how many bikes each dock had at the start: `{"Praça": 2, "Cais": 5}`. Each departure takes one from the origin at time `saida`; each arrival puts one at the destination at time `chegada`. In the same minute, **arrivals come before departures**. A dock missing from the JSON starts at 0.\n\nPrint one line per dock, in alphabetical order, with what was left at the end and the first moment it reached 0 or less **after a movement**:\n\n`Cais: 4 no fim, nunca vazio` (4 at the end, never empty)\n`Praça: 1 no fim, vazio em 02/03 07:40` (empty at day/month hour:minute)"""),
            '''
            import csv
            import json

            # Transforme cada viagem em dois eventos: uma saída e uma chegada.
            ''',
            '''
            import csv
            import json
            from datetime import datetime

            CHEGADA, SAIDA = 0, 1  # no empate de horário, a chegada vem primeiro

            def eventos(linhas):
                for v in linhas:
                    yield datetime.fromisoformat(v["saida"]), SAIDA, v["origem"]
                    yield datetime.fromisoformat(v["chegada"]), CHEGADA, v["destino"]

            def simular(estoque, movimentos):
                vazio = {}
                for quando, tipo, ponto in sorted(movimentos):
                    estoque[ponto] = estoque.get(ponto, 0) + (1 if tipo == CHEGADA else -1)
                    if estoque[ponto] <= 0:
                        vazio.setdefault(ponto, quando)
                return vazio

            def main():
                with open("pontos.json", encoding="utf-8") as f:
                    estoque = json.load(f)
                with open("viagens.csv", encoding="utf-8", newline="") as f:
                    vazio = simular(estoque, eventos(csv.DictReader(f)))
                for ponto in sorted(estoque):
                    quando = "nunca vazio"
                    if ponto in vazio:
                        quando = f"vazio em {vazio[ponto]:%d/%m %H:%M}"
                    print(f"{ponto}: {estoque[ponto]} no fim, {quando}")

            if __name__ == "__main__":
                main()
            ''',
            [(("O dia do exemplo", "The example day"), '''
              r = roda({"Praça": 2, "Mercado": 1, "Estação": 0}, [("Praça", "Estação", "07:05", "07:19"), ("Praça", "Mercado", "07:40", "07:52"), ("Estação", "Praça", "08:10", "08:31")])
              mostra(r, ["Estação: 0 no fim, vazio em 02/03 08:10", "Mercado: 2 no fim, nunca vazio", "Praça: 1 no fim, vazio em 02/03 07:40"],
                (lambda v: any("Estação: 0 no fim, nunca" in l or "Estação: 0 no fim, vazio em 02/03 07" in l for l in v), "Estação começa em 0, recebe uma às 07:19 e a perde às 08:10. O primeiro vazio **depois de um movimento** é 08:10.", "Estação starts at 0, gets one at 07:19 and loses it at 08:10. The first empty moment **after a movement** is 08:10."))
              '''),
             (("O arquivo vem fora de ordem", "The file comes out of order"), '''
              v = [("A", "B", "10:00", "10:20"), ("A", "B", "08:00", "09:00"), ("B", "A", "09:30", "09:50")]
              r = roda({"A": 1, "B": 0}, v)
              mostra(r, ["A: 0 no fim, vazio em 02/03 08:00", "B: 1 no fim, vazio em 02/03 09:30"], (lambda l: True, "A primeira linha do arquivo não é a primeira viagem do dia, e as chegadas se misturam com as saídas. Junte todos os eventos numa lista e ordene pelo horário.", "The first line of the file is not the first trip of the day, and arrivals mix with departures. Gather all the events in a list and sort by time."))
              '''),
             (("No mesmo minuto, chegada antes de saída", "In the same minute, arrival before departure"), '''
              r = roda({"A": 5, "B": 1}, [("B", "A", "09:00", "09:30"), ("A", "B", "08:40", "09:00")])
              mostra(r, ["A: 5 no fim, nunca vazio", "B: 1 no fim, nunca vazio"], (lambda l: True, "Às 09:00 chega uma em B e sai outra. Com a chegada primeiro, B nunca fica vazio: no empate de horário, ela precisa vir antes.", "At 09:00 one arrives at B and another leaves. With the arrival first, B never runs empty: on a time tie, it must come before."))
              '''),
             (("Ponto novo, meia-noite e nenhum movimento", "New dock, midnight and no movement"), '''
              r = roda({"Z": 3}, [("Z", "Novo", "23:50", "2026-03-03T00:08"), ("Novo", "Z", "2026-03-03T00:10", "2026-03-03T00:20")])
              mostra(r, ["Novo: 0 no fim, vazio em 03/03 00:10", "Z: 3 no fim, nunca vazio"])
              mostra(roda({"B": 0, "A": 4}, []), ["A: 4 no fim, nunca vazio", "B: 0 no fim, nunca vazio"])
              '''),
             (("Um mês inteiro sorteado", "A whole random month"), '''
              from datetime import datetime, timedelta
              t0, nomes = datetime(2026, 3, 1), ["Cais", "Praça", "Zoo", "Mercado"]
              v, est = [], {n: sorteio.randrange(3, 9) for n in nomes[:3]}
              for _ in range(150):
                  a = t0 + timedelta(minutes=sorteio.randrange(40000)); b = a + timedelta(minutes=sorteio.randrange(3, 50))
                  v.append((sorteio.choice(nomes), sorteio.choice(nomes), a.isoformat(timespec="minutes"), b.isoformat(timespec="minutes")))
              e, vaz = dict(est), {}
              for q, t, p in sorted([(a, 1, o) for o, d, a, b in v] + [(b, 0, d) for o, d, a, b in v]):
                  e[p] = e.get(p, 0) + (-1 if t else 1)
                  if e[p] <= 0: vaz.setdefault(p, datetime.fromisoformat(q).strftime("%d/%m %H:%M"))
              mostra(roda(est, v), [f"{p}: {e[p]} no fim, " + (f"vazio em {vaz[p]}" if p in vaz else "nunca vazio") for p in sorted(e)])
              ''')],
            [("Não simule viagem por viagem: transforme cada uma em **dois eventos**, `(horário, tipo, ponto)`, junte tudo e ordene.", "Do not simulate trip by trip: turn each one into **two events**, `(time, type, dock)`, gather them all and sort."),
             ("Se a chegada for o número 0 e a saída o 1, a própria ordenação de tuplas resolve o empate de horário.", "If arrival is the number 0 and departure is 1, tuple sorting itself settles the time tie."),
             ("Guarde o primeiro vazio com `vazio.setdefault(ponto, quando)`, que não troca o valor já guardado. Para mostrar: `f\"{quando:%d/%m %H:%M}\"`.", "Keep the first empty moment with `vazio.setdefault(ponto, quando)`, which does not replace a stored value. To show it: `f\"{quando:%d/%m %H:%M}\"`.")],
            ("Transformar registros em eventos ordenados serve para fila de banco, estoque, servidor e estacionamento. E um saldo negativo no fim é uma descoberta: alguma viagem não foi registrada, ou a contagem inicial estava errada.",
             "Turning records into sorted events works for bank queues, stock, servers and car parks. And a negative balance at the end is a discovery: some trip was not recorded, or the initial count was wrong."),
            sozinho=True, dados={"viagens.csv": VIAGENS, "pontos.json": '{"Praça": 2, "Mercado": 1, "Estação": 0}\n'}, preparo='''
def roda(pontos, viagens):
    h = lambda t: t if "T" in t else "2026-03-02T" + t
    csv_ = "bici,origem,destino,saida,chegada\\n" + "".join(f"{i},{o},{d},{h(a)},{b if 'T' in b else h(b)}\\n" for i, (o, d, a, b) in enumerate(viagens))
    return programa(dados={"viagens.csv": csv_, "pontos.json": json.dumps(pontos, ensure_ascii=False)})
''',
            outras=['''
            import csv, json
            from datetime import datetime

            saldo = json.load(open("pontos.json", encoding="utf-8"))
            quando = {}
            movs = []
            for v in csv.DictReader(open("viagens.csv", encoding="utf-8")):
                movs.append((v["saida"], -1, v["origem"]))
                movs.append((v["chegada"], 1, v["destino"]))
            movs.sort(key=lambda m: (m[0], -m[1]))
            for hora, passo, p in movs:
                saldo[p] = saldo.get(p, 0) + passo
                if saldo[p] <= 0 and p not in quando:
                    quando[p] = datetime.fromisoformat(hora).strftime("vazio em %d/%m %H:%M")
            for p in sorted(saldo):
                print(f"{p}: {saldo[p]} no fim, {quando.get(p, 'nunca vazio')}")
            '''],
            erros=[('''
            import csv, json
            from datetime import datetime

            saldo = json.load(open("pontos.json", encoding="utf-8"))
            quando = {}
            movs = []
            for v in csv.DictReader(open("viagens.csv", encoding="utf-8")):
                movs.append((v["saida"], -1, v["origem"]))
                movs.append((v["chegada"], 1, v["destino"]))
            for hora, passo, p in sorted(movs):
                saldo[p] = saldo.get(p, 0) + passo
                if saldo[p] <= 0 and p not in quando:
                    quando[p] = datetime.fromisoformat(hora).strftime("vazio em %d/%m %H:%M")
            for p in sorted(saldo):
                print(f"{p}: {saldo[p]} no fim, {quando.get(p, 'nunca vazio')}")
            ''', "chega uma em B e sai outra"),
                   ('''
            import csv, json
            from datetime import datetime

            saldo = json.load(open("pontos.json", encoding="utf-8"))
            quando = {}
            for v in csv.DictReader(open("viagens.csv", encoding="utf-8")):
                for p, passo, hora in ((v["origem"], -1, v["saida"]), (v["destino"], 1, v["chegada"])):
                    saldo[p] = saldo.get(p, 0) + passo
                    if saldo[p] <= 0 and p not in quando:
                        quando[p] = datetime.fromisoformat(hora).strftime("vazio em %d/%m %H:%M")
            for p in sorted(saldo):
                print(f"{p}: {saldo[p]} no fim, {quando.get(p, 'nunca vazio')}")
            ''', "ordene pelo horário")]),
    ],
    ("""Tudo aqui passa linha por linha pelo Python. Até algumas centenas de milhares de viagens, sobra rapidez. Com milhões, ou com muitas colunas para cruzar, o pandas, da próxima missão, é a ferramenta certa.""",
     """Everything here goes line by line through Python. Up to a few hundred thousand trips, it is plenty fast. With millions, or with many columns to cross, pandas, in the next mission, is the right tool."""),
    ("""Scripts assim rodam em servidores onde ninguém pode instalar nada, em rotinas noturnas e em ferramentas internas. Um programa sem dependências continua funcionando daqui a cinco anos.""",
     """Scripts like these run on servers where nobody may install anything, in nightly jobs and in internal tools. A program without dependencies still works five years from now."""),
    pontes=[("/finch-stat/", ("Mediana, percentil e o que eles escondem: Finch.stat", "Median, percentiles and what they hide: Finch.stat"))],
    fontes=[("https://docs.python.org/3.12/library/collections.html", "docs.python.org · collections"), ("https://docs.python.org/3.12/library/datetime.html", "docs.python.org · datetime"), ("https://docs.python.org/3.12/library/statistics.html", "docs.python.org · statistics")])
