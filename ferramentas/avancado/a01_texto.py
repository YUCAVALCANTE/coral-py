from .base import C, N, T, escolha, missao, programa

missao(
    "a01", "etiquetas", 7, 35,
    ("Texto sujo, coleções limpas", "Dirty text, clean collections"),
    ("strip, split, join, fatias, tuplas e set", "strip, split, join, slices, tuples and set"),
    ("""O balcão de uma transportadora anota o código dos volumes à mão. O mesmo volume aparece como `rec-0421`, ` REC 0421 ` e `Rec0421`, e o sistema conta três. A sua primeira tarefa no emprego novo: fazer o texto chegar limpo.""",
     """The counter of a courier company writes parcel codes by hand. The same parcel shows up as `rec-0421`, ` REC 0421 ` and `Rec0421`, and the system counts three. Your first task in the new job: make the text arrive clean."""),
    [
        T("""Texto em Python não muda: cada método devolve um texto **novo**. Por isso `codigo.strip()` sozinho numa linha não faz nada de útil, é preciso guardar o resultado. Como cada método devolve texto, dá para encadear um no outro e ler da esquerda para a direita.""",
          """Text in Python does not change: each method returns a **new** text. That is why `code.strip()` alone on a line does nothing useful; you have to keep the result. Since each method returns text, you can chain them and read from left to right."""),
        C('''
            bruto = "  rec-0421 "
            limpo = bruto.strip().upper().replace("-", "")
            print(repr(bruto))
            print(repr(limpo))
          ''', """
            '  rec-0421 '
            'REC0421'
          """, ("`repr` mostra as aspas, e com elas os espaços que o `print` esconde.", "`repr` shows the quotes, and with them the spaces that `print` hides.")),
        T("""`split` corta um texto e devolve uma lista; `join` faz o caminho de volta. Com separador, `split(";")` corta em cada `;`, mesmo que sobre um pedaço vazio. Sem nada, `split()` corta em qualquer sequência de espaços e joga fora os vazios. Quando você sabe quantos pedaços vêm, dá para **desempacotar**: um nome para cada pedaço.""",
          """`split` cuts a text and returns a list; `join` goes the other way. With a separator, `split(";")` cuts at every `;`, even if an empty piece is left. With nothing, `split()` cuts at any run of spaces and throws the empty ones away. When you know how many pieces are coming, you can **unpack** them: one name for each piece."""),
        C('''
            linha = "REC0421;Recife;12.5"
            codigo, cidade, peso = linha.split(";")
            print(cidade, float(peso) * 2)
            print("a;;b".split(";"))
            print("  dois   espaços ".split())
            print(" > ".join(["Recife", "Natal", "Belém"]))
          ''', """
            Recife 25.0
            ['a', '', 'b']
            ['dois', 'espaços']
            Recife > Natal > Belém
          """),
        T("""Vários valores entre parênteses formam uma **tupla**: uma sequência que não muda depois de criada. É o jeito natural de uma função devolver duas coisas de uma vez, e serve como chave de dicionário, coisa que uma lista não pode.\n\nA **fatia** `lista[início:fim]` copia um pedaço. O fim fica de fora: `itens[0:3]` traz as posições 0, 1 e 2. Se o fim passar do tamanho, o Python para no último sem reclamar.""",
          """Several values inside parentheses form a **tuple**: a sequence that does not change once created. It is the natural way for a function to return two things at once, and it works as a dictionary key, which a list cannot do.\n\nThe **slice** `items[start:end]` copies a piece. The end is left out: `items[0:3]` brings positions 0, 1 and 2. If the end goes past the size, Python stops at the last one without complaining."""),
        C('''
            itens = ["a", "b", "c", "d", "e"]
            print(itens[0:2], itens[2:4], itens[4:6])
            print(itens[-2:], itens[::-1])
          ''', """
            ['a', 'b'] ['c', 'd'] ['e']
            ['d', 'e'] ['e', 'd', 'c', 'b', 'a']
          """),
        T("""Um **set** guarda cada valor uma vez só e responde "já vi este?" quase na hora, mesmo com milhões de itens. Procurar numa lista olha um por um. Em troca, o set não guarda a ordem em que você colocou.""",
          """A **set** keeps each value only once and answers "have I seen this one?" almost instantly, even with millions of items. Searching a list looks at them one by one. In exchange, a set does not keep the order in which you added things."""),
        C('''
            vistos = {"REC0421", "NAT0007"}
            vistos.add("REC0421")
            print(len(vistos), "NAT0007" in vistos)
            print({1, 2, 3} & {2, 3, 4}, {1, 2, 3} - {2, 3, 4})
          ''', """
            2 True
            {2, 3} {1}
          """, ("`&` traz o que está nos dois; `-`, o que está só no primeiro. Um set vazio se escreve `set()`, porque `{}` é um dicionário.", "`&` brings what is in both; `-`, what is only in the first. An empty set is written `set()`, because `{}` is a dictionary.")),
    ],
    [
        programa("a01.1", ("Um código, um jeito de escrever", "One code, one way to write it"),
            ("""Escreva `limpar(codigo)`. Ela recebe o que foi digitado e devolve o código em maiúsculas, sem espaços nem hífens em **nenhuma** posição. `" rec-0421 "`, `"REC 0421"` e `"Rec0421"` precisam virar o mesmo texto.""",
             """Write `limpar(codigo)` ("clean"). It receives what was typed and returns the code in capitals, with no spaces or hyphens in **any** position. `" rec-0421 "`, `"REC 0421"` and `"Rec0421"` must become the same text."""),
            '''
            def limpar(codigo):
                codigo.strip()
                return codigo.upper()

            for digitado in [" rec-0421 ", "REC 0421", "Rec0421"]:
                print(repr(limpar(digitado)))
            ''',
            '''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")

            for digitado in [" rec-0421 ", "REC 0421", "Rec0421"]:
                print(repr(limpar(digitado)))
            ''',
            [(("As três escritas do balcão viram uma", "The three spellings from the counter become one"), '''
              P = Programa()
              for x in [" rec-0421 ", "REC 0421", "Rec0421"]:
                  P.caso("limpar", [x], "REC0421",
                         (lambda v: isinstance(v, str) and v != v.strip(), "Ainda há espaço nas pontas. `codigo.strip()` devolve um texto novo; sozinho na linha, ele se perde.", "There is still space at the ends. `codigo.strip()` returns a new text; alone on a line, it is lost."),
                         (lambda v: isinstance(v, str) and " " in v, "Sobrou um espaço no meio. `strip` só limpa as pontas; para o meio, use `replace`.", "A space is left in the middle. `strip` only cleans the ends; for the middle, use `replace`."),
                         (lambda v: isinstance(v, str) and "-" in v, "O hífen continua no texto. Troque por nada: `replace(\\"-\\", \\"\\")`.", "The hyphen is still in the text. Replace it with nothing: `replace(\\"-\\", \\"\\")`."),
                         (lambda v: isinstance(v, str) and v != v.upper(), "Faltou passar tudo para maiúsculas.", "It still has to be turned into capitals."))
              '''),
             (("Outros códigos, sorteados na hora", "Other codes, drawn on the spot"), '''
              P = Programa()
              for _ in range(20):
                  uf, n = "".join(sorteio.choices("abcdefgh", k=3)), f"{sorteio.randrange(10000):04}"
                  sujo = " " * sorteio.randrange(3) + uf + sorteio.choice(["-", " ", " - ", "  "]) + n[:2] + sorteio.choice(["", " ", "-"]) + n[2:] + " "
                  P.caso("limpar", [sujo], uf.upper() + n)
              '''),
             (("Texto vazio continua vazio", "Empty text stays empty"), 'P = Programa()\nP.caso("limpar", [""], "")\nP.caso("limpar", [" - "], "")')],
            [("Olhe a primeira linha da função: o resultado de `codigo.strip()` não foi guardado em lugar nenhum.", "Look at the first line of the function: the result of `codigo.strip()` is not kept anywhere."),
             ("`strip` nem é o melhor aqui: ele só tira das pontas. `replace(\" \", \"\")` tira de todo lugar.", "`strip` is not even the best choice here: it only cleans the ends. `replace(\" \", \"\")` removes them everywhere."),
             ("Encadeie três métodos a partir de `codigo`: maiúsculas, troca do espaço por nada e troca do hífen por nada.", "Chain three methods from `codigo`: capitals, replace the space with nothing, replace the hyphen with nothing.")],
            ("Os métodos de texto não mexem no original: devolvem outro. Limpar numa função só garante que o balcão, o site e o aplicativo usem a mesma regra.",
             "Text methods do not touch the original: they return another one. Cleaning in a single function guarantees that the counter, the site and the app use the same rule."),
            outras=['''
            def limpar(codigo):
                partes = codigo.replace("-", " ").split()
                return "".join(partes).upper()
            '''],
            erros=[('''
            def limpar(codigo):
                return codigo.strip().upper().replace("-", "")
            ''', "Sobrou um espaço no meio"), ('''
            def limpar(codigo):
                return "REC0421"
            ''', "não bate"), ('''
            def limpar(codigo):
                print(codigo.upper().replace(" ", "").replace("-", ""))
            ''', "return")]),
        programa("a01.2", ("Uma linha vira três valores", "One line becomes three values"),
            ("""Cada volume chega numa linha como `" rec-0421 ; Recife ; 12,5 "`. Escreva `ler_volume(linha)`, que devolve a **tupla** `(codigo, cidade, peso)`: código limpo pela função que já está pronta, cidade sem espaços nas pontas e peso como `float`. O peso vem com vírgula, do jeito que se escreve no Brasil.""",
             """Each parcel arrives on a line like `" rec-0421 ; Recife ; 12,5 "`. Write `ler_volume(linha)` ("read parcel"), which returns the **tuple** `(codigo, cidade, peso)`: the code cleaned by the ready-made function, the city with no spaces at the ends and the weight as a `float`. The weight comes with a comma, as decimals are written in Brazil."""),
            '''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")

            def ler_volume(linha):
                ...

            print(ler_volume(" rec-0421 ; Recife ; 12,5 "))
            ''',
            '''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")

            def ler_volume(linha):
                codigo, cidade, peso = linha.split(";")
                return limpar(codigo), cidade.strip(), float(peso.replace(",", "."))

            print(ler_volume(" rec-0421 ; Recife ; 12,5 "))
            ''',
            [(("A linha do exemplo", "The line in the example"), '''
              P = Programa()
              P.caso("ler_volume", [" rec-0421 ; Recife ; 12,5 "], ("REC0421", "Recife", 12.5),
                     (lambda v: isinstance(v, list), "Veio uma lista. Uma função devolve uma tupla quando você separa os valores com vírgula: `return a, b, c`.", "A list came back. A function returns a tuple when you separate the values with commas: `return a, b, c`."),
                     (lambda v: isinstance(v, tuple) and len(v) == 3 and isinstance(v[2], str), "O peso ainda é texto. Troque a vírgula por ponto e passe por `float`.", "The weight is still text. Replace the comma with a dot and pass it through `float`."),
                     (lambda v: isinstance(v, tuple) and len(v) == 3 and v[1] != v[1].strip(), "A cidade ficou com espaço nas pontas.", "The city still has spaces at the ends."),
                     (lambda v: isinstance(v, tuple) and len(v) == 3 and v[0] != "REC0421", "O código precisa passar pela função `limpar`.", "The code has to go through the `limpar` function."))
              '''),
             (("Cidade com espaço no meio e peso inteiro", "City with a space inside and whole weight"), '''
              P = Programa()
              P.caso("ler_volume", ["bel 9;São José dos Campos;3"], ("BEL9", "São José dos Campos", 3.0),
                     (lambda v: isinstance(v, tuple) and len(v) == 3 and " " not in v[1], "O nome da cidade perdeu os espaços do meio. Para ela, limpe só as pontas.", "The city lost its inner spaces. For the city, clean only the ends."))
              '''),
             (("Linhas sorteadas", "Random lines"), '''
              P = Programa()
              for _ in range(15):
                  n, c, p = sorteio.randrange(1000, 9999), sorteio.choice(["Natal", "Rio Branco", "Porto Velho"]), sorteio.randrange(1, 900) / 10
                  P.caso("ler_volume", [f"sao-{n};  {c};{str(p).replace('.', ',')} "], (f"SAO{n}", c, p))
              ''')],
            [("Comece separando: `codigo, cidade, peso = linha.split(\";\")`. São três nomes para três pedaços.", "Start by splitting: `codigo, cidade, peso = linha.split(\";\")`. Three names for three pieces."),
             ("`float(\"12,5\")` dá `ValueError`: o Python espera ponto. Já espaço nas pontas ele aceita.", "`float(\"12,5\")` gives `ValueError`: Python expects a dot. Spaces at the ends, on the other hand, are accepted."),
             ("O `return` leva três valores separados por vírgula: `limpar(...)`, `....strip()` e `float(...)`.", "The `return` takes three values separated by commas: `limpar(...)`, `....strip()` and `float(...)`.")],
            ("Desempacotar tem um efeito bom: se um dia a linha vier com dois ou quatro pedaços, o Python avisa com `ValueError` em vez de trocar cidade por peso em silêncio.",
             "Unpacking has a good side effect: if one day the line arrives with two or four pieces, Python warns you with `ValueError` instead of silently swapping city and weight."),
            outras=['''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")

            def ler_volume(linha):
                p = [x.strip() for x in linha.split(";")]
                return (limpar(p[0]), p[1], float(p[2].replace(",", ".")))
            '''],
            erros=[('''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")
            def ler_volume(linha):
                a, b, c = linha.split(";")
                return limpar(a), b.strip(), float(c)
            ''', "parou com um erro"), ('''
            def limpar(codigo):
                return codigo.upper().replace(" ", "").replace("-", "")
            def ler_volume(linha):
                a, b, c = linha.split(";")
                return [limpar(a), b.strip(), float(c.replace(",", "."))]
            ''', "Veio uma lista")]),
        escolha("a01.3", ("Lista ou set?", "List or set?"),
            ("""A transportadora guarda 2 milhões de códigos já entregues. A cada leitura do leitor de código de barras, o programa precisa responder se aquele volume já foi entregue. Onde guardar os códigos?""",
             """The courier keeps 2 million codes already delivered. At each scan, the program must answer whether that parcel has already been delivered. Where should the codes be kept?"""),
            [("Numa lista ordenada, porque com os códigos em ordem o `in` já sabe onde procurar", "In a sorted list, because with the codes in order `in` already knows where to look",
              "O `in` de uma lista não sabe que ela está em ordem: compara um por um, do começo. Existe o módulo `bisect` para tirar proveito da ordem, mas é outra operação.", "The `in` of a list does not know it is sorted: it compares one by one, from the start. There is the `bisect` module to use the order, but that is a different operation."),
             ("Num set, porque ele calcula onde o código estaria e olha direto ali, sem percorrer os outros", "In a set, because it computes where the code would be and looks right there, without going through the others", "", ""),
             ("Num texto único com os códigos separados por vírgula, porque procurar em texto é mais leve que em lista", "In a single text with the codes separated by commas, because searching text is lighter than searching a list",
              "Procurar no texto também percorre do começo ao fim, e ainda acha pedaços: `REC042` apareceria dentro de `REC0421`.", "Searching the text also goes from start to end, and it even finds fragments: `REC042` would show up inside `REC0421`."),
             ("Numa tupla, porque ela não muda depois de criada e por isso o Python consegue procurar mais rápido", "In a tuple, because it does not change once created and so Python can search it faster",
              "Não mudar não ajuda a procurar: o `in` de uma tupla percorre item por item, igual ao da lista.", "Not changing does not help the search: the `in` of a tuple goes item by item, just like the list.")],
            1, ("""O set usa o próprio valor para calcular o endereço (o *hash*), então o tempo de busca quase não cresce com o tamanho. A ideia por trás dele, a tabela hash, é um assunto inteiro do Octopus.alg.""",
                """The set uses the value itself to compute the address (the *hash*), so search time barely grows with size. The idea behind it, the hash table, is a whole topic in Octopus.alg.""")),
        programa("a01.4", ("Sem repetir e na ordem", "No repeats, in order"),
            ("""O leitor de código de barras às vezes lê o mesmo volume duas vezes. Escreva duas funções:\n\n- `sem_repetir(codigos)`: devolve uma lista nova só com a **primeira** aparição de cada código, na ordem em que chegaram;\n- `em_grupos(codigos, tamanho)`: corta a lista em grupos de `tamanho` itens para a etiquetadora. O último grupo pode vir menor.""",
             """The barcode reader sometimes scans the same parcel twice. Write two functions:\n\n- `sem_repetir(codigos)` ("without repeats"): returns a new list with only the **first** appearance of each code, in order of arrival;\n- `em_grupos(codigos, tamanho)` ("in groups"): cuts the list into groups of `tamanho` items for the label printer. The last group may be smaller."""),
            '''
            def sem_repetir(codigos):
                ...

            def em_grupos(codigos, tamanho):
                ...

            leituras = ["REC1", "NAT7", "REC1", "BEL3", "NAT7", "MCZ2", "AJU5"]
            unicos = sem_repetir(leituras)
            print(unicos)
            print(em_grupos(unicos, 2))
            ''',
            '''
            def sem_repetir(codigos):
                vistos = set()
                unicos = []
                for codigo in codigos:
                    if codigo not in vistos:
                        vistos.add(codigo)
                        unicos.append(codigo)
                return unicos

            def em_grupos(codigos, tamanho):
                grupos = []
                for inicio in range(0, len(codigos), tamanho):
                    grupos.append(codigos[inicio:inicio + tamanho])
                return grupos

            leituras = ["REC1", "NAT7", "REC1", "BEL3", "NAT7", "MCZ2", "AJU5"]
            unicos = sem_repetir(leituras)
            print(unicos)
            print(em_grupos(unicos, 2))
            ''',
            [(("Tira os repetidos sem mudar a ordem", "Removes repeats without changing the order"), '''
              P = Programa()
              base = [f"C{i}" for i in range(40)]
              for _ in range(8):
                  l = [sorteio.choice(base) for _ in range(60)]
                  certo = list(dict.fromkeys(l))
                  P.caso("sem_repetir", [l], certo,
                         (lambda v: isinstance(v, set), "Veio um set. Ele tira os repetidos, mas perde a ordem de chegada. Use o set só para lembrar o que já passou.", "A set came back. It removes repeats but loses the order of arrival. Use the set only to remember what has gone by."),
                         (lambda v: isinstance(v, list) and set(v) == set(certo) and len(v) == len(certo), "Os códigos estão certos, mas fora da ordem de chegada. `list(set(...))` embaralha.", "The codes are right, but out of the order of arrival. `list(set(...))` shuffles them."),
                         (l, "Ainda há códigos repetidos na lista.", "There are still repeated codes in the list."))
              P.caso("sem_repetir", [[]], [])
              '''),
             (("A lista recebida não é alterada", "The received list is not changed"), '''
              P = Programa()
              l = ["A", "B", "A"]
              P.chama("sem_repetir", l)
              exige(l == ["A", "B", "A"], "A função mexeu na lista de quem chamou. Monte uma lista nova.", "The function changed the caller's list. Build a new one.", veio=l, esperado=["A", "B", "A"])
              '''),
             (("Grupos do tamanho pedido, com a sobra no fim", "Groups of the requested size, leftovers at the end"), '''
              P = Programa()
              for n, k in [(5, 2), (6, 3), (1, 4), (0, 3), (sorteio.randrange(20, 60), sorteio.randrange(2, 9))]:
                  l = [f"C{i}" for i in range(n)]
                  P.caso("em_grupos", [l, k], [l[i:i + k] for i in range(0, n, k)],
                         (lambda v: isinstance(v, list) and sum(len(g) for g in v) < n, "Sumiram códigos: a sobra do fim precisa virar um grupo menor.", "Codes went missing: the leftovers at the end must become a smaller group."),
                         (lambda v: isinstance(v, list) and sum(len(g) for g in v) > n, "Há códigos em mais de um grupo. O início de cada grupo precisa andar de `tamanho` em `tamanho`.", "Some codes are in more than one group. The start of each group must advance by `tamanho`."))
              ''')],
            [("Para `sem_repetir`, use os dois: um set para perguntar \"já vi?\" e uma lista para guardar a ordem.", "For `sem_repetir`, use both: a set to ask \"seen it?\" and a list to keep the order."),
             ("Para `em_grupos`, os começos dos grupos são 0, tamanho, 2 × tamanho... É o que `range(0, len(codigos), tamanho)` entrega.", "For `em_grupos`, the groups start at 0, size, 2 × size... That is what `range(0, len(codigos), tamanho)` yields."),
             ("Dentro do laço, a fatia é `codigos[inicio:inicio + tamanho]`. Se passar do fim, ela para sozinha.", "Inside the loop, the slice is `codigos[inicio:inicio + tamanho]`. If it goes past the end, it stops by itself.")],
            ("Existe um atalho para o primeiro: `list(dict.fromkeys(codigos))`, porque dicionários guardam a ordem de inserção (garantido desde o Python 3.7). Para o segundo, o Python 3.12 trouxe `itertools.batched`.",
             "There is a shortcut for the first one: `list(dict.fromkeys(codigos))`, because dictionaries keep insertion order (guaranteed since Python 3.7). For the second one, Python 3.12 brought `itertools.batched`."),
            outras=['''
            def sem_repetir(codigos):
                return list(dict.fromkeys(codigos))
            def em_grupos(codigos, tamanho):
                resto, saida = codigos, []
                while resto:
                    saida.append(resto[:tamanho])
                    resto = resto[tamanho:]
                return saida
            '''],
            erros=[('''
            def sem_repetir(codigos):
                return list(set(codigos))
            def em_grupos(codigos, tamanho):
                return []
            ''', "fora da ordem"), ('''
            def sem_repetir(codigos):
                return list(dict.fromkeys(codigos))
            def em_grupos(codigos, tamanho):
                return [codigos[i:i + tamanho] for i in range(0, len(codigos) - tamanho + 1, tamanho)]
            ''', "Sumiram códigos"), ('''
            def sem_repetir(codigos):
                return list(dict.fromkeys(codigos))
            def em_grupos(codigos, tamanho):
                return [codigos[i:i + tamanho] for i in range(len(codigos))]
            ''', "mais de um grupo")]),
        programa("a01.5", ("O caderno inteiro", "The whole notebook"),
            ("""Agora sem apoio. Escreva `fechar_dia(texto)`, que recebe o caderno do balcão, com uma linha por volume (`codigo;cidade;peso`), e devolve um dicionário com a cidade como chave e a tupla `(quantidade, peso_total)` como valor.\n\nRegras do balcão: linha em branco é ignorada; o mesmo código lido de novo conta uma vez só, valendo a primeira leitura; `recife` e `Recife ` são a mesma cidade, escrita com `.title()`; o peso total sai com 1 casa, por `round(peso, 1)`.""",
             """Now without support. Write `fechar_dia(texto)` ("close the day"), which receives the counter's notebook, one parcel per line (`code;city;weight`), and returns a dictionary with the city as key and the tuple `(quantity, total_weight)` as value.\n\nCounter rules: blank lines are ignored; the same code scanned again counts only once, and the first scan is the one that counts; `recife` and `Recife ` are the same city, written with `.title()`; the total weight is rounded to 1 decimal with `round(weight, 1)`."""),
            '''
            caderno = """rec-0421;Recife;12,5
            nat 0007; natal ;3

            REC0421;Recife;12,5
            rec-0500;recife;0,8"""

            # escreva fechar_dia(texto) e confira:
            # {'Recife': (2, 13.3), 'Natal': (1, 3.0)}
            ''',
            '''
            def fechar_dia(texto):
                vistos = set()
                cidades = {}
                for linha in texto.splitlines():
                    if not linha.strip():
                        continue
                    codigo, cidade, peso = linha.split(";")
                    codigo = codigo.upper().replace(" ", "").replace("-", "")
                    if codigo in vistos:
                        continue
                    vistos.add(codigo)
                    cidade = cidade.strip().title()
                    quantidade, total = cidades.get(cidade, (0, 0.0))
                    cidades[cidade] = (quantidade + 1, round(total + float(peso.replace(",", ".")), 1))
                return cidades

            caderno = """rec-0421;Recife;12,5
            nat 0007; natal ;3

            REC0421;Recife;12,5
            rec-0500;recife;0,8"""
            print(fechar_dia(caderno))
            ''',
            [(("O caderno do exemplo", "The notebook in the example"), '''
              P = Programa()
              cad = "rec-0421;Recife;12,5\\nnat 0007; natal ;3\\n\\nREC0421;Recife;12,5\\nrec-0500;recife;0,8"
              P.caso("fechar_dia", [cad], {"Recife": (2, 13.3), "Natal": (1, 3.0)},
                     (lambda v: isinstance(v, dict) and len(v) > 2, "A mesma cidade entrou com duas escritas. Tire os espaços das pontas e passe por `.title()` antes de usar como chave.", "The same city went in with two spellings. Strip the ends and use `.title()` before using it as a key."),
                     (lambda v: isinstance(v, dict) and v.get("Recife", (0,))[0] == 3, "O volume REC0421 foi contado duas vezes. Compare os códigos já limpos.", "Parcel REC0421 was counted twice. Compare the codes after cleaning them."),
                     (lambda v: isinstance(v, dict) and all(isinstance(x, list) for x in v.values()), "O valor de cada cidade precisa ser uma tupla, e veio uma lista.", "The value of each city must be a tuple, and a list came back."))
              '''),
             (("Repetido com outra cidade: vale a primeira leitura", "Repeat with another city: the first scan counts"), '''
              P = Programa()
              P.caso("fechar_dia", ["a1;Natal;2\\nA-1;Belém;9"], {"Natal": (1, 2.0)}, (lambda v: "Belém" in v, "A segunda leitura do mesmo código entrou na conta. A regra é ignorar o código que já passou.", "The second scan of the same code was counted. The rule is to ignore a code that has already gone by."))
              '''),
             (("Caderno vazio e só com linhas em branco", "Empty notebook and only blank lines"), '''
              P = Programa()
              P.caso("fechar_dia", [""], {})
              P.caso("fechar_dia", ["\\n   \\n"], {})
              '''),
             (("Um dia sorteado, com 200 leituras", "A random day with 200 scans"), '''
              P = Programa()
              linhas, certo, vistos = [], {}, set()
              for _ in range(200):
                  n, c, p = sorteio.randrange(120), sorteio.choice(["recife", " Natal", "RIO BRANCO ", "Belém"]), sorteio.randrange(1, 400) / 10
                  linhas.append(f"{sorteio.choice(['v-', 'V ', 'v'])}{n:03};{c};{str(p).replace('.', ',')}")
                  if n not in vistos:
                      vistos.add(n)
                      k = c.strip().title(); q, t = certo.get(k, (0, 0.0)); certo[k] = (q + 1, t + p)
              certo = {k: (q, round(t, 1)) for k, (q, t) in certo.items()}
              veio = P.chama("fechar_dia", "\\n".join(linhas))
              exige(isinstance(veio, dict) and veio.keys() == certo.keys(), "As cidades não batem num dia maior.", "The cities do not match on a bigger day.", veio=veio, esperado=certo)
              for k in certo:
                  exige(veio[k][0] == certo[k][0] and abs(veio[k][1] - certo[k][1]) < 0.051, f"Os números de {k} não batem num dia com 200 leituras.", f"The numbers for {k} do not match on a day with 200 scans.", veio=veio[k], esperado=certo[k])
                  exige(round(veio[k][1], 1) == veio[k][1], "A soma está certa, mas o peso total saiu com casas demais. Passe por `round(peso, 1)`.", "The sum is right, but the total weight came with too many decimals. Pass it through `round(weight, 1)`.", veio=veio[k][1], esperado=certo[k][1])
              ''')],
            [("Quebre em passos: linhas do texto, pular as vazias, separar em três, limpar o código, pular o repetido, somar na cidade.", "Break it into steps: lines of the text, skip the empty ones, split into three, clean the code, skip the repeat, add to the city."),
             ("`texto.splitlines()` entrega as linhas. Para somar, pegue o que já existe com `cidades.get(cidade, (0, 0.0))`.", "`texto.splitlines()` gives you the lines. To add up, take what is there already with `cidades.get(cidade, (0, 0.0))`."),
             ("Uma tupla não muda: para atualizar, crie outra e guarde na mesma chave, `cidades[cidade] = (quantidade + 1, ...)`.", "A tuple does not change: to update it, create another one and store it under the same key, `cidades[cidade] = (quantidade + 1, ...)`.")],
            ("Esse é o formato de quase todo programa de dados: ler linha por linha, limpar, decidir se vale e acumular. Nas próximas missões, o texto virá de arquivos e as linhas ruins ganharão tratamento próprio.",
             "This is the shape of almost every data program: read line by line, clean, decide whether it counts, accumulate. In the next missions the text will come from files and bad lines will get their own treatment."),
            sozinho=True,
            outras=['''
            from collections import defaultdict
            def fechar_dia(texto):
                primeira = {}
                for linha in filter(str.strip, texto.splitlines()):
                    c, cid, p = [x.strip() for x in linha.split(";")]
                    primeira.setdefault("".join(c.replace("-", " ").split()).upper(), (cid.title(), float(p.replace(",", "."))))
                r = defaultdict(list)
                for cid, p in primeira.values():
                    r[cid].append(p)
                return {k: (len(v), round(sum(v), 1)) for k, v in r.items()}
            '''],
            erros=[('''
            def fechar_dia(texto):
                r = {}
                for linha in texto.splitlines():
                    if not linha.strip(): continue
                    c, cid, p = linha.split(";")
                    cid = cid.strip().title()
                    q, t = r.get(cid, (0, 0.0))
                    r[cid] = (q + 1, round(t + float(p.replace(",", ".")), 1))
                return r
            ''', "contado duas vezes"), ('''
            def fechar_dia(texto):
                return {"Recife": (2, 13.3), "Natal": (1, 3.0)}
            ''', "não bate"), ('''
            def fechar_dia(texto):
                vistos, r = set(), {}
                for linha in texto.splitlines():
                    if not linha.strip(): continue
                    c, cid, p = linha.split(";")
                    c = c.upper().replace(" ", "").replace("-", "")
                    if c in vistos: continue
                    vistos.add(c)
                    q, t = r.get(cid.strip().title(), (0, 0.0))
                    r[cid.strip().title()] = (q + 1, t + float(p.replace(",", ".")))
                return r
            ''', "casas demais"), ('''
            def fechar_dia(texto):
                r = {}
                for linha in texto.splitlines():
                    c, cid, p = linha.split(";")
                return r
            ''', "parou com um erro")]),
    ],
    ("""`split(";")` serve para linhas simples. Se um campo puder conter o próprio separador, como `"Silva; Filhos Ltda"`, o corte sai errado. Para isso existe o módulo `csv`, que você usa na missão dos arquivos.""",
     """`split(";")` works for simple lines. If a field may contain the separator itself, such as `"Silva; Sons Ltd"`, the cut goes wrong. The `csv` module exists for that, and you use it in the files mission."""),
    ("""Limpar identificadores (CPF, placa, código de produto) é das tarefas mais comuns de quem mexe com dados. A equipe costuma guardar a regra numa função só, com testes, porque dois programas com regras diferentes criam clientes duplicados.""",
     """Cleaning identifiers (ID numbers, licence plates, product codes) is one of the most common tasks for anyone who handles data. Teams usually keep the rule in a single function, with tests, because two programs with different rules create duplicate customers."""),
    pontes=[("/octopus-alg/", ("Por que o set é tão rápido: Octopus.alg", "Why the set is so fast: Octopus.alg"))],
    fontes=[("https://docs.python.org/3.12/library/stdtypes.html#string-methods", "docs.python.org · String Methods"), ("https://docs.python.org/3.12/tutorial/datastructures.html", "docs.python.org · Data Structures")])
