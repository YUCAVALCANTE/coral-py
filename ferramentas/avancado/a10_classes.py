from .base import C, N, T, escolha, missao, programa

missao(
    "a10", "colmeia", 8, 45,
    ("Classes de trabalho", "Working classes"),
    ("dataclass, composição, propriedades e tipos", "dataclass, composition, properties and type hints"),
    ("""Uma empresa de ônibus guarda cada viagem num dicionário. Metade do código escreve `viagem["poltronas"]`, a outra metade `viagem["assentos"]`, e uma venda passou do limite porque ninguém conferia. Uma classe boa dá nome às coisas, avisa quando o nome está errado e não deixa o objeto ficar num estado impossível.""",
     """A bus company keeps each trip in a dictionary. Half of the code writes `trip["seats"]`, the other half `trip["places"]`, and a sale went over the limit because nobody checked. A good class names things, warns when the name is wrong and does not let the object reach an impossible state."""),
    [
        T("""Você já escreveu classes com `__init__`. Quando a classe serve principalmente para guardar dados, `@dataclass` escreve por você o `__init__`, um `repr` legível e o `==` que compara os campos. Os **tipos** ao lado dos nomes são obrigatórios ali.""",
          """You have already written classes with `__init__`. When a class mainly holds data, `@dataclass` writes `__init__`, a readable `repr` and an `==` that compares the fields for you. The **types** next to the names are mandatory there."""),
        C('''
            from dataclasses import dataclass

            @dataclass
            class Trecho:
                origem: str
                destino: str
                km: float = 0.0

            a = Trecho("Recife", "Natal", 285)
            print(a)
            print(a == Trecho("Recife", "Natal", 285))
          ''', """
            Trecho(origem='Recife', destino='Natal', km=285)
            True
          """, ("O `285` ficou inteiro mesmo com `km: float`. O Python não confere os tipos quando roda: quem confere são ferramentas como o `mypy`, e o editor.", "The `285` stayed an integer even with `km: float`. Python does not check types at run time: tools such as `mypy`, and your editor, do.")),
        T("""Valor padrão que muda, como lista, precisa de `field(default_factory=list)`: cada objeto ganha a sua. É o defeito da \"lista que lembra demais\", e aqui o Python recusa na hora. `frozen=True` deixa o objeto imutável, o que permite usá-lo como chave de dicionário. O método `__post_init__` roda logo depois do `__init__` e é o lugar de validar.""",
          """A default that can change, such as a list, needs `field(default_factory=list)`: each object gets its own. It is the \"list that remembers too much\" bug, and here Python refuses at once. `frozen=True` makes the object immutable, which lets you use it as a dictionary key. The method `__post_init__` runs right after `__init__` and is the place to validate."""),
        T("""`@property` faz um método parecer atributo: `viagem.livres`, sem parênteses, calculado na hora e sempre certo. Guardar `livres` como número separado é pedir para ele desencontrar das vendas.""",
          """`@property` makes a method look like an attribute: `trip.livres`, no parentheses, computed on the spot and always right. Keeping `livres` as a separate number is asking for it to drift away from the sales."""),
        C('''
            from dataclasses import dataclass, field

            @dataclass
            class Viagem:
                poltronas: int
                vendidas: list[int] = field(default_factory=list)

                def __post_init__(self):
                    if self.poltronas < 1:
                        raise ValueError("a viagem precisa de poltronas")

                @property
                def livres(self) -> int:
                    return self.poltronas - len(self.vendidas)

            v = Viagem(3)
            v.vendidas.append(1)
            print(v.livres, Viagem(3).livres)
          ''', "2 3"),
        T("""**Compor** é um objeto **ter** outro (a viagem tem um trecho). **Herdar** é um objeto **ser** um caso do outro (leito é uma poltrona). Na dúvida, componha: trocar uma peça é fácil, trocar de família não.""",
          """To **compose** is for one object to **have** another (the trip has a route). To **inherit** is for one object to **be** a case of another (a sleeper is a seat). When in doubt, compose: swapping a part is easy, changing families is not."""),
    ],
    [
        programa("a10.1", ("Um trecho que não muda", "A route that does not change"),
            ("""Escreva a dataclass **imutável** `Trecho` com `origem: str`, `destino: str`, `km: float` e `minutos: int`. Ela recusa com `ValueError` quilometragem ou tempo que não seja maior que zero. A propriedade `velocidade` devolve a média em km/h, com `round(x, 1)`, e `volta()` devolve **outro** `Trecho`, com origem e destino trocados.""",
             """Write the **immutable** dataclass `Trecho` ("route") with `origem: str`, `destino: str`, `km: float` and `minutos: int`. It refuses, with `ValueError`, a distance or a time that is not greater than zero. The property `velocidade` returns the average speed in km/h, with `round(x, 1)`, and `volta()` ("way back") returns **another** `Trecho`, with origin and destination swapped."""),
            '''
            class Trecho:
                def __init__(self, origem, destino, km, minutos):
                    self.origem = origem
                    self.destino = destino
                    self.km = km
                    self.minutos = minutos

            ida = Trecho("Recife", "Natal", 285, 270)
            print(ida)
            ''',
            '''
            from dataclasses import dataclass, replace

            @dataclass(frozen=True)
            class Trecho:
                origem: str
                destino: str
                km: float
                minutos: int

                def __post_init__(self):
                    if self.km <= 0 or self.minutos <= 0:
                        raise ValueError("km e minutos precisam ser maiores que zero")

                @property
                def velocidade(self) -> float:
                    return round(self.km / (self.minutos / 60), 1)

                def volta(self) -> "Trecho":
                    return replace(self, origem=self.destino, destino=self.origem)

            ida = Trecho("Recife", "Natal", 285, 270)
            print(ida)
            print(ida.velocidade, ida.volta())
            ''',
            [(("Compara por valor e serve de chave", "Compares by value and works as a key"), '''
              P = Programa()
              t = lambda: P.chama("Trecho", "Recife", "Natal", 285, 270)
              exige(t() == t(), "Dois trechos com os mesmos dados deveriam ser iguais. `@dataclass` escreve o `==` por você.", "Two routes with the same data should be equal. `@dataclass` writes `==` for you.", chamada="Trecho(...) == Trecho(...)")
              x = t()
              try: x.km = 1
              except AttributeError: pass
              else: raise Falha("Deu para mudar `km` depois de criado. O pedido é imutável: `@dataclass(frozen=True)`.", "It was possible to change `km` after creation. The request is immutable: `@dataclass(frozen=True)`.")
              igual({t(): 5}.get(t()), 5, "{trecho: 5}[trecho igual]")
              '''),
             (("Velocidade é propriedade", "Speed is a property"), '''
              P = Programa()
              for km, m in [(285, 270), (90, 60), (sorteio.randrange(50, 900), sorteio.randrange(40, 700))]:
                  x = P.chama("Trecho", "A", "B", km, m)
                  v = P.dentro(lambda: x.velocidade, f"Trecho('A', 'B', {km}, {m}).velocidade")
                  exige(not callable(v), "`velocidade` veio como método, e precisaria de parênteses. Coloque `@property` em cima dela.", "`velocidade` came as a method, and would need parentheses. Put `@property` above it.")
                  igual(v, round(km / (m / 60), 1), f"Trecho('A', 'B', {km}, {m}).velocidade", (round(km / m, 1), "Essa é a velocidade em km por **minuto**.", "That is the speed in km per **minute**."))
              '''),
             (("Volta é outro trecho", "The way back is another route"), '''
              P = Programa()
              x = P.chama("Trecho", "A", "B", 10, 20)
              y = P.dentro(lambda: x.volta(), "Trecho('A', 'B', 10, 20).volta()")
              exige(y == P.chama("Trecho", "B", "A", 10, 20), "`volta()` deveria ser um `Trecho` de B para A, com os mesmos km e minutos.", "`volta()` should be a `Trecho` from B to A, with the same km and minutes.", veio=y)
              exige(x.origem == "A", "O trecho original mudou.", "The original route changed.")
              '''),
             (("Valores impossíveis são recusados", "Impossible values are refused"), 'P = Programa()\nfor km, m in [(0, 10), (10, 0), (-1, 5), (5, -1)]:\n    P.levanta(ValueError, "Trecho", "A", "B", km, m)')],
            [("Troque o `__init__` inteiro por quatro linhas `nome: tipo` embaixo de `@dataclass(frozen=True)`.", "Replace the whole `__init__` with four `name: type` lines under `@dataclass(frozen=True)`."),
             ("Valide em `__post_init__(self)`: os campos já estão preenchidos quando ele roda.", "Validate in `__post_init__(self)`: the fields are already filled when it runs."),
             ("Para a volta, crie outro: `Trecho(self.destino, self.origem, self.km, self.minutos)`.", "For the way back, create another: `Trecho(self.destino, self.origem, self.km, self.minutos)`.")],
            ("Um valor que não muda pode ser passado para qualquer parte do programa sem medo: ninguém vai alterá-lo pelas suas costas. É por isso que textos e tuplas são assim.",
             "A value that does not change can be handed to any part of the program without fear: nobody will alter it behind your back. That is why texts and tuples are like that."),
            outras=['''
            from dataclasses import dataclass
            @dataclass(frozen=True)
            class Trecho:
                origem: str
                destino: str
                km: float
                minutos: int
                def __post_init__(self):
                    for nome in ("km", "minutos"):
                        if not getattr(self, nome) > 0:
                            raise ValueError(nome)
                velocidade = property(lambda self: round(60 * self.km / self.minutos, 1))
                def volta(self):
                    return Trecho(self.destino, self.origem, self.km, self.minutos)
            '''],
            erros=[('''
            from dataclasses import dataclass
            @dataclass
            class Trecho:
                origem: str
                destino: str
                km: float
                minutos: int
            ''', "frozen=True"), ('''
            from dataclasses import dataclass
            @dataclass(frozen=True)
            class Trecho:
                origem: str
                destino: str
                km: float
                minutos: int
                def velocidade(self): return round(self.km / self.minutos * 60, 1)
            ''', "@property"), ('''
            class Trecho:
                def __init__(self, origem, destino, km, minutos):
                    self.km = km
            ''', "deveriam ser iguais")]),
        escolha("a10.2", ("Herdar ou compor?", "Inherit or compose?"),
            ("""A empresa vai aceitar pagamento em dinheiro, cartão e Pix, e no ano que vem deve entrar mais um. Uma `Venda` precisa cobrar pelo meio escolhido. Qual desenho aguenta melhor a mudança?""",
             """The company will accept cash, card and Pix (Brazil's instant payment), and next year another is expected. A `Venda` (sale) has to charge by the chosen method. Which design copes best with the change?"""),
            [("`VendaDinheiro`, `VendaCartao` e `VendaPix`, todas filhas de `Venda`, cada uma com a sua cobrança", "`VendaDinheiro`, `VendaCartao` and `VendaPix`, all children of `Venda`, each with its own charging",
              "Quando a venda também puder ser balcão ou site, serão seis classes. E uma venda não consegue trocar de classe se o cliente mudar o meio.", "When a sale can also be counter or website, there will be six classes. And a sale cannot change class if the customer changes the method."),
             ("Uma `Venda` que herda de `Dinheiro`, `Cartao` e `Pix` ao mesmo tempo, e escolhe o método certo", "A `Venda` that inherits from `Dinheiro`, `Cartao` and `Pix` at once, and picks the right method",
              "Uma venda não **é** um cartão. Com três métodos `cobrar` herdados, vale o da primeira classe da lista, e os outros ficam escondidos.", "A sale **is** not a card. With three inherited `cobrar` methods, the one from the first class in the list wins, and the others stay hidden."),
             ("Um `if` em cada lugar que cobra, comparando o texto `\"pix\"`, `\"cartao\"` ou `\"dinheiro\"` da venda", "An `if` in every place that charges, comparing the sale's text `\"pix\"`, `\"cartao\"` or `\"dinheiro\"`",
              "Funciona até alguém escrever `\"Pix\"`. E o meio novo obriga a achar todos os `if` espalhados.", "It works until someone writes `\"Pix\"`. And the new method forces you to find every scattered `if`."),
             ("Uma `Venda` que **tem** um objeto de pagamento, e qualquer objeto com o método `cobrar` serve", "A `Venda` that **has** a payment object, and any object with a `cobrar` method will do", "", "")],
            3, ("""Isso é composição, e o combinado \"ter o método `cobrar`\" pode ser escrito com `typing.Protocol`. O meio novo vira uma classe nova, e a `Venda` não muda uma linha.""",
                """That is composition, and the agreement \"to have a `cobrar` method\" can be written down with `typing.Protocol`. The new method becomes a new class, and `Venda` does not change a single line.""")),
        programa("a10.3", ("O relatório não escolhe o formato", "The report does not choose the format"),
            ("""`Relatorio` recebe um **formatador** pronto e o usa. Escreva dois: `Texto`, em que `linha(nome, valor)` devolve `"Natal: 12"`, e `Csv`, em que devolve `"Natal;12"`. Depois complete `Relatorio.montar()`: uma linha para cada par de `dados`, em ordem alfabética do nome, juntas por `\\n`.\n\nAs provas vão passar um formatador que você nunca viu. `Relatorio` não pode saber qual é.""",
             """`Relatorio` ("report") receives a ready-made **formatter** and uses it. Write two: `Texto`, where `linha(nome, valor)` returns `"Natal: 12"`, and `Csv`, where it returns `"Natal;12"`. Then complete `Relatorio.montar()` ("build"): one line for each pair in `dados`, in alphabetical order of the name, joined by `\\n`.\n\nThe checks will pass a formatter you have never seen. `Relatorio` must not know which one it is."""),
            '''
            from dataclasses import dataclass
            from typing import Protocol

            class Formatador(Protocol):
                def linha(self, nome: str, valor: int) -> str: ...

            class Texto:
                def linha(self, nome: str, valor: int) -> str:
                    ...

            class Csv:
                def linha(self, nome: str, valor: int) -> str:
                    ...

            @dataclass
            class Relatorio:
                dados: dict[str, int]
                formatador: Formatador

                def montar(self) -> str:
                    ...

            vendas = {"Natal": 12, "Belém": 30}
            print(Relatorio(vendas, Texto()).montar())
            print(Relatorio(vendas, Csv()).montar())
            ''',
            '''
            from dataclasses import dataclass
            from typing import Protocol

            class Formatador(Protocol):
                def linha(self, nome: str, valor: int) -> str: ...

            class Texto:
                def linha(self, nome: str, valor: int) -> str:
                    return f"{nome}: {valor}"

            class Csv:
                def linha(self, nome: str, valor: int) -> str:
                    return f"{nome};{valor}"

            @dataclass
            class Relatorio:
                dados: dict[str, int]
                formatador: Formatador

                def montar(self) -> str:
                    pares = sorted(self.dados.items())
                    return "\\n".join(self.formatador.linha(nome, valor) for nome, valor in pares)

            vendas = {"Natal": 12, "Belém": 30}
            print(Relatorio(vendas, Texto()).montar())
            print(Relatorio(vendas, Csv()).montar())
            ''',
            [(("Os dois formatos pedidos", "The two requested formats"), '''
              P = Programa()
              d = {"Natal": 12, "Belém": 30}
              for k, e in [("Texto", "Belém: 30\\nNatal: 12"), ("Csv", "Belém;30\\nNatal;12")]:
                  r = P.chama("Relatorio", d, P.chama(k))
                  igual(P.dentro(lambda: r.montar(), f"Relatorio({d}, {k}()).montar()"), e, f"Relatorio({d}, {k}()).montar()", ("\\n".join(reversed(e.split("\\n"))), "As linhas estão certas, mas na ordem do dicionário. O pedido é ordem alfabética.", "The lines are right, but in dictionary order. The request is alphabetical order."), (lambda v: isinstance(v, str) and v.endswith("\\n"), "Sobrou uma quebra de linha no fim. `join` põe o separador só **entre** as linhas.", "There is an extra line break at the end. `join` puts the separator only **between** the lines."))
              '''),
             (("Um formatador desconhecido", "An unknown formatter"), '''
              P = Programa()
              class Estrelas:
                  def __init__(self): self.n = 0
                  def linha(self, nome, valor):
                      self.n += 1
                      return f"{self.n}) {nome} " + "*" * valor
              r = P.chama("Relatorio", {"b": 2, "a": 1}, Estrelas())
              igual(P.dentro(lambda: r.montar(), "Relatorio({'b': 2, 'a': 1}, Estrelas()).montar()"), "1) a *\\n2) b **", "Relatorio(..., Estrelas()).montar()", (lambda v: isinstance(v, str) and ("a: 1" in v or "a;1" in v), "O relatório ignorou o formatador que recebeu. Chame `self.formatador.linha(...)`, sem perguntar o tipo dele.", "The report ignored the formatter it received. Call `self.formatador.linha(...)`, without asking its type."), (None, "Com um formatador novo, o relatório não devolveu nada. Há um `if` escolhendo pelo tipo?", "With a new formatter, the report returned nothing. Is there an `if` choosing by type?"))
              '''),
             (("Sem dados", "No data"), 'P = Programa()\nr = P.chama("Relatorio", {}, P.chama("Texto"))\nigual(P.dentro(lambda: r.montar(), "Relatorio({}, Texto()).montar()"), "", "Relatorio({}, Texto()).montar()")')],
            [("`Texto` e `Csv` só precisam de uma f-string cada.", "`Texto` and `Csv` only need one f-string each."),
             ("Dentro de `montar`, quem sabe escrever uma linha é `self.formatador`.", "Inside `montar`, the one who knows how to write a line is `self.formatador`."),
             ("`sorted(self.dados.items())` já ordena pelo nome; junte tudo com `\"\\n\".join(...)`.", "`sorted(self.dados.items())` already sorts by name; join it all with `\"\\n\".join(...)`.")],
            ("`Texto` não herda de `Formatador` e mesmo assim serve: basta ter o método com a forma combinada. É o *duck typing* do Python, e o `Protocol` deixa esse acordo escrito para o `mypy` conferir.",
             "`Texto` does not inherit from `Formatador` and still fits: having the method with the agreed shape is enough. This is Python's *duck typing*, and `Protocol` writes the agreement down so that `mypy` can check it."),
            outras=['''
            class Texto:
                def linha(self, nome, valor):
                    return nome + ": " + str(valor)
            class Csv:
                def linha(self, nome, valor):
                    return ";".join([nome, str(valor)])
            class Relatorio:
                def __init__(self, dados, formatador):
                    self.dados, self.formatador = dados, formatador
                def montar(self):
                    linhas = []
                    for nome in sorted(self.dados):
                        linhas.append(self.formatador.linha(nome, self.dados[nome]))
                    return "\\n".join(linhas)
            '''],
            erros=[('''
            class Texto: pass
            class Csv: pass
            class Relatorio:
                def __init__(self, dados, formatador): self.dados, self.formatador = dados, formatador
                def montar(self):
                    p = sorted(self.dados.items())
                    if isinstance(self.formatador, Csv): return "\\n".join(f"{n};{v}" for n, v in p)
                    return "\\n".join(f"{n}: {v}" for n, v in p)
            ''', "ignorou o formatador"), ('''
            class Texto:
                def linha(self, n, v): return f"{n}: {v}"
            class Csv:
                def linha(self, n, v): return f"{n};{v}"
            class Relatorio:
                def __init__(self, dados, formatador): self.dados, self.formatador = dados, formatador
                def montar(self): return "\\n".join(self.formatador.linha(n, v) for n, v in self.dados.items())
            ''', "ordem do dicionário")]),
        programa("a10.4", ("O ônibus não lota demais", "The bus never overfills"),
            ("""Escreva `Viagem(trecho, poltronas)` do zero, com estas garantias:\n\n- `vender(passageiro, poltrona=None)`: vende a poltrona pedida ou, sem pedido, a **menor** livre; devolve o número;\n- antes de vender, confere nesta ordem: levanta `Lotado` (sua exceção) se não houver nenhuma livre, e `ValueError` se a poltrona não existir ou já estiver vendida;\n- `cancelar(poltrona)`: libera; `KeyError` se ela não estava vendida;\n- propriedades `livres` (quantas) e `mapa` (dicionário poltrona → passageiro, em ordem de poltrona). Mexer no `mapa` devolvido **não** muda a viagem;\n- `len(viagem)` é o número de passageiros e `"Ana" in viagem` diz se Ana viaja.\n\nPoltronas vão de 1 a `poltronas`.""",
             """Write `Viagem(trecho, poltronas)` ("trip": route, seats) from scratch, with these guarantees:\n\n- `vender(passageiro, poltrona=None)` ("sell": passenger, seat): sells the requested seat or, with no request, the **lowest** free one; returns the number;\n- before selling, checks in this order: raises `Lotado` ("full", your exception) if there are none free, and `ValueError` if the seat does not exist or is already sold;\n- `cancelar(poltrona)` ("cancel"): frees it; `KeyError` if it was not sold;\n- properties `livres` (how many are free) and `mapa` (dictionary seat → passenger, in seat order). Changing the returned `mapa` does **not** change the trip;\n- `len(viagem)` is the number of passengers and `"Ana" in viagem` tells whether Ana is travelling.\n\nSeats go from 1 to `poltronas`."""),
            '''
            # escreva Lotado e Viagem(trecho, poltronas)

            ''',
            '''
            class Lotado(Exception):
                """Não há poltrona livre nesta viagem."""

            class Viagem:
                def __init__(self, trecho: str, poltronas: int) -> None:
                    self.trecho = trecho
                    self.poltronas = poltronas
                    self._vendidas: dict[int, str] = {}

                def vender(self, passageiro: str, poltrona: int | None = None) -> int:
                    livres = [n for n in range(1, self.poltronas + 1) if n not in self._vendidas]
                    if not livres:
                        raise Lotado(self.trecho)
                    if poltrona is None:
                        poltrona = livres[0]
                    if poltrona not in livres:
                        raise ValueError(f"poltrona {poltrona} não está disponível")
                    self._vendidas[poltrona] = passageiro
                    return poltrona

                def cancelar(self, poltrona: int) -> None:
                    del self._vendidas[poltrona]

                @property
                def livres(self) -> int:
                    return self.poltronas - len(self._vendidas)

                @property
                def mapa(self) -> dict[int, str]:
                    return dict(sorted(self._vendidas.items()))

                def __len__(self) -> int:
                    return len(self._vendidas)

                def __contains__(self, passageiro: str) -> bool:
                    return passageiro in self._vendidas.values()

            v = Viagem("Recife → Natal", 4)
            v.vender("Ana", 3)
            print(v.vender("Beto"), v.livres, "Ana" in v, v.mapa)
            ''',
            [(("Vende a pedida e a menor livre", "Sells the requested one and the lowest free one"), '''
              P = Programa(); v = P.chama("Viagem", "A → B", 4)
              igual(P.dentro(lambda: [v.vender("Ana", 1), v.vender("Beto"), v.vender("Caio", 4), v.vender("Duda")], "vender Ana na 1, Beto, Caio na 4, Duda"), [1, 2, 4, 3], "[vender('Ana', 1), vender('Beto'), vender('Caio', 4), vender('Duda')]", (lambda x: x[1] == 1, "Beto recebeu a poltrona da Ana.", "Beto got Ana's seat."), (lambda x: None in x, "`vender` precisa **devolver** o número da poltrona.", "`vender` must **return** the seat number."))
              '''),
             (("Recusas certas, na ordem certa", "The right refusals, in the right order"), '''
              P = Programa(); v = P.chama("Viagem", "A → B", 2); L_ = P.pega("Lotado")
              exige(isinstance(L_, type) and issubclass(L_, Exception), "`Lotado` precisa ser uma exceção.", "`Lotado` must be an exception.")
              def q(f):
                  try: f()
                  except Exception as e: return type(e).__name__
                  return "nada"
              igual(P.dentro(lambda: [q(lambda: v.vender("Ana", n)) for n in (0, 3, -1)]), ["ValueError"] * 3, "vender nas poltronas 0, 3 e -1 de um ônibus de 2")
              P.dentro(lambda: v.vender("Ana", 1))
              igual(P.dentro(lambda: q(lambda: v.vender("Beto", 1))), "ValueError", "vender de novo a poltrona 1", ("nada", "A mesma poltrona foi vendida duas vezes.", "The same seat was sold twice."))
              P.dentro(lambda: v.vender("Beto"))
              igual(P.dentro(lambda: [q(lambda: v.vender("Caio")), q(lambda: v.vender("Caio", 2))]), ["Lotado", "Lotado"], "vender num ônibus cheio, sem e com poltrona pedida", (lambda x: x[0] != "Lotado", "Com o ônibus cheio, `vender` deveria levantar `Lotado`.", "With the bus full, `vender` should raise `Lotado`."), (["Lotado", "ValueError"], "Com o ônibus cheio, `Lotado` vem primeiro, mesmo que a pessoa peça uma poltrona.", "With the bus full, `Lotado` comes first, even if the person asks for a seat."))
              igual(P.dentro(lambda: q(lambda: v.cancelar(9))), "KeyError", "cancelar(9), que não foi vendida")
              '''),
             (("Cancelar libera, e as contas acompanham", "Cancelling frees, and the counts follow"), '''
              P = Programa(); v = P.chama("Viagem", "A → B", 3)
              def r():
                  v.vender("Ana"); v.vender("Beto"); v.cancelar(1)
                  a = (v.livres, len(v), "Ana" in v, "Beto" in v)
                  return a, v.vender("Caio"), v.mapa, list(v.mapa)
              igual(P.dentro(r, "Ana, Beto, cancelar(1), Caio"), ((2, 1, False, True), 1, {1: "Caio", 2: "Beto"}, [1, 2]), "((livres, len, 'Ana' in v, 'Beto' in v), vender('Caio'), mapa, ordem)", (lambda x: callable(x[0][0]), "`livres` precisa ser propriedade: sem parênteses.", "`livres` must be a property: no parentheses."), (lambda x: x[3] == [2, 1], "O `mapa` não está em ordem de poltrona.", "`mapa` is not in seat order."))
              '''),
             (("Ninguém mexe por fora", "Nobody meddles from outside"), '''
              P = Programa(); v, w = P.chama("Viagem", "A → B", 3), P.chama("Viagem", "C → D", 3)
              def r():
                  v.vender("Ana"); m = v.mapa; m[2] = "Clandestino"
                  return len(v), v.livres, len(w)
              igual(P.dentro(r, "mudar o dicionário devolvido por mapa"), (1, 2, 0), "(len(v), v.livres, len(w)) depois de mudar o mapa devolvido", (lambda x: x[0] == 2, "Mudar o dicionário devolvido colocou um clandestino no ônibus. Devolva uma cópia.", "Changing the returned dictionary put a stowaway on the bus. Return a copy."), (lambda x: x[2] == 1, "As duas viagens dividem os mesmos passageiros: o dicionário precisa nascer no `__init__`.", "Both trips share the same passengers: the dictionary must be created in `__init__`."))
              '''),
             (("Um dia sorteado de vendas e cancelamentos", "A random day of sales and cancellations"), '''
              P = Programa(); n = sorteio.randrange(5, 20); v, m = P.chama("Viagem", "A → B", n), {}
              def r():
                  for i in range(150):
                      if m and sorteio.random() < .45:
                          p = sorteio.choice(list(m)); v.cancelar(p); del m[p]
                      elif len(m) < n:
                          livre = [x for x in range(1, n + 1) if x not in m]; p = sorteio.choice([None, sorteio.choice(livre)])
                          k = v.vender(f"p{i}", p); exige(k == (p or livre[0]), "A poltrona vendida não é a combinada num dia com muitos cancelamentos.", "The seat sold is not the agreed one on a day with many cancellations.", veio=k, esperado=p or livre[0]); m[k] = f"p{i}"
                      if len(v) != len(m) or v.livres != n - len(m): raise Falha("`len` e `livres` se desencontraram das vendas.", "`len` and `livres` drifted away from the sales.")
                  return v.mapa
              igual(P.dentro(r, "150 operações"), dict(sorted(m.items())), "mapa depois de 150 operações")
              ''')],
            [("Guarde **uma** coisa só: o dicionário poltrona → passageiro. `livres`, `len` e `mapa` saem dele.", "Store **one** thing only: the dictionary seat → passenger. `livres`, `len` and `mapa` come from it."),
             ("Confira na ordem: lotado, depois se a poltrona está entre as livres. Só então venda.", "Check in order: full, then whether the seat is among the free ones. Only then sell."),
             ("`__len__` responde a `len(v)` e `__contains__` responde a `in`. Para a cópia, `dict(sorted(...))`.", "`__len__` answers `len(v)` and `__contains__` answers `in`. For the copy, `dict(sorted(...))`.")],
            ("Uma verdade só, guardada num lugar só, e tudo o mais calculado. O sublinhado em `_vendidas` avisa que é assunto interno: o Python não impede o acesso, mas quem respeita o combinado não usa.",
             "A single truth, kept in a single place, and everything else computed. The underscore in `_vendidas` says it is an internal matter: Python does not prevent access, but whoever respects the convention stays out."),
            sozinho=True,
            outras=['''
            class Lotado(Exception): pass
            class Viagem:
                def __init__(self, trecho, poltronas):
                    self.trecho = trecho
                    self._assentos = [None] * poltronas
                def vender(self, passageiro, poltrona=None):
                    if None not in self._assentos:
                        raise Lotado()
                    if poltrona is None:
                        poltrona = self._assentos.index(None) + 1
                    if not 1 <= poltrona <= len(self._assentos) or self._assentos[poltrona - 1] is not None:
                        raise ValueError(poltrona)
                    self._assentos[poltrona - 1] = passageiro
                    return poltrona
                def cancelar(self, poltrona):
                    if poltrona not in self.mapa:
                        raise KeyError(poltrona)
                    self._assentos[poltrona - 1] = None
                @property
                def mapa(self):
                    return {i: p for i, p in enumerate(self._assentos, 1) if p is not None}
                @property
                def livres(self):
                    return self._assentos.count(None)
                def __len__(self):
                    return len(self.mapa)
                def __contains__(self, p):
                    return p in self._assentos
            '''],
            erros=[('''
            class Lotado(Exception): pass
            class Viagem:
                _v = {}
                def __init__(self, t, n): self.n = n
                def vender(self, p, k=None):
                    l = [i for i in range(1, self.n + 1) if i not in self._v]
                    if not l: raise Lotado
                    k = l[0] if k is None else k
                    if k not in l: raise ValueError
                    self._v[k] = p
                    return k
                def cancelar(self, k): del self._v[k]
                @property
                def livres(self): return self.n - len(self._v)
                @property
                def mapa(self): return dict(sorted(self._v.items()))
                def __len__(self): return len(self._v)
                def __contains__(self, p): return p in self._v.values()
            ''', "dividem os mesmos passageiros"), ('''
            class Lotado(Exception): pass
            class Viagem:
                def __init__(self, t, n): self.n, self.mapa = n, {}
                def vender(self, p, k=None):
                    l = [i for i in range(1, self.n + 1) if i not in self.mapa]
                    if not l: raise Lotado
                    k = l[0] if k is None else k
                    if k not in l: raise ValueError
                    self.mapa[k] = p
                    self.mapa = dict(sorted(self.mapa.items()))
                    return k
                def cancelar(self, k): del self.mapa[k]
                @property
                def livres(self): return self.n - len(self.mapa)
                def __len__(self): return len(self.mapa)
                def __contains__(self, p): return p in self.mapa.values()
            ''', "clandestino"), ('''
            class Lotado(Exception): pass
            class Viagem:
                def __init__(self, t, n): self.n, self.v = n, {}
                def vender(self, p, k=None):
                    if k is None: k = len(self.v) + 1
                    if k > self.n: raise Lotado
                    self.v[k] = p
                    return k
            ''', "não bate")]),
    ],
    ("""Nem tudo precisa ser classe. Se ela só tem `__init__` e um método, uma função basta. E tipos anotados não validam dados que chegam de fora: um JSON com `"km": "dez"` entra numa dataclass sem protesto. Para isso, valide no `__post_init__` ou use uma biblioteca como o Pydantic.""",
     """Not everything needs to be a class. If it only has `__init__` and one method, a function is enough. And annotated types do not validate data coming from outside: a JSON with `"km": "ten"` enters a dataclass without protest. For that, validate in `__post_init__` or use a library such as Pydantic."""),
    ("""Em equipe, os tipos são lidos o dia inteiro: o editor completa nomes, avisa do `None` esquecido e mostra o que a função devolve. Projetos sérios rodam `mypy` ou `pyright` junto com os testes.""",
     """In a team, types are read all day long: the editor completes names, warns about the forgotten `None` and shows what a function returns. Serious projects run `mypy` or `pyright` along with the tests."""),
    pontes=[("/armadillo-ts/", ("Uma linguagem em que os tipos são conferidos antes de rodar: Armadillo.ts", "A language where types are checked before running: Armadillo.ts")), ("/heron-arch/", ("Desenhar sistemas maiores: Heron.arch", "Designing larger systems: Heron.arch"))],
    fontes=[("https://docs.python.org/3.12/library/dataclasses.html", "docs.python.org · dataclasses"), ("https://docs.python.org/3.12/library/typing.html#typing.Protocol", "docs.python.org · typing.Protocol")])
