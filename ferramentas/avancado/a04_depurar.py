from .base import C, N, T, escolha, missao, programa

missao(
    "a04", "raizes", 8, 40,
    ("Ler o erro e caçar o defeito", "Read the error, hunt the bug"),
    ("traceback, print com método e conserto de código alheio", "tracebacks, methodical prints and fixing someone else's code"),
    ("""Sexta, 17h40. O relatório de consumo de água do condomínio parou, quem escreveu o programa saiu da empresa e o síndico quer os números hoje. Você nunca viu esse código. Quem conserta rápido não é quem sabe mais Python: é quem lê o erro inteiro antes de mexer.""",
     """Friday, 5:40 pm. The water report of an apartment block has stopped, whoever wrote the program has left the company and the manager wants the numbers today. You have never seen this code. The person who fixes things fast is not the one who knows most Python: it is the one who reads the whole error before touching anything."""),
    [
        T("""O **traceback** é o caminho até o erro. Leia de baixo para cima: a última linha diz **o quê** (tipo e mensagem); as de cima dizem **onde**, da chamada mais recente para a mais antiga. O defeito pode não estar na linha que quebrou, e sim em quem mandou o valor errado para ela.""",
          """The **traceback** is the path to the error. Read it from the bottom up: the last line says **what** (type and message); the ones above say **where**, from the most recent call to the oldest. The defect may not be on the line that broke, but in whoever sent it the wrong value."""),
        C('''
            def media(valores):
                return sum(valores) / len(valores)

            def relatorio(leituras):
                return f"média: {media(leituras)}"

            print(relatorio([]))
          ''', "ZeroDivisionError: division by zero", ("Quebrou dentro de `media`, mas a causa é a lista vazia que `relatorio` recebeu. O traceback mostra as duas funções.", "It broke inside `media`, but the cause is the empty list that `relatorio` received. The traceback shows both functions.")),
        T("""Quando não há erro e o resultado está errado, use o método:\n\n- **reproduza** com o menor caso que ainda falha;\n- **divida ao meio**: imprima um valor no meio do caminho. Está certo ali? O defeito está depois. Errado? Está antes;\n- **mude uma coisa por vez** e rode de novo;\n- **guarde o caso** como teste, para o defeito não voltar.""",
          """When there is no error and the result is wrong, use the method:\n\n- **reproduce** it with the smallest case that still fails;\n- **split in half**: print a value midway. Is it right there? The bug is after. Wrong? It is before;\n- **change one thing at a time** and run again;\n- **keep the case** as a test, so the bug does not return."""),
        C('''
            consumo = ["12", "7"]
            print(f"{consumo=}")
            total = consumo[0] + consumo[1]
            print(f"{total=} {type(total)=}")
          ''', """
            consumo=['12', '7']
            total='127' type(total)=<class 'str'>
          """, ("O `=` dentro da f-string mostra o nome e o valor. As aspas entregam o defeito: são textos.", "The `=` inside the f-string shows the name and the value. The quotes give the bug away: these are texts.")),
        N("""No seu computador, `breakpoint()` numa linha pausa o programa ali e abre o depurador `pdb`: `n` anda uma linha, `p nome` mostra uma variável, `c` continua. Editores como o VS Code têm o mesmo com o mouse. Aqui no navegador não há terminal para isso, então usamos `print`.""",
          """On your computer, `breakpoint()` on a line pauses the program there and opens the `pdb` debugger: `n` moves one line, `p name` shows a variable, `c` continues. Editors such as VS Code offer the same with the mouse. In the browser there is no terminal for it, so we use `print`."""),
    ],
    [
        escolha("a04.1", ("De quem é a culpa?", "Whose fault is it?"),
            ("""Este foi o erro que apareceu na sexta. Qual linha você olharia **primeiro** para consertar a causa?""",
             """This is the error that showed up on Friday. Which line would you look at **first** to fix the cause?"""),
            [("A linha 8: é ela que lê o hidrômetro e entrega a leitura como texto para a conta", "Line 8: it is the one that reads the meter and hands the reading as text to the sum", "", ""),
             ("A linha 2: é a última do traceback, e o erro está sempre na linha que quebrou", "Line 2: it is the last one in the traceback, and the bug is always on the line that broke",
              "A linha 2 só recebeu dois tipos que não combinam. Trocar a conta ali esconderia o problema: o texto continuaria chegando.", "Line 2 merely received two types that do not match. Changing the sum there would hide the problem: the text would keep coming in."),
             ("A linha 9: é a primeira do traceback, e o Python lista os defeitos em ordem de gravidade", "Line 9: it is the first in the traceback, and Python lists the bugs in order of severity",
              "A ordem não é de gravidade: é de chamadas. A linha 9 é só onde a história começou.", "The order is not severity: it is calls. Line 9 is just where the story began."),
             ("Nenhuma: `TypeError` é defeito da instalação do Python, e o certo é instalar de novo", "None: `TypeError` is a flaw in the Python installation, and the fix is to reinstall it",
              "`TypeError` fala do seu código: uma operação recebeu um tipo que ela não aceita.", "`TypeError` is about your code: an operation received a type it does not accept.")],
            0, ("""A mensagem diz que um dos lados da conta era `str`. O `151` está escrito no código como número, então o texto só pode ser `leitura`. Suba um nível e pergunte de onde ela veio: da linha 8, que lê com `input()` e esquece o `int()`.""",
                """The message says one side of the sum was a `str`. The `151` is written in the code as a number, so the text can only be `leitura`. Go up one level and ask where it came from: line 8, which reads with `input()` and forgets `int()`."""),
            codigo='''
            1  def consumo(anterior, atual):
            2      return atual - anterior
            ...
            8  leitura = input("Leitura do mês: ")
            9  print("m³:", consumo(151, leitura))

            Traceback (most recent call last):
              File "agua.py", line 9, in <module>
                print("m³:", consumo(151, leitura))
                             ^^^^^^^^^^^^^^^^^^^^^
              File "agua.py", line 2, in consumo
                return atual - anterior
                       ~~~~~~^~~~~~~~~~
            TypeError: unsupported operand type(s) for -: 'str' and 'int'
            '''),
        programa("a04.2", ("O relatório que parou", "The report that stopped"),
            ("""Rode o programa e leia o traceback. Ele lê três linhas (`apartamento anterior atual`) e mostra o consumo de cada uma. Conserte até rodar com qualquer entrada válida. A saída certa para `101 151 163` é `101: 12 m³`, e a última linha traz a soma no mesmo formato, como `Total: 40 m³`.""",
             """Run the program and read the traceback. It reads three lines (`apartment previous current`) and shows the use of each. Fix it until it runs with any valid input. The right output for `101 151 163` is `101: 12 m³`, and the last line has the sum in the same format, such as `Total: 40 m³`."""),
            '''
            def consumo(anterior, atual):
                return atual - anterior

            total = 0
            for i in range(1, 4):
                apto, anterior, atual = input().split()
                gasto = consumo(anterior, atual)
                print(f"{apto}: {gasto} m³")
                totl = total + gasto

            print("Total: " + total)
            ''',
            '''
            def consumo(anterior, atual):
                return atual - anterior

            total = 0
            for i in range(1, 4):
                apto, anterior, atual = input().split()
                gasto = consumo(int(anterior), int(atual))
                print(f"{apto}: {gasto} m³")
                total = total + gasto

            print(f"Total: {total} m³")
            ''',
            [(("A entrada do síndico", "The manager's input"), '''
              r = programa(entrada=["101 151 163", "102 80 87", "201 9 30"])
              mostra(r, ["101: 12 m³", "102: 7 m³", "201: 21 m³", "Total: 40 m³"], (["101: 12 m³", "102: 7 m³", "201: 21 m³", "Total: 0 m³"], "O total saiu 0 sem erro nenhum. Compare letra por letra o nome da variável que soma com o que é mostrado.", "The total came out as 0 with no error. Compare, letter by letter, the name of the variable that adds with the one that is printed."),
                     (lambda v: v[-1:] == ["Total: 40"] or v[-1:] == ["Total: 0"], "Falta o ` m³` no total, igual às outras linhas.", "The total is missing ` m³`, like the other lines."), dados="101 151 163 ⏎ 102 80 87 ⏎ 201 9 30")
              '''),
             (("Outras leituras", "Other readings"), '''
              for _ in range(5):
                  ls = [(100 + i, a := sorteio.randrange(900), a + sorteio.randrange(60)) for i in range(3)]
                  mostra(programa(entrada=[" ".join(map(str, l)) for l in ls]), [f"{p}: {b - a} m³" for p, a, b in ls] + [f"Total: {sum(b - a for _, a, b in ls)} m³"])
              ''')],
            [("São três defeitos, e o Python só mostra um por vez. Conserte o primeiro, rode de novo, leia o próximo.", "There are three bugs, and Python shows only one at a time. Fix the first, run again, read the next."),
             ("`split()` sempre devolve textos. Quem precisa de número tem de converter com `int()`.", "`split()` always returns texts. Whoever needs a number has to convert with `int()`."),
             ("O terceiro não dá erro: `totl` é uma variável nova, criada por engano a cada volta.", "The third gives no error: `totl` is a new variable, created by mistake at each round.")],
            ("O pior dos três foi o nome trocado: atribuir a um nome errado não é erro para o Python. Ferramentas como o `ruff` avisam de variável criada e nunca usada; você vai conhecê-las na missão do projeto.",
             "The worst of the three was the misspelled name: assigning to a wrong name is not an error for Python. Tools such as `ruff` warn about a variable that is created and never used; you will meet them in the project mission."),
            entrada=["101 151 163", "102 80 87", "201 9 30"],
            outras=['''
            total = 0
            for _ in range(3):
                apto, a, b = input().split()
                total += int(b) - int(a)
                print(f"{apto}: {int(b) - int(a)} m³")
            print("Total:", total, "m³")
            '''],
            erros=[('''
            total = 0
            for i in range(3):
                apto, a, b = input().split()
                gasto = int(b) - int(a)
                print(f"{apto}: {gasto} m³")
                totl = total + gasto
            print(f"Total: {total} m³")
            ''', "letra por letra"), ('''
            total = 0
            for i in range(3):
                apto, a, b = input().split()
                gasto = int(b) - int(a)
                print(f"{apto}: {gasto} m³")
                total = total + gasto
            print("Total: " + total)
            ''', "TypeError")]),
        programa("a04.3", ("A lista que lembra demais", "The list that remembers too much"),
            ("""Este código não dá erro, e mesmo assim a segunda família recebe as reclamações da primeira. Rode e veja. Conserte `registrar`: chamada sem lista, ela começa uma **nova**; chamada com uma lista, ela devolve uma lista maior **sem** mudar a de quem chamou.""",
             """This code gives no error, and still the second family gets the first one's complaints. Run it and see. Fix `registrar` ("record"): called without a list, it starts a **new** one; called with a list, it returns a longer list **without** changing the caller's."""),
            '''
            def registrar(reclamacao, historico=[]):
                historico.append(reclamacao)
                return historico

            silva = registrar("vazamento")
            souza = registrar("conta alta")
            print("Silva:", silva)
            print("Souza:", souza)
            ''',
            '''
            def registrar(reclamacao, historico=None):
                if historico is None:
                    historico = []
                return historico + [reclamacao]

            silva = registrar("vazamento")
            souza = registrar("conta alta")
            print("Silva:", silva)
            print("Souza:", souza)
            ''',
            [(("Cada família com a sua lista", "Each family with its own list"), '''
              P = Programa()
              P.caso("registrar", ["a"], ["a"], (lambda v: isinstance(v, list) and len(v) > 1, "A lista do valor padrão é criada uma vez só, quando o Python lê o `def`, e todas as chamadas dividem a mesma. Use `None` como padrão e crie a lista dentro.", "The default list is created only once, when Python reads the `def`, and every call shares it. Use `None` as the default and create the list inside."))
              P.caso("registrar", ["b"], ["b"], (lambda v: isinstance(v, list) and len(v) > 1, "A segunda chamada ainda vê a reclamação da primeira. O padrão não pode ser uma lista.", "The second call still sees the first complaint. The default cannot be a list."))
              '''),
             (("A lista de quem chamou não muda", "The caller's list does not change"), '''
              P = Programa()
              minha = ["x"]
              v = P.chama("registrar", "y", minha)
              igual(v, ["x", "y"], 'registrar("y", ["x"])')
              exige(minha == ["x"], "A função devolveu certo, mas também mudou a lista recebida. `append` mexe na lista original; `historico + [novo]` cria outra.", "The function returned the right thing, but it also changed the list it received. `append` touches the original; `historico + [new]` creates another.", veio=minha, esperado=["x"])
              '''),
             (("Uma lista vazia passada por alguém", "An empty list passed in by someone"), 'P = Programa()\nP.caso("registrar", ["z", []], ["z"])\nP.caso("registrar", ["w", ["z"]], ["z", "w"])')],
            [("Imprima `silva is souza`. O resultado diz se são duas listas ou dois nomes para a mesma.", "Print `silva is souza`. The result says whether they are two lists or two names for the same one."),
             ("O padrão de um parâmetro é criado uma vez só, no `def`. Com `historico=None`, você cria a lista a cada chamada.", "A parameter's default is created only once, at the `def`. With `historico=None`, you create the list at each call."),
             ("Para não mexer na lista recebida, junte: `historico + [reclamacao]`.", "To leave the received list alone, join: `historico + [reclamacao]`.")],
            ("Dois nomes para a mesma lista é a causa de muitos defeitos fantasmas. `b = a` não copia; `b = a.copy()` ou `a + [...]` copiam (só o primeiro nível: listas dentro de listas continuam divididas).",
             "Two names for the same list is the cause of many ghost bugs. `b = a` does not copy; `b = a.copy()` or `a + [...]` do (only the first level: lists inside lists remain shared)."),
            outras=['''
            def registrar(reclamacao, historico=()):
                return [*historico, reclamacao]
            '''],
            erros=[('''
            def registrar(reclamacao, historico=None):
                if historico is None:
                    historico = []
                historico.append(reclamacao)
                return historico
            ''', "também mudou a lista recebida"), ('''
            def registrar(reclamacao, historico=[]):
                historico.append(reclamacao)
                return historico
            ''', "ainda vê a reclamação da primeira")]),
        programa("a04.4", ("O código de quem saiu", "The code of the one who left"),
            ("""`fechamento(leituras)` recebe um dicionário de apartamento para a lista de leituras mensais do hidrômetro e deveria devolver:\n\n- `consumos`: apartamento para a lista de consumos (diferença entre leituras seguidas);\n- `media`: média de todos os consumos, com 1 casa (0.0 se não houver nenhum);\n- `alertas`: apartamentos em ordem, em que o **último** consumo passou do **dobro** da média dos anteriores dele (precisa ter pelo menos 2 consumos).\n\nHá quatro defeitos plantados, e o Python só acusa um deles ao rodar o exemplo. Faça as contas do exemplo à mão e compare para achar os outros.""",
             """`fechamento(leituras)` ("closing") receives a dictionary from apartment to the list of monthly meter readings and should return:\n\n- `consumos`: apartment to the list of uses (difference between consecutive readings);\n- `media`: average of all uses, with 1 decimal (0.0 if there are none);\n- `alertas`: apartments in order, where the **last** use was more than **twice** the average of its previous ones (it needs at least 2 uses).\n\nFour bugs are planted, and Python only complains about one of them when you run the example. Work the example out by hand and compare to find the others."""),
            '''
            def fechamento(leituras):
                consumos = {}
                todos = []
                alertas = []
                for apto, valores in leituras.items():
                    gastos = []
                    for i in range(1, len(valores) - 1):
                        gastos.append(valores[i] - valores[i - 1])
                    consumos[apto] = gastos
                    todos.append(gastos)
                    if len(gastos) >= 2:
                        media_antes = sum(gastos) / len(gastos)
                        if gastos[-1] > 2 * media_antes:
                            alertas.append(apto)
                media = round(sum(todos) / len(todos), 1)
                return {"consumos": consumos, "media": media, "alertas": sorted(alertas)}

            print(fechamento({"101": [10, 20, 31, 80], "102": [5, 12, 18]}))
            ''',
            '''
            def fechamento(leituras):
                consumos = {}
                todos = []
                alertas = []
                for apto, valores in leituras.items():
                    gastos = []
                    for i in range(1, len(valores)):
                        gastos.append(valores[i] - valores[i - 1])
                    consumos[apto] = gastos
                    todos.extend(gastos)
                    if len(gastos) >= 2:
                        media_antes = sum(gastos[:-1]) / len(gastos[:-1])
                        if gastos[-1] > 2 * media_antes:
                            alertas.append(apto)
                media = round(sum(todos) / len(todos), 1) if todos else 0.0
                return {"consumos": consumos, "media": media, "alertas": sorted(alertas)}

            print(fechamento({"101": [10, 20, 31, 80], "102": [5, 12, 18]}))
            ''',
            [(("Os consumos de cada mês", "The use of each month"), '''
              P = Programa()
              v = P.chama("fechamento", {"101": [10, 20, 31, 80], "102": [5, 12, 18]})
              igual(v["consumos"], {"101": [10, 11, 49], "102": [7, 6]}, 'fechamento({"101": [10, 20, 31, 80], ...})["consumos"]', ({"101": [10, 11], "102": [7]}, "Sumiu o último mês. Quatro leituras dão três consumos: confira onde o `range` para.", "The last month is gone. Four readings give three uses: check where the `range` stops."))
              '''),
             (("A média de todos", "The overall average"), '''
              P = Programa()
              v = P.chama("fechamento", {"101": [10, 20, 31, 80], "102": [5, 12, 18]})
              igual(v["media"], 16.6, 'fechamento(...)["media"]', (lambda m: isinstance(m, (int, float)) and abs(m - 41.5) < .1, "A soma foi dividida pelo número de apartamentos, e não pelo número de consumos.", "The sum was divided by the number of apartments, not by the number of uses."))
              '''),
             (("O alerta compara com os meses anteriores", "The alert compares with previous months"), '''
              P = Programa()
              l = {"9": [0, 10, 20, 45], "3": [0, 5, 10, 20], "7": [0, 10, 31]}
              igual(P.chama("fechamento", l)["alertas"], ["7", "9"], f"fechamento({l})['alertas']", ([], "Nenhum alerta saiu, mas o apartamento 9 gastou 10, 10 e 25. A média dos anteriores não pode incluir o próprio mês que está sendo julgado.", "No alert came out, but apartment 9 used 10, 10 and 25. The average of the previous months cannot include the very month being judged."),
                    (lambda a: "3" in a, "O apartamento 3 gastou exatamente o dobro. O alerta é só para quem **passou** do dobro.", "Apartment 3 used exactly twice. The alert is only for those **above** twice."))
              '''),
             (("Prédio novo: sem leitura ou com uma só", "New building: no readings or just one"), '''
              P = Programa()
              P.caso("fechamento", [{}], {"consumos": {}, "media": 0.0, "alertas": []})
              P.caso("fechamento", [{"1": [30], "2": []}], {"consumos": {"1": [], "2": []}, "media": 0.0, "alertas": []})
              '''),
             (("Um prédio sorteado", "A random building"), '''
              P = Programa()
              l = {}
              for a in range(101, 121):
                  x = [sorteio.randrange(50)]
                  for _ in range(sorteio.randrange(6)): x.append(x[-1] + sorteio.randrange(1, 40))
                  l[str(a)] = x
              c = {a: [q - p for p, q in zip(x, x[1:])] for a, x in l.items()}; t = [g for x in c.values() for g in x]
              P.caso("fechamento", [l], {"consumos": c, "media": round(sum(t) / len(t), 1), "alertas": sorted(a for a, g in c.items() if len(g) > 1 and g[-1] > 2 * sum(g[:-1]) / len(g[:-1]))})
              ''')],
            [("Comece pelo erro que aparece e pergunte: `todos` deveria ser uma lista de números ou uma lista de listas?", "Start with the error that shows up and ask: should `todos` be a list of numbers or a list of lists?"),
             ("Confira na mão: 4 leituras dão quantos consumos? E a média \"dos anteriores\" pode incluir o último?", "Check by hand: how many uses do 4 readings give? And can the average \"of the previous ones\" include the last?"),
             ("O quarto só aparece com um prédio vazio: o que acontece com a divisão quando não há consumo nenhum?", "The fourth only shows with an empty building: what happens to the division when there are no uses at all?")],
            ("Cada defeito era de uma família conhecida: limite do laço errado por um, `append` no lugar de `extend`, conta que inclui o que não devia e o caso vazio esquecido. Quem já viu as famílias acha os próximos mais depressa.",
             "Each bug came from a well-known family: loop limit off by one, `append` instead of `extend`, a computation that includes what it should not, and the forgotten empty case. Once you know the families, you find the next ones faster."),
            sozinho=True,
            outras=['''
            def fechamento(leituras):
                consumos = {a: [y - x for x, y in zip(v, v[1:])] for a, v in leituras.items()}
                todos = [g for v in consumos.values() for g in v]
                media = round(sum(todos) / len(todos), 1) if todos else 0.0
                def alto(g):
                    *antes, ultimo = g
                    return ultimo > 2 * sum(antes) / len(antes)
                return {"consumos": consumos, "media": media,
                        "alertas": sorted(a for a, g in consumos.items() if len(g) > 1 and alto(g))}
            '''],
            erros=[('''
            def fechamento(leituras):
                consumos = {a: [y - x for x, y in zip(v, v[1:])] for a, v in leituras.items()}
                t = [g for v in consumos.values() for g in v]
                return {"consumos": consumos, "media": round(sum(t) / len(t), 1), "alertas": sorted(a for a, g in consumos.items() if len(g) > 1 and g[-1] > 2 * sum(g) / len(g))}
            ''', "próprio mês que está sendo julgado"), ('''
            def fechamento(leituras):
                consumos = {a: [y - x for x, y in zip(v, v[1:])] for a, v in leituras.items()}
                t = [g for v in consumos.values() for g in v]
                return {"consumos": consumos, "media": round(sum(t) / len(t), 1), "alertas": sorted(a for a, g in consumos.items() if len(g) > 1 and g[-1] > 2 * sum(g[:-1]) / len(g[:-1]))}
            ''', "ZeroDivisionError"), ('''
            def fechamento(leituras):
                consumos = {a: [v[i] - v[i - 1] for i in range(1, len(v) - 1)] for a, v in leituras.items()}
                return {"consumos": consumos, "media": 0.0, "alertas": []}
            ''', "Sumiu o último mês")]),
    ],
    ("""`print` resolve muito, mas some quando o programa roda num servidor sem tela. Para isso existe o módulo `logging`, que grava data, nível e mensagem num arquivo e pode ser desligado sem apagar linhas.""",
     """`print` goes a long way, but it vanishes when the program runs on a server with no screen. For that there is the `logging` module, which records date, level and message in a file and can be turned off without deleting lines."""),
    ("""Nas empresas, a maior parte do tempo é gasta lendo e mudando código que já existe. Ao abrir um chamado, mande o traceback inteiro em texto, a entrada que causou o erro e o que você esperava ver: metade dos defeitos se resolve só com isso.""",
     """At work, most of the time goes into reading and changing code that already exists. When you open a ticket, send the whole traceback as text, the input that caused it and what you expected to see: half of the bugs are solved with just that."""),
    pontes=[("/raven-sh/", ("Investigar logs no terminal: Raven.sh", "Investigating logs in the terminal: Raven.sh"))],
    fontes=[("https://docs.python.org/3.12/tutorial/errors.html", "docs.python.org · Errors and Exceptions"), ("https://docs.python.org/3.12/library/pdb.html", "docs.python.org · pdb")])
