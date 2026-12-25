from .base import C, N, T, escolha, missao, programa

missao(
    "a02", "balsa", 7, 35,
    ("Laços com controle", "Loops under control"),
    ("while, break, enumerate e zip", "while, break, enumerate and zip"),
    ("""A balsa que cruza o rio leva até 10 toneladas por viagem, e a fila de caminhões muda de tamanho todo dia. Ninguém sabe de antemão quantas viagens serão. O `for` percorre o que já existe; aqui você precisa de um laço que continua **enquanto** houver fila.""",
     """The ferry that crosses the river carries up to 10 tonnes per trip, and the queue of trucks changes size every day. Nobody knows in advance how many trips there will be. `for` walks through what already exists; here you need a loop that goes on **while** there is a queue."""),
    [
        T("""O `while` repete o bloco enquanto a condição for verdadeira. Três coisas precisam existir: um valor antes do laço, uma condição que olha esse valor e uma linha **dentro** do laço que o aproxima do fim. Se a terceira faltar, o programa nunca sai dali.""",
          """`while` repeats the block as long as the condition is true. Three things must exist: a value before the loop, a condition that looks at it and a line **inside** the loop that brings it closer to the end. If the third is missing, the program never leaves."""),
        C('''
            fila = ["caminhão", "van", "moto"]
            while fila:
                veiculo = fila.pop(0)
                print("embarcou:", veiculo, "| faltam", len(fila))
          ''', """
            embarcou: caminhão | faltam 2
            embarcou: van | faltam 1
            embarcou: moto | faltam 0
          """, ("Lista vazia vale como falso, então `while fila` quer dizer \"enquanto houver alguém\". O `pop(0)` tira o primeiro e é ele que faz o laço acabar.", "An empty list counts as false, so `while fila` means \"while there is someone\". `pop(0)` takes the first one out, and that is what makes the loop end.")),
        T("""`break` sai do laço na hora; `continue` pula para a próxima volta. Com eles dá para escrever `while True` e decidir a saída no meio, o que é comum quando só se sabe que acabou depois de ler. O `for` também aceita um `else`, que roda quando o laço terminou **sem** `break`.""",
          """`break` leaves the loop at once; `continue` jumps to the next round. With them you can write `while True` and decide the exit in the middle, which is common when you only know it is over after reading. `for` also accepts an `else`, which runs when the loop ended **without** `break`."""),
        C('''
            pesos = [3, 8, 2]
            for peso in pesos:
                if peso > 9:
                    print("um passou do limite")
                    break
            else:
                print("todos cabem")
          ''', "todos cabem"),
        T("""Para numerar, não crie um contador: `enumerate` entrega o par (número, item), e `start=1` começa em 1. Para andar em duas listas ao mesmo tempo, `zip` entrega os pares, e para na lista **mais curta**. Desde o Python 3.10, `zip(a, b, strict=True)` dá erro se os tamanhos forem diferentes, o que evita perder dados em silêncio.""",
          """To number things, do not create a counter: `enumerate` hands you the pair (number, item), and `start=1` begins at 1. To walk through two lists at once, `zip` hands you the pairs, and it stops at the **shorter** list. Since Python 3.10, `zip(a, b, strict=True)` raises an error if the sizes differ, which avoids losing data in silence."""),
        C('''
            placas = ["ABC1D23", "XYZ9K88"]
            pesos = [3.5, 8.0]
            for n, (placa, peso) in enumerate(zip(placas, pesos), start=1):
                print(f"{n}. {placa}: {peso} t")
          ''', """
            1. ABC1D23: 3.5 t
            2. XYZ9K88: 8.0 t
          """),
        N("""Aqui na trilha do rio, um laço que não termina é parado depois de um milhão de linhas, e o aviso mostra em que linha ele estava e quanto valia cada variável. No seu computador, quem para é você, com Ctrl+C.""",
          """Here on the river trail, a loop that never ends is stopped after a million lines, and the message shows which line it was on and the value of each variable. On your computer, you are the one who stops it, with Ctrl+C."""),
    ],
    [
        programa("a02.1", ("O contador que não anda", "The counter that never moves"),
            ("""Este programa calcula em quantos dias um reservatório esvazia, e nunca termina. Rode, leia o aviso e conserte `dias_ate_secar(litros, gasto)`: quantos dias completos o reservatório aguenta até ficar com menos do que o gasto de um dia.""",
             """This program works out how many days a tank takes to empty, and it never ends. Run it, read the message and fix `dias_ate_secar(litros, gasto)` ("days until dry"): how many full days the tank lasts until it holds less than one day's use."""),
            '''
            def dias_ate_secar(litros, gasto):
                dias = 0
                while litros > gasto:
                    dias = dias + 1
                return dias

            print(dias_ate_secar(100, 30))
            ''',
            '''
            def dias_ate_secar(litros, gasto):
                dias = 0
                while litros >= gasto:
                    litros = litros - gasto
                    dias = dias + 1
                return dias

            print(dias_ate_secar(100, 30))
            ''',
            [(("100 litros, gasto de 30: 3 dias", "100 litres, 30 a day: 3 days"), '''
              P = Programa()
              P.caso("dias_ate_secar", [100, 30], 3, (4, "Sobraram 10 litros, e um dia gasta 30: o quarto dia não fica completo. O laço só continua enquanto houver água para um dia inteiro.", "There are 10 litres left, and a day uses 30: the fourth day is not complete. The loop only goes on while there is water for a full day."), (lambda v: isinstance(v, float) and v != int(v), "O pedido é de dias **completos**, um número inteiro. `/` devolve a fração.", "The request is for **full** days, a whole number. `/` returns the fraction."))
              '''),
             (("Quando a conta é exata", "When the division is exact"), '''
              P = Programa()
              for l, g in [(90, 30), (30, 30), (7, 1)]:
                  P.caso("dias_ate_secar", [l, g], l // g, (l // g - 1, "Faltou um dia. Com 30 litros e gasto de 30 ainda dá para passar um dia inteiro: compare com `>=`.", "One day is missing. With 30 litres and 30 a day you still get one full day: compare with `>=`."))
              '''),
             (("Menos que um dia, e valores sorteados", "Less than a day, and random values"), '''
              P = Programa()
              P.caso("dias_ate_secar", [5, 30], 0)
              for _ in range(20):
                  l, g = sorteio.randrange(0, 5000), sorteio.randrange(3, 90)
                  P.caso("dias_ate_secar", [l, g], l // g)
              ''')],
            [("O aviso mostra as variáveis no momento da parada. Qual delas deveria estar mudando e não está?", "The message shows the variables when it stopped. Which one should be changing and is not?"),
             ("A cada dia, o reservatório perde `gasto` litros. Falta essa linha dentro do laço.", "Every day the tank loses `gasto` litres. That line is missing inside the loop."),
             ("Depois de consertar, teste 90 e 30. No terceiro dia sobram exatamente 30: esse dia conta?", "Once fixed, try 90 and 30. On the third day exactly 30 are left: does that day count?")],
            ("Todo `while` merece duas perguntas: o que muda a cada volta e o que acontece no valor exato do limite. A segunda causa mais erro que a primeira, porque o programa termina e parece certo.",
             "Every `while` deserves two questions: what changes at each round, and what happens at the exact limit. The second causes more bugs than the first, because the program ends and looks right."),
            outras=['''
            def dias_ate_secar(litros, gasto):
                return litros // gasto
            '''],
            erros=[('''
            def dias_ate_secar(litros, gasto):
                dias = 0
                while litros > gasto:
                    litros -= gasto
                    dias += 1
                return dias
            ''', "Faltou um dia"), ('''
            def dias_ate_secar(litros, gasto):
                dias = 0
                while litros > gasto:
                    dias += 1
                return dias
            print(dias_ate_secar(100, 30))
            ''', "LacoSemFim"), ('''
            def dias_ate_secar(litros, gasto):
                dias = 0
                while litros > 0:
                    litros -= gasto
                    dias += 1
                return dias
            ''', "o quarto dia não fica completo")]),
        programa("a02.2", ("O quadro de partidas", "The departures board"),
            ("""Escreva `quadro(veiculos, horarios)`, que devolve uma lista de textos numerados a partir de 1, como `"1. 07:30 Van"`. Se uma das listas for maior, não esconda o problema: a função deve levantar `ValueError`.""",
             """Write `quadro(veiculos, horarios)` ("board"), which returns a list of texts numbered from 1, such as `"1. 07:30 Van"`. If one of the lists is longer, do not hide the problem: the function must raise `ValueError`."""),
            '''
            def quadro(veiculos, horarios):
                linhas = []
                ...
                return linhas

            for linha in quadro(["Van", "Caminhão"], ["07:30", "08:10"]):
                print(linha)
            ''',
            '''
            def quadro(veiculos, horarios):
                linhas = []
                pares = zip(horarios, veiculos, strict=True)
                for n, (hora, veiculo) in enumerate(pares, start=1):
                    linhas.append(f"{n}. {hora} {veiculo}")
                return linhas

            for linha in quadro(["Van", "Caminhão"], ["07:30", "08:10"]):
                print(linha)
            ''',
            [(("Dois veículos", "Two vehicles"), '''
              P = Programa()
              P.caso("quadro", [["Van", "Caminhão"], ["07:30", "08:10"]], ["1. 07:30 Van", "2. 08:10 Caminhão"],
                     (lambda v: isinstance(v, list) and v and str(v[0]).startswith("0."), "A numeração começou em 0. Use `enumerate(..., start=1)`.", "The numbering started at 0. Use `enumerate(..., start=1)`."),
                     (["1. Van 07:30", "2. Caminhão 08:10"], "O horário vem antes do veículo.", "The time comes before the vehicle."),
                     (lambda v: isinstance(v, list) and len(v) == 4, "Saíram 4 linhas para 2 veículos: há um laço dentro do outro. O `zip` anda nas duas listas juntas.", "4 lines came out for 2 vehicles: there is one loop inside another. `zip` walks both lists together."))
              '''),
             (("Filas de vários tamanhos, até vazia", "Queues of several sizes, even empty"), '''
              P = Programa()
              for n in [0, 1, 12]:
                  v = [f"V{sorteio.randrange(99)}" for _ in range(n)]; h = [f"{i + 6:02}:15" for i in range(n)]
                  P.caso("quadro", [v, h], [f"{i + 1}. {h[i]} {v[i]}" for i in range(n)])
              '''),
             (("Tamanhos diferentes levantam ValueError", "Different sizes raise ValueError"), '''
              P = Programa()
              for v, h in [(["Van"], []), (["Van"], ["07:00", "08:00"])]:
                  P.levanta(ValueError, "quadro", v, h)
              ''')],
            [("`zip(horarios, veiculos)` entrega os pares já na ordem do texto.", "`zip(horarios, veiculos)` hands you the pairs already in the order of the text."),
             ("Para numerar os pares: `for n, (hora, veiculo) in enumerate(pares, start=1)`.", "To number the pairs: `for n, (hora, veiculo) in enumerate(pares, start=1)`."),
             ("O `zip` comum para na lista mais curta. Com `strict=True`, ele levanta o `ValueError` sozinho.", "Plain `zip` stops at the shorter list. With `strict=True`, it raises the `ValueError` by itself.")],
            ("Um quadro com veículo faltando é pior que um erro na tela: ninguém percebe. `strict=True` transforma o engano silencioso em aviso.",
             "A board with a missing vehicle is worse than an error on the screen: nobody notices. `strict=True` turns a silent mistake into a warning."),
            outras=['''
            def quadro(veiculos, horarios):
                if len(veiculos) != len(horarios):
                    raise ValueError("tamanhos diferentes")
                return [f"{i + 1}. {horarios[i]} {veiculos[i]}" for i in range(len(veiculos))]
            '''],
            erros=[('''
            def quadro(veiculos, horarios):
                return [f"{n}. {h} {v}" for n, (h, v) in enumerate(zip(horarios, veiculos))]
            ''', "começou em 0"), ('''
            def quadro(veiculos, horarios):
                return [f"{n}. {h} {v}" for n, (h, v) in enumerate(zip(horarios, veiculos), 1)]
            ''', "deveria levantar `ValueError`"), ('''
            def quadro(veiculos, horarios):
                l = []
                for h in horarios:
                    for v in veiculos:
                        l.append(f"{len(l) + 1}. {h} {v}")
                return l
            ''', "um laço dentro do outro")]),
        programa("a02.3", ("Conversa na bilheteria", "At the ticket window"),
            ("""Escreva o programa inteiro. Ele lê com `input()` o peso de cada veículo, um por linha, até alguém digitar `fim`. Se vier algo que não é número, mostra `Peso inválido: ` seguido do texto e continua. No fim, mostra duas linhas:\n\n`Veículos: 3`\n`Peso total: 12.5 t`\n\nO peso sai com 1 casa. Os testes digitam filas diferentes, inclusive uma vazia.""",
             """Write the whole program. It reads each vehicle's weight with `input()`, one per line, until someone types `fim` ("end"). If something that is not a number comes in, it prints `Peso inválido: ` ("invalid weight") followed by the text and goes on. At the end it prints two lines:\n\n`Veículos: 3`\n`Peso total: 12.5 t`\n\nThe weight has 1 decimal. The tests type different queues, including an empty one."""),
            '''
            quantidade = 0
            total = 0.0

            while True:
                texto = input()
                break

            print(f"Veículos: {quantidade}")
            ''',
            '''
            quantidade = 0
            total = 0.0

            while True:
                texto = input()
                if texto == "fim":
                    break
                try:
                    peso = float(texto)
                except ValueError:
                    print(f"Peso inválido: {texto}")
                    continue
                quantidade += 1
                total += peso

            print(f"Veículos: {quantidade}")
            print(f"Peso total: {total:.1f} t")
            ''',
            [(("Três veículos", "Three vehicles"), '''
              r = programa(entrada=["3.5", "8", "1", "fim"])
              mostra(r, ["Veículos: 3", "Peso total: 12.5 t"], (lambda v: v and v[0].endswith("Veículos: 3") and v[0] != "Veículos: 3", "O texto dentro do `input(...)` também vai para a tela, e apareceu na saída. Aqui, use `input()` vazio.", "The text inside `input(...)` also goes to the screen, and it showed up in the output. Here, use an empty `input()`."), (lambda v: v and v[0] == "Veículos: 0", "Nenhum veículo foi contado: o laço saiu antes de somar.", "No vehicle was counted: the loop left before adding."), (["Veículos: 1", "Peso total: 3.5 t"], "O laço parou no primeiro veículo. O `break` só pode acontecer quando chega `fim`.", "The loop stopped at the first vehicle. `break` may only happen when `fim` arrives."), dados="3.5 ⏎ 8 ⏎ 1 ⏎ fim")
              '''),
             (("Texto no meio não derruba o programa", "Text in the middle does not break the program"), '''
              r = programa(entrada=["2", "dois", "4", "", "fim"])
              mostra(r, ["Peso inválido: dois", "Peso inválido:", "Veículos: 2", "Peso total: 6.0 t"], (lambda v: "Veículos: 4" in v or "Veículos: 3" in v, "Os textos inválidos entraram na contagem. Conte só depois que o `float` der certo.", "The invalid texts were counted. Count only after `float` works."), dados="2 ⏎ dois ⏎ 4 ⏎ (vazio) ⏎ fim")
              '''),
             (("Fila vazia", "Empty queue"), 'mostra(programa(entrada=["fim"]), ["Veículos: 0", "Peso total: 0.0 t"], dados="fim")'),
             (("Uma fila sorteada", "A random queue"), '''
              ps = [sorteio.randrange(1, 100) / 10 for _ in range(sorteio.randrange(5, 30))]
              mostra(programa(entrada=[*ps, "fim"]), [f"Veículos: {len(ps)}", f"Peso total: {sum(ps):.1f} t"])
              ''')],
            [("A ordem dentro do laço: ler, ver se é `fim` (sai), tentar virar número (avisa e continua), somar.", "The order inside the loop: read, check for `fim` (leave), try to turn it into a number (warn and go on), add."),
             ("`try: peso = float(texto)` e, no `except ValueError`, o aviso e um `continue`.", "`try: peso = float(texto)` and, in `except ValueError`, the warning and a `continue`."),
             ("Para 1 casa: `f\"Peso total: {total:.1f} t\"`.", "For 1 decimal: `f\"Peso total: {total:.1f} t\"`.")],
            ("`while True` com `break` no meio é o jeito direto de escrever \"leia até o sinal de fim\". Repare que a contagem só anda depois que a conversão deu certo.",
             "`while True` with a `break` in the middle is the direct way to write \"read until the end signal\". Notice that the count only moves after the conversion works."),
            entrada=["3.5", "abacate", "8", "fim"],
            outras=['''
            pesos = []
            while (texto := input()) != "fim":
                try:
                    pesos.append(float(texto))
                except ValueError:
                    print("Peso inválido:", texto)
            print("Veículos:", len(pesos))
            print(f"Peso total: {sum(pesos):.1f} t")
            '''],
            erros=[('''
            n = 0
            t = 0
            while True:
                x = input()
                if x == "fim":
                    break
                n += 1
                t += float(x)
            print(f"Veículos: {n}")
            print(f"Peso total: {t:.1f} t")
            ''', "ValueError"), ('''
            n = 0
            t = 0
            while True:
                x = input()
                if x == "fim":
                    break
                n += 1
                try:
                    t += float(x)
                except ValueError:
                    print(f"Peso inválido: {x}")
            print(f"Veículos: {n}")
            print(f"Peso total: {t:.1f} t")
            ''', "entraram na contagem"), ('''
            n = 0
            t = 0
            while True:
                x = input("Peso: ")
                if x == "fim":
                    break
                try:
                    t += float(x)
                    n += 1
                except ValueError:
                    print(f"Peso inválido: {x}")
            print(f"Veículos: {n}")
            print(f"Peso total: {t:.1f} t")
            ''', "também vai para a tela")]),
        programa("a02.4", ("As viagens da balsa", "The ferry trips"),
            ("""Escreva `viagens(pesos, limite)`. A fila anda na ordem: a balsa recebe veículos enquanto a soma couber no `limite`; quando o próximo não cabe, ela parte e ele abre a viagem seguinte. Quem pesa sozinho mais que o limite fica em terra, sem interromper o embarque dos outros.\n\nDevolva a tupla `(lista_de_viagens, recusados)`. Para `[4, 5, 12, 3, 7]` e limite 10, sai `([[4, 5], [3, 7]], [12])`.""",
             """Write `viagens(pesos, limite)` ("trips"). The queue moves in order: the ferry takes vehicles while the sum fits within `limite`; when the next one does not fit, the ferry leaves and that vehicle opens the next trip. A vehicle that alone weighs more than the limit stays ashore, without interrupting the boarding of the others.\n\nReturn the tuple `(list_of_trips, refused)`. For `[4, 5, 12, 3, 7]` and limit 10, it is `([[4, 5], [3, 7]], [12])`."""),
            '''
            # escreva viagens(pesos, limite)

            ''',
            '''
            def viagens(pesos, limite):
                feitas = []
                recusados = []
                atual = []
                for peso in pesos:
                    if peso > limite:
                        recusados.append(peso)
                        continue
                    if sum(atual) + peso > limite:
                        feitas.append(atual)
                        atual = []
                    atual.append(peso)
                if atual:
                    feitas.append(atual)
                return feitas, recusados

            print(viagens([4, 5, 12, 3, 7], 10))
            ''',
            [(("A fila do exemplo", "The queue in the example"), '''
              P = Programa()
              P.caso("viagens", [[4, 5, 12, 3, 7], 10], ([[4, 5], [3, 7]], [12]),
                     (([[4, 5]], [12]), "A última viagem sumiu, com os veículos de 3 e 7 t. Duas causas comuns: ela ainda estava aberta quando a fila acabou, e falta guardá-la depois do laço; ou um `break` no veículo recusado parou a fila inteira.", "The last trip is missing, with the 3 t and 7 t vehicles. Two common causes: it was still open when the queue ended, and it has to be stored after the loop; or a `break` at the refused vehicle stopped the whole queue."),
                     (lambda v: isinstance(v, tuple) and len(v) == 2 and len(v[0]) > 1 and v[0][0] is v[0][1], "As viagens são todas a mesma lista. `clear()` esvazia a que você já guardou: comece outra com `atual = []`.", "All the trips are the same list. `clear()` empties the one you already stored: start another with `atual = []`."),
                     (([[4, 5], [3], [7]], [12]), "3 + 7 dá exatamente 10 e deveria caber na mesma viagem. Só parta quando **passar** do limite.", "3 + 7 is exactly 10 and should fit in the same trip. Only leave when it goes **over** the limit."),
                     (lambda v: isinstance(v, tuple) and len(v) == 2 and any(12 in x for x in v[0] if isinstance(x, list)), "Um veículo de 12 t embarcou numa balsa de 10 t.", "A 12 t vehicle boarded a 10 t ferry."),
                     (lambda v: isinstance(v, tuple) and len(v) == 2 and [] in v[0], "Saiu uma viagem vazia. Só parta se houver alguém a bordo.", "An empty trip left. Only depart if there is someone on board."))
              '''),
             (("Soma exata no limite cabe", "A sum exactly at the limit fits"), '''
              P = Programa()
              P.caso("viagens", [[6, 4, 10], 10], ([[6, 4], [10]], []), (([[6], [4], [10]], []), "6 + 4 dá exatamente 10 e deveria caber. Só parta quando **passar** do limite.", "6 + 4 is exactly 10 and should fit. Only leave when it goes **over** the limit."))
              '''),
             (("Fila vazia e fila só de recusados", "Empty queue and only refused vehicles"), '''
              P = Programa()
              P.caso("viagens", [[], 10], ([], []), (([[]], []), "Fila vazia não tem viagem: devolva `([], [])`.", "An empty queue has no trips: return `([], [])`."))
              P.caso("viagens", [[11, 30], 10], ([], [11, 30]))
              '''),
             (("Filas sorteadas: ninguém some, ninguém fura", "Random queues: nobody vanishes, nobody jumps ahead"), '''
              P = Programa()
              for _ in range(25):
                  lim = sorteio.randrange(5, 20); ps = [sorteio.randrange(1, 25) for _ in range(sorteio.randrange(1, 40))]
                  v = P.chama("viagens", ps, lim)
                  exige(isinstance(v, tuple) and len(v) == 2, "Devolva uma tupla com duas listas: viagens e recusados.", "Return a tuple with two lists: trips and refused.", veio=v)
                  vs, rec = v
                  exige(all(sum(x) <= lim for x in vs), "Uma viagem passou do limite.", "One trip went over the limit.", chamada=f"viagens({ps}, {lim})", veio=vs)
                  exige([p for x in vs for p in x] == [p for p in ps if p <= lim], "Alguém sumiu ou furou a fila: juntando as viagens, a ordem precisa ser a da chegada.", "Someone vanished or jumped the queue: joining the trips must give the order of arrival.", chamada=f"viagens({ps}, {lim})", veio=vs)
                  exige(all(sum(a) + b[0] > lim for a, b in zip(vs, vs[1:])), "A balsa partiu com espaço para o próximo da fila.", "The ferry left with room for the next vehicle.", chamada=f"viagens({ps}, {lim})", veio=vs)
                  exige(rec == [p for p in ps if p > lim], "A lista de recusados não bate.", "The refused list does not match.", chamada=f"viagens({ps}, {lim})", veio=rec)
              ''')],
            [("Mantenha três listas: viagens feitas, recusados e a viagem que está sendo carregada agora.", "Keep three lists: trips done, refused and the trip being loaded now."),
             ("Antes de embarcar, pergunte se `sum(atual) + peso` passa do limite. Se passar, guarde a atual e comece outra vazia.", "Before boarding, ask whether `sum(atual) + peso` goes over the limit. If so, store the current one and start a new empty one."),
             ("Depois do laço ainda pode haver gente a bordo. É o erro mais comum neste tipo de programa.", "After the loop there may still be someone on board. It is the most common mistake in this kind of program.")],
            ("Agrupar até encher e fechar o último grupo fora do laço é um molde que volta sempre: páginas de um relatório, lotes de envio, mensagens de tamanho limitado. Este método, o primeiro que couber na ordem, nem sempre dá o menor número de viagens; achar o mínimo é um problema difícil, e o Octopus.alg conta por quê.",
             "Filling groups and closing the last one outside the loop is a pattern that keeps coming back: report pages, shipping batches, size-limited messages. This method, first come first served, does not always give the fewest trips; finding the minimum is a hard problem, and Octopus.alg tells you why."),
            sozinho=True,
            outras=['''
            def viagens(pesos, limite):
                recusados = [p for p in pesos if p > limite]
                feitas, carga = [], limite + 1
                for p in pesos:
                    if p <= limite:
                        if carga + p > limite:
                            feitas.append([])
                            carga = 0
                        feitas[-1].append(p)
                        carga += p
                return feitas, recusados
            '''],
            erros=[('''
            def viagens(pesos, limite):
                feitas, recusados, atual = [], [], []
                for p in pesos:
                    if p > limite:
                        recusados.append(p); continue
                    if sum(atual) + p > limite:
                        feitas.append(atual); atual = []
                    atual.append(p)
                return feitas, recusados
            ''', "última viagem sumiu"), ('''
            def viagens(pesos, limite):
                feitas, recusados, atual = [], [], []
                for p in pesos:
                    if p > limite:
                        recusados.append(p); continue
                    if sum(atual) + p >= limite:
                        feitas.append(atual); atual = []
                    atual.append(p)
                if atual: feitas.append(atual)
                return [f for f in feitas if f], recusados
            ''', "dá exatamente 10"), ('''
            def viagens(pesos, limite):
                feitas, recusados, atual = [], [], []
                for p in pesos:
                    if p > limite:
                        recusados.append(p); continue
                    if sum(atual) + p > limite:
                        feitas.append(atual); atual.clear()
                    atual.append(p)
                if atual: feitas.append(atual)
                return feitas, recusados
            ''', "a mesma lista"), ('''
            def viagens(pesos, limite):
                feitas, atual = [], []
                for p in pesos:
                    if sum(atual) + p > limite:
                        feitas.append(atual); atual = []
                    atual.append(p)
                feitas.append(atual)
                return feitas, []
            ''', "balsa de 10 t")]),
    ],
    ("""`lista.pop(0)` empurra todos os outros uma posição, o que pesa em filas grandes. Para filas de verdade use `collections.deque`, que tira do começo com `popleft()` sem mexer no resto.""",
     """`list.pop(0)` shifts all the others by one position, which gets heavy in large queues. For real queues use `collections.deque`, which takes from the start with `popleft()` without touching the rest."""),
    ("""Laços abertos aparecem em tudo que fica esperando: um serviço lendo mensagens, um menu, um jogo, uma nova tentativa quando a rede falha. Todos têm um limite de segurança, para que uma falha não vire um programa preso por horas.""",
     """Open loops show up in everything that waits: a service reading messages, a menu, a game, a retry when the network fails. They all have a safety limit, so that a failure does not become a program stuck for hours."""),
    pontes=[("/octopus-alg/", ("Filas, pilhas e o problema de encher caixas: Octopus.alg", "Queues, stacks and the bin packing problem: Octopus.alg"))],
    fontes=[("https://docs.python.org/3.12/tutorial/controlflow.html", "docs.python.org · More Control Flow Tools"), ("https://docs.python.org/3.12/library/functions.html#zip", "docs.python.org · zip")])
