from .base import C, N, T, escolha, missao, programa

missao(
    "a09", "casulos", 8, 45,
    ("Funções que vestem funções", "Functions that dress functions"),
    ("closures, @decorador, functools.wraps e parâmetros", "closures, @decorator, functools.wraps and parameters"),
    ("""O sistema de uma biblioteca pública tem 60 funções, e a direção quer saber quais são lentas, quais falham e quantas vezes cada uma é usada. Escrever o mesmo cronômetro dentro das 60 é copiar o mesmo erro 60 vezes. Um decorador põe o comportamento **em volta** da função, com uma linha.""",
     """A public library's system has 60 functions, and the board wants to know which are slow, which fail and how often each is used. Writing the same stopwatch inside all 60 means copying the same mistake 60 times. A decorator puts the behaviour **around** the function, with a single line."""),
    [
        T("""Função em Python é um valor como outro: dá para guardar numa variável, passar como argumento e devolver. Uma função criada dentro de outra lembra das variáveis de onde nasceu. Isso se chama **closure**.""",
          """In Python a function is a value like any other: you can store it in a variable, pass it as an argument and return it. A function created inside another remembers the variables from where it was born. That is called a **closure**."""),
        C('''
            def multiplicador(fator):
                def conta(x):
                    return x * fator
                return conta

            dobro = multiplicador(2)
            triplo = multiplicador(3)
            print(dobro(10), triplo(10))
          ''', "20 30", ("`multiplicador` já terminou, e `dobro` ainda sabe que o fator é 2.", "`multiplicador` has already finished, and `dobro` still knows the factor is 2.")),
        T("""Um **decorador** recebe uma função e devolve outra no lugar dela. Escrever `@anunciar` em cima de `def somar` é o mesmo que escrever `somar = anunciar(somar)` logo depois. O `*args, **kwargs` repassa qualquer argumento, seja a função qual for.""",
          """A **decorator** receives a function and returns another in its place. Writing `@anunciar` above `def somar` is the same as writing `somar = anunciar(somar)` right after. `*args, **kwargs` passes any argument along, whatever the function."""),
        C('''
            from functools import wraps

            def anunciar(funcao):
                @wraps(funcao)
                def nova(*args, **kwargs):
                    print("chamando", funcao.__name__, args)
                    return funcao(*args, **kwargs)
                return nova

            @anunciar
            def somar(a, b):
                """Soma dois números."""
                return a + b

            print(somar(2, 3))
            print(somar.__name__, "|", somar.__doc__)
          ''', ("""
            chamando somar (2, 3)
            5
            somar | Soma dois números.
          """, """
            chamando somar (2, 3)
            5
            somar | Adds two numbers.
          """), ("Sem `@wraps`, o nome seria `nova` e a documentação sumiria: um pesadelo na hora de ler um traceback.", "Without `@wraps`, the name would be `nova` and the docstring would vanish: a nightmare when reading a traceback.")),
        T("""Quando o decorador tem parâmetros, como `@tentar(3)`, há uma camada a mais: `tentar(3)` roda primeiro e devolve o decorador. São três funções, uma dentro da outra: a que recebe o parâmetro, a que recebe a função e a que recebe os argumentos.""",
          """When the decorator has parameters, as in `@tentar(3)`, there is one more layer: `tentar(3)` runs first and returns the decorator. Three functions, one inside the other: the one that receives the parameter, the one that receives the function and the one that receives the arguments."""),
        N("""Você já usou decoradores: `@pytest.mark.parametrize` é um. A biblioteca padrão traz outros prontos, como `@property`, `@functools.cache` (desde o Python 3.9) e `@dataclass`, da próxima missão.""",
          """You have already used decorators: `@pytest.mark.parametrize` is one. The standard library brings others ready-made, such as `@property`, `@functools.cache` (since Python 3.9) and `@dataclass`, from the next mission."""),
    ],
    [
        programa("a09.1", ("Uma fábrica de descontos", "A discount factory"),
            ("""Escreva `desconto(porcentagem)`, que **devolve uma função**. A função devolvida recebe um preço e devolve o preço com o desconto, em `round(x, 2)`. Assim, `meia = desconto(50)` e `meia(30)` dá `15.0`. Porcentagem fora de 0 a 100 levanta `ValueError` na hora de **criar**, e não na de usar.""",
             """Write `desconto(porcentagem)` ("discount"), which **returns a function**. The returned function receives a price and returns the discounted price, with `round(x, 2)`. So `meia = desconto(50)` and `meia(30)` gives `15.0`. A percentage outside 0 to 100 raises `ValueError` when it is **created**, not when it is used."""),
            '''
            def desconto(porcentagem):
                ...

            meia = desconto(50)
            socio = desconto(15)
            print(meia(30), socio(30))
            ''',
            '''
            def desconto(porcentagem):
                if not 0 <= porcentagem <= 100:
                    raise ValueError(f"porcentagem inválida: {porcentagem}")

                def aplicar(preco):
                    return round(preco * (100 - porcentagem) / 100, 2)
                return aplicar

            meia = desconto(50)
            socio = desconto(15)
            print(meia(30), socio(30))
            ''',
            [(("Devolve uma função que lembra a porcentagem", "Returns a function that remembers the percentage"), '''
              P = Programa()
              f = P.chama("desconto", 50)
              exige(callable(f), "`desconto(50)` precisa devolver uma função, e não um valor. Escreva `return aplicar`, sem parênteses.", "`desconto(50)` must return a function, not a value. Write `return aplicar`, without parentheses.", chamada="desconto(50)", veio=f, esperado="uma função")
              igual(P.dentro(lambda: f(30), "desconto(50)(30)"), 15.0, "desconto(50)(30)")
              '''),
             (("Duas funções criadas não se atrapalham", "Two functions created do not get in each other's way"), '''
              P = Programa()
              ps = [sorteio.randrange(1, 100) for _ in range(6)]
              fs = [P.chama("desconto", p) for p in ps]
              for p, f in zip(ps, fs):
                  x = sorteio.randrange(100, 20000) / 100
                  igual(P.dentro(lambda: f(x), f"desconto({p})({x})"), round(x * (100 - p) / 100, 2), f"desconto({p})({x})", (lambda v: abs(v - x * p / 100) < .011, "Veio o valor do desconto, e não o preço já descontado.", "The amount of the discount came back, not the discounted price."), (lambda v: abs(v - x * (100 - ps[-1]) / 100) < .011, "Todas as funções usam a última porcentagem criada. Ela precisa vir do parâmetro, e não de uma variável global.", "All functions use the last percentage created. It must come from the parameter, not from a global variable."))
              '''),
             (("Porcentagem sem sentido é recusada ao criar", "A senseless percentage is refused at creation"), 'P = Programa()\nfor p in (-1, 101):\n    P.levanta(ValueError, "desconto", p)\nigual(P.dentro(lambda: P.chama("desconto", 100)(80)), 0.0, "desconto(100)(80)")\nigual(P.dentro(lambda: P.chama("desconto", 0)(80)), 80.0, "desconto(0)(80)")')],
            [("Escreva um `def aplicar(preco):` **dentro** de `desconto`. Ela enxerga `porcentagem` sem receber.", "Write a `def aplicar(preco):` **inside** `desconto`. It can see `porcentagem` without receiving it."),
             ("Devolva a função, e não o resultado dela: `return aplicar`.", "Return the function, not its result: `return aplicar`."),
             ("O `if` com o `raise` fica antes do `def` de dentro.", "The `if` with the `raise` goes before the inner `def`.")],
            ("Cada chamada de `desconto` cria uma função nova, com a sua própria porcentagem guardada. Falhar na criação é um presente para quem usa: o erro aparece na linha onde foi cometido.",
             "Each call to `desconto` creates a new function, with its own percentage kept. Failing at creation is a gift to the user: the error shows up on the line where it was made."),
            outras=['''
            def desconto(porcentagem):
                if porcentagem < 0 or porcentagem > 100:
                    raise ValueError(porcentagem)
                return lambda preco: round(preco - preco * porcentagem / 100, 2)
            '''],
            erros=[('''
            def desconto(porcentagem):
                def aplicar(preco):
                    return round(preco * (100 - porcentagem) / 100, 2)
                return aplicar(30)
            ''', "sem parênteses"), ('''
            def desconto(porcentagem):
                return lambda p: round(p * porcentagem / 100, 2)
            ''', "Veio o valor do desconto"), ('''
            def desconto(porcentagem):
                def aplicar(p):
                    if not 0 <= porcentagem <= 100: raise ValueError
                    return round(p * (100 - porcentagem) / 100, 2)
                return aplicar
            ''', "deveria levantar")]),
        programa("a09.2", ("O decorador que estraga tudo", "The decorator that ruins everything"),
            ("""`contar` deveria contar quantas vezes cada função foi usada, em `funcao.usos`. Do jeito que está, a função decorada perde o resultado, o nome e os argumentos com nome. Conserte sem mexer em `emprestar`.""",
             """`contar` ("count") should count how many times each function was used, in `funcao.usos`. As it is, the decorated function loses its result, its name and its keyword arguments. Fix it without touching `emprestar` ("lend")."""),
            '''
            def contar(funcao):
                def nova(*args):
                    nova.usos += 1
                    funcao(*args)
                nova.usos = 0
                return nova

            @contar
            def emprestar(livro, dias=7):
                """Empresta um livro."""
                return f"{livro} por {dias} dias"

            print(emprestar("Torto Arado"))
            print(emprestar.__name__, emprestar.usos)
            ''',
            '''
            from functools import wraps

            def contar(funcao):
                @wraps(funcao)
                def nova(*args, **kwargs):
                    nova.usos += 1
                    return funcao(*args, **kwargs)
                nova.usos = 0
                return nova

            @contar
            def emprestar(livro, dias=7):
                """Empresta um livro."""
                return f"{livro} por {dias} dias"

            print(emprestar("Torto Arado"))
            print(emprestar.__name__, emprestar.usos)
            ''',
            [(("O resultado volta", "The result comes back"), '''
              P = Programa()
              @P.pega("contar")
              def f(a, b=1): 
                  "ajuda"
                  return a * b
              igual(P.dentro(lambda: f(6), "f(6), decorada"), 6, "f(6), com f decorada", (None, "A função rodou, mas o resultado se perdeu no caminho. Falta o `return` antes de `funcao(...)`.", "The function ran, but its result got lost on the way. The `return` before `funcao(...)` is missing."))
              igual(P.dentro(lambda: f(6, b=7), "f(6, b=7)"), 42, "f(6, b=7)")
              '''),
             (("Nome e documentação preservados", "Name and docstring kept"), '''
              P = Programa()
              @P.pega("contar")
              def renovar():
                  "Renova o prazo."
              igual((renovar.__name__, renovar.__doc__), ("renovar", "Renova o prazo."), "(renovar.__name__, renovar.__doc__)", (lambda v: v[0] != "renovar", "A função decorada se apresenta com outro nome. Use `@wraps(funcao)`, de `functools`, em cima da função de dentro.", "The decorated function introduces itself with another name. Use `@wraps(funcao)`, from `functools`, above the inner function."))
              '''),
             (("Cada função com a sua contagem", "Each function with its own count"), '''
              P = Programa()
              c = P.pega("contar")
              a, b = c(lambda x: x), c(lambda: 0)
              n = sorteio.randrange(3, 20)
              def f():
                  for i in range(n): a(i)
                  b()
              P.dentro(f, "a() várias vezes, b() uma vez")
              igual((a.usos, b.usos), (n, 1), "(a.usos, b.usos)")
              '''),
             (("Conta também as chamadas que falham", "Failing calls count too"), '''
              P = Programa()
              @P.pega("contar")
              def ruim(): raise KeyError("x")
              def f():
                  try: ruim()
                  except KeyError: return True
              exige(P.dentro(f, "ruim()"), "O erro da função decorada sumiu. O decorador não deve engolir erros.", "The decorated function's error vanished. The decorator must not swallow errors.")
              igual(ruim.usos, 1, "ruim.usos")
              ''')],
            [("São três consertos: devolver o resultado, aceitar `**kwargs` e manter a identidade.", "Three fixes: return the result, accept `**kwargs` and keep the identity."),
             ("`return funcao(*args, **kwargs)` resolve dois deles.", "`return funcao(*args, **kwargs)` solves two of them."),
             ("`from functools import wraps` e `@wraps(funcao)` na linha antes de `def nova`.", "`from functools import wraps` and `@wraps(funcao)` on the line before `def nova`.")],
            ("Este é o molde para guardar: `wraps`, `*args, **kwargs` e `return`. Qualquer decorador simples começa por ele.",
             "This is the template to keep: `wraps`, `*args, **kwargs` and `return`. Any simple decorator starts from it."),
            outras=['''
            import functools
            def contar(funcao):
                def nova(*a, **k):
                    nova.usos = nova.usos + 1
                    resultado = funcao(*a, **k)
                    return resultado
                functools.update_wrapper(nova, funcao)
                nova.usos = 0
                return nova
            '''],
            erros=[('''
            def contar(funcao):
                def nova(*args, **kwargs):
                    nova.usos += 1
                    funcao(*args, **kwargs)
                nova.usos = 0
                return nova
            ''', "Falta o `return`"), ('''
            def contar(funcao):
                def nova(*args, **kwargs):
                    nova.usos += 1
                    return funcao(*args, **kwargs)
                nova.usos = 0
                return nova
            ''', "se apresenta com outro nome"), ('''
            def contar(funcao):
                def nova(*args):
                    nova.usos += 1
                    return funcao(*args)
                nova.usos = 0
                return nova
            ''', "TypeError")]),
        escolha("a09.3", ("Decorar ou não?", "To decorate or not?"),
            ("""Qual destas necessidades combina **menos** com um decorador?""",
             """Which of these needs is the **worst** fit for a decorator?"""),
            [("Registrar quanto tempo cada uma das 60 funções levou, sem mexer no que elas fazem por dentro", "Recording how long each of the 60 functions took, without touching what they do inside",
              "É o uso clássico: o mesmo comportamento em volta de muitas funções diferentes.", "That is the classic use: the same behaviour around many different functions."),
             ("Exigir que a pessoa esteja logada antes de abrir qualquer uma das páginas da área do leitor", "Requiring the person to be signed in before opening any page of the reader's area",
              "Também combina: a conferência é igual para todas e acontece antes da função. Muitos sites em Python fazem assim.", "It fits too: the check is the same for all and happens before the function. Many Python sites do just that."),
             ("Mudar a regra da multa por atraso, que só existe em uma função e mudou por causa de uma lei", "Changing the late fee rule, which exists in a single function and changed because of a law", "", ""),
             ("Guardar por uma hora a resposta de consultas lentas que recebem sempre os mesmos argumentos", "Keeping for one hour the answer to slow queries that always receive the same arguments",
              "Combina bem: guardar resposta não depende do que a função calcula. É o próximo exercício, aliás.", "It fits well: keeping answers does not depend on what the function computes. It is the next exercise, in fact.")],
            2, ("""Decorador serve para o que se repete **em volta** e não depende do assunto. Regra de negócio de um lugar só fica na própria função, onde quem procura vai achar.""",
                """A decorator is for what repeats **around** functions and does not depend on their subject. A business rule that lives in one place stays in the function itself, where people will look for it.""")),
        programa("a09.4", ("Tentar de novo", "Try again"),
            ("""O catálogo nacional de livros cai toda hora. Escreva o decorador com parâmetro `tentar(vezes, em=Exception)`:\n\n- chama a função até `vezes` vezes no total;\n- se ela falhar com um erro do tipo `em`, tenta de novo; na última, deixa o erro **subir**;\n- erro de outro tipo sobe na primeira, sem repetir;\n- se der certo, devolve o resultado e para.""",
             """The national book catalogue goes down all the time. Write the decorator with a parameter `tentar(vezes, em=Exception)` ("try"):\n\n- it calls the function up to `vezes` times in total;\n- if it fails with an error of type `em`, it tries again; on the last one, it lets the error **climb**;\n- an error of another type climbs at once, with no retry;\n- if it works, it returns the result and stops."""),
            '''
            from functools import wraps

            def tentar(vezes, em=Exception):
                def decorador(funcao):
                    @wraps(funcao)
                    def nova(*args, **kwargs):
                        return funcao(*args, **kwargs)
                    return nova
                return decorador

            quedas = [ConnectionError("fora do ar"), ConnectionError("fora do ar")]

            @tentar(3, em=ConnectionError)
            def consultar(isbn):
                if quedas:
                    raise quedas.pop()
                return f"{isbn}: Torto Arado"

            print(consultar("978-65"))
            ''',
            '''
            from functools import wraps

            def tentar(vezes, em=Exception):
                def decorador(funcao):
                    @wraps(funcao)
                    def nova(*args, **kwargs):
                        for tentativa in range(1, vezes + 1):
                            try:
                                return funcao(*args, **kwargs)
                            except em:
                                if tentativa == vezes:
                                    raise
                    return nova
                return decorador

            quedas = [ConnectionError("fora do ar"), ConnectionError("fora do ar")]

            @tentar(3, em=ConnectionError)
            def consultar(isbn):
                if quedas:
                    raise quedas.pop()
                return f"{isbn}: Torto Arado"

            print(consultar("978-65"))
            ''',
            [(("Dá certo na terceira", "It works on the third"), '''
              P = Programa()
              n = {"c": 0}
              @P.dentro(lambda: P.pega("tentar")(3, em=ConnectionError), "tentar(3, em=ConnectionError)")
              def f(x, y=0):
                  n["c"] += 1
                  if n["c"] < 3: raise ConnectionError("fora")
                  return x + y
              igual(P.dentro(lambda: f(1, y=2), "f(1, y=2), que falha duas vezes"), 3, "f(1, y=2), que falha duas vezes", (None, "Deu certo, mas o resultado não voltou.", "It worked, but the result did not come back."))
              igual(n["c"], 3, "quantas vezes a função foi chamada")
              '''),
             (("Falha sempre: sobe na última", "Always fails: climbs on the last"), '''
              P = Programa()
              for k in (1, 4):
                  c, subiu = [], None
                  @P.pega("tentar")(k)
                  def f():
                      c.append(1); raise OSError("cabo")
                  try: r = P.dentro(lambda: _t(f), "f()")
                  except Falha: raise
                  exige(r == "OSError", f"Com {k} tentativa(s) falhando, o erro da última precisa subir, e a função terminou devolvendo algo. Quem chamou nunca saberia da falha.", f"With {k} failing attempt(s), the last error must climb, and the function ended returning something. The caller would never know it failed.", veio=r, esperado="OSError")
                  igual(len(c), k, f"tentar({k}): quantas chamadas", (k + 1, "`vezes` é o total de chamadas, e não o de repetições depois da primeira.", "`vezes` is the total number of calls, not the retries after the first."))
              '''),
             (("Outro tipo de erro não é repetido", "Another kind of error is not retried"), '''
              P = Programa()
              c = []
              @P.pega("tentar")(5, em=ConnectionError)
              def f():
                  c.append(1); raise ValueError("ISBN torto")
              igual(P.dentro(lambda: _t(f), "f(), com ValueError"), "ValueError", "f(), com ValueError")
              igual(len(c), 1, "chamadas com um erro que não é o combinado", (5, "A função insistiu num erro que não adianta repetir. Capture o tipo de `em`, e não `Exception`.", "The function insisted on an error that is pointless to retry. Catch the type in `em`, not `Exception`."))
              '''),
             (("Acerto de primeira chama uma vez só", "Success at once calls it only once"), '''
              P = Programa()
              c = []
              @P.pega("tentar")(5)
              def buscar():
                  c.append(1); return 0
              igual(P.dentro(buscar, "buscar()"), 0, "buscar(), que devolve 0", (lambda v: v is None, "O resultado 0 foi tratado como falha. Só exceção é falha.", "The result 0 was treated as a failure. Only an exception is a failure."))
              igual(len(c), 1, "chamadas quando dá certo de primeira", (5, "Deu certo e continuou chamando. O `return` dentro do `try` encerra o laço.", "It worked and kept calling. A `return` inside the `try` ends the loop."))
              igual(buscar.__name__, "buscar", "buscar.__name__")
              ''')],
            [("As três camadas já estão no código. Só a de dentro precisa mudar.", "The three layers are already in the code. Only the inner one has to change."),
             ("Um `for` com `vezes` voltas e, dentro, `try: return funcao(...)`. O `return` já encerra o laço.", "A `for` with `vezes` rounds and, inside, `try: return funcao(...)`. The `return` already ends the loop."),
             ("No `except em:`, se for a última volta, `raise` sozinho relança o mesmo erro.", "In `except em:`, if it is the last round, a bare `raise` raises the same error again.")],
            ("Repetir só ajuda em falhas passageiras, como rede. Repetir um cadastro ou um pagamento pode fazer a mesma coisa duas vezes; por isso `em` existe, e por isso a missão da API volta ao assunto com espera entre as tentativas.",
             "Retrying only helps with passing failures, such as the network. Retrying a registration or a payment may do the same thing twice; that is why `em` exists, and why the API mission returns to the subject with a wait between attempts."),
            preparo='''
            def _t(f):
                try: return f()
                except (OSError, ValueError) as e: return type(e).__name__
            ''',
            outras=['''
            import functools
            def tentar(vezes, em=Exception):
                def dec(f):
                    @functools.wraps(f)
                    def g(*a, **k):
                        restam = vezes
                        while True:
                            restam -= 1
                            try:
                                r = f(*a, **k)
                            except em:
                                if not restam:
                                    raise
                            else:
                                return r
                    return g
                return dec
            '''],
            erros=[('''
            def tentar(vezes, em=Exception):
                def d(f):
                    def n(*a, **k):
                        for _ in range(vezes):
                            try: return f(*a, **k)
                            except em: pass
                    return n
                return d
            ''', "nunca saberia da falha"), ('''
            def tentar(vezes, em=Exception):
                def d(f):
                    def n(*a, **k):
                        for i in range(vezes):
                            try: return f(*a, **k)
                            except Exception:
                                if i == vezes - 1: raise
                    return n
                return d
            ''', "não adianta repetir"), ('''
            def tentar(vezes, em=Exception):
                def d(f):
                    def n(*a, **k):
                        for i in range(vezes + 1):
                            try: return f(*a, **k)
                            except em:
                                if i == vezes: raise
                    return n
                return d
            ''', "total de chamadas")]),
        programa("a09.5", ("Memória com prazo", "Memory with an expiry date"),
            ("""Escreva o decorador `guardar(segundos, relogio)`. Na primeira chamada com certos argumentos, ele calcula e guarda o resultado; nas seguintes com os **mesmos** argumentos, devolve o guardado, até passarem `segundos` desde o cálculo. A partir daí, calcula de novo.\n\n`relogio` é uma função que devolve o instante atual em segundos. Ela vem de fora para o teste poder adiantar o tempo sem esperar. Erros não são guardados. `f(1, b=2)` e `f(1, b=3)` são chamadas diferentes.""",
             """Write the decorator `guardar(segundos, relogio)` ("keep"). On the first call with given arguments, it computes and keeps the result; on later calls with the **same** arguments, it returns what it kept, until `segundos` seconds have passed since it was computed. From then on, it computes again.\n\n`relogio` ("clock") is a function that returns the current instant in seconds. It comes from outside so that the test can move time forward without waiting. Errors are not kept. `f(1, b=2)` and `f(1, b=3)` are different calls."""),
            '''
            # escreva guardar(segundos, relogio)

            ''',
            '''
            from functools import wraps

            def guardar(segundos, relogio):
                def decorador(funcao):
                    memoria = {}

                    @wraps(funcao)
                    def nova(*args, **kwargs):
                        chave = (args, tuple(sorted(kwargs.items())))
                        agora = relogio()
                        if chave in memoria:
                            quando, resultado = memoria[chave]
                            if agora - quando < segundos:
                                return resultado
                        resultado = funcao(*args, **kwargs)
                        memoria[chave] = (agora, resultado)
                        return resultado
                    return nova
                return decorador

            hora = [0]

            @guardar(60, relogio=lambda: hora[0])
            def consultar(isbn):
                print("consultou de verdade")
                return isbn.upper()

            print(consultar("a1"), consultar("a1"))
            hora[0] = 61
            print(consultar("a1"))
            ''',
            [(("Não calcula de novo dentro do prazo", "Does not compute again within the time limit"), '''
              P = Programa(); f, c, h = novo(P, 60)
              v = P.dentro(lambda: [f(2), f(2), f(2)], "f(2) três vezes seguidas")
              igual(v, [4, 4, 4], "f(2) três vezes seguidas")
              igual(len(c), 1, "quantas vezes a função original rodou", (3, "A função original rodou nas três vezes: o resultado não está sendo guardado, ou a memória nasce de novo a cada chamada.", "The original function ran all three times: the result is not being kept, or the memory is born again at each call."))
              '''),
             (("Argumentos diferentes, respostas diferentes", "Different arguments, different answers"), '''
              P = Programa(); f, c, h = novo(P, 60)
              v = P.dentro(lambda: [f(1), f(3), f(1, b=5), f(1, b=7), f(1)], "f(1), f(3), f(1, b=5), f(1, b=7), f(1)")
              igual(v, [2, 6, 5, 7, 2], "[f(1), f(3), f(1, b=5), f(1, b=7), f(1)]", ([2, 2, 2, 2, 2], "Toda chamada recebe o primeiro resultado. A chave da memória precisa incluir os argumentos.", "Every call gets the first result. The memory key must include the arguments."), (lambda x: x[2] == x[3] or x[2] == 2, "Os argumentos com nome ficaram fora da chave.", "The keyword arguments were left out of the key."))
              '''),
             (("O prazo vence e renova", "The time limit expires and renews"), '''
              P = Programa(); f, c, h = novo(P, 60)
              def r():
                  marcas = []
                  for t in (0, 59, 60, 119, 120):
                      h[0] = t; f(1); marcas.append(len(c))
                  return marcas
              igual(P.dentro(r, "f(1) nos instantes 0, 59, 60, 119 e 120, com prazo de 60"), [1, 1, 2, 2, 3], "cálculos acumulados nos instantes 0, 59, 60, 119 e 120, com prazo de 60",
                    ([1, 1, 1, 1, 1], "O resultado nunca vence. Guarde também o instante em que ele foi calculado.", "The result never expires. Keep the instant when it was computed too."), ([1, 1, 1, 2, 2], "Aos 60 segundos o prazo já passou: o guardado vale enquanto a idade for **menor** que `segundos`.", "At 60 seconds the time is up: what was kept is valid while its age is **less** than `segundos`."), ([1, 1, 2, 3, 4], "Depois de recalcular, o instante guardado não foi atualizado.", "After recomputing, the stored instant was not updated."), ([1, 1, 1, 1, 2], "O prazo está sendo renovado a cada leitura. Ele conta desde o **cálculo**.", "The time limit is being renewed at each read. It counts from the **computation**."))
              '''),
             (("Resultado None também se guarda; erro, não", "A None result is kept too; an error is not"), '''
              P = Programa(); g, c, h = P.pega("guardar"), [], [0]
              @g(9, relogio=lambda: h[0])
              def nada(): c.append(1)
              P.dentro(lambda: (nada(), nada()), "nada() duas vezes")
              igual(len(c), 1, "cálculos de uma função que devolve None", (2, "`None` é um resultado válido, e foi confundido com \\"não está guardado\\". Pergunte se a chave existe.", "`None` is a valid result, and it was mistaken for \\"not kept\\". Ask whether the key exists."))
              d = []
              @g(9, relogio=lambda: h[0])
              def pane():
                  d.append(1)
                  if len(d) == 1: raise OSError("x")
                  return "ok"
              def r():
                  try: pane()
                  except OSError: pass
                  return pane()
              igual(P.dentro(r, "pane(), que falha só na primeira"), "ok", "segunda chamada de pane(), que falha só na primeira")
              igual(nada.__name__, "nada", "nada.__name__")
              ''')],
            [("São três camadas, e a memória (um dicionário) nasce na do meio: uma para cada função decorada.", "There are three layers, and the memory (a dictionary) is born in the middle one: one for each decorated function."),
             ("A chave precisa caber num dicionário: `(args, tuple(sorted(kwargs.items())))`.", "The key must fit in a dictionary: `(args, tuple(sorted(kwargs.items())))`."),
             ("Guarde o par `(instante, resultado)` e compare `relogio() - instante < segundos`.", "Keep the pair `(instant, result)` and compare `relogio() - instant < segundos`.")],
            ("Receber o relógio de fora é um truque de gente experiente: o teste de um prazo de 60 segundos roda em um milésimo. Sem prazo, a biblioteca já traz pronto: `functools.cache` e `functools.lru_cache`.",
             "Receiving the clock from outside is a trick of experienced people: the test of a 60-second limit runs in a millisecond. Without an expiry, the library already has it ready: `functools.cache` and `functools.lru_cache`."),
            sozinho=True,
            preparo='''
            def novo(P, s):
                c, h = [], [0]
                @P.dentro(lambda: P.pega("guardar")(s, relogio=lambda: h[0]), f"guardar({s}, relogio=...)")
                def f(a, b=2):
                    c.append((a, b)); return a * b
                return f, c, h
            ''',
            outras=['''
            from functools import wraps
            def guardar(segundos, relogio):
                def dec(f):
                    vence, valor = {}, {}
                    @wraps(f)
                    def g(*a, **k):
                        ch = (a, frozenset(k.items()))
                        if relogio() >= vence.get(ch, float("-inf")):
                            valor[ch] = f(*a, **k)
                            vence[ch] = relogio() + segundos
                        return valor[ch]
                    return g
                return dec
            '''],
            erros=[('''
            def guardar(segundos, relogio):
                def dec(f):
                    m = {}
                    def g(*a, **k):
                        if a not in m: m[a] = f(*a, **k)
                        return m[a]
                    return g
                return dec
            ''', "ficaram fora da chave"), ('''
            def guardar(segundos, relogio):
                def dec(f):
                    m = {}
                    def g(*a, **k):
                        c = (a, tuple(k.items()))
                        if c not in m: m[c] = f(*a, **k)
                        return m[c]
                    return g
                return dec
            ''', "nunca vence"), ('''
            def guardar(segundos, relogio):
                def dec(f):
                    m = {}
                    def g(*a, **k):
                        c = (a, tuple(k.items()))
                        if c not in m or relogio() - m[c][0] > segundos: m[c] = (relogio(), f(*a, **k))
                        return m[c][1]
                    return g
                return dec
            ''', "o prazo já passou")]),
    ],
    ("""Cada decorador esconde um passo. Com três empilhados, a ordem importa (o de baixo veste primeiro) e o traceback fica mais fundo. E a memória do último exercício cresce para sempre: numa aplicação real, limite o tamanho, como o `lru_cache(maxsize=...)`.""",
     """Each decorator hides a step. With three stacked, the order matters (the bottom one dresses first) and the traceback gets deeper. And the memory in the last exercise grows forever: in a real application, limit its size, as `lru_cache(maxsize=...)` does."""),
    ("""Frameworks como Flask, FastAPI e pytest são feitos de decoradores: `@app.get("/livros")` registra a sua função para aquele endereço. Quem entende as três camadas deixa de achar que é mágica.""",
     """Frameworks such as Flask, FastAPI and pytest are made of decorators: `@app.get("/books")` registers your function for that address. Once you understand the three layers, it stops looking like magic."""),
    pontes=[("/code-fauna/", ("Decoradores que viram endereços de uma API: Ant.api, na Code Fauna", "Decorators that become API addresses: Ant.api, on Code Fauna"))],
    fontes=[("https://docs.python.org/3.12/glossary.html#term-decorator", "docs.python.org · decorator"), ("https://docs.python.org/3.12/library/functools.html", "docs.python.org · functools")])
