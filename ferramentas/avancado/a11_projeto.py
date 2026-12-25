from .base import C, N, T, escolha, missao, programa

missao(
    "a11", "oficina", 9, 50,
    ("Do script ao projeto", "From script to project"),
    ("módulos, import, main, organização e qualidade", "modules, import, main, structure and quality"),
    ("""O programa que calcula a conta de luz solidária de um bairro nasceu com 30 linhas. Hoje tem 900, tudo em `programa.py`, com a tarifa escrita em sete lugares diferentes. Quando ela mudou, seis foram trocadas. Dividir em arquivos com nome e responsabilidade é o que permite outra pessoa mexer sem quebrar.""",
     """The program that computes a neighbourhood's community power bill was born with 30 lines. Today it has 900, all in `programa.py`, with the rate written in seven different places. When it changed, six were replaced. Splitting into files with a name and a responsibility is what lets someone else make changes without breaking things."""),
    [
        T("""Todo arquivo `.py` é um **módulo**. `import tarifa` executa o arquivo `tarifa.py` uma vez e dá acesso ao que ele tem: `tarifa.calcular(...)`. `from tarifa import calcular` traz só o nome. Uma pasta com módulos é um **pacote**, e o caminho usa ponto: `from luz.tarifa import calcular`.""",
          """Every `.py` file is a **module**. `import tarifa` runs the file `tarifa.py` once and gives you access to what it holds: `tarifa.calcular(...)`. `from tarifa import calcular` brings only the name. A folder with modules is a **package**, and the path uses dots: `from luz.tarifa import calcular`."""),
        T("""Importar **executa** o arquivo. Se ele tem `print` ou `input()` soltos, eles rodam na hora do `import`, até nos testes. Por isso a parte que age fica atrás deste portão: `__name__` vale `"__main__"` só no arquivo que você mandou rodar.""",
          """Importing **runs** the file. If it has loose `print` or `input()` calls, they run at `import` time, even in the tests. That is why the part that acts stays behind this gate: `__name__` is `"__main__"` only in the file you asked to run."""),
        C('''
            TARIFA = 0.92

            def conta(kwh: float) -> float:
                """Valor da conta em reais, com 2 casas."""
                return round(kwh * TARIFA, 2)

            def main() -> None:
                print(f"100 kWh custam R$ {conta(100):.2f}")

            if __name__ == "__main__":
                main()
          ''', "100 kWh custam R$ 92.00", ("Rodado direto, mostra a conta. Importado por outro arquivo, só entrega `conta` e `TARIFA`, em silêncio.", "Run directly, it prints the bill. Imported by another file, it just hands over `conta` and `TARIFA`, in silence.")),
        T("""Um projeto pequeno costuma ter esta forma. O `pyproject.toml` diz o nome, a versão mínima do Python e de quais pacotes ele depende. O **ambiente virtual** (`python -m venv .venv`) guarda esses pacotes numa pasta só do projeto, para um não atrapalhar o outro.""",
          """A small project usually has this shape. `pyproject.toml` states the name, the minimum Python version and which packages it depends on. The **virtual environment** (`python -m venv .venv`) keeps those packages in a folder that belongs only to the project, so that one does not disturb another."""),
        C('''
            conta-de-luz/
                pyproject.toml
                README.md
                luz/
                    __init__.py
                    tarifa.py
                    relatorio.py
                    __main__.py
                tests/
                    test_tarifa.py
          ''', conferir=False, legenda=("Com `__main__.py`, o pacote roda com `python -m luz`.", "With `__main__.py`, the package runs with `python -m luz`.")),
        N("""`venv`, `pip`, `git` e `ruff` rodam no seu computador, e não aqui no navegador. Nesta missão você organiza os arquivos de verdade, e a última prova mede o código com regras parecidas com as do `ruff`: função sem documentação, `import` sobrando, número solto.""",
          """`venv`, `pip`, `git` and `ruff` run on your computer, not here in the browser. In this mission you organise the files for real, and the last check measures the code with rules similar to `ruff`'s: a function without a docstring, a leftover `import`, a loose number."""),
    ],
    [
        programa("a11.1", ("Dois arquivos, uma responsabilidade cada", "Two files, one responsibility each"),
            ("""Mova a conta para `tarifa.py` e deixe em `programa.py` só a conversa com a pessoa. `tarifa.py` precisa ter `BANDEIRAS` (o dicionário) e `conta(kwh, bandeira)`; `programa.py` importa e mostra. A tela tem de continuar igual.""",
             """Move the calculation to `tarifa.py` and leave only the conversation with the person in `programa.py`. `tarifa.py` must have `BANDEIRAS` (the dictionary of surcharge levels) and `conta(kwh, bandeira)` ("bill"); `programa.py` imports it and prints. The screen has to stay the same."""),
            {"programa.py": '''
            BANDEIRAS = {"verde": 0.80, "amarela": 0.82, "vermelha": 0.87}

            kwh = float(input())
            bandeira = input()
            valor = round(kwh * BANDEIRAS[bandeira], 2)
            print(f"R$ {valor:.2f}")
            ''', "tarifa.py": '''
            # a conta vem para cá
            '''},
            {"programa.py": '''
            from tarifa import conta

            kwh = float(input())
            bandeira = input()
            print(f"R$ {conta(kwh, bandeira):.2f}")
            ''', "tarifa.py": '''
            BANDEIRAS = {"verde": 0.80, "amarela": 0.82, "vermelha": 0.87}

            def conta(kwh, bandeira):
                return round(kwh * BANDEIRAS[bandeira], 2)
            '''},
            [(("A tela continua igual", "The screen stays the same"), '''
              for k, b, t in [(100, "verde", .8), (250.5, "vermelha", .87), (sorteio.randrange(900), "amarela", .82)]:
                  mostra(programa(entrada=[k, b]), [f"R$ {round(float(k) * t, 2):.2f}"])
              '''),
             (("tarifa.py funciona sozinho", "tarifa.py works on its own"), '''
              P = Programa("tarifa.py")
              P.caso("conta", [100, "verde"], 80.0)
              P.caso("conta", [10, "vermelha"], 8.7)
              exige(P.tem("BANDEIRAS"), "`BANDEIRAS` precisa morar em `tarifa.py`, junto da conta que a usa.", "`BANDEIRAS` must live in `tarifa.py`, next to the calculation that uses it.")
              exige(not P.r.saida, "Importar `tarifa.py` escreveu na tela. Um módulo de contas não conversa.", "Importing `tarifa.py` printed something. A calculation module does not talk.")
              '''),
             (("A tarifa está escrita num lugar só", "The rate is written in one place only"), '''
              exige(not any(isinstance(n, ast.Constant) and n.value in (.8, .82, .87) for n in ast.walk(arvore("programa.py"))), "Os valores da tarifa continuam em `programa.py`. Quando mudarem, serão dois lugares para lembrar.", "The rates are still in `programa.py`. When they change, there will be two places to remember.")
              r = programa(entrada=[100, "verde"], arquivos={"tarifa.py": "BANDEIRAS = {'verde': 1}\\ndef conta(kwh, bandeira):\\n    return 7\\n"})
              mostra(r, ["R$ 7.00"], (lambda v: True, "`programa.py` não está usando a função `conta` do outro arquivo.", "`programa.py` is not using the `conta` function from the other file."))
              ''')],
            [("Recorte `BANDEIRAS` para `tarifa.py` e escreva ali uma função que recebe `kwh` e `bandeira`.", "Cut `BANDEIRAS` into `tarifa.py` and write a function there that receives `kwh` and `bandeira`."),
             ("No topo de `programa.py`: `from tarifa import conta`. Sem `.py` no nome.", "At the top of `programa.py`: `from tarifa import conta`. No `.py` in the name.")],
            ("Agora dá para testar a conta sem digitar nada, e trocar o `input` por uma página da web sem tocar nela. É o ganho de separar quem calcula de quem conversa.",
             "Now you can test the calculation without typing anything, and replace `input` with a web page without touching it. That is the gain of separating who computes from who talks."),
            entrada=[100, "amarela"],
            outras=[{"programa.py": "import tarifa\n\nkwh, cor = float(input()), input()\nprint(\"R$\", format(tarifa.conta(kwh, cor), \".2f\"))\n", "tarifa.py": "BANDEIRAS = dict(verde=0.80, amarela=0.82, vermelha=0.87)\n\nconta = lambda kwh, bandeira: round(kwh * BANDEIRAS[bandeira], 2)\n"}],
            erros=[({"programa.py": "from tarifa import *\nkwh = float(input())\nb = input()\nprint(f\"R$ {conta(kwh, b):.2f}\")\n", "tarifa.py": "def conta(kwh, bandeira):\n    return round(kwh * {'verde': .8, 'amarela': .82, 'vermelha': .87}[bandeira], 2)\n"}, "`BANDEIRAS` precisa morar"),
                   ({"tarifa.py": "BANDEIRAS = {'verde': 0.80, 'amarela': 0.82, 'vermelha': 0.87}\ndef conta(kwh, bandeira):\n    return round(kwh * BANDEIRAS[bandeira], 2)\n"}, "continuam em `programa.py`"),
                   ({"programa.py": "from tarifa.py import conta\nprint(conta(1, 'verde'))\n"}, "ModuleNotFoundError")]),
        programa("a11.2", ("O módulo que fala demais", "The module that talks too much"),
            ("""`teste.py` só queria a função `media`, e ao importar `medidas.py` ganhou um relatório na tela e uma parada esperando `input()`. Conserte `medidas.py`: importado, fica em silêncio; rodado direto, continua fazendo o mesmo de antes.""",
             """`teste.py` only wanted the function `media` ("average"), and when it imported `medidas.py` it got a report on the screen and a stop waiting for `input()`. Fix `medidas.py`: imported, it stays silent; run directly, it still does the same as before."""),
            {"medidas.py": '''
            def media(valores):
                return sum(valores) / len(valores)

            print("Relatório de consumo")
            valores = [float(x) for x in input().split()]
            print(f"média: {media(valores):.1f}")
            '''},
            {"medidas.py": '''
            def media(valores):
                return sum(valores) / len(valores)

            def main():
                print("Relatório de consumo")
                valores = [float(x) for x in input().split()]
                print(f"média: {media(valores):.1f}")

            if __name__ == "__main__":
                main()
            '''},
            [(("Importar não escreve nem pergunta", "Importing neither prints nor asks"), '''
              r = rodar(principal="teste.py")
              if r.erro and r.erro["tipo"] == "EOFError":
                  raise Falha("Ao ser importado, `medidas.py` ainda para num `input()`. Ele precisa ficar atrás do `if __name__ == \\"__main__\\":`.", "When imported, `medidas.py` still stops at an `input()`. It must stay behind `if __name__ == \\"__main__\\":`.", erro=r.erro)
              mostra(programa(principal="teste.py"), ["teste ok"], (lambda v: len(v) > 1, "O `import` ainda escreve na tela.", "The `import` still prints to the screen."))
              '''),
             (("Rodado direto, faz o mesmo", "Run directly, it does the same"), '''
              mostra(programa(entrada=["10 20 33"]), ["Relatório de consumo", "média: 21.0"], ([], "Rodado direto, o programa não faz mais nada. `__name__` vale `\\"__main__\\"`, com dois sublinhados de cada lado, e `main()` precisa ser chamada.", "Run directly, the program no longer does anything. `__name__` is `\\"__main__\\"`, with two underscores on each side, and `main()` must be called."))
              '''),
             (("media continua à disposição", "media is still available"), 'P = Programa()\nP.caso("media", [[1, 2, 6]], 3.0)')],
            [("Junte as três últimas linhas numa função `main()`.", "Gather the last three lines into a `main()` function."),
             ("Embaixo de tudo: `if __name__ == \"__main__\":` e, dentro, `main()`.", "At the very bottom: `if __name__ == \"__main__\":` and, inside, `main()`.")],
            ("Todo módulo que também serve de programa termina com essas duas linhas. Com elas, o mesmo arquivo serve à pessoa no terminal e ao teste automático.",
             "Every module that is also a program ends with those two lines. With them, the same file serves the person at the terminal and the automated test."),
            fixos={"teste.py": '''
            from medidas import media

            assert media([2, 4]) == 3
            print("teste ok")
            '''}, principal="medidas.py", entrada=["10 20 33"],
            outras=[{"medidas.py": "def media(valores):\n    return sum(valores) / len(valores)\n\nif __name__ == \"__main__\":\n    print(\"Relatório de consumo\")\n    v = list(map(float, input().split()))\n    print(f\"média: {media(v):.1f}\")\n"}],
            erros=[({"medidas.py": "def media(v):\n    return sum(v) / len(v)\n\ndef main():\n    print(\"Relatório de consumo\")\n    v = [float(x) for x in input().split()]\n    print(f\"média: {media(v):.1f}\")\n"}, "não faz mais nada"),
                   ({"medidas.py": "def media(v):\n    return sum(v) / len(v)\n\nprint(\"Relatório de consumo\")\nif __name__ == \"__main__\":\n    v = [float(x) for x in input().split()]\n    print(f\"média: {media(v):.1f}\")\n"}, "ainda escreve na tela")]),
        escolha("a11.3", ("Funciona na minha máquina", "It works on my machine"),
            ("""O projeto usa `pandas`. No computador de quem escreveu roda; no da colega aparece `ModuleNotFoundError`, e no servidor o pandas é de outra versão e uma função mudou de nome. Que combinado evita os dois problemas?""",
             """The project uses `pandas`. It runs on the author's computer; on a colleague's it says `ModuleNotFoundError`, and on the server pandas is another version and a function changed name. Which agreement avoids both problems?"""),
            [("Escrever no README \"instale o pandas\", e cada pessoa instala no Python geral do computador dela", "Write \"install pandas\" in the README, and each person installs it in their computer's general Python",
              "Resolve o primeiro e não o segundo: cada um instala a versão do dia, e dois projetos na mesma máquina brigam.", "It solves the first and not the second: everyone installs the version of the day, and two projects on the same machine clash."),
             ("Copiar a pasta do pandas para dentro do projeto, assim a versão certa viaja junto com o código", "Copy the pandas folder into the project, so the right version travels along with the code",
              "Os pacotes têm partes compiladas para cada sistema: a pasta copiada do Windows não roda no servidor Linux.", "Packages have parts compiled for each system: a folder copied from Windows does not run on the Linux server."),
             ("Declarar o pandas com a versão no `pyproject.toml` e instalar num ambiente virtual do projeto", "Declare pandas with its version in `pyproject.toml` and install it in a virtual environment for the project", "", ""),
             ("Trocar todo `import pandas` por um `try`, que instala o pacote sozinho quando ele estiver faltando", "Replace every `import pandas` with a `try` that installs the package by itself when it is missing",
              "Um programa que instala coisas ao rodar é difícil de prever, falha sem internet e continua sem dizer qual versão.", "A program that installs things while running is hard to predict, fails without internet and still does not say which version.")],
            2, ("""O arquivo diz **o que** o projeto precisa, e o ambiente virtual garante que só ele use aquilo. Para repetir a instalação exata, com as dependências das dependências, há arquivos de trava, como o `uv.lock` ou um `requirements.txt` gerado com `pip freeze`.""",
                """The file says **what** the project needs, and the virtual environment makes sure only it uses that. To repeat the exact installation, with the dependencies of the dependencies, there are lock files, such as `uv.lock` or a `requirements.txt` made with `pip freeze`.""")),
        programa("a11.4", ("Um importa o outro, que importa o um", "One imports the other, which imports the one"),
            ("""Rode: `ImportError ... (most likely due to a circular import)`. `morador.py` precisa de `casa.py`, que precisa de `morador.py`. O que os dois dividem é a função `reais`. Crie um terceiro módulo, `formato.py`, com ela, e desfaça o nó. Não junte tudo num arquivo só, nem esconda o `import` dentro de uma função.""",
             """Run it: `ImportError ... (most likely due to a circular import)`. `morador.py` (resident) needs `casa.py` (house), which needs `morador.py`. What both share is the function `reais`. Create a third module, `formato.py`, with it, and untie the knot. Do not merge everything into one file, nor hide the `import` inside a function."""),
            {"programa.py": '''
            from morador import resumo

            print(resumo("Ana", 120.5, 3))
            ''', "morador.py": '''
            from casa import divisao

            def reais(valor):
                return f"R$ {valor:.2f}".replace(".", ",")

            def resumo(nome, conta, pessoas):
                return f"{nome}: {reais(conta)} ({divisao(conta, pessoas)} por pessoa)"
            ''', "casa.py": '''
            from morador import reais

            def divisao(conta, pessoas):
                return reais(conta / pessoas)
            ''', "formato.py": '''
            # o que os dois dividem vem para cá
            '''},
            {"programa.py": '''
            from morador import resumo

            print(resumo("Ana", 120.5, 3))
            ''', "morador.py": '''
            from casa import divisao
            from formato import reais

            def resumo(nome, conta, pessoas):
                return f"{nome}: {reais(conta)} ({divisao(conta, pessoas)} por pessoa)"
            ''', "casa.py": '''
            from formato import reais

            def divisao(conta, pessoas):
                return reais(conta / pessoas)
            ''', "formato.py": '''
            def reais(valor):
                return f"R$ {valor:.2f}".replace(".", ",")
            '''},
            [(("O programa roda", "The program runs"), 'mostra(programa(), ["Ana: R$ 120,50 (R$ 40,17 por pessoa)"])'),
             (("Cada módulo carrega sozinho, em qualquer ordem", "Each module loads on its own, in any order"), '''
              for n in ("formato.py", "casa.py", "morador.py"):
                  r = rodar(principal=n)
                  if r.erro: raise Falha(f"`{n}` não carrega quando é o primeiro a ser importado: o nó continua, só mudou de lugar.", f"`{n}` does not load when it is imported first: the knot is still there, it just moved.", erro=r.erro)
              Programa("formato.py").caso("reais", [1234.5], "R$ 1234,50")
              Programa("casa.py").caso("divisao", [90, 4], "R$ 22,50")
              '''),
             (("Os imports ficam no topo e num sentido só", "Imports stay at the top and go one way only"), '''
              quem = {}
              for n in ("formato", "casa", "morador"):
                  a = arvore(n + ".py")
                  topo = [x for x in a.body if isinstance(x, (ast.Import, ast.ImportFrom))]
                  todos = [x for x in ast.walk(a) if isinstance(x, (ast.Import, ast.ImportFrom))]
                  exige(len(topo) == len(todos), f"Em `{n}.py` há um `import` dentro de uma função. Isso adia o erro, mas o nó continua lá.", f"In `{n}.py` there is an `import` inside a function. That postpones the error, but the knot is still there.")
                  quem[n] = {x.module if isinstance(x, ast.ImportFrom) else x.names[0].name for x in todos}
              exige(not quem["formato"] & {"casa", "morador"}, "`formato.py` não pode depender dos outros dois: ele é a base.", "`formato.py` may not depend on the other two: it is the base.")
              exige("morador" not in quem["casa"], "`casa.py` ainda importa `morador.py`.", "`casa.py` still imports `morador.py`.")
              exige(sum(any(isinstance(x, ast.FunctionDef) and x.name == "reais" for x in ast.walk(arvore(n + ".py"))) for n in quem) == 1, "A função `reais` está escrita em mais de um arquivo. Copiar desfaz o nó, mas cria duas verdades.", "The function `reais` is written in more than one file. Copying unties the knot, but creates two truths.")
              ''')],
            [("Desenhe as setas: morador → casa → morador. Qual função provoca a volta?", "Draw the arrows: morador → casa → morador. Which function causes the way back?"),
             ("Mova `reais` para `formato.py`. Os dois passam a importar dali, e `formato.py` não importa ninguém.", "Move `reais` to `formato.py`. Both now import from there, and `formato.py` imports nobody.")],
            ("Import em círculo quase sempre diz que há uma peça comum sem casa própria. As setas de um projeto saudável vão num sentido só: da tela para as regras, das regras para as ferramentas.",
             "A circular import almost always says there is a shared part without a home of its own. The arrows of a healthy project go one way only: from the screen to the rules, from the rules to the tools."),
            outras=[{"morador.py": "import casa\nimport formato\n\ndef resumo(nome, conta, pessoas):\n    parte = casa.divisao(conta, pessoas)\n    return f\"{nome}: {formato.reais(conta)} ({parte} por pessoa)\"\n", "casa.py": "import formato\n\ndef divisao(conta, pessoas):\n    return formato.reais(conta / pessoas)\n", "formato.py": "def reais(valor):\n    return \"R$ \" + format(valor, \".2f\").replace(\".\", \",\")\n"}],
            erros=[({"morador.py": "def reais(valor):\n    return f\"R$ {valor:.2f}\".replace(\".\", \",\")\n\ndef resumo(nome, conta, pessoas):\n    from casa import divisao\n    return f\"{nome}: {reais(conta)} ({divisao(conta, pessoas)} por pessoa)\"\n", "formato.py": "from morador import reais\n"}, "dentro de uma função"),
                   ({"casa.py": "def reais(valor):\n    return f\"R$ {valor:.2f}\".replace(\".\", \",\")\n\ndef divisao(conta, pessoas):\n    return reais(conta / pessoas)\n", "formato.py": "from casa import reais\n"}, "não pode depender")]),
        programa("a11.5", ("A reforma", "The renovation"),
            ("""`programa.py` funciona e ninguém quer mexer nele. Reforme **sem mudar o que ele mostra**: uma tela diferente em um único espaço reprova. Regras da casa, parecidas com as do `ruff`:\n\n- pelo menos 3 arquivos, com as contas fora de `programa.py`;\n- toda função com documentação, tipos nos parâmetros e no retorno, e no máximo 15 linhas;\n- `0.92`, `0.35` e `30` com nome: só aparecem em constantes MAIÚSCULAS, uma para cada sentido;\n- nenhum `import` sem uso, nada de `import *`, e `if __name__ == "__main__":` no programa.""",
             """`programa.py` works and nobody wants to touch it. Renovate it **without changing what it prints**: a screen that differs by a single space fails. House rules, similar to `ruff`'s:\n\n- at least 3 files, with the calculations out of `programa.py`;\n- every function with a docstring, types on the parameters and on the return, and at most 15 lines;\n- `0.92`, `0.35` and `30` get a name: they only appear in UPPERCASE constants, one for each meaning;\n- no unused `import`, no `import *`, and `if __name__ == "__main__":` in the program."""),
            {"programa.py": '''
            import json
            import sys

            n = int(input())
            t = 0
            m = -1
            nm = ""
            for i in range(n):
                p = input().split(";")
                k = float(p[1])
                if k <= 30:
                    v = k * 0.35
                else:
                    v = 30 * 0.35 + (k - 30) * 0.92
                print(p[0].strip().title() + " | " + str(int(k)) + " kWh | R$ " + format(v, ".2f"))
                t = t + v
                if v > m:
                    m = v
                    nm = p[0].strip().title()
            print("-" * 30)
            print("Total: R$ " + format(t, ".2f"))
            if n > 0:
                print("Maior: " + nm)
            ''', "tarifa.py": '''
            # contas e constantes
            ''', "relatorio.py": '''
            # como cada linha aparece
            '''},
            {"programa.py": '''
            """Conta de luz solidária do bairro."""
            from relatorio import linha, rodape
            from tarifa import valor_da_conta

            def ler_casa() -> tuple[str, float]:
                """Lê uma casa digitada como `nome;kwh`."""
                nome, kwh = input().split(";")
                return nome.strip().title(), float(kwh)

            def main() -> None:
                """Lê as casas, mostra uma linha para cada e o rodapé."""
                valores: list[tuple[str, float]] = []
                for _ in range(int(input())):
                    nome, kwh = ler_casa()
                    valor = valor_da_conta(kwh)
                    valores.append((nome, valor))
                    print(linha(nome, kwh, valor))
                print(rodape(valores))

            if __name__ == "__main__":
                main()
            ''', "tarifa.py": '''
            """Regras de cobrança: a faixa social paga menos."""
            FAIXA_SOCIAL = 30
            TARIFA_SOCIAL = 0.35
            TARIFA_CHEIA = 0.92

            def valor_da_conta(kwh: float) -> float:
                """Devolve o valor em reais, com desconto até o fim da faixa social."""
                social = min(kwh, FAIXA_SOCIAL)
                return social * TARIFA_SOCIAL + (kwh - social) * TARIFA_CHEIA
            ''', "relatorio.py": '''
            """Como o relatório aparece na tela."""
            LARGURA = 30

            def linha(nome: str, kwh: float, valor: float) -> str:
                """Uma casa em uma linha."""
                return f"{nome} | {int(kwh)} kWh | R$ {valor:.2f}"

            def rodape(valores: list[tuple[str, float]]) -> str:
                """Total e, se houver casas, quem pagou mais."""
                total = sum(valor for _, valor in valores)
                partes = ["-" * LARGURA, f"Total: R$ {total:.2f}"]
                if valores:
                    partes.append("Maior: " + max(valores, key=lambda par: par[1])[0])
                return "\\n".join(partes)
            '''},
            [(("A tela não mudou nada", "The screen has not changed at all"), '''
              def velho(casas):
                  r, t, m, nm = [], 0, -1, ""
                  for nome, k in casas:
                      v = k * .35 if k <= 30 else 30 * .35 + (k - 30) * .92
                      nome = nome.strip().title(); r.append(f"{nome} | {int(k)} kWh | R$ {v:.2f}"); t += v
                      if v > m: m, nm = v, nome
                  return r + ["-" * 30, f"Total: R$ {t:.2f}"] + ([f"Maior: {nm}"] if casas else [])
              for casas in ([("ana lima", 30), ("beto", 31), ("caio", 250.7)], [], [("zé", 12), ("rosa", 12)], [("zé", 0)], [(sorteio.choice("abcdef") * 3, sorteio.randrange(1, 400)) for _ in range(12)]):
                  mostra(programa(entrada=[len(casas), *(f"{n};{k}" for n, k in casas)]), velho(casas), dados="\\n".join([str(len(casas)), *(f"{n};{k}" for n, k in casas)]))
              '''),
             (("Três arquivos, e as contas fora do programa", "Three files, with the calculations out of the program"), '''
              uteis = [n for n in nomes() if any(isinstance(x, ast.FunctionDef) for x in ast.walk(arvore(n)))]
              exige(len(uteis) >= 3, f"Há funções em {len(uteis)} arquivo(s), e o pedido é pelo menos 3.", f"There are functions in {len(uteis)} file(s), and the request is at least 3.")
              r = rodar(principal="programa.py", como="importado")
              exige(not r.erro and not r.saida, "Importar `programa.py` já lê ou escreve. Falta o `if __name__ == \\"__main__\\":`.", "Importing `programa.py` already reads or prints. `if __name__ == \\"__main__\\":` is missing.")
              '''),
             (("Funções documentadas, com tipos e curtas", "Documented, typed, short functions"), '''
              for n in nomes():
                  for f in ast.walk(arvore(n)):
                      if not isinstance(f, ast.FunctionDef): continue
                      exige(ast.get_docstring(f), f"`{f.name}`, em `{n}`, não tem documentação: um texto entre três aspas logo abaixo do `def`.", f"`{f.name}`, in `{n}`, has no docstring: a text in triple quotes right below the `def`.")
                      sem = [a.arg for a in f.args.args + f.args.kwonlyargs if a.annotation is None and a.arg not in ("self", "cls")]
                      exige(not sem and f.returns is not None, f"`{f.name}`, em `{n}`, está sem tipo em: {', '.join(sem) or 'retorno'}.", f"`{f.name}`, in `{n}`, lacks a type on: {', '.join(sem) or 'return'}.")
                      exige(f.end_lineno - f.lineno + 1 <= 15, f"`{f.name}` tem {f.end_lineno - f.lineno + 1} linhas. Acima de 15, quase sempre há duas funções morando juntas.", f"`{f.name}` has {f.end_lineno - f.lineno + 1} lines. Above 15, there are almost always two functions living together.")
              '''),
             (("Números com nome, escritos uma vez", "Numbers with a name, written once"), '''
              for alvo in (0.92, 0.35):
                  onde = [n for n in nomes() for x in ast.walk(arvore(n)) if isinstance(x, ast.Constant) and x.value == alvo and not isinstance(x.value, bool)]
                  exige(len(onde) == 1, f"O número {alvo} aparece {len(onde)} vez(es). Uma constante em maiúsculas, num lugar só.", f"The number {alvo} appears {len(onde)} time(s). One uppercase constant, in a single place.")
              tops = [(t.id, getattr(a.value, "value", None)) for n in nomes() for a in arvore(n).body if isinstance(a, (ast.Assign, ast.AnnAssign)) for t in (a.targets if isinstance(a, ast.Assign) else [a.target]) if isinstance(t, ast.Name)]
              exige({0.92, 0.35, 30} <= {v for k, v in tops if k.isupper()}, "0.92, 0.35 e 30 precisam ser constantes no topo de um módulo, com nome em MAIÚSCULAS.", "0.92, 0.35 and 30 must be constants at the top of a module, with an UPPERCASE name.")
              exige(sum(isinstance(x, ast.Constant) and x.value == 30 and not isinstance(x.value, bool) for n in nomes() for f in ast.walk(arvore(n)) if isinstance(f, ast.FunctionDef) for x in ast.walk(f)) == 0, "Ainda há um `30` solto dentro de uma função.", "There is still a loose `30` inside a function.")
              '''),
             (("Imports limpos", "Clean imports"), '''
              for n in nomes():
                  a = arvore(n); usados = {x.id for x in ast.walk(a) if isinstance(x, ast.Name)}
                  for i in ast.walk(a):
                      if not isinstance(i, (ast.Import, ast.ImportFrom)): continue
                      for k in i.names:
                          exige(k.name != "*", f"`import *` em `{n}` esconde de onde vem cada nome.", f"`import *` in `{n}` hides where each name comes from.")
                          exige((k.asname or k.name).split(".")[0] in usados, f"`{k.name}` é importado em `{n}` e nunca usado.", f"`{k.name}` is imported in `{n}` and never used.")
              ''')],
            [("Comece rodando e guardando a saída. Depois mova uma coisa por vez, rodando a cada passo: assim você sabe o que quebrou.", "Start by running it and keeping the output. Then move one thing at a time, running at each step: that way you know what broke."),
             ("Uma divisão que funciona: `tarifa.py` com as constantes e a conta, `relatorio.py` com os textos, `programa.py` com a leitura e o `main()`.", "A split that works: `tarifa.py` with the constants and the calculation, `relatorio.py` with the texts, `programa.py` with the reading and `main()`."),
             ("O risco de 30 traços não é a faixa de 30 kWh: são dois números iguais com sentidos diferentes, então cada um tem o seu nome.", "The line of 30 dashes is not the 30 kWh band: they are two equal numbers with different meanings, so each has its own name.")],
            ("Mudar a forma sem mudar o comportamento tem nome: **refatorar**. Só é seguro com testes, e foi a primeira prova que deixou você mexer sem medo. No seu computador, `ruff check` e `mypy` fazem as outras quatro em menos de um segundo.",
             "Changing the shape without changing the behaviour has a name: **refactoring**. It is only safe with tests, and it was the first check that let you make changes without fear. On your computer, `ruff check` and `mypy` do the other four in less than a second."),
            sozinho=True, entrada=[3, "ana lima;30", "beto;31", "caio;250.7"],
            preparo='''
            from_montagem = pytest_com.__globals__["_montagem"]["arquivos"]
            def nomes():
                return [n for n in from_montagem if n.endswith(".py")]
            ''',
            outras=[{"programa.py": '''
            """Entrada do programa."""
            from relatorio import montar
            from tarifa import cobrar

            def ler() -> list[tuple[str, float]]:
                """Lê todas as casas."""
                pares = (input().split(";") for _ in range(int(input())))
                return [(nome.strip().title(), float(kwh)) for nome, kwh in pares]

            if __name__ == "__main__":
                print(montar([(nome, kwh, cobrar(kwh)) for nome, kwh in ler()]))
            ''', "tarifa.py": '''
            """Cobrança."""
            LIMITE = 30
            BARATA = 0.35
            CHEIA = 0.92

            def cobrar(kwh: float) -> float:
                """Valor em reais."""
                if kwh <= LIMITE:
                    return kwh * BARATA
                return LIMITE * BARATA + (kwh - LIMITE) * CHEIA
            ''', "relatorio.py": '''
            """Texto do relatório."""
            LARGURA = 30

            def montar(casas: list[tuple[str, float, float]]) -> str:
                """Relatório inteiro."""
                linhas = [f"{n} | {int(k)} kWh | R$ {v:.2f}" for n, k, v in casas]
                linhas.append("-" * LARGURA)
                linhas.append(f"Total: R$ {sum(v for *_, v in casas):.2f}")
                if casas:
                    linhas.append(f"Maior: {max(casas, key=lambda c: c[2])[0]}")
                return "\\n".join(linhas)
            '''}],
            erros=[({"programa.py": "from relatorio import *\nprint(1)\n"}, "A saída não é a esperada"),
                   ({"tarifa.py": "def a():\n    pass\n"}, "Há funções em 1 arquivo(s)")]),
    ],
    ("""Dividir demais também atrapalha: vinte arquivos de dez linhas escondem a história. Um bom sinal para separar é quando duas partes mudam por motivos diferentes.""",
     """Splitting too much also gets in the way: twenty files of ten lines hide the story. A good sign for splitting is when two parts change for different reasons."""),
    ("""Nas empresas, cada mudança passa por revisão antes de entrar, e o que mais se comenta é o que você treinou aqui: nome, tamanho da função, número solto, teste faltando.""",
     """At work, every change goes through review before it gets in, and what people comment on most is what you practised here: names, function size, loose numbers, missing tests."""),
    pontes=[("/weaver-hub/", ("Versões, ramos e revisão de código com git: Weaver.hub", "Versions, branches and code review with git: Weaver.hub")), ("/termite-cicd/", ("Rodar testes e ruff a cada envio: Termite.cicd", "Running tests and ruff on every push: Termite.cicd"))],
    fontes=[("https://docs.python.org/3.12/tutorial/modules.html", "docs.python.org · Modules"), ("https://packaging.python.org/en/latest/tutorials/packaging-projects/", "packaging.python.org · Packaging Python Projects"), ("https://docs.astral.sh/ruff/", "docs.astral.sh · Ruff")])
