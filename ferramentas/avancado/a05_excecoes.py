from .base import C, N, T, escolha, missao, programa

missao(
    "a05", "comporta", 8, 40,
    ("Erros de propósito", "Errors on purpose"),
    ("raise, exceções próprias, finally e onde capturar", "raise, your own exceptions, finally and where to catch"),
    ("""Uma associação de moradores guarda a caixinha das obras num programa. Num sábado, alguém registrou um saque de `-200` e o saldo **subiu**. Ninguém viu erro nenhum, porque o programa não reclamou. Um bom programa recusa o que não faz sentido e diz por quê.""",
     """A residents' association keeps its works fund in a program. One Saturday someone recorded a withdrawal of `-200` and the balance went **up**. Nobody saw any error, because the program did not complain. A good program refuses what makes no sense and says why."""),
    [
        T("""No mundo 8 você aprendeu a **capturar** erros. Aqui você aprende a **levantar** um: `raise ValueError("mensagem")` interrompe a função na hora e sobe, de chamada em chamada, até alguém tratar. Validar na entrada tem uma vantagem: o resto da função pode confiar nos dados.""",
          """In world 8 you learned to **catch** errors. Here you learn to **raise** one: `raise ValueError("message")` stops the function at once and climbs, call by call, until someone handles it. Validating at the entrance has an advantage: the rest of the function can trust the data."""),
        C('''
            def sacar(saldo, valor):
                if valor <= 0:
                    raise ValueError(f"o saque precisa ser positivo, veio {valor}")
                return saldo - valor

            try:
                sacar(500, -200)
            except ValueError as erro:
                print("recusado:", erro)
          ''', "recusado: o saque precisa ser positivo, veio -200"),
        T("""O `try` tem quatro partes. O `else` roda quando **não** houve erro; o `finally` roda **sempre**, com erro ou sem, mesmo se houver um `return` no meio. É o lugar de fechar, devolver, desligar.""",
          """`try` has four parts. `else` runs when there was **no** error; `finally` **always** runs, error or not, even if there is a `return` in the middle. It is the place to close, hand back, switch off."""),
        C('''
            def abrir_comporta(nivel):
                print("abre")
                try:
                    return 100 / nivel
                except ZeroDivisionError:
                    return 0
                finally:
                    print("fecha")

            print(abrir_comporta(4))
            print(abrir_comporta(0))
          ''', """
            abre
            fecha
            25.0
            abre
            fecha
            0
          """),
        T("""Quando `ValueError` diz pouco, crie o seu tipo: `class SaldoInsuficiente(Exception)`. Quem chama pode tratar só esse caso, e o objeto pode levar dados junto. Ao trocar um erro por outro, escreva `raise Novo(...) from erro`: o traceback mostra os dois e ninguém perde a causa.""",
          """When `ValueError` says too little, create your own type: `class SaldoInsuficiente(Exception)`. The caller can handle just that case, and the object can carry data along. When you swap one error for another, write `raise New(...) from error`: the traceback shows both and nobody loses the cause."""),
        C('''
            class SaldoInsuficiente(Exception):
                def __init__(self, falta):
                    super().__init__(f"faltam R$ {falta:.2f}")
                    self.falta = falta

            try:
                raise SaldoInsuficiente(35.5)
            except SaldoInsuficiente as erro:
                print(erro, "|", erro.falta)
          ''', "faltam R$ 35.50 | 35.5"),
        N("""`except:` sem tipo captura **tudo**, até o Ctrl+C e o nome de variável que você digitou errado. `except Exception` é menos ruim, mas também esconde defeitos seus. Capture o tipo que você sabe tratar e deixe o resto subir.""",
          """`except:` with no type catches **everything**, even Ctrl+C and the variable name you misspelled. `except Exception` is less bad, but it also hides your own bugs. Catch the type you know how to handle and let the rest climb."""),
    ],
    [
        programa("a05.1", ("A porta da caixinha", "The door of the fund"),
            ("""Escreva `depositar(saldo, valor)`, que devolve o novo saldo. Ela levanta `TypeError` se `valor` não for `int` nem `float` (um texto como `"50"`, por exemplo) e `ValueError` se for zero ou negativo. A mensagem do `ValueError` precisa **mostrar o valor recebido**.""",
             """Write `depositar(saldo, valor)` ("deposit"), which returns the new balance. It raises `TypeError` if `valor` is neither `int` nor `float` (a text such as `"50"`, for instance) and `ValueError` if it is zero or negative. The `ValueError` message must **show the value received**."""),
            '''
            def depositar(saldo, valor):
                return saldo + valor

            print(depositar(100, 50))
            print(depositar(100, -30))
            ''',
            '''
            def depositar(saldo, valor):
                if not isinstance(valor, (int, float)):
                    raise TypeError(f"o valor precisa ser número, veio {valor!r}")
                if valor <= 0:
                    raise ValueError(f"o depósito precisa ser positivo, veio {valor}")
                return saldo + valor

            print(depositar(100, 50))
            try:
                print(depositar(100, -30))
            except ValueError as erro:
                print("recusado:", erro)
            ''',
            [(("Depósito normal", "Normal deposit"), 'P = Programa()\nP.caso("depositar", [100, 50], 150)\nP.caso("depositar", [0, 0.5], 0.5)'),
             (("Zero e negativo são recusados", "Zero and negative are refused"), '''
              P = Programa()
              for v in (-30, 0, -sorteio.randrange(100, 999)):
                  e = P.levanta(ValueError, "depositar", 100, v)
                  exige(str(v) in str(e), "A exceção veio, mas a mensagem não mostra o valor recebido. Quem lê o aviso de madrugada precisa dele.", "The exception came, but the message does not show the value received. Whoever reads it at 3 am needs it.", chamada=f"depositar(100, {v})", veio=str(e))
              '''),
             (("Texto não entra na conta", "Text does not enter the sum"), '''
              P = Programa()
              for v in ("50", None, [10]):
                  P.levanta(TypeError, "depositar", 100, v)
              r = P.levanta(TypeError, "depositar", "100", "50")
              ''')],
            [("Confira o tipo **antes** de comparar com zero: `\"50\" <= 0` já dá erro por conta própria, com uma mensagem ruim.", "Check the type **before** comparing with zero: `\"50\" <= 0` already fails by itself, with a poor message."),
             ("`isinstance(valor, (int, float))` aceita os dois tipos de uma vez.", "`isinstance(valor, (int, float))` accepts both types at once."),
             ("Use uma f-string na mensagem: `raise ValueError(f\"... veio {valor}\")`.", "Use an f-string in the message: `raise ValueError(f\"... got {valor}\")`.")],
            ("`TypeError` para o tipo errado e `ValueError` para o valor que não serve: é a mesma divisão que o próprio Python usa. Quem conhece a linguagem já sabe o que esperar da sua função.",
             "`TypeError` for the wrong type and `ValueError` for a value that will not do: it is the same split Python itself uses. Anyone who knows the language already knows what to expect from your function."),
            outras=['''
            def depositar(saldo, valor):
                if type(valor) not in (int, float):
                    raise TypeError("quero um número")
                if valor > 0:
                    return saldo + valor
                raise ValueError("valor inválido: " + str(valor))
            '''],
            erros=[('''
            def depositar(saldo, valor):
                if valor <= 0:
                    return "valor inválido"
                return saldo + valor
            ''', "deveria levantar `ValueError`"), ('''
            def depositar(saldo, valor):
                if not isinstance(valor, (int, float)): raise TypeError("x")
                if valor <= 0: raise ValueError("valor inválido")
                return saldo + valor
            ''', "não mostra o valor recebido"), ('''
            def depositar(saldo, valor):
                if not isinstance(valor, (int, float)): raise ValueError("texto")
                if valor <= 0: raise ValueError(f"{valor}")
                return saldo + valor
            ''', "levantou `ValueError`, e o pedido é `TypeError`")]),
        programa("a05.2", ("A chave volta sempre", "The key always comes back"),
            ("""A sala do gerador tem uma chave só. `usar_gerador(chaveiro, tarefa)` precisa: chamar `chaveiro.pegar()`, executar `tarefa()`, devolver o resultado dela e chamar `chaveiro.devolver()` **aconteça o que acontecer**. Se a tarefa falhar, o erro dela sobe para quem chamou, mas a chave já voltou.""",
             """The generator room has a single key. `usar_gerador(chaveiro, tarefa)` ("use generator") must: call `chaveiro.pegar()` (take), run `tarefa()` (task), return its result and call `chaveiro.devolver()` (give back) **no matter what**. If the task fails, its error climbs to the caller, but the key is already back."""),
            '''
            class Chaveiro:
                def __init__(self):
                    self.aqui = True

                def pegar(self):
                    self.aqui = False

                def devolver(self):
                    self.aqui = True

            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                resultado = tarefa()
                chaveiro.devolver()
                return resultado

            chaveiro = Chaveiro()
            try:
                usar_gerador(chaveiro, lambda: 10 / 0)
            except ZeroDivisionError:
                print("a tarefa falhou. Chave no lugar?", chaveiro.aqui)
            ''',
            '''
            class Chaveiro:
                def __init__(self):
                    self.aqui = True

                def pegar(self):
                    self.aqui = False

                def devolver(self):
                    self.aqui = True

            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                try:
                    return tarefa()
                finally:
                    chaveiro.devolver()

            chaveiro = Chaveiro()
            try:
                usar_gerador(chaveiro, lambda: 10 / 0)
            except ZeroDivisionError:
                print("a tarefa falhou. Chave no lugar?", chaveiro.aqui)
            ''',
            [(("Tarefa que dá certo", "A task that works"), '''
              P = Programa()
              class K:
                  def __init__(self): self.h = []
                  def pegar(self): self.h.append("pegar")
                  def devolver(self): self.h.append("devolver")
              k = K()
              igual(P.dentro(lambda: P.pega("usar_gerador")(k, lambda: (k.h.append("tarefa"), 42)[1])), 42, "usar_gerador(chaveiro, tarefa)")
              igual(k.h, ["pegar", "tarefa", "devolver"], "ordem das chamadas", (["pegar", "tarefa"], "A tarefa deu certo e a chave não voltou. Devolver só no `except` esquece o caso comum: o `finally` cobre os dois.", "The task worked and the key did not come back. Handing it back only in `except` forgets the common case: `finally` covers both."))
              '''),
             (("Tarefa que falha", "A task that fails"), '''
              P = Programa()
              class K:
                  def __init__(self): self.h = []
                  def pegar(self): self.h.append("pegar")
                  def devolver(self): self.h.append("devolver")
              for E_ in (ZeroDivisionError, KeyError, RuntimeError, KeyboardInterrupt):
                  k, subiu = K(), None
                  def falha(): raise E_("pane")
                  try: P.pega("usar_gerador")(k, falha)
                  except BaseException as e: subiu = e
                  exige(k.h.count("devolver") == 1, f"A tarefa levantou `{E_.__name__}` e a chave foi devolvida {k.h.count('devolver')} vez(es). Precisa ser exatamente uma, em qualquer caso: é o trabalho do `finally`.", f"The task raised `{E_.__name__}` and the key was handed back {k.h.count('devolver')} time(s). It must be exactly once, in every case: that is the job of `finally`.", veio=k.h)
                  exige(isinstance(subiu, E_), "A chave voltou, mas o erro da tarefa sumiu. Quem chamou precisa saber que ela falhou.", "The key came back, but the task's error vanished. The caller needs to know that it failed.", veio=subiu, esperado=E_.__name__)
              ''')],
            [("Quando `tarefa()` falha, a função sai naquela linha. O que vem depois não roda.", "When `tarefa()` fails, the function leaves at that line. What comes after does not run."),
             ("`try` / `finally` sem `except` é permitido: garante a limpeza e deixa o erro subir.", "`try` / `finally` without `except` is allowed: it guarantees the clean-up and lets the error climb."),
             ("Pode devolver direto de dentro do `try`: o `finally` roda antes de a função sair.", "You can return straight from inside the `try`: `finally` runs before the function leaves.")],
            ("É o que o `with open(...)` faz por você com arquivos. Qualquer classe pode funcionar com `with` se tiver os métodos `__enter__` e `__exit__`; o `Chaveiro` seria um bom candidato.",
             "It is what `with open(...)` does for you with files. Any class can work with `with` if it has the methods `__enter__` and `__exit__`; `Chaveiro` would be a good candidate."),
            outras=['''
            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                try:
                    r = tarefa()
                except BaseException:
                    chaveiro.devolver()
                    raise
                chaveiro.devolver()
                return r
            '''],
            erros=[('''
            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                try:
                    return tarefa()
                except Exception:
                    chaveiro.devolver()
                    raise
                finally:
                    chaveiro.devolver()
            ''', "2 vez(es)"), ('''
            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                r = None
                try:
                    r = tarefa()
                except:
                    pass
                chaveiro.devolver()
                return r
            ''', "o erro da tarefa sumiu"), ('''
            def usar_gerador(chaveiro, tarefa):
                chaveiro.pegar()
                r = tarefa()
                chaveiro.devolver()
                return r
            #
            ''', "0 vez(es)")]),
        escolha("a05.3", ("Onde capturar?", "Where to catch?"),
            ("""Uma função lê uma linha do extrato, outra soma o mês, e a principal mostra o resumo para a tesoureira. Uma linha veio com `R$ dez`. Quem deve capturar o `ValueError`?""",
             """One function reads a line of the statement, another adds up the month, and the main one shows the summary to the treasurer. One line came with `R$ dez`. Who should catch the `ValueError`?"""),
            [("A que lê a linha, devolvendo 0 no lugar do valor, para que as outras duas nem precisem saber", "The one that reads the line, returning 0 instead of the value, so that the other two need not know",
              "Um 0 inventado entra na soma e ninguém percebe. É o mesmo defeito do sábado, com outra roupa.", "An invented 0 enters the sum and nobody notices. It is Saturday's bug again, in different clothes."),
             ("A principal, com um `except Exception` em volta de tudo, para a tela nunca mostrar um erro feio", "The main one, with an `except Exception` around everything, so the screen never shows an ugly error",
              "O mês inteiro se perderia por uma linha, e um defeito de programação sairia disfarçado de dado ruim.", "The whole month would be lost because of one line, and a programming bug would go out disguised as bad data."),
             ("Todas as três, cada uma com o seu `try`, porque capturar mais de uma vez deixa o programa mais seguro", "All three, each with its own `try`, because catching more than once makes the program safer",
              "Capturar sem saber o que fazer só espalha o tratamento. A primeira que capturasse já tiraria a chance das outras.", "Catching without knowing what to do only spreads the handling around. The first to catch would take the chance away from the others."),
             ("A que soma o mês: ela pode pular a linha, anotar o motivo e seguir com as outras linhas boas", "The one that adds up the month: it can skip the line, note the reason and go on with the good lines", "", "")],
            3, ("""Capture onde existe uma **decisão** a tomar. Quem lê uma linha não sabe se o mês pode seguir sem ela; quem soma o mês sabe. A tela só apresenta: o total e a lista de linhas recusadas, com o motivo.""",
                """Catch where there is a **decision** to make. The function that reads one line does not know whether the month can go on without it; the one that adds up the month does. The screen only presents: the total and the list of refused lines, with the reason.""")),
        programa("a05.4", ("Um erro com nome próprio", "An error with its own name"),
            ("""Crie a exceção `SaldoInsuficiente` (filha de `Exception`), com o atributo `falta`, e a classe `Caixinha(saldo)` com:\n\n- `sacar(valor)`: desconta do `saldo`; se não houver dinheiro, levanta `SaldoInsuficiente` com `falta` igual ao que faltou, **sem mexer no saldo**;\n- `transferir(outra, valor)`: tira de uma e põe na outra. Se o saque falhar, nenhuma das duas muda.""",
             """Create the exception `SaldoInsuficiente` ("insufficient balance", a child of `Exception`), with the attribute `falta` ("missing"), and the class `Caixinha(saldo)` with:\n\n- `sacar(valor)` ("withdraw"): takes from `saldo`; if there is not enough money, it raises `SaldoInsuficiente` with `falta` equal to what was missing, **without touching the balance**;\n- `transferir(outra, valor)` ("transfer"): takes from one and puts into the other. If the withdrawal fails, neither changes."""),
            '''
            class SaldoInsuficiente(Exception):
                pass

            class Caixinha:
                def __init__(self, saldo):
                    self.saldo = saldo

                def sacar(self, valor):
                    ...

                def transferir(self, outra, valor):
                    outra.saldo += valor
                    self.sacar(valor)

            obras, festas = Caixinha(300), Caixinha(50)
            try:
                festas.transferir(obras, 80)
            except SaldoInsuficiente as erro:
                print("não deu:", erro)
            print(obras.saldo, festas.saldo)
            ''',
            '''
            class SaldoInsuficiente(Exception):
                def __init__(self, falta):
                    super().__init__(f"faltam {falta}")
                    self.falta = falta

            class Caixinha:
                def __init__(self, saldo):
                    self.saldo = saldo

                def sacar(self, valor):
                    if valor > self.saldo:
                        raise SaldoInsuficiente(valor - self.saldo)
                    self.saldo -= valor

                def transferir(self, outra, valor):
                    self.sacar(valor)
                    outra.saldo += valor

            obras, festas = Caixinha(300), Caixinha(50)
            try:
                festas.transferir(obras, 80)
            except SaldoInsuficiente as erro:
                print("não deu:", erro)
            print(obras.saldo, festas.saldo)
            ''',
            [(("Saque com saldo, até o último real", "Withdrawal with balance, down to the last coin"), '''
              P = Programa()
              c = P.chama("Caixinha", 100)
              P.dentro(lambda: c.sacar(30), "c.sacar(30)")
              igual(c.saldo, 70, "Caixinha(100), sacar(30), saldo", (100, "O saque não descontou do saldo.", "The withdrawal did not reduce the balance."))
              P.dentro(lambda: c.sacar(70), "c.sacar(70), com saldo 70")
              igual(c.saldo, 0, "saldo depois de sacar tudo")
              '''),
             (("Sem saldo: exceção com o que faltou", "No balance: exception with what was missing"), '''
              P = Programa()
              E_ = P.pega("SaldoInsuficiente")
              exige(isinstance(E_, type) and issubclass(E_, Exception), "`SaldoInsuficiente` precisa ser uma classe filha de `Exception`.", "`SaldoInsuficiente` must be a class that inherits from `Exception`.")
              s, v = sorteio.randrange(10, 90), sorteio.randrange(100, 200)
              c, erro = P.chama("Caixinha", s), None
              def t():
                  global erro
                  try: c.sacar(v)
                  except E_ as e: erro = e
              P.dentro(t, f"Caixinha({s}).sacar({v})")
              exige(erro is not None, "O saque maior que o saldo não levantou `SaldoInsuficiente`.", "The withdrawal larger than the balance did not raise `SaldoInsuficiente`.", chamada=f"Caixinha({s}).sacar({v})")
              exige(hasattr(erro, "falta"), "A exceção veio sem o atributo `falta`. Guarde-o no `__init__` dela.", "The exception came without the `falta` attribute. Store it in its `__init__`.")
              igual(erro.falta, v - s, f"Caixinha({s}).sacar({v}): erro.falta", (v, "`falta` é o que ficou faltando, e não o valor pedido.", "`falta` is what was missing, not the amount requested."), (s - v, "`falta` veio negativa.", "`falta` came out negative."))
              igual(c.saldo, s, "saldo depois do saque recusado", (s - v, "O saque foi recusado, mas o saldo mudou. Confira **antes** de descontar.", "The withdrawal was refused, but the balance changed. Check **before** subtracting."))
              '''),
             (("Transferência: tudo ou nada", "Transfer: all or nothing"), '''
              P = Programa()
              a, b = P.chama("Caixinha", 50), P.chama("Caixinha", 300)
              P.dentro(lambda: a.transferir(b, 20), "a.transferir(b, 20)")
              igual((a.saldo, b.saldo), (30, 320), "saldos depois de transferir 20")
              def t():
                  try: a.transferir(b, 80)
                  except P.pega("SaldoInsuficiente"): pass
                  else: raise Falha("A transferência sem saldo não levantou `SaldoInsuficiente`: quem chamou acha que deu certo.", "The transfer without balance did not raise `SaldoInsuficiente`: the caller believes it worked.")
              P.dentro(t, "a.transferir(b, 80), com a.saldo == 30")
              igual((a.saldo, b.saldo), (30, 320), "saldos depois da transferência recusada", ((30, 400), "O dinheiro apareceu na outra caixinha sem sair desta. Faça primeiro o passo que pode falhar.", "The money showed up in the other fund without leaving this one. Do the step that can fail first."))
              ''')],
            [("Rode e olhe os saldos: 380 e 50. De onde vieram os 80 a mais?", "Run it and look at the balances: 380 and 50. Where did the extra 80 come from?"),
             ("O `__init__` da exceção recebe `falta`, chama `super().__init__(mensagem)` e guarda `self.falta`.", "The exception's `__init__` receives `falta`, calls `super().__init__(message)` and stores `self.falta`."),
             ("Em `transferir`, saque primeiro. Se ele falhar, a linha que soma na outra nem chega a rodar.", "In `transferir`, withdraw first. If it fails, the line that adds to the other one never runs.")],
            ("Ordenar os passos para que o que pode falhar venha antes evita metade dos problemas de \"dinheiro que apareceu\". Quando isso não basta, entram as transações de banco de dados, que o Mole.sql e o Bison.sys mostram.",
             "Ordering the steps so that whatever can fail comes first avoids half of the \"money that appeared\" problems. When that is not enough, database transactions come in, as Mole.sql and Bison.sys show."),
            outras=['''
            class SaldoInsuficiente(Exception):
                @property
                def falta(self):
                    return self.args[0]
            class Caixinha:
                def __init__(self, saldo):
                    self.saldo = saldo
                def sacar(self, valor):
                    if (falta := valor - self.saldo) > 0:
                        raise SaldoInsuficiente(falta)
                    self.saldo = -falta
                def transferir(self, outra, valor):
                    self.sacar(valor)
                    outra.saldo += valor
            '''],
            erros=[('''
            class SaldoInsuficiente(Exception):
                def __init__(self, falta):
                    self.falta = falta
            class Caixinha:
                def __init__(self, saldo): self.saldo = saldo
                def sacar(self, valor):
                    self.saldo -= valor
                    if self.saldo < 0: raise SaldoInsuficiente(-self.saldo)
                def transferir(self, outra, valor):
                    self.sacar(valor); outra.saldo += valor
            ''', "o saldo mudou"), ('''
            class SaldoInsuficiente(Exception): pass
            class Caixinha:
                def __init__(self, saldo): self.saldo = saldo
                def sacar(self, valor):
                    if valor > self.saldo: raise SaldoInsuficiente("não dá")
                    self.saldo -= valor
                def transferir(self, outra, valor): pass
            ''', "sem o atributo `falta`"), ('''
            class SaldoInsuficiente(Exception):
                def __init__(self, falta):
                    self.falta = falta
            class Caixinha:
                def __init__(self, saldo): self.saldo = saldo
                def sacar(self, valor):
                    if valor > self.saldo: raise SaldoInsuficiente(valor - self.saldo)
                    self.saldo -= valor
                def transferir(self, outra, valor):
                    outra.saldo += valor
                    self.sacar(valor)
            ''', "apareceu na outra caixinha")]),
        programa("a05.5", ("O extrato do mês", "The month's statement"),
            ("""Escreva `importar(linhas, categorias)`. Cada linha é `descrição;categoria;valor`, com vírgula nos centavos (`Tinta;obra;89,90`). Devolva a tupla `(lancamentos, recusadas)`:\n\n- `lancamentos`: lista de dicionários com `descricao`, `categoria` e `valor` (float);\n- `recusadas`: lista de tuplas `(número da linha, motivo)`, contando a partir de 1.\n\nMotivos, nesta ordem de conferência: `"campos"` (não tem 3 partes), `"categoria"` (não está em `categorias`), `"valor"` (não é número maior que zero; `nan` também não serve). Só dado ruim é recusado: um defeito de verdade, como `linhas` ser `None`, tem de subir.""",
             """Write `importar(linhas, categorias)` ("import"). Each line is `description;category;amount`, with a comma for the cents (`Tinta;obra;89,90`). Return the tuple `(lancamentos, recusadas)` (entries, refused):\n\n- `lancamentos`: list of dictionaries with `descricao`, `categoria` and `valor` (float);\n- `recusadas`: list of tuples `(line number, reason)`, counting from 1.\n\nReasons, in this order of checking: `"campos"` (it does not have 3 parts), `"categoria"` (not in `categorias`), `"valor"` (not a number above zero; `nan` will not do either). Only bad data is refused: a real bug, such as `linhas` being `None`, must climb."""),
            '''
            # escreva importar(linhas, categorias)

            ''',
            '''
            class LinhaRuim(Exception):
                """O argumento é o motivo da recusa."""

            def ler(linha, categorias):
                partes = [p.strip() for p in linha.split(";")]
                if len(partes) != 3:
                    raise LinhaRuim("campos")
                descricao, categoria, texto = partes
                if categoria not in categorias:
                    raise LinhaRuim("categoria")
                try:
                    valor = float(texto.replace(",", "."))
                except ValueError as erro:
                    raise LinhaRuim("valor") from erro
                if not valor > 0:  # pega também o "nan", que float() aceita
                    raise LinhaRuim("valor")
                return {"descricao": descricao, "categoria": categoria, "valor": valor}

            def importar(linhas, categorias):
                lancamentos, recusadas = [], []
                for n, linha in enumerate(linhas, start=1):
                    try:
                        lancamentos.append(ler(linha, categorias))
                    except LinhaRuim as erro:
                        recusadas.append((n, str(erro)))
                return lancamentos, recusadas

            print(importar(["Tinta;obra;89,90", "Bolo;festa;dez"], {"obra", "festa"}))
            ''',
            [(("Linhas boas e ruins", "Good and bad lines"), '''
              P = Programa()
              ls = ["Tinta;obra;89,90", "Bolo;festa;dez", "Areia;obra", "Pneu;carro;300", "Balão;festa;12"]
              P.caso("importar", [ls, {"obra", "festa"}], ([{"descricao": "Tinta", "categoria": "obra", "valor": 89.9}, {"descricao": "Balão", "categoria": "festa", "valor": 12.0}], [(2, "valor"), (3, "campos"), (4, "categoria")]),
                     (lambda v: isinstance(v, tuple) and len(v) == 2 and v[1][:1] == [(1, "valor")], "A numeração das linhas começou em 0. A tesoureira conta a partir de 1.", "Line numbering started at 0. The treasurer counts from 1."),
                     (lambda v: isinstance(v, tuple) and len(v) == 2 and v[1] and len(v[0]) + len(v[1]) < 5, "Alguma linha não está nem entre os lançamentos nem entre as recusadas. Nada pode sumir em silêncio.", "Some line is neither among the entries nor among the refused. Nothing may vanish in silence."))
              '''),
             (("A ordem dos motivos e os valores no limite", "The order of the reasons and values at the limit"), '''
              P = Programa()
              for l, m in [("a;b;c;d", "campos"), ("", "campos"), ("a;carro;dez", "categoria"), ("a;obra;0", "valor"), ("a;obra;-5", "valor"), ("a;obra;", "valor"), ("a;obra;nan", "valor")]:
                  P.caso("importar", [[l], ["obra"]], ([], [(1, m)]), (lambda v: "nan" in l and v and v[0], "`float(\\"nan\\")` não levanta erro: devolve um valor que não é número, e `nan <= 0` dá `False`. Pergunte pelo que serve: `valor > 0`.", "`float(\\"nan\\")` raises no error: it returns a value that is not a number, and `nan <= 0` is `False`. Ask for what is acceptable: `valor > 0`."))
              P.caso("importar", [["a ; obra ; 0,01"], ["obra"]], ([{"descricao": "a", "categoria": "obra", "valor": 0.01}], []), (lambda v: v == ([], [(1, "categoria")]), "Os espaços em volta do `;` atrapalharam. Limpe cada parte antes de comparar.", "The spaces around `;` got in the way. Clean each part before comparing."))
              P.caso("importar", [[], ["obra"]], ([], []))
              '''),
             (("Defeito de verdade não vira linha recusada", "A real bug does not become a refused line"), '''
              P = Programa()
              P.levanta(TypeError, "importar", None, {"obra"})
              def fonte_ruim():
                  yield "Tinta;obra;5"
                  raise OSError("cabo solto")
              P.levanta(OSError, "importar", fonte_ruim(), {"obra"})
              def f():
                  try: P.pega("importar")(["Tinta;obra;5", 77], {"obra"})
                  except AttributeError: return True
                  return False
              exige(P.dentro(f, 'importar(["Tinta;obra;5", 77], ...)'), "Uma linha que nem é texto é defeito de quem chamou, e foi engolida. Capture só o erro que você espera, só em volta da conversão do número.", "A line that is not even text is the caller's bug, and it was swallowed. Catch only the error you expect, only around the number conversion.")
              '''),
             (("Um extrato sorteado", "A random statement"), '''
              P = Programa()
              ls, a, b = [], [], []
              for n in range(1, 61):
                  m = sorteio.choice(["ok", "ok", "campos", "categoria", "valor"]); v = sorteio.randrange(1, 9999) / 100
                  ls.append({"ok": f"i{n};obra;{str(v).replace('.', ',')}", "campos": f"i{n};obra", "categoria": f"i{n};xis;{v}", "valor": f"i{n};obra;?"}[m])
                  if m == "ok": a.append({"descricao": f"i{n}", "categoria": "obra", "valor": v})
                  else: b.append((n, m))
              P.caso("importar", [ls, {"obra"}], (a, b))
              ''')],
            [("Separe em duas funções: uma lê **uma** linha e levanta quando não serve; a outra percorre todas e decide.", "Split it into two functions: one reads **a single** line and raises when it will not do; the other walks through them all and decides."),
             ("Uma exceção sua, como `LinhaRuim(\"campos\")`, leva o motivo de uma para a outra sem se misturar com erros do Python.", "An exception of your own, such as `LinhaRuim(\"campos\")`, carries the reason from one to the other without mixing with Python's own errors."),
             ("O `except ValueError` fica só em volta do `float(...)`. Se cobrir o laço inteiro, esconde defeitos.", "`except ValueError` stays only around `float(...)`. If it covers the whole loop, it hides bugs.")],
            ("Aproveitar o que é bom, listar o que é ruim com o motivo e deixar subir o que é defeito: é a regra de qualquer importação séria. A soma das duas listas sempre bate com o número de linhas.",
             "Keep what is good, list what is bad with the reason and let real bugs climb: that is the rule of any serious import. The two lists together always match the number of lines."),
            sozinho=True,
            outras=['''
            def importar(linhas, categorias):
                bons, ruins = [], []
                for n, linha in enumerate(linhas, 1):
                    p = linha.split(";")
                    if len(p) != 3:
                        ruins.append((n, "campos"))
                        continue
                    d, c, v = map(str.strip, p)
                    if c not in categorias:
                        ruins.append((n, "categoria"))
                        continue
                    try:
                        v = float(v.replace(",", "."))
                    except ValueError:
                        v = 0
                    if v > 0:
                        bons.append({"descricao": d, "categoria": c, "valor": v})
                    else:
                        ruins.append((n, "valor"))
                return bons, ruins
            '''],
            erros=[('''
            def importar(linhas, categorias):
                a, b = [], []
                for n, l in enumerate(linhas, 1):
                    try:
                        d, c, v = [x.strip() for x in l.split(";")]
                    except Exception:
                        b.append((n, "campos")); continue
                    if c not in categorias: b.append((n, "categoria")); continue
                    try:
                        v = float(v.replace(",", "."))
                        if not v > 0: raise ValueError
                    except ValueError:
                        b.append((n, "valor")); continue
                    a.append({"descricao": d, "categoria": c, "valor": v})
                return a, b
            ''', "foi engolida"), ('''
            def importar(linhas, categorias):
                a, b = [], []
                for n, l in enumerate(linhas, 1):
                    p = [x.strip() for x in l.split(";")]
                    if len(p) != 3: b.append((n, "campos")); continue
                    if p[1] not in categorias: b.append((n, "categoria")); continue
                    try: v = float(p[2].replace(",", "."))
                    except ValueError: b.append((n, "valor")); continue
                    if v <= 0: b.append((n, "valor")); continue
                    a.append({"descricao": p[0], "categoria": p[1], "valor": v})
                return a, b
            ''', "devolve um valor que não é número"), ('''
            def importar(linhas, categorias):
                a, b = [], []
                for n, l in enumerate(linhas):
                    p = l.split(";")
                    if len(p) != 3: b.append((n, "campos")); continue
                    try: a.append({"descricao": p[0], "categoria": p[1], "valor": float(p[2].replace(",", "."))})
                    except ValueError: b.append((n, "valor"))
                return a, b
            ''', "começou em 0"), ('''
            def importar(linhas, categorias):
                a, b = [], []
                for n, l in enumerate(linhas, 1):
                    p = l.split(";")
                    if len(p) != 3: continue
                    if p[1] not in categorias: b.append((n, "categoria")); continue
                    try: a.append({"descricao": p[0], "categoria": p[1], "valor": float(p[2].replace(",", "."))})
                    except ValueError: b.append((n, "valor"))
                return a, b
            ''', "sumir em silêncio")]),
    ],
    ("""Exceção é para o que foge do combinado. Se a falta é um resultado esperado, como procurar um nome que pode não existir, devolver `None` é mais simples. E dinheiro de verdade não se guarda em `float`: use centavos inteiros ou `decimal.Decimal`.""",
     """Exceptions are for what falls outside the agreement. If absence is an expected result, such as looking for a name that may not exist, returning `None` is simpler. And real money is not kept in `float`: use whole cents or `decimal.Decimal`."""),
    ("""Toda biblioteca séria tem as suas exceções: `requests.Timeout`, `sqlite3.IntegrityError`, `json.JSONDecodeError`. A documentação lista quais cada função pode levantar, e é a primeira coisa a procurar antes de escrever o `except`.""",
     """Every serious library has its own exceptions: `requests.Timeout`, `sqlite3.IntegrityError`, `json.JSONDecodeError`. The documentation lists which ones each function may raise, and that is the first thing to look up before writing the `except`."""),
    pontes=[("/hermit-rs/", ("Outra linguagem, outra ideia: erros como valores no Hermit.rs", "Another language, another idea: errors as values in Hermit.rs"))],
    fontes=[("https://docs.python.org/3.12/tutorial/errors.html#raising-exceptions", "docs.python.org · Raising Exceptions"), ("https://docs.python.org/3.12/library/exceptions.html", "docs.python.org · Built-in Exceptions")])
