import random

from .base import C, N, T, cod, missao, programa


def rio(semente, n):
    """Nível de um rio de mentira: chuvas sorteadas que descem a bacia em três etapas, em centímetros."""
    r, q, v = random.Random(semente), [0.0, 0.0, 0.0], []
    for _ in range(n):
        q[0] += r.choice([0, 0, 0, 0, 0, r.uniform(20, 160)])
        a = q[0] * .45
        q[0] -= a
        q[1] += a
        b = q[1] * .4
        q[1] -= b
        q[2] = (q[2] + b) * .82
        v.append(round(180 + q[2] + r.uniform(-1.5, 1.5), 1))
    return v


def nivel_csv():
    from datetime import date, timedelta
    d0, linhas = date(2026, 1, 1), ["dia;nivel_cm"]
    for i, v in enumerate(rio(4, 60)):
        d = (d0 + timedelta(days=i)).isoformat()
        if i in (18, 19, 41):
            continue
        linhas.append(f"{d};{str(v).replace('.', ',')}")
        if i == 9:
            linhas.append(f"{d};?")
        if i == 25:
            linhas.append("2026-02-30;210,0")
        if i == 33:
            linhas.append(f"{d};{str(round(v + 2, 1)).replace('.', ',')}")
        if i == 47:
            linhas.append("")
    return "\n".join(linhas) + "\n"


NIVEL = nivel_csv()

LEITURA = '''
"""Lê a régua do rio: cada linha boa vira uma Leitura, e cada linha ruim vira um problema."""
import csv
from dataclasses import dataclass
from datetime import date

MAXIMO = 2000


@dataclass(frozen=True)
class Leitura:
    """O nível do rio, em centímetros, num dia."""
    dia: date
    nivel: float


def ler(caminho):
    """Devolve (leituras em ordem de dia, problemas). Dia repetido: vale a última linha."""
    por_dia, problemas = {}, []
    with open(caminho, encoding="utf-8", newline="") as f:
        linhas = csv.reader(f, delimiter=";")
        next(linhas, None)
        for campos in linhas:
            if not campos:
                continue
            try:
                texto_dia, texto_nivel = campos
                dia = date.fromisoformat(texto_dia.strip())
                nivel = float(texto_nivel.replace(",", "."))
                if not 0 <= nivel <= MAXIMO:
                    raise ValueError(f"nível impossível: {nivel}")
            except ValueError as erro:
                problemas.append((linhas.line_num, str(erro)))
            else:
                por_dia[dia] = Leitura(dia, nivel)
    return [por_dia[d] for d in sorted(por_dia)], problemas
'''

ANALISE = '''
"""Perguntas sobre as leituras: que dias faltam e quando houve cheia."""
from datetime import timedelta

UM_DIA = timedelta(days=1)


def faltantes(leituras):
    """Dias sem leitura entre a primeira e a última."""
    if not leituras:
        return []
    tem = {x.dia for x in leituras}
    dia, faltam = leituras[0].dia, []
    while dia < leituras[-1].dia:
        if dia not in tem:
            faltam.append(dia)
        dia += UM_DIA
    return faltam


def cheias(leituras, cota):
    """Períodos de dias seguidos com nível na cota ou acima: lista de (início, fim, pico)."""
    periodos = []
    for x in leituras:
        if x.nivel < cota:
            continue
        if periodos and x.dia - periodos[-1][1] == UM_DIA:
            inicio, _, pico = periodos[-1]
            periodos[-1] = (inicio, x.dia, max(pico, x.nivel))
        else:
            periodos.append((x.dia, x.dia, x.nivel))
    return periodos
'''

PREVISAO = '''
"""Previsão do nível de amanhã, medida contra a mais simples possível."""

FREIO = 0.7


def ingenua(passado):
    """Amanhã será igual a hoje."""
    return passado[-1]


def prever(passado):
    """Continua o movimento de ontem para hoje, com um freio."""
    if len(passado) < 2:
        return passado[-1]
    return passado[-1] + FREIO * (passado[-1] - passado[-2])


def avaliar(serie, modelo, comeco=7):
    """Erro absoluto médio, prevendo cada dia só com os dias anteriores a ele."""
    erros = [abs(modelo(serie[:i]) - serie[i]) for i in range(comeco, len(serie))]
    return sum(erros) / len(erros)
'''

PREP_LEITURA = '''
from datetime import date, timedelta
D0 = date(2026, 1, 1)
def le(texto):
    P = Programa("leitura.py", dados={"x.csv": texto})
    r = P.chama("ler", "x.csv")
    exige(isinstance(r, tuple) and len(r) == 2, "`ler` devolve duas listas: `return leituras, problemas`.", "`ler` returns two lists: `return leituras, problemas`.")
    exige(all(hasattr(x, "dia") and hasattr(x, "nivel") for x in r[0]), "Cada leitura precisa ter os campos `dia` e `nivel`.", "Each reading needs the fields `dia` and `nivel`.")
    return [(x.dia, x.nivel) for x in r[0]], r[1]
'''

PREP_ANALISE = '''
from datetime import date, timedelta
D0 = date(2026, 1, 30)
def arruma(pares):
    P = Programa("analise.py")
    L = P.dentro(lambda: __import__("leitura")).Leitura
    return P, [L(D0 + timedelta(days=d), float(n)) for d, n in pares]
d = lambda n: D0 + timedelta(days=n)
'''

PREP_RIO = '''
def rio(semente, n):
    r, q, v = random.Random(semente), [0.0, 0.0, 0.0], []
    for _ in range(n):
        q[0] += r.choice([0, 0, 0, 0, 0, r.uniform(20, 160)])
        a = q[0] * .45; q[0] -= a; q[1] += a
        b = q[1] * .4; q[1] -= b; q[2] = (q[2] + b) * .82
        v.append(round(180 + q[2] + r.uniform(-1.5, 1.5), 1))
    return v
def erro(serie, m, c=7):
    e = [abs(m(serie[:i]) - serie[i]) for i in range(c, len(serie))]
    return sum(e) / len(e)
'''

MATA = '''
def certa(minimo):
    s = pytest_com()
    exige(s.total > 0, "O pytest não achou nenhum teste. O nome da função precisa começar com `test_`.", "pytest found no tests. The function name must start with `test_`.")
    if s.falhou or s.erros:
        n = (s.falhou + s.erros)[0]
        raise Falha(f"A sua suíte reprova o código **certo**. Reveja o valor esperado em `{n}`.", f"Your suite fails the **correct** code. Review the expected value in `{n}`.", veio=s.motivos.get(n, "")[-700:], bloco=True)
    exige(len(s.passou) >= minimo, f"O pedido é de pelo menos {minimo} testes, e o pytest contou {len(s.passou)}.", f"The request is for at least {minimo} tests, and pytest counted {len(s.passou)}.")
def mata(de, para, pt, en):
    c = fonte("analise.py"); assert de in c, de
    s = pytest_com({"analise.py": c.replace(de, para)})
    exige(s.falhou or s.erros, "Uma versão com defeito passou por todos os seus testes. " + pt, "A faulty version went through all of your tests. " + en)
'''

missao(
    "a15", "regua", 11, 90,
    ("O rio chega ao mar", "The river reaches the sea"),
    ("projeto aberto: da régua ao alerta de cheia", "open project: from the river gauge to the flood alert"),
    ("""Na foz mora uma comunidade de três mil pessoas. Há dois anos, gente voluntária lê todo dia uma régua pintada no pilar da ponte e anota o nível da água. A Defesa Civil pediu um programa que leia essas anotações, diga quando houve cheia e avise o que esperar para amanhã, dizendo também **quanto costuma errar**. É seu, do arquivo ao relatório.""",
     """At the river mouth lives a community of three thousand people. For two years, volunteers have read a ruler painted on the bridge pillar every day and written down the water level. Civil Defence asked for a program that reads those notes, says when there were floods and warns what to expect tomorrow, also saying **how much it usually misses by**. It is yours, from the file to the report."""),
    [
        T("""Um projeto assim não se escreve de uma vez. Ele é cortado em peças que se testam sozinhas, e cada etapa abaixo entrega uma:\n\n- `leitura.py`: do arquivo sujo para dados com tipo;\n- `analise.py`: as perguntas sobre o passado;\n- `test_analise.py`: a sua rede de proteção;\n- `previsao.py`: amanhã, com o erro medido;\n- `programa.py`: junta tudo e grava o relatório.\n\nO que você escrever em uma etapa é usado de verdade na seguinte.""",
          """A project like this is not written in one go. It is cut into pieces that are tested on their own, and each step below delivers one:\n\n- `leitura.py` ("reading"): from the messy file to typed data;\n- `analise.py`: the questions about the past;\n- `test_analise.py`: your safety net;\n- `previsao.py` ("forecast"): tomorrow, with its error measured;\n- `programa.py`: puts it all together and writes the report.\n\nWhat you write in one step is really used in the next."""),
        T("""A novidade desta missão é **medir uma previsão**. Duas regras valem para qualquer uma, da mais simples à rede neural. A primeira: compare com a previsão **ingênua**, "amanhã será igual a hoje". Se a sua não ganha dela, não serve. A segunda: ao prever o dia 20, use só os dias 1 a 19. Espiar o futuro dá um erro lindo no teste e um desastre na vida real.""",
          """What is new in this mission is **measuring a forecast**. Two rules apply to any of them, from the simplest to a neural network. First: compare it with the **naive** forecast, "tomorrow will be the same as today". If yours does not beat it, it is useless. Second: when forecasting day 20, use only days 1 to 19. Peeking at the future gives a beautiful error in the test and a disaster in real life."""),
        C('''
            serie = [200, 210, 230, 240]

            def ingenua(passado):
                return passado[-1]

            erros = []
            for i in range(1, len(serie)):
                previsto = ingenua(serie[:i])
                erros.append(abs(previsto - serie[i]))
                print(serie[:i], "->", previsto, "| veio", serie[i])
            print("erro médio:", round(sum(erros) / len(erros), 1))
          ''', "[200] -> 200 | veio 210\n[200, 210] -> 210 | veio 230\n[200, 210, 230] -> 230 | veio 240\nerro médio: 13.3", ("`serie[:i]` para antes da posição `i`: é a garantia de que a previsão não viu o dia que está tentando adivinhar.", "`serie[:i]` stops before position `i`: it is the guarantee that the forecast has not seen the day it is trying to guess.")),
        N("""Os dados deste rio são simulados: chuvas sorteadas que descem a bacia aos poucos. O comportamento é o de um rio de verdade, que sobe em poucos dias e desce devagar, mas os números não medem lugar nenhum.""",
          """This river's data is simulated: random rains that come down the basin little by little. It behaves like a real river, which rises in a few days and falls slowly, but the numbers do not measure any actual place."""),
    ],
    [
        programa("a15.1", ("Peça 1: ler a régua", "Piece 1: reading the gauge"),
            ("""Em `leitura.py`, crie a dataclass `Leitura` com `dia` (`date`) e `nivel` (`float`), e a função `ler(caminho)`, que devolve `(leituras, problemas)`. O arquivo tem cabeçalho, `;` entre os campos e vírgula decimal.\n\n- `leituras` sai em ordem de dia; dia repetido fica com a **última** linha;\n- data impossível, nível que não é número, fora de 0 a 2000, ou linha com campos a mais ou a menos vão para `problemas`, como `(número da linha no arquivo, motivo)`; o cabeçalho é a linha 1;\n- linha em branco é ignorada.""",
             """In `leitura.py`, create the dataclass `Leitura` ("reading") with `dia` (day, a `date`) and `nivel` (level, a `float`), and the function `ler(caminho)` ("read"; path), which returns `(leituras, problemas)` (readings, problems). The file has a header, `;` between fields and a decimal comma.\n\n- `leituras` comes out in day order; a repeated day keeps the **last** row;\n- an impossible date, a level that is not a number, outside 0 to 2000, or a row with too many or too few fields go to `problemas`, as `(line number in the file, reason)`; the header is line 1;\n- a blank line is ignored."""),
            {"leitura.py": '''
            """Lê a régua do rio."""
            import csv
            from dataclasses import dataclass
            from datetime import date


            def ler(caminho):
                ...


            if __name__ == "__main__":
                leituras, problemas = ler("nivel.csv")
                print(len(leituras), "leituras")
                print(problemas)
            '''},
            {"leitura.py": cod(LEITURA) + '''

if __name__ == "__main__":
    leituras, problemas = ler("nivel.csv")
    print(len(leituras), "leituras")
    print(problemas)
'''},
            [(("Linhas boas viram Leitura", "Good rows become Leitura"), '''
              b, p = le("dia;nivel_cm\\n2026-01-03;210,5\\n2026-01-01;200\\n2026-01-02;0\\n")
              igual(b, [(date(2026, 1, 1), 200.0), (date(2026, 1, 2), 0.0), (date(2026, 1, 3), 210.5)], "ler(...)", (lambda v: sorted(v) == [(date(2026, 1, 1), 200.0), (date(2026, 1, 2), 0.0), (date(2026, 1, 3), 210.5)], "As leituras estão certas, mas fora de ordem: o arquivo pode vir embaralhado.", "The readings are right, but out of order: the file may come shuffled."), (lambda v: len(v) == 2, "Sumiu a leitura de nível 0, que é possível: régua seca.", "The level 0 reading vanished, and it is possible: a dry gauge."))
              igual(list(p), [], "problemas")
              '''),
             (("Linhas ruins viram problema, com o número certo", "Bad rows become problems, with the right number"), '''
              b, p = le("dia;nivel_cm\\n2026-01-01;200\\n2026-02-30;210\\n\\n2026-01-02;?\\n2026-01-03;-4\\n2026-01-04;2001\\n2026-01-05\\n2026-01-06;1;2\\n2026-01-07;2000\\n")
              igual([x[0].day for x in b], [1, 7], "dias aceitos")
              igual([x[0] for x in p], [3, 5, 6, 7, 8, 9], "linhas com problema", (lambda v: v == [3, 4, 5, 6, 7, 8], "A linha em branco também conta na numeração: quem for corrigir vai abrir o arquivo no editor. `line_num`, do leitor de csv, já conta certo.", "The blank line also counts in the numbering: whoever fixes it will open the file in an editor. The csv reader's `line_num` counts correctly."), (lambda v: len(v) == 6, "Os problemas foram achados, mas a numeração não bate. O cabeçalho é a linha 1.", "The problems were found, but the numbering is off. The header is line 1."))
              exige(all(isinstance(x[1], str) and x[1].strip() for x in p), "Cada problema precisa de um motivo em texto.", "Each problem needs a reason in text.", veio=p)
              '''),
             (("Dia repetido: vale a última linha", "Repeated day: the last row counts"), 'b, p = le("dia;nivel_cm\\n2026-01-01;200\\n2026-01-02;300\\n2026-01-01;205,5\\n2026-01-02;??\\n")\nigual(b, [(date(2026, 1, 1), 205.5), (date(2026, 1, 2), 300.0)], "ler(...)", (lambda v: v[:1] == [(date(2026, 1, 1), 200.0)], "Do dia repetido ficou a primeira linha. A correção vem depois: vale a última.", "The first row of the repeated day was kept. The correction comes later: the last one counts."))\nigual(len(p), 1, "quantidade de problemas")'),
             (("Só o cabeçalho, e um arquivo grande", "Only the header, and a large file"), '''
              igual(le("dia;nivel_cm\\n")[0], [], "arquivo só com cabeçalho")
              v = [(D0 + timedelta(days=i), round(sorteio.uniform(100, 500), 1)) for i in range(300)]
              m = v[:]; sorteio.shuffle(m)
              igual(le("dia;nivel_cm\\n" + "".join(f"{a};{str(n).replace('.', ',')}\\n" for a, n in m))[0], v, "300 dias embaralhados")
              ''')],
            [("Um dicionário `{dia: Leitura}` resolve o dia repetido: a última linha substitui a anterior. No fim, percorra as chaves em ordem.", "A dictionary `{day: Leitura}` solves the repeated day: the last row replaces the earlier one. At the end, go through the keys in order."),
             ("`date.fromisoformat` e `float` levantam `ValueError`, e desempacotar um número errado de campos também. Um `try` só cobre os três.", "`date.fromisoformat` and `float` raise `ValueError`, and so does unpacking the wrong number of fields. A single `try` covers all three."),
             ("Para a faixa, levante você: `if not 0 <= nivel <= 2000: raise ValueError(...)`. E o leitor de csv tem `line_num`.", "For the range, raise it yourself: `if not 0 <= nivel <= 2000: raise ValueError(...)`. And the csv reader has `line_num`.")],
            ("Tudo o que vem depois recebe `Leitura`, com data e número de verdade. A sujeira ficou presa nesta peça, e a lista de problemas volta para quem anota a régua.",
             "Everything that comes next receives `Leitura`, with a real date and number. The mess stayed trapped in this piece, and the list of problems goes back to whoever writes down the gauge."),
            principal="leitura.py", dados={"nivel.csv": NIVEL}, preparo=PREP_LEITURA,
            outras=[{"leitura.py": '''
            from dataclasses import dataclass
            from datetime import datetime, date

            @dataclass
            class Leitura:
                dia: date
                nivel: float

            def ler(caminho):
                boas, problemas = {}, []
                texto = open(caminho, encoding="utf-8").read().splitlines()
                for n, linha in enumerate(texto[1:], start=2):
                    if not linha.strip():
                        continue
                    partes = linha.split(";")
                    try:
                        if len(partes) != 2:
                            raise ValueError("campos")
                        d = datetime.strptime(partes[0], "%Y-%m-%d").date()
                        v = float(partes[1].replace(",", "."))
                        if v < 0 or v > 2000:
                            raise ValueError("faixa")
                        boas[d] = Leitura(d, v)
                    except ValueError as e:
                        problemas.append((n, f"{linha!r}: {e}"))
                return sorted(boas.values(), key=lambda x: x.dia), problemas
            '''}],
            erros=[({"leitura.py": '''
            import csv
            from dataclasses import dataclass
            from datetime import date

            @dataclass
            class Leitura:
                dia: date
                nivel: float

            def ler(caminho):
                boas, ruins = {}, []
                with open(caminho, encoding="utf-8", newline="") as f:
                    for n, c in enumerate(csv.reader(f, delimiter=";"), start=1):
                        if n == 1 or not c:
                            continue
                        try:
                            a, b = c
                            d, v = date.fromisoformat(a), float(b.replace(",", "."))
                            if not 0 <= v <= 2000:
                                raise ValueError("faixa")
                            boas[d] = Leitura(d, v)
                        except ValueError as e:
                            ruins.append((n - 1, str(e)))
                return [boas[k] for k in sorted(boas)], ruins
            '''}, "numeração não bate"),
                   ({"leitura.py": '''
            import csv
            from dataclasses import dataclass
            from datetime import date

            @dataclass
            class Leitura:
                dia: date
                nivel: float

            def ler(caminho):
                boas, ruins = [], []
                with open(caminho, encoding="utf-8", newline="") as f:
                    r = csv.reader(f, delimiter=";")
                    next(r)
                    for a, b in r:
                        boas.append(Leitura(date.fromisoformat(a), float(b.replace(",", "."))))
                return boas, ruins
            '''}, "fora de ordem")]),
        programa("a15.2", ("Peça 2: perguntar ao passado", "Piece 2: asking the past"),
            ("""Em `analise.py`, escreva duas funções que recebem a lista de `Leitura` em ordem de dia:\n\n- `faltantes(leituras)`: a lista de datas sem leitura entre a primeira e a última;\n- `cheias(leituras, cota)`: os períodos de **dias seguidos** com `nivel` maior ou igual à `cota`, como lista de `(inicio, fim, pico)`. Um dia sem leitura no meio encerra o período: ninguém sabe o que houve ali.""",
             """In `analise.py`, write two functions that receive the list of `Leitura` in day order:\n\n- `faltantes(leituras)` ("missing"): the list of dates without a reading between the first and the last;\n- `cheias(leituras, cota)` ("floods"; threshold): the periods of **consecutive days** with `nivel` greater than or equal to `cota`, as a list of `(start, end, peak)`. A day without a reading in the middle ends the period: nobody knows what happened there."""),
            {"analise.py": '''
            """Perguntas sobre as leituras do rio."""
            from datetime import timedelta


            def faltantes(leituras):
                ...


            def cheias(leituras, cota):
                ...


            if __name__ == "__main__":
                from leitura import ler

                leituras, _ = ler("nivel.csv")
                print(faltantes(leituras))
                print(cheias(leituras, 300))
            '''},
            {"analise.py": cod(ANALISE) + '''

if __name__ == "__main__":
    from leitura import ler

    leituras, _ = ler("nivel.csv")
    print(faltantes(leituras))
    print(cheias(leituras, 300))
'''},
            [(("Dias que faltam, até na virada do mês", "Missing days, even across months"), '''
              P, x = arruma([(0, 1), (1, 1), (4, 1), (5, 1), (7, 1)])
              P.caso("faltantes", [x], [d(2), d(3), d(6)])
              P, x = arruma([(0, 1), (1, 1)]); P.caso("faltantes", [x], [])
              P.caso("faltantes", [[]], [])
              '''),
             (("Uma cheia, com começo, fim e pico", "One flood, with start, end and peak"), '''
              P, x = arruma([(0, 100), (1, 300), (2, 420), (3, 350), (4, 299.9)])
              P.caso("cheias", [x, 300], [(d(1), d(3), 420.0)], (lambda v: v == [(d(2), d(3), 420.0)], "Um dia com nível **igual** à cota já é cheia: use `>=`.", "A day with a level **equal** to the threshold is already a flood: use `>=`."))
              '''),
             (("Cheia que ainda não acabou, e nenhuma", "A flood that is not over yet, and none"), '''
              P, x = arruma([(0, 500), (1, 100), (2, 310), (3, 320)])
              P.caso("cheias", [x, 300], [(d(0), d(0), 500.0), (d(2), d(3), 320.0)], (lambda v: isinstance(v, list) and len(v) == 1, "A última cheia ainda estava acontecendo no fim dos dados e ficou de fora. É justamente a mais importante.", "The last flood was still going on at the end of the data and was left out. It is precisely the most important one."))
              P.caso("cheias", [x, 900], []); P.caso("cheias", [[], 300], [])
              '''),
             (("Dia sem leitura encerra o período", "A day without a reading ends the period"), '''
              P, x = arruma([(0, 400), (1, 410), (3, 405), (4, 100)])
              P.caso("cheias", [x, 300], [(d(0), d(1), 410.0), (d(3), d(3), 405.0)], (lambda v: isinstance(v, list) and len(v) == 1, "Faltou a leitura do dia 2, e o seu código emendou as duas cheias numa só. Compare as datas, e não a posição na lista.", "The reading for day 2 is missing, and your code merged the two floods into one. Compare the dates, not the position in the list."))
              '''),
             (("Um ano sorteado", "A random year"), '''
              pares = [(i, sorteio.choice([100, 250, 300, 480, 510])) for i in range(365) if sorteio.random() > .1]
              P, x = arruma(pares); esp = []
              for i, n in pares:
                  if n < 300: continue
                  if esp and esp[-1][1] == d(i - 1): esp[-1] = (esp[-1][0], d(i), max(esp[-1][2], float(n)))
                  else: esp.append((d(i), d(i), float(n)))
              P.caso("cheias", [x, 300], esp)
              tem = {i for i, _ in pares}
              P.caso("faltantes", [x], [d(i) for i in range(min(tem), max(tem)) if i not in tem])
              ''')],
            [("Para os faltantes, ande um dia de cada vez com `timedelta(days=1)` e pergunte se a data está num conjunto.", "For the missing days, walk one day at a time with `timedelta(days=1)` and ask whether the date is in a set."),
             ("Para as cheias, guarde a lista de períodos. Se o dia vem logo depois do `fim` do último período, estique-o; senão, abra um novo.", "For the floods, keep the list of periods. If the day comes right after the `end` of the last period, stretch it; otherwise, open a new one."),
             ("Tupla não muda: para esticar, troque a última inteira, `periodos[-1] = (inicio, x.dia, max(pico, x.nivel))`.", "Tuples do not change: to stretch, replace the whole last one, `periodos[-1] = (inicio, x.dia, max(pico, x.nivel))`.")],
            ("Abrir ou esticar o último período dispensa a variável \"estou numa cheia\" e o conserto depois do laço, onde mora o esquecimento mais comum: a cheia que está acontecendo agora.",
             "Opening or stretching the last period does away with the \"I am in a flood\" variable and the fix after the loop, where the most common oversight lives: the flood that is happening right now."),
            principal="analise.py", fixos={"leitura.py": LEITURA}, herda={"leitura.py": "a15.1"}, dados={"nivel.csv": NIVEL}, preparo=PREP_ANALISE,
            outras=[{"analise.py": '''
            from datetime import timedelta

            def faltantes(leituras):
                saida = []
                for a, b in zip(leituras, leituras[1:]):
                    saida += [a.dia + timedelta(days=k) for k in range(1, (b.dia - a.dia).days)]
                return saida

            def cheias(leituras, cota):
                saida, grupo = [], []
                for x in leituras:
                    if grupo and (x.nivel < cota or (x.dia - grupo[-1].dia).days > 1):
                        saida.append(grupo)
                        grupo = []
                    if x.nivel >= cota:
                        grupo.append(x)
                if grupo:
                    saida.append(grupo)
                return [(g[0].dia, g[-1].dia, max(x.nivel for x in g)) for g in saida]
            '''}],
            erros=[({"analise.py": '''
            from datetime import timedelta

            def faltantes(l):
                return [a.dia + timedelta(days=k) for a, b in zip(l, l[1:]) for k in range(1, (b.dia - a.dia).days)]

            def cheias(leituras, cota):
                saida, grupo = [], []
                for x in leituras:
                    if x.nivel >= cota:
                        grupo.append(x)
                    elif grupo:
                        saida.append((grupo[0].dia, grupo[-1].dia, max(g.nivel for g in grupo)))
                        grupo = []
                return saida
            '''}, "ainda estava acontecendo"),
                   ({"analise.py": '''
            from datetime import timedelta

            def faltantes(l):
                return [a.dia + timedelta(days=k) for a, b in zip(l, l[1:]) for k in range(1, (b.dia - a.dia).days)]

            def cheias(leituras, cota):
                saida, grupo = [], []
                for x in leituras + [None]:
                    if x and x.nivel >= cota:
                        grupo.append(x)
                    elif grupo:
                        saida.append((grupo[0].dia, grupo[-1].dia, max(g.nivel for g in grupo)))
                        grupo = []
                return saida
            '''}, "emendou as duas cheias")]),
        programa("a15.3", ("Peça 3: a rede de proteção", "Piece 3: the safety net"),
            ("""Outra pessoa vai mexer em `analise.py` no ano que vem. Escreva em `test_analise.py` pelo menos 5 testes que aprovem este código e reprovem quem quebrar: a cota exata, o dia sem leitura no meio, a cheia que chega ao último dia, o pico e os dias faltantes. Aqui `analise.py` é a versão de referência, só para leitura.""",
             """Someone else will change `analise.py` next year. Write in `test_analise.py` at least 5 tests that pass this code and fail anyone who breaks: the exact threshold, the day without a reading in the middle, the flood that reaches the last day, the peak and the missing days. Here `analise.py` is the reference version, read-only."""),
            {"test_analise.py": '''
            from datetime import date

            from analise import cheias, faltantes
            from leitura import Leitura


            def dias(*niveis):
                """Cria leituras em dias seguidos a partir de 1º de março. None: dia sem leitura."""
                return [
                    Leitura(date(2026, 3, i), float(n)) for i, n in enumerate(niveis, 1) if n is not None
                ]


            def test_sem_cheia():
                assert cheias(dias(100, 120), 300) == []
            '''},
            {"test_analise.py": '''
            from datetime import date

            from analise import cheias, faltantes
            from leitura import Leitura


            def dias(*niveis):
                """Cria leituras em dias seguidos a partir de 1º de março. None: dia sem leitura."""
                return [
                    Leitura(date(2026, 3, i), float(n)) for i, n in enumerate(niveis, 1) if n is not None
                ]


            def dia(n):
                return date(2026, 3, n)


            def test_sem_cheia():
                assert cheias(dias(100, 120), 300) == []


            def test_cota_exata_conta():
                assert cheias(dias(299, 300, 299), 300) == [(dia(2), dia(2), 300)]


            def test_pico_no_meio():
                assert cheias(dias(310, 450, 320, 100), 300) == [(dia(1), dia(3), 450)]


            def test_cheia_ate_o_ultimo_dia():
                assert cheias(dias(100, 310, 320), 300) == [(dia(2), dia(3), 320)]


            def test_dia_sem_leitura_separa():
                assert cheias(dias(310, None, 320), 300) == [
                    (dia(1), dia(1), 310),
                    (dia(3), dia(3), 320),
                ]


            def test_faltantes():
                assert faltantes(dias(1, None, None, 1, None, 1)) == [dia(2), dia(3), dia(5)]
                assert faltantes([]) == []
            '''},
            [(("Aprova o código certo", "Passes the correct code"), "certa(5)"),
             (("Pega o erro da cota", "Catches the threshold bug"), 'mata("x.nivel < cota", "x.nivel <= cota", "Nela, um dia com nível exatamente na cota não conta como cheia.", "In it, a day with a level exactly at the threshold does not count as a flood.")'),
             (("Pega a emenda sobre um dia sem leitura", "Catches the merge over a day without a reading"), 'mata("x.dia - periodos[-1][1] == UM_DIA", "x.dia - periodos[-1][1] <= 2 * UM_DIA", "Nela, duas cheias separadas por um dia sem leitura viram uma só. Use `None` em `dias(...)`.", "In it, two floods separated by a day without a reading become one. Use `None` in `dias(...)`.")\nmata("x.dia - periodos[-1][1] == UM_DIA", "False", "Nela, cada dia vira uma cheia separada.", "In it, each day becomes a separate flood.")'),
             (("Pega o pico errado e a cheia que some", "Catches the wrong peak and the vanished flood"), 'mata("max(pico, x.nivel)", "x.nivel", "Nela, o pico é o nível do último dia. Teste uma cheia que sobe e depois desce.", "In it, the peak is the last day\'s level. Test a flood that rises and then falls.")\nmata("max(pico, x.nivel)", "pico", "Nela, o pico é o nível do primeiro dia. Teste uma cheia que sobe.", "In it, the peak is the first day\'s level. Test a flood that rises.")\nmata("    return periodos", "    return [p for p in periodos if p[1] != leituras[-1].dia]", "Nela, a cheia que ainda está acontecendo no último dia some.", "In it, the flood still going on at the last day vanishes.")'),
             (("Pega os dias faltantes errados", "Catches wrong missing days"), 'mata("dia < leituras[-1].dia", "dia < leituras[-1].dia and not faltam", "Nela, só o primeiro dia faltante aparece.", "In it, only the first missing day shows up.")\nmata("if dia not in tem", "if dia in tem", "Nela, `faltantes` devolve os dias que **têm** leitura.", "In it, `faltantes` returns the days that **have** a reading.")')],
            [("Copie `test_sem_cheia`, mude o nome e os números. A função `dias` já monta as leituras: `dias(310, None, 320)` deixa o dia 2 sem leitura.", "Copy `test_sem_cheia`, change the name and the numbers. The `dias` function builds the readings: `dias(310, None, 320)` leaves day 2 without a reading."),
             ("Um bom caso para o pico sobe e desce: `dias(310, 450, 320)`. O esperado é `[(date(2026, 3, 1), date(2026, 3, 3), 450)]`.", "A good case for the peak goes up and down: `dias(310, 450, 320)`. The expected value is `[(date(2026, 3, 1), date(2026, 3, 3), 450)]`.")],
            ("Os defeitos plantados aqui são os que você acabou de evitar na peça 2. Teste bom é memória: ele guarda, para quem vier depois, os lugares onde é fácil errar.",
             "The bugs planted here are the ones you have just avoided in piece 2. A good test is memory: it keeps, for whoever comes next, the places where it is easy to go wrong."),
            principal="test_analise.py", pytest=True, pacotes=["pytest"], fixos={"analise.py": ANALISE, "leitura.py": LEITURA}, preparo=MATA,
            outras=[{"test_analise.py": '''
            from datetime import date, timedelta
            import pytest
            import analise
            from leitura import Leitura
            D = date(2025, 12, 30)

            def L(i, n):
                return Leitura(D + timedelta(days=i), n)

            @pytest.mark.parametrize('l,e', [([L(0, 300)], [(D, D, 300)]), ([L(0, 299.9)], []), ([L(0, 1), L(1, 350), L(2, 340)], [(D + timedelta(1), D + timedelta(2), 350)]), ([L(0, 350), L(2, 340)], [(D, D, 350), (D + timedelta(2), D + timedelta(2), 340)]), ([L(0, 310), L(1, 390), L(2, 305), L(3, 2)], [(D, D + timedelta(2), 390)]), ([], [])])
            def test_cheias(l, e):
                assert analise.cheias(l, 300) == e

            @pytest.mark.parametrize('dias,f', [([0, 1], []), ([0, 3], [1, 2]), ([], []), ([0, 1, 3, 5], [2, 4])])
            def test_falt(dias, f):
                assert analise.faltantes([L(i, 1) for i in dias]) == [D + timedelta(i) for i in f]
            '''}],
            erros=[({"test_analise.py": '''
            from datetime import date
            from analise import cheias, faltantes
            from leitura import Leitura

            def test_a():
                assert cheias([], 1) == []
            '''}, "pelo menos 5"),
                   ({"test_analise.py": '''
            import pytest
            from datetime import date
            from analise import cheias, faltantes
            from leitura import Leitura

            @pytest.mark.parametrize("n", range(6))
            def test_a(n):
                assert cheias([Leitura(date(2026, 1, 1), 100.0 * n)], 1000) == []
            '''}, "exatamente na cota")]),
        programa("a15.4", ("Peça 4: prever, e medir o erro", "Piece 4: forecasting, and measuring the error"),
            ("""Em `previsao.py`, escreva:\n\n- `ingenua(passado)`: devolve o último valor da lista;\n- `avaliar(serie, modelo, comeco=7)`: para cada posição de `comeco` até o fim, chama `modelo` só com os valores **anteriores** e devolve a média das diferenças absolutas;\n- `prever(passado)`: o **seu** modelo. Ele precisa errar pelo menos 15% menos que a ingênua em rios que você não viu, e funcionar até com um valor só.\n\nAqui não há resposta única: teste ideias e compare os números.""",
             """In `previsao.py`, write:\n\n- `ingenua(passado)` ("naive"; past): returns the last value of the list;\n- `avaliar(serie, modelo, comeco=7)` ("evaluate"; series, model, start): for each position from `comeco` to the end, it calls `modelo` with only the **earlier** values and returns the average of the absolute differences;\n- `prever(passado)` ("forecast"): **your** model. It has to miss by at least 15% less than the naive one on rivers you have not seen, and work even with a single value.\n\nThere is no single answer here: try ideas and compare the numbers."""),
            {"previsao.py": '''
            """Previsão do nível de amanhã."""


            def ingenua(passado):
                ...


            def avaliar(serie, modelo, comeco=7):
                ...


            def prever(passado):
                """O seu modelo. Dica do rio: água que está subindo costuma continuar subindo."""
                return sum(passado) / len(passado)


            if __name__ == "__main__":
                from leitura import ler

                serie = [x.nivel for x in ler("nivel.csv")[0]]
                print("ingênua:", avaliar(serie, ingenua))
                print("a minha:", avaliar(serie, prever))
            '''},
            {"previsao.py": cod(PREVISAO) + '''

if __name__ == "__main__":
    from leitura import ler

    serie = [x.nivel for x in ler("nivel.csv")[0]]
    print("ingênua:", round(avaliar(serie, ingenua), 2))
    print("a minha:", round(avaliar(serie, prever), 2))
'''},
            [(("A linha de base e a conta do erro", "The baseline and the error calculation"), '''
              P = Programa("previsao.py")
              P.caso("ingenua", [[200.0, 210.0, 230.0]], 230.0)
              s = [200.0, 210.0, 230.0, 240.0, 220.0]
              f = P.pega("ingenua")
              igual(P.chama("avaliar", s, f, comeco=1), 15.0, "avaliar([200, 210, 230, 240, 220], ingenua, comeco=1)", (0.0, "Erro zero é bom demais: o modelo recebeu o próprio dia que devia prever. Passe `serie[:i]`, que para antes de `i`.", "Zero error is too good: the model received the very day it had to forecast. Pass `serie[:i]`, which stops before `i`."), (lambda v: isinstance(v, float) and v < 15, "O erro saiu menor que o verdadeiro. Sem `abs`, errar para cima cancela errar para baixo.", "The error came out smaller than the true one. Without `abs`, missing high cancels missing low."))
              s = rio(sorteio.randrange(9999), 40)
              igual(round(P.chama("avaliar", s, f), 6), round(erro(s, lambda p: p[-1]), 6), "avaliar(série de 40 dias, ingenua)")
              '''),
             (("O modelo nunca vê o futuro", "The model never sees the future"), '''
              P = Programa("previsao.py"); vistos = []
              s = [float(x) for x in range(100, 112)]
              def espia(passado):
                  vistos.append(list(passado)); return 0.0
              P.chama("avaliar", s, espia, comeco=9)
              exige(vistos == [s[:9], s[:10], s[:11]], "O modelo recebeu dias que não devia, ou deixou de receber algum do passado. Para prever a posição `i`, ele recebe `serie[:i]`.", "The model received days it should not have, or missed some of the past. To forecast position `i`, it receives `serie[:i]`.", veio=[f"{len(v)} valores" for v in vistos], esperado=["9 valores", "10 valores", "11 valores"])
              '''),
             (("prever ganha da ingênua em três rios novos", "prever beats the naive one on three new rivers"), '''
              P = Programa("previsao.py"); f = P.pega("prever"); placar = []
              for k in range(3):
                  s = rio(sorteio.randrange(10**6), 160)
                  meu = P.dentro(lambda: erro(s, f), "prever em um rio novo de 160 dias"); base = erro(s, lambda p: p[-1])
                  placar.append((meu, base))
              txt = "; ".join(f"{a:.1f} cm contra {b:.1f} cm" for a, b in placar)
              exige(all(a <= .85 * b for a, b in placar), ("A média do passado chega sempre atrasada: quando a água sobe, ela ainda lembra da seca. Use os últimos dois ou três dias e o movimento entre eles." if placar[0][0] > placar[0][1] * 1.2 else "Quase: a sua previsão ainda não erra 15% menos que a ingênua. Experimente somar ao último valor uma parte da última variação."), ("The average of the past always arrives late: when the water rises, it still remembers the drought. Use the last two or three days and the movement between them." if placar[0][0] > placar[0][1] * 1.2 else "Almost: your forecast still does not miss by 15% less than the naive one. Try adding to the last value a part of the last change."), veio=txt, esperado="≤ 85%")
              '''),
             (("Funciona com pouco passado", "Works with little past"), '''
              P = Programa("previsao.py")
              for p in ([250.0], [250.0, 250.0], [200.0, 210.0, 220.0]):
                  v = P.chama("prever", p)
                  exige(isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v < 600, "Com poucos dias, `prever` precisa devolver um número plausível.", "With few days, `prever` must return a plausible number.", veio=v)
              ''')],
            [("Comece por `ingenua` e `avaliar`: com a régua pronta, cada ideia nova se mede em segundos.", "Start with `ingenua` and `avaliar`: with the ruler ready, each new idea is measured in seconds."),
             ("O rio tem embalo: se subiu 20 cm hoje, amanhã deve subir mais um pouco. `passado[-1] - passado[-2]` é a última variação.", "The river has momentum: if it rose 20 cm today, tomorrow it should rise a bit more. `passado[-1] - passado[-2]` is the last change."),
             ("Some só uma parte da variação (experimente 0.5, 0.7, 0.9) e, com um valor só, devolva o próprio.", "Add only a part of the change (try 0.5, 0.7, 0.9) and, with a single value, return it.")],
            ("Uma linha de conta venceu a ingênua porque você pensou no rio. Só vale trocar por um modelo maior se ele ganhar **desta** marca, medida do mesmo jeito.",
             "One line of arithmetic beat the naive forecast because you thought about the river. It is only worth switching to a bigger model if it beats **this** mark, measured the same way."),
            principal="previsao.py", fixos={"leitura.py": LEITURA}, herda={"leitura.py": "a15.1"}, dados={"nivel.csv": NIVEL}, preparo=PREP_RIO,
            outras=[{"previsao.py": '''
            def ingenua(passado):
                return passado[-1]

            def avaliar(serie, modelo, comeco=7):
                total = 0
                for i in range(comeco, len(serie)):
                    total += abs(serie[i] - modelo(serie[:i]))
                return total / (len(serie) - comeco)

            def prever(passado):
                if len(passado) < 3:
                    return passado[-1]
                a, b, c = passado[-3:]
                return c + 0.8 * (c - b) - 0.1 * (b - a)
            '''}],
            erros=[({"previsao.py": "def ingenua(p):\n    return p[-1]\n\ndef avaliar(s, modelo, comeco=7):\n    e = [abs(modelo(s[:i + 1]) - s[i]) for i in range(comeco, len(s))]\n    return sum(e) / len(e)\n\nprever = ingenua\n"}, "Erro zero é bom demais"),
                   ({"previsao.py": "def ingenua(p):\n    return p[-1]\n\ndef avaliar(s, modelo, comeco=7):\n    e = [abs(modelo(s[:i]) - s[i]) for i in range(comeco, len(s))]\n    return sum(e) / len(e)\n\ndef prever(p):\n    return sum(p[-5:]) / len(p[-5:])\n"}, "chega sempre atrasada"),
                   ({"previsao.py": "def ingenua(p):\n    return p[-1]\n\ndef avaliar(s, modelo, comeco=7):\n    e = [abs(modelo(s[:i]) - s[i]) for i in range(comeco, len(s))]\n    return sum(e) / len(e)\n\nprever = ingenua\n"}, "ainda não erra 15%")]),
        programa("a15.5", ("Peça 5: o programa inteiro", "Piece 5: the whole program"),
            ("""Junte as suas peças em `programa.py`. Ele lê `nivel.csv` e `config.json` (`{"cota": 300}`) e grava `relatorio.json` com:\n\n- `leituras` e `descartadas`: quantas; `faltantes`: lista de datas em texto (`2026-01-19`);\n- `cheias`: lista de `{"inicio", "fim", "pico"}`;\n- `previsao`: `{"dia", "nivel", "erro_medio", "erro_ingenuo"}`, para o dia seguinte à última leitura, com 1 casa decimal. Com menos de 10 leituras, `null`;\n- `alerta`: `true` se a última leitura **ou** a previsão chegar à cota;\n- `minha_analise`: `{"pergunta", "resposta"}`, uma pergunta **sua** sobre o rio, respondida com os dados.\n\nNa tela, uma ou mais linhas para quem mora na foz, com a palavra `ALERTA` quando for o caso, e só nele. Se `nivel.csv` não existir, explique em uma linha, sem traceback e sem gravar relatório.""",
             """Put your pieces together in `programa.py`. It reads `nivel.csv` and `config.json` (`{"cota": 300}`, the threshold) and writes `relatorio.json` with:\n\n- `leituras` and `descartadas` (readings, discarded): how many; `faltantes` (missing): a list of dates as text (`2026-01-19`);\n- `cheias` (floods): a list of `{"inicio", "fim", "pico"}` (start, end, peak);\n- `previsao` (forecast): `{"dia", "nivel", "erro_medio", "erro_ingenuo"}` (day, level, mean error, naive error), for the day after the last reading, with 1 decimal place. With fewer than 10 readings, `null`;\n- `alerta`: `true` if the last reading **or** the forecast reaches the threshold;\n- `minha_analise` (my analysis): `{"pergunta", "resposta"}` (question, answer), a question of **yours** about the river, answered with the data.\n\nOn the screen, one or more lines for the people who live at the mouth, with the word `ALERTA` when that is the case, and only then. If `nivel.csv` does not exist, explain it in one line, with no traceback and without writing a report."""),
            '''
            """Relatório diário da régua do rio."""

            ''',
            '''
            """Relatório diário da régua do rio."""
            import json
            from datetime import timedelta

            from analise import cheias, faltantes
            from leitura import ler
            from previsao import avaliar, ingenua, prever

            MINIMO = 10


            def prever_amanha(leituras):
                """Previsão com os dois erros, ou None quando há poucas leituras."""
                if len(leituras) < MINIMO:
                    return None
                serie = [x.nivel for x in leituras]
                return {
                    "dia": str(leituras[-1].dia + timedelta(days=1)),
                    "nivel": round(prever(serie), 1),
                    "erro_medio": round(avaliar(serie, prever), 1),
                    "erro_ingenuo": round(avaliar(serie, ingenua), 1),
                }


            def maior_subida(leituras):
                """A pergunta extra: a maior subida de um dia para o outro."""
                subidas = [
                    (b.nivel - a.nivel, str(b.dia))
                    for a, b in zip(leituras, leituras[1:])
                    if b.dia - a.dia == timedelta(days=1)
                ]
                if not subidas:
                    resposta = "faltam dias seguidos para responder"
                else:
                    tamanho, dia = max(subidas)
                    resposta = f"{tamanho:.1f} cm, em {dia}"
                return {"pergunta": "Qual foi a maior subida em um dia?", "resposta": resposta}


            def montar(leituras, problemas, cota):
                """Monta o relatório inteiro, pronto para virar JSON."""
                previsao = prever_amanha(leituras)
                niveis = [leituras[-1].nivel] if leituras else []
                if previsao:
                    niveis.append(previsao["nivel"])
                return {
                    "leituras": len(leituras),
                    "descartadas": len(problemas),
                    "faltantes": [str(d) for d in faltantes(leituras)],
                    "cheias": [
                        {"inicio": str(a), "fim": str(b), "pico": p} for a, b, p in cheias(leituras, cota)
                    ],
                    "previsao": previsao,
                    "alerta": any(n >= cota for n in niveis),
                    "minha_analise": maior_subida(leituras),
                }


            def main():
                """Lê os arquivos, grava o relatório e avisa quem mora na foz."""
                with open("config.json", encoding="utf-8") as f:
                    cota = json.load(f)["cota"]
                try:
                    leituras, problemas = ler("nivel.csv")
                except FileNotFoundError:
                    print("Não encontrei nivel.csv. Peça o arquivo a quem anota a régua.")
                    return
                relatorio = montar(leituras, problemas, cota)
                with open("relatorio.json", "w", encoding="utf-8") as f:
                    json.dump(relatorio, f, ensure_ascii=False, indent=2)
                p = relatorio["previsao"]
                if relatorio["alerta"]:
                    print(f"ALERTA: o rio está na cota de {cota} cm ou deve chegar a ela.")
                else:
                    print("Rio abaixo da cota.")
                if p:
                    print(f"Amanhã: perto de {p['nivel']} cm, errando em média {p['erro_medio']} cm.")


            if __name__ == "__main__":
                main()
            ''',
            [(("Contas, faltas e cheias do arquivo", "Counts, gaps and floods in the file"), '''
              r, j = rel()
              igual([j["leituras"], j["descartadas"]], [57, 2], "leituras e descartadas")
              igual(j["faltantes"], ["2026-01-19", "2026-01-20", "2026-02-11"], "faltantes")
              for k in (0, 1):
                  dados = r_novo(sorteio); cota = sorteio.randrange(200, 280); r, j = rel(csv_de(dados), cota); esp = []
                  for i, n in dados:
                      if n < cota: continue
                      if esp and esp[-1][1] == i - 1: esp[-1] = [esp[-1][0], i, max(esp[-1][2], n)]
                      else: esp.append([i, i, n])
                  igual(j["cheias"], [{"inicio": dt(a), "fim": dt(b), "pico": p} for a, b, p in esp], f"cheias com cota {cota}")
              '''),
             (("Previsão com o erro ao lado", "Forecast with its error beside it"), '''
              dados = r_novo(sorteio); r, j = rel(csv_de(dados), 5000); s = [n for _, n in dados]; p = j["previsao"]
              exige(isinstance(p, dict), "Com mais de 10 leituras, `previsao` precisa ser preenchida.", "With more than 10 readings, `previsao` must be filled in.", veio=p)
              P = Programa("previsao.py"); meu = P.chama("prever", s)
              igual(p["dia"], dt(dados[-1][0] + 1), "previsao.dia")
              igual(float(p["nivel"]), float(round(meu, 1)), "previsao.nivel", (lambda v: abs(v - meu) < .1, "Falta arredondar `nivel` em 1 casa.", "`nivel` is not rounded to 1 place."))
              igual(float(p["erro_medio"]), float(round(erro(s, P.pega("prever")), 1)), "previsao.erro_medio")
              igual(float(p["erro_ingenuo"]), float(round(erro(s, lambda q: q[-1]), 1)), "previsao.erro_ingenuo")
              '''),
             (("O alerta toca quando precisa, e só quando precisa", "The alert sounds when needed, and only then"), '''
              calmo = [(i, 200.0) for i in range(12)]
              for d_, cota, esp, pt, en in (
                  (calmo, 300, False, "Rio parado em 200 cm e cota de 300: não há alerta.", "River still at 200 cm and a threshold of 300: there is no alert."),
                  (calmo, 200, True, "O nível está exatamente na cota: já é alerta.", "The level is exactly at the threshold: that is already an alert."),
                  ([(i, 200.0) for i in range(12)] + [(12, 350.0), (13, 200.0), (14, 200.0)], 300, False, "A cheia já passou: o alerta fala de hoje e de amanhã.", "The flood has passed: the alert is about today and tomorrow."),
                  ([(0, 350.0)], 300, True, "Com uma leitura só não há previsão, mas o nível de hoje já passa da cota.", "With a single reading there is no forecast, but today's level is already above the threshold.")):
                  r, j = rel(csv_de(d_), cota)
                  exige(j["alerta"] is esp, pt, en, veio=j["alerta"], esperado=esp)
                  exige(("ALERTA" in r.saida) == esp, "A tela e o relatório não dizem a mesma coisa: `ALERTA` aparece na tela só quando `alerta` é `true`. " + pt, "The screen and the report disagree: `ALERTA` shows on the screen only when `alerta` is `true`. " + en, veio=r.saida)
              s = [200.0 + 9 * i for i in range(12)]; amanha = Programa("previsao.py").chama("prever", s)
              if amanha > s[-1] + 1:
                  cota = (s[-1] + amanha) / 2
                  r, j = rel(csv_de(list(enumerate(s))), cota)
                  exige(j["alerta"] is True and "ALERTA" in r.saida, f"O rio sobe 9 cm por dia e está em {s[-1]} cm, abaixo da cota de {cota:.1f}, mas a sua previsão para amanhã passa dela. O alerta existe para esse caso: avisar **antes**.", f"The river rises 9 cm a day and is at {s[-1]} cm, below the threshold of {cota:.1f}, but your forecast for tomorrow goes above it. The alert exists for this case: to warn **before**.", veio=j["alerta"], esperado=True)
              '''),
             (("Poucos dados, nenhum dado e nenhum arquivo", "Little data, no data and no file"), '''
              r, j = rel(csv_de([(i, 100.0) for i in range(9)]), 300)
              exige(j["previsao"] is None, "Com 9 leituras não dá para medir o erro: `previsao` precisa ser `null`.", "With 9 readings the error cannot be measured: `previsao` must be `null`.", veio=j["previsao"])
              r, j = rel("dia;nivel_cm\\n", 300)
              igual([j["leituras"], j["cheias"], j["alerta"]], [0, [], False], "arquivo só com cabeçalho")
              r = programa(dados={"nivel.csv": None})
              exige(len(r.linhas) == 1, "Sem `nivel.csv`, mostre uma linha explicando o que falta.", "Without `nivel.csv`, print one line explaining what is missing.", veio=r.saida or "(nada)")
              exige(not r.existe("relatorio.json"), "Sem dados, o programa gravou um relatório mesmo assim. Um relatório vazio parece um dia calmo.", "Without data, the program wrote a report anyway. An empty report looks like a calm day.")
              '''),
             (("A sua pergunta é respondida pelos dados", "Your question is answered by the data"), '''
              respostas = []
              for _ in range(3):
                  r, j = rel(csv_de(r_novo(sorteio)), 300); m = j["minha_analise"]
                  exige(isinstance(m, dict) and {"pergunta", "resposta"} <= m.keys(), "`minha_analise` precisa ter `pergunta` e `resposta`.", "`minha_analise` needs `pergunta` and `resposta`.", veio=m)
                  exige(isinstance(m["pergunta"], str) and m["pergunta"].strip().endswith("?") and len(m["pergunta"].split()) >= 4, "Escreva `pergunta` como uma pergunta inteira, com ponto de interrogação.", "Write `pergunta` as a full question, with a question mark.", veio=m["pergunta"])
                  respostas.append(json.dumps(m["resposta"]))
              exige(len(set(respostas)) > 1, "A resposta foi a mesma em três rios diferentes. Ela precisa sair dos dados, e não de um texto pronto.", "The answer was the same on three different rivers. It must come from the data, not from a ready-made text.", veio=respostas[0])
              ''')],
            [("Escreva `main()` como uma lista de passos e uma função para cada um que tenha mais de três linhas: prever, montar o relatório, avisar.", "Write `main()` as a list of steps and one function for each that has more than three lines: forecast, build the report, warn."),
             ("Datas não entram em JSON: passe por `str(dia)`. O dia da previsão é `leituras[-1].dia + timedelta(days=1)`.", "Dates do not go into JSON: pass them through `str(dia)`. The forecast day is `leituras[-1].dia + timedelta(days=1)`."),
             ("Teste as bordas à mão: arquivo só com o cabeçalho (`leituras[-1]` quebra com lista vazia), uma leitura só, nove leituras.", "Try the edges by hand: a file with only the header (`leituras[-1]` breaks with an empty list), a single reading, nine readings.")],
            ("Você saiu de um arquivo sujo e chegou a um aviso com o erro declarado, em cinco peças que outra pessoa consegue ler, testar e trocar. É assim que um programa cresce sem afundar. Bom mergulho!",
             "You started from a messy file and arrived at a warning with its error stated, in five pieces that someone else can read, test and replace. That is how a program grows without sinking. Enjoy the dive!"),
            sozinho=True, fixos={"leitura.py": LEITURA, "analise.py": ANALISE, "previsao.py": PREVISAO}, herda={"leitura.py": "a15.1", "analise.py": "a15.2", "previsao.py": "a15.4"},
            dados={"nivel.csv": NIVEL, "config.json": '{"cota": 300}\n'}, preparo=PREP_RIO + '''
from datetime import date, timedelta
dt = lambda i: str(date(2025, 11, 20) + timedelta(days=i))
def r_novo(s):
    v = rio(s.randrange(10**6), 70)
    return [(i, n) for i, n in enumerate(v) if s.random() > .08]
def csv_de(dados):
    return "dia;nivel_cm\\n" + "".join(f"{dt(i)};{str(n).replace('.', ',')}\\n" for i, n in dados)
def rel(texto=None, cota=300):
    r = programa(dados={"config.json": json.dumps({"cota": cota}), **({"nivel.csv": texto} if texto else {})})
    try:
        j = json.loads(r.arquivo("relatorio.json"))
    except ValueError:
        raise Falha("`relatorio.json` não é um JSON válido.", "`relatorio.json` is not valid JSON.", veio=r.arquivo("relatorio.json")[:300])
    faltam = [c for c in ("leituras", "descartadas", "faltantes", "cheias", "previsao", "alerta", "minha_analise") if not isinstance(j, dict) or c not in j]
    exige(not faltam, f"Faltam estas chaves no relatório: {', '.join(faltam)}.", f"These keys are missing from the report: {', '.join(faltam)}.")
    return r, j
''',
            outras=[{"programa.py": '''
            import json, os
            from datetime import timedelta
            import analise, previsao
            from leitura import ler

            def rel(L, P, cota):
                pv = None
                if len(L) >= 10:
                    s = [x.nivel for x in L]
                    pv = {'dia': (L[-1].dia + timedelta(1)).isoformat(), 'nivel': round(previsao.prever(s), 1), 'erro_medio': round(previsao.avaliar(s, previsao.prever), 1), 'erro_ingenuo': round(previsao.avaliar(s, previsao.ingenua), 1)}
                al = bool(L and L[-1].nivel >= cota or (pv and pv['nivel'] >= cota))
                return {'leituras': len(L), 'descartadas': len(P), 'faltantes': [d.isoformat() for d in analise.faltantes(L)], 'cheias': [dict(inicio=str(a), fim=str(b), pico=c) for a, b, c in analise.cheias(L, cota)], 'previsao': pv, 'alerta': al, 'minha_analise': {'pergunta': 'Qual o nível médio?', 'resposta': sum((x.nivel for x in L)) / len(L) if L else None}}
            if not os.path.exists('nivel.csv'):
                print('Falta o arquivo nivel.csv')
            else:
                L, P = ler('nivel.csv')
                r = rel(L, P, json.load(open('config.json'))['cota'])
                with open('relatorio.json', 'w', encoding='utf-8') as f:
                    json.dump(r, f)
                print('ALERTA de cheia' if r['alerta'] else 'Tudo calmo no rio')
            '''}],
            erros=[({"programa.py": '''
            import json, os
            from datetime import timedelta
            import analise, previsao
            from leitura import ler

            def rel(L, P, cota):
                pv = None
                if len(L) >= 10:
                    s = [x.nivel for x in L]
                    pv = {'dia': (L[-1].dia + timedelta(1)).isoformat(), 'nivel': round(previsao.prever(s), 1), 'erro_medio': round(previsao.avaliar(s, previsao.prever), 1), 'erro_ingenuo': round(previsao.avaliar(s, previsao.ingenua), 1)}
                al = bool(L and L[-1].nivel >= cota)
                return {'leituras': len(L), 'descartadas': len(P), 'faltantes': [d.isoformat() for d in analise.faltantes(L)], 'cheias': [dict(inicio=str(a), fim=str(b), pico=c) for a, b, c in analise.cheias(L, cota)], 'previsao': pv, 'alerta': al, 'minha_analise': {'pergunta': 'Qual o nível médio?', 'resposta': sum((x.nivel for x in L)) / len(L) if L else None}}
            if not os.path.exists('nivel.csv'):
                print('Falta o arquivo nivel.csv')
            else:
                L, P = ler('nivel.csv')
                r = rel(L, P, json.load(open('config.json'))['cota'])
                with open('relatorio.json', 'w', encoding='utf-8') as f:
                    json.dump(r, f)
                print('ALERTA de cheia' if r['alerta'] else 'Tudo calmo no rio')
            '''}, "avisar **antes**"),
                   ('''
            import json
            from leitura import ler

            l, p = ler("nivel.csv")
            with open("relatorio.json", "w") as f:
                json.dump({"leituras": len(l), "descartadas": len(p)}, f)
            ''', "Faltam estas chaves"),
                   ('''
            import json
            from datetime import timedelta
            from analise import cheias, faltantes
            from leitura import ler
            from previsao import avaliar, ingenua, prever

            cota = json.load(open("config.json"))["cota"]
            l, p = ler("nivel.csv")
            s = [x.nivel for x in l]
            prev = None
            if len(l) >= 10:
                prev = {"dia": str(l[-1].dia + timedelta(1)), "nivel": round(prever(s), 1)}
                prev["erro_medio"] = round(avaliar(s, prever), 1)
                prev["erro_ingenuo"] = round(avaliar(s, ingenua), 1)
            ch = [{"inicio": str(a), "fim": str(b), "pico": c} for a, b, c in cheias(l, cota)]
            r = {"leituras": len(l), "descartadas": len(p), "faltantes": [str(d) for d in faltantes(l)]}
            r.update(cheias=ch, previsao=prev, alerta=bool(ch))
            r["minha_analise"] = {"pergunta": "O rio subiu muito este ano?", "resposta": "sim"}
            json.dump(r, open("relatorio.json", "w"))
            if ch:
                print("ALERTA")
            ''', "A cheia já passou")]),
    ],
    ("""Uma régua por dia não vê uma enxurrada de duas horas, e um modelo de uma linha não sabe da chuva que cai na serra. Previsão de cheia de verdade junta sensores, radar e gente experiente. O valor do seu programa está em dizer o tamanho do próprio erro.""",
     """One gauge reading a day does not see a two-hour flash flood, and a one-line model does not know about the rain falling in the highlands. Real flood forecasting combines sensors, radar and experienced people. The value of your program lies in stating the size of its own error."""),
    ("""Guarde este projeto no GitHub com um README que diga o problema, como rodar e quanto ele erra. Numa entrevista, cinco peças pequenas e testadas contam mais do que um caderno de cem células.""",
     """Keep this project on GitHub with a README that states the problem, how to run it and how much it misses by. In an interview, five small tested pieces say more than a hundred-cell notebook."""),
    pontes=[("/raccoon-ml/", ("Modelos que aprendem com os dados: Raccoon.ml", "Models that learn from data: Raccoon.ml")), ("/termite-cicd/", ("Rodar este programa todo dia, sozinho: Termite.cicd", "Running this program every day, by itself: Termite.cicd"))],
    fontes=[("https://docs.python.org/3.12/library/dataclasses.html", "docs.python.org · dataclasses"), ("https://otexts.com/fpp3/accuracy.html", "Hyndman e Athanasopoulos · Evaluating point forecast accuracy"), ("https://otexts.com/fpp3/tscv.html", "Hyndman e Athanasopoulos · Time series cross-validation")])
