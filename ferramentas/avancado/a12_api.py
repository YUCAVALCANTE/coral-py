import textwrap

from .base import C, N, T, escolha, missao, programa

# Uma internet de brinquedo com a cara da biblioteca requests. Cada exercício acrescenta o seu `servidor`.
REDE = '''
"""Uma internet de brinquedo. As respostas têm a mesma forma das da biblioteca requests."""
import json
from urllib.parse import parse_qsl, urlsplit

pedidos = []  # tudo o que o seu programa pediu, na ordem


class FalhaDeRede(Exception):
    """Ninguém respondeu: cabo solto, servidor caído ou tempo esgotado."""


class Resposta:
    def __init__(self, status_code, corpo, headers=None):
        self.status_code = status_code
        self.headers = headers or {}
        self.text = corpo if isinstance(corpo, str) else json.dumps(corpo, ensure_ascii=False)

    def json(self):
        return json.loads(self.text)


def get(url, params=None, timeout=None):
    partes = urlsplit(url)
    if partes.netloc != "ar.exemplo":
        raise FalhaDeRede(f"não existe o servidor {partes.netloc!r}")
    if " " in url:
        raise FalhaDeRede("o endereço tem um espaço: monte a busca com params")
    busca = dict(parse_qsl(partes.query)) | {k: str(v) for k, v in (params or {}).items()}
    pedidos.append({"caminho": partes.path, "busca": busca, "timeout": timeout})
    return Resposta(*servidor(partes.path, busca))
'''


def rede(servidor):
    return {"rede.py": textwrap.dedent(REDE).strip("\n") + "\n\n\n" + textwrap.dedent(servidor).strip("\n") + "\n"}


# Usado nas provas: carrega o programa e troca o servidor por outro.
PREPARO = '''
def abre(servidor):
    P = Programa()
    R = P.dentro(lambda: __import__("rede"))
    R.servidor = servidor
    R.pedidos.clear()
    P.r.sonos.clear()
    return P, R
'''

UMA = '''
def servidor(caminho, busca):
    if caminho == "/estacoes/centro":
        return 200, {"id": "centro", "pm25": 18.4}
    if caminho == "/estacoes/porto":
        return 200, {"id": "porto", "pm25": 0}
    if caminho == "/estacoes/serra":
        return 500, "<html>Erro interno</html>"
    return 404, {"erro": "estação não encontrada"}
'''

VARIAS = '''
ESTACOES = [
    {"nome": "Centro", "cidade": "São José", "pm25": 18.4},
    {"nome": "Porto", "cidade": "São José", "pm25": 41.0},
    {"nome": "Serra", "cidade": "Rio Claro", "pm25": 6.2},
    {"nome": "Parque", "cidade": "São José", "pm25": 9.9},
    {"nome": "Lago", "cidade": "Rio Claro", "pm25": 27.5},
]


def servidor(caminho, busca):
    if caminho != "/estacoes":
        return 404, {"erro": "caminho desconhecido"}
    achou = [e for e in ESTACOES if e["cidade"] == busca.get("cidade", e["cidade"])]
    pagina, por = int(busca.get("pagina", 1)), 2
    corte = achou[(pagina - 1) * por : pagina * por]
    proxima = pagina + 1 if pagina * por < len(achou) else None
    return 200, {"itens": corte, "proxima": proxima}
'''

INSTAVEL = '''
vezes = 0


def servidor(caminho, busca):
    global vezes
    vezes += 1
    if vezes == 1:
        raise FalhaDeRede("tempo esgotado")
    if vezes == 2:
        return 429, "calma", {"Retry-After": "5"}
    if vezes == 3:
        return 503, "em manutenção"
    return 200, {"ok": True}
'''

TUDO = VARIAS.replace("def servidor(caminho, busca):\n", '''vezes = 0


def servidor(caminho, busca):
    global vezes
    vezes += 1
    if vezes == 2:
        return 503, "em manutenção"
    if busca.get("cidade") == "Vila Muda":
        return 503, "em manutenção"
''')

missao(
    "a12", "antena", 9, 55,
    ("Conversar com uma API", "Talking to an API"),
    ("status, params, páginas, novas tentativas e tempo limite", "status, params, pages, retries and timeouts"),
    ("""Uma escola decide todo dia às 9 h se o recreio é no pátio ou na sala, olhando a qualidade do ar. O número vem de uma API pública da cidade. Num dia de fumaça o servidor ficou sobrecarregado, o programa recebeu uma página de erro, leu como se fosse medida e mandou todo mundo para fora. Falar com a rede é, na maior parte, saber o que fazer quando ela falha.""",
     """Every day at 9 am a school decides whether break is in the yard or indoors by looking at the air quality. The number comes from a public city API. On a smoky day the server was overloaded, the program got an error page, read it as if it were a measurement and sent everyone outside. Talking to the network is mostly knowing what to do when it fails."""),
    [
        T("""Uma **API web** é um endereço que responde dados em vez de página. Você manda um pedido `GET` e recebe três coisas: um **status** (número), **cabeçalhos** e um **corpo**, quase sempre JSON. O status vem primeiro porque ele diz se o corpo é o que você pediu:\n\n- **2xx**: deu certo;\n- **4xx**: o pedido está errado (404 não existe, 401 falta senha, 429 pediu demais);\n- **5xx**: o servidor falhou, e talvez funcione daqui a pouco.""",
          """A **web API** is an address that answers with data instead of a page. You send a `GET` request and get three things back: a **status** (a number), **headers** and a **body**, almost always JSON. The status comes first because it says whether the body is what you asked for:\n\n- **2xx**: it worked;\n- **4xx**: the request is wrong (404 does not exist, 401 password missing, 429 asked too much);\n- **5xx**: the server failed, and it may work in a little while."""),
        C('''
            import rede

            r = rede.get("https://ar.exemplo/estacoes/centro", timeout=5)
            print(r.status_code)
            print(r.json()["pm25"])
          ''', "200\n18.4", ("`timeout=5` quer dizer: espere no máximo 5 segundos. Sem ele, o programa pode ficar parado para sempre.", "`timeout=5` means: wait at most 5 seconds. Without it, the program may hang forever."), dados=rede(UMA)),
        T("""Buscas vão em `params`, um dicionário. A biblioteca monta o `?cidade=S%C3%A3o+Jos%C3%A9` por você: acento, espaço e `&` precisam virar código, e colar texto na mão dá errado no primeiro nome com espaço.""",
          """Searches go in `params`, a dictionary. The library builds `?cidade=S%C3%A3o+Jos%C3%A9` for you: accents, spaces and `&` have to become codes, and gluing text by hand goes wrong on the first name with a space."""),
        T("""Ninguém devolve 80 mil registros de uma vez: a resposta vem em **páginas**, e cada API diz como pedir a próxima. E quando a falha é passageira, tenta-se de novo **esperando cada vez mais** (1 s, 2 s, 4 s). Mil programas insistindo sem pausa derrubam de vez um servidor que só estava lento.""",
          """Nobody returns 80 thousand records at once: the answer comes in **pages**, and each API says how to ask for the next one. And when the failure is temporary, you try again **waiting longer each time** (1 s, 2 s, 4 s). A thousand programs insisting without a pause take down for good a server that was only slow."""),
        N("""O navegador do jogo não sai para a internet: o módulo `rede` é uma internet de brinquedo, com servidor, falhas e relógio simulados (o `time.sleep` não faz você esperar). No seu computador, troque `import rede` por `import requests`, instalado com `pip install requests`: `get`, `params`, `timeout`, `status_code`, `headers` e `json()` são iguais. A falha de rede lá se chama `requests.RequestException`.""",
          """The game's browser does not reach out to the internet: the `rede` ("network") module is a toy internet, with a simulated server, failures and clock (`time.sleep` does not make you wait). On your computer, replace `import rede` with `import requests`, installed with `pip install requests`: `get`, `params`, `timeout`, `status_code`, `headers` and `json()` are the same. The network failure there is called `requests.RequestException`."""),
    ],
    [
        programa("a12.1", ("Olhe o status antes do corpo", "Look at the status before the body"),
            ("""Escreva `pm25(estacao)`, que pede `https://ar.exemplo/estacoes/<estacao>` com `timeout` e devolve:\n\n- o número `pm25`, quando o status é 200;\n- `None`, quando é 404 (a estação não existe);\n- em qualquer outro status, levanta `RuntimeError` com o número do status na mensagem.""",
             """Write `pm25(estacao)` ("estacao" = station), which requests `https://ar.exemplo/estacoes/<estacao>` with a `timeout` and returns:\n\n- the number `pm25`, when the status is 200;\n- `None`, when it is 404 (the station does not exist);\n- for any other status, it raises `RuntimeError` with the status number in the message."""),
            '''
            import rede

            def pm25(estacao):
                r = rede.get("https://ar.exemplo/estacoes/" + estacao)
                return r.json()["pm25"]

            print(pm25("centro"))
            print(pm25("norte"))
            ''',
            '''
            import rede

            def pm25(estacao):
                r = rede.get("https://ar.exemplo/estacoes/" + estacao, timeout=5)
                if r.status_code == 404:
                    return None
                if r.status_code != 200:
                    raise RuntimeError(f"a API respondeu {r.status_code}")
                return r.json()["pm25"]

            print(pm25("centro"))
            print(pm25("norte"))
            ''',
            [(("Status 200: devolve a medida", "Status 200: returns the measurement"), '''
              v = round(sorteio.uniform(1, 90), 1)
              P, R = abre(lambda c, b: (200, {"id": c.split("/")[-1], "pm25": v}))
              P.caso("pm25", ["centro"], v)
              igual(R.pedidos[-1]["caminho"], "/estacoes/centro", "caminho pedido")
              P, R = abre(lambda c, b: (200, {"pm25": 0}))
              P.caso("pm25", ["porto"], 0, (None, "Zero é uma medida válida (ar limpíssimo) e o seu código trocou por `None`.", "Zero is a valid measurement (very clean air) and your code turned it into `None`."))
              '''),
             (("404: devolve None", "404: returns None"), 'P, R = abre(lambda c, b: (404, {"erro": "não existe"}))\nP.caso("pm25", ["norte"], None)'),
             (("Outro status: avisa em vez de inventar", "Other status: warns instead of making things up"), '''
              for s in (500, 503, 401):
                  P, R = abre(lambda c, b: (s, "<html>Erro</html>"))
                  e = P.levanta(RuntimeError, "pm25", "serra")
                  exige(str(s) in str(e), "A mensagem precisa trazer o número do status: é a primeira coisa que alguém vai procurar.", "The message must carry the status number: it is the first thing anyone will look for.", veio=str(e), esperado=str(s))
              '''),
             (("Todo pedido tem tempo limite", "Every request has a time limit"), '''
              P, R = abre(lambda c, b: (200, {"pm25": 1}))
              P.chama("pm25", "x")
              exige(R.pedidos[-1]["timeout"], "Faltou `timeout=` no `rede.get`. Sem ele, um servidor mudo deixa o programa parado para sempre.", "`timeout=` is missing in `rede.get`. Without it, a silent server leaves the program hanging forever.")
              ''')],
            [("`r.status_code` é um número. Compare antes de tocar em `r.json()`.", "`r.status_code` is a number. Compare before touching `r.json()`."),
             ("Três caminhos: `if r.status_code == 404: return None`, depois `if r.status_code != 200: raise RuntimeError(...)`, e só então o `return` com a medida.", "Three paths: `if r.status_code == 404: return None`, then `if r.status_code != 200: raise RuntimeError(...)`, and only then the `return` with the measurement.")],
            ("`None` quer dizer \"não existe\", e a exceção quer dizer \"não sei\". Quem decide o recreio precisa dessa diferença: numa, troca-se de estação; na outra, fica todo mundo na sala.",
             "`None` means \"it does not exist\", and the exception means \"I do not know\". Whoever decides about the break needs that difference: in one case you switch station; in the other, everyone stays indoors."),
            fixos=rede(UMA), preparo=PREPARO,
            outras=["import rede\n\ndef pm25(estacao):\n    r = rede.get(f\"https://ar.exemplo/estacoes/{estacao}\", timeout=10)\n    match r.status_code:\n        case 200:\n            return r.json()[\"pm25\"]\n        case 404:\n            return None\n        case outro:\n            raise RuntimeError(outro)\n"],
            erros=[("import rede\n\ndef pm25(estacao):\n    r = rede.get(\"https://ar.exemplo/estacoes/\" + estacao, timeout=5)\n    if r.status_code != 200:\n        return None\n    return r.json()[\"pm25\"]\n", "deveria levantar `RuntimeError`"),
                   ("import rede\n\ndef pm25(estacao):\n    r = rede.get(\"https://ar.exemplo/estacoes/\" + estacao)\n    if r.status_code == 404:\n        return None\n    if r.status_code != 200:\n        raise RuntimeError(r.status_code)\n    return r.json()[\"pm25\"]\n", "Faltou `timeout=`"),
                   ("import rede\n\ndef pm25(estacao):\n    r = rede.get(\"https://ar.exemplo/estacoes/\" + estacao, timeout=5)\n    if r.status_code == 404:\n        return None\n    if r.status_code != 200:\n        raise RuntimeError(r.status_code)\n    return r.json()[\"pm25\"] or None\n", "Zero é uma medida válida")]),
        programa("a12.2", ("Todas as páginas", "Every page"),
            ("""`/estacoes` devolve no máximo 2 itens por vez, neste formato: `{"itens": [...], "proxima": 2}`. Na última página, `proxima` é `null` (no Python, `None`). Escreva `estacoes(cidade)`, que devolve a lista completa, pedindo com `params` `cidade` e `pagina`, começando na 1.""",
             """`/estacoes` ("stations") returns at most 2 items at a time, in this format: `{"itens": [...], "proxima": 2}` ("items", "next"). On the last page, `proxima` is `null` (in Python, `None`). Write `estacoes(cidade)`, which returns the complete list, requesting with `params` `cidade` (city) and `pagina` (page), starting at 1."""),
            '''
            import rede

            URL = "https://ar.exemplo/estacoes"

            def estacoes(cidade):
                r = rede.get(URL + "?cidade=" + cidade, timeout=5)
                return r.json()["itens"]

            for e in estacoes("São José"):
                print(e["nome"], e["pm25"])
            ''',
            '''
            import rede

            URL = "https://ar.exemplo/estacoes"

            def estacoes(cidade):
                todas, pagina = [], 1
                while pagina is not None:
                    r = rede.get(URL, params={"cidade": cidade, "pagina": pagina}, timeout=5)
                    dados = r.json()
                    todas.extend(dados["itens"])
                    pagina = dados["proxima"]
                return todas

            for e in estacoes("São José"):
                print(e["nome"], e["pm25"])
            ''',
            [(("Junta todas as páginas, na ordem", "Joins every page, in order"), '''
              for total in (5, 1, 4, sorteio.randrange(7, 15)):
                  tudo = [{"nome": f"E{i}", "pm25": i} for i in range(total)]
                  def servidor(c, b, tudo=tudo):
                      p = int(b.get("pagina", 1))
                      return 200, {"itens": tudo[p * 2 - 2:p * 2], "proxima": p + 1 if p * 2 < len(tudo) else None}
                  P, R = abre(servidor)
                  P.caso("estacoes", ["Rio Claro"], tudo, (tudo[:2], "Só a primeira página chegou. Siga `proxima` até ela ser `None`.", "Only the first page arrived. Follow `proxima` until it is `None`."), (lambda v: isinstance(v, list) and any(isinstance(x, list) for x in v), "A lista ficou com listas dentro. `append` guarda a página inteira como um item; `extend` acrescenta os itens dela.", "The list ended up with lists inside. `append` stores the whole page as one item; `extend` adds its items."))
                  exige(len(R.pedidos) == max(1, -(-total // 2)), f"Foram {len(R.pedidos)} pedidos para {max(1, -(-total // 2))} página(s). Pare assim que `proxima` for `None`.", f"There were {len(R.pedidos)} requests for {max(1, -(-total // 2))} page(s). Stop as soon as `proxima` is `None`.")
              '''),
             (("O nome da cidade chega inteiro", "The city name arrives whole"), '''
              for cidade in ("São José", "Mogi & Cia", "Vila 100%"):
                  P, R = abre(lambda c, b: (200, {"itens": [], "proxima": None}))
                  P.caso("estacoes", [cidade], [])
                  igual(R.pedidos[-1]["busca"].get("cidade"), cidade, "o que o servidor recebeu em `cidade`")
              '''),
             (("A numeração das páginas é a da API", "Page numbers are the API's own"), '''
              passos = {1: 7, 7: 3, 3: None}
              P, R = abre(lambda c, b: (200, {"itens": [int(b.get("pagina", 1))], "proxima": passos[int(b.get("pagina", 1))]}) if int(b.get("pagina", 1)) in passos else (200, {"itens": [], "proxima": None}))
              P.caso("estacoes", ["X"], [1, 7, 3], (lambda v: True, "Você contou as páginas por conta própria. Use o número que veio em `proxima`: algumas APIs pulam ou mandam um código.", "You counted the pages on your own. Use the number that came in `proxima`: some APIs skip or send a code."))
              ''')],
            [("Você não sabe quantas páginas há: é um caso de `while`.", "You do not know how many pages there are: this is a case for `while`."),
             ("Comece com `pagina = 1`. Dentro do laço, peça com `params={\"cidade\": cidade, \"pagina\": pagina}`, junte os itens e troque `pagina` por `dados[\"proxima\"]`.", "Start with `pagina = 1`. Inside the loop, request with `params={\"cidade\": cidade, \"pagina\": pagina}`, join the items and replace `pagina` with `dados[\"proxima\"]`.")],
            ("O erro mais caro com páginas é silencioso: o programa funciona, só que com os primeiros itens. Quando a API informa um total, compare com o tamanho da sua lista.",
             "The most expensive mistake with pages is silent: the program works, only with the first items. When the API reports a total, compare it with the size of your list."),
            fixos=rede(VARIAS), preparo=PREPARO,
            outras=["import rede\n\ndef paginas(cidade, n=1):\n    d = rede.get(\"https://ar.exemplo/estacoes\", params=dict(cidade=cidade, pagina=n), timeout=5).json()\n    yield from d[\"itens\"]\n    if d[\"proxima\"]:\n        yield from paginas(cidade, d[\"proxima\"])\n\ndef estacoes(cidade):\n    return list(paginas(cidade))\n"],
            erros=[("import rede\n\ndef estacoes(cidade):\n    r = rede.get(\"https://ar.exemplo/estacoes\", params={\"cidade\": cidade}, timeout=5)\n    return r.json()[\"itens\"]\n", "Só a primeira página"),
                   ("import rede\n\ndef estacoes(cidade):\n    todas, n = [], 1\n    while n:\n        d = rede.get(\"https://ar.exemplo/estacoes\", params={\"cidade\": cidade, \"pagina\": n}, timeout=5).json()\n        todas.append(d[\"itens\"])\n        n = d[\"proxima\"]\n    return todas\n", "listas dentro"),
                   ("import rede\n\ndef estacoes(cidade):\n    todas, n = [], 1\n    while True:\n        d = rede.get(\"https://ar.exemplo/estacoes\", params={\"cidade\": cidade, \"pagina\": n}, timeout=5).json()\n        todas += d[\"itens\"]\n        if not d[\"proxima\"]:\n            return todas\n        n += 1\n", "por conta própria")]),
        escolha("a12.3", ("Tentar de novo, ou não?", "Try again, or not?"),
            ("""De madrugada o programa registrou quatro falhas: um `404`, um `401`, um `503` e uma queda de conexão sem resposta nenhuma. Em quais faz sentido o próprio programa tentar de novo daqui a alguns segundos?""",
             """Overnight the program logged four failures: a `404`, a `401`, a `503` and a dropped connection with no answer at all. In which ones does it make sense for the program itself to try again in a few seconds?"""),
            [("Em todas elas, porque repetir um pedido de leitura não muda nada no servidor e uma hora dá certo", "In all of them, because repeating a read request changes nothing on the server and it will work eventually",
              "Repetir leitura é mesmo seguro, mas 404 e 401 vão responder igual para sempre: o endereço e a senha continuam errados.", "Repeating a read is indeed safe, but 404 and 401 will answer the same forever: the address and the password are still wrong."),
             ("No `503` e na queda de conexão: a causa é passageira, e o mesmo pedido pode funcionar depois", "In the `503` and the dropped connection: the cause is temporary, and the same request may work later", "", ""),
             ("No `404` e no `401`, que começam por 4 e por isso indicam um problema momentâneo na conexão", "In the `404` and the `401`, which start with 4 and therefore indicate a momentary connection problem",
              "É o contrário: os 4xx dizem que o pedido está errado. Só mudando o pedido a resposta muda.", "It is the opposite: 4xx codes say the request is wrong. Only by changing the request does the answer change."),
             ("Só na queda de conexão, porque se o servidor respondeu um número é sinal de que o pedido foi atendido", "Only in the dropped connection, because if the server answered a number it means the request was served",
              "`503` é o servidor dizendo que está sobrecarregado ou em manutenção: ele respondeu, mas não atendeu.", "`503` is the server saying it is overloaded or under maintenance: it answered, but did not serve the request.")],
            1, ("""Tente de novo o que é passageiro: sem resposta, 5xx de sobrecarga (502, 503, 504) e o 429, que ainda diz quanto esperar em `Retry-After`. O resto precisa de uma pessoa. E cuidado com pedidos que **mudam** algo: repetir um pagamento cobra duas vezes.""",
                """Retry what is temporary: no answer, overload 5xx codes (502, 503, 504) and 429, which even says how long to wait in `Retry-After`. The rest needs a person. And be careful with requests that **change** something: repeating a payment charges twice.""")),
        programa("a12.4", ("Insistir com educação", "Insisting politely"),
            ("""Escreva `buscar(url, params=None, tentativas=4)`, que devolve o JSON quando o status é 200. Regras:\n\n- `503` e `rede.FalhaDeRede`: esperar 1 s, depois 2 s, depois 4 s, com `time.sleep`, e tentar de novo;\n- `429`: esperar os segundos de `r.headers["Retry-After"]` (aqui, um número em texto);\n- outros status: `RuntimeError` na hora, sem repetir;\n- esgotadas as `tentativas`: `RuntimeError`, sem dormir depois da última.""",
             """Write `buscar(url, params=None, tentativas=4)` ("fetch"; "tentativas" = attempts), which returns the JSON when the status is 200. Rules:\n\n- `503` and `rede.FalhaDeRede` (network failure): wait 1 s, then 2 s, then 4 s, with `time.sleep`, and try again;\n- `429`: wait the seconds in `r.headers["Retry-After"]` (here, a number as text);\n- other statuses: `RuntimeError` at once, without repeating;\n- when `tentativas` run out: `RuntimeError`, without sleeping after the last one."""),
            '''
            import time
            import rede

            def buscar(url, params=None, tentativas=4):
                r = rede.get(url, params=params, timeout=5)
                return r.json()

            print(buscar("https://ar.exemplo/estacoes"))
            print(len(rede.pedidos), "pedidos")
            ''',
            '''
            import time
            import rede

            def buscar(url, params=None, tentativas=4):
                for i in range(tentativas):
                    espera = 2 ** i
                    try:
                        r = rede.get(url, params=params, timeout=5)
                    except rede.FalhaDeRede as erro:
                        motivo = str(erro)
                    else:
                        if r.status_code == 200:
                            return r.json()
                        motivo = f"status {r.status_code}"
                        if r.status_code == 429:
                            espera = int(r.headers["Retry-After"])
                        elif r.status_code != 503:
                            raise RuntimeError(motivo)
                    if i < tentativas - 1:
                        time.sleep(espera)
                raise RuntimeError(f"desisti depois de {tentativas} tentativas: {motivo}")

            print(buscar("https://ar.exemplo/estacoes"))
            print(len(rede.pedidos), "pedidos")
            ''',
            [(("Deu certo de primeira: sem espera", "Worked first time: no waiting"), '''
              P, R = roteiro(200)
              P.caso("buscar", ["https://ar.exemplo/x"], {"n": 1})
              exige(P.r.sonos == [] and len(R.pedidos) == 1, "Deu certo na primeira e mesmo assim houve espera ou outro pedido.", "It worked the first time and yet there was a wait or another request.", veio=P.r.sonos)
              P, R = roteiro(200); P.chama("buscar", "https://ar.exemplo/x", {"cidade": "Rio Claro"})
              igual(R.pedidos[0]["busca"], {"cidade": "Rio Claro"}, "params recebidos pelo servidor")
              '''),
             (("Falha passageira: espera cada vez mais", "Temporary failure: waits longer each time"), '''
              for r_, n, sono in (((503, 200), 2, [1]), ((0, 503, 200), 3, [1, 2]), ((503, 0, 503, 200), 4, [1, 2, 4])):
                  P, R = roteiro(*r_)
                  P.caso("buscar", ["https://ar.exemplo/x"], {"n": n})
                  exige([float(s) for s in P.r.sonos] == sono, "Os tempos de espera não são os pedidos (1, 2, 4...).", "The waiting times are not the requested ones (1, 2, 4...).", veio=P.r.sonos, esperado=sono)
              '''),
             (("429: respeita o Retry-After", "429: respects Retry-After"), '''
              P, R = roteiro(429, 200)
              P.caso("buscar", ["https://ar.exemplo/x"], {"n": 2})
              exige([float(s) for s in P.r.sonos] == [7], "No 429 o servidor disse quanto esperar, em `Retry-After`.", "In a 429 the server said how long to wait, in `Retry-After`.", veio=P.r.sonos, esperado=[7])
              '''),
             (("Erro do pedido: não repete", "Request error: does not repeat"), '''
              for s in (404, 401):
                  P, R = roteiro(s, 200)
                  P.levanta(RuntimeError, "buscar", "https://ar.exemplo/x")
                  exige(len(R.pedidos) == 1, f"Um {s} não melhora sozinho, e o seu código repetiu o pedido {len(R.pedidos)} vezes.", f"A {s} does not fix itself, and your code repeated the request {len(R.pedidos)} times.")
              '''),
             (("Desiste na hora certa", "Gives up at the right time"), '''
              for t in (4, 2, 1):
                  P, R = roteiro(*[503, 0] * 5)
                  P.levanta(RuntimeError, "buscar", "https://ar.exemplo/x", tentativas=t)
                  exige(len(R.pedidos) == t, f"Com `tentativas={t}`, foram {len(R.pedidos)} pedidos.", f"With `tentativas={t}`, there were {len(R.pedidos)} requests.")
                  exige(len(P.r.sonos) == t - 1, "Há uma espera depois da última tentativa: ela só atrasa a má notícia.", "There is a wait after the last attempt: it only delays the bad news.", veio=P.r.sonos)
              ''')],
            [("`for i in range(tentativas)` conta as tentativas, e `2 ** i` dá 1, 2, 4.", "`for i in range(tentativas)` counts the attempts, and `2 ** i` gives 1, 2, 4."),
             ("Só o `rede.get` vai dentro do `try`. O `except rede.FalhaDeRede` cai no mesmo caminho do 503.", "Only `rede.get` goes inside the `try`. `except rede.FalhaDeRede` takes the same path as the 503."),
             ("Durma só se ainda houver tentativa: `if i < tentativas - 1`. Depois do laço, `raise RuntimeError(...)`.", "Sleep only if there is an attempt left: `if i < tentativas - 1`. After the loop, `raise RuntimeError(...)`.")],
            ("O `Retry-After` também pode vir como data (`Fri, 31 Dec 2027 23:59:59 GMT`): numa API real, veja na documentação dela qual dos dois formatos esperar. Em produção acrescenta-se um sorteio pequeno a cada espera, para mil programas não voltarem no mesmo segundo. A biblioteca `tenacity` traz isso pronto, e o decorador da missão dos casulos também resolveria.",
             "`Retry-After` may also come as a date (`Fri, 31 Dec 2027 23:59:59 GMT`): with a real API, check its documentation for which of the two formats to expect. In production a small random amount is added to each wait, so that a thousand programs do not come back in the same second. The `tenacity` library has this ready, and the decorator from the cocoons mission would do it too."),
            fixos=rede(INSTAVEL), preparo=PREPARO + '''
def roteiro(*respostas):
    fila = list(respostas); conta = [0]
    def servidor(c, b):
        conta[0] += 1
        s = fila.pop(0) if fila else 200
        if s == 0:
            raise R.FalhaDeRede("tempo esgotado")
        return s, {"n": conta[0]}, {"Retry-After": "7"} if s == 429 else {}
    P, R = abre(servidor)
    return P, R
''',
            outras=["import time\nimport rede\n\ndef buscar(url, params=None, tentativas=4, espera=1):\n    try:\n        r = rede.get(url, params=params, timeout=3)\n        status, pausa = r.status_code, espera\n        if status == 200:\n            return r.json()\n        if status == 429:\n            pausa = float(r.headers[\"Retry-After\"])\n    except rede.FalhaDeRede:\n        status, pausa = 503, espera\n    if status not in (429, 503) or tentativas <= 1:\n        raise RuntimeError(f\"falhou: {status}\")\n    time.sleep(pausa)\n    return buscar(url, params, tentativas - 1, espera * 2)\n"],
            erros=[("import time\nimport rede\n\ndef buscar(url, params=None, tentativas=4):\n    for i in range(tentativas):\n        espera = 2 ** i\n        try:\n            r = rede.get(url, params=params, timeout=5)\n            if r.status_code == 200:\n                return r.json()\n            if r.status_code == 429:\n                espera = r.headers[\"Retry-After\"]\n        except rede.FalhaDeRede:\n            pass\n        time.sleep(espera)\n    raise RuntimeError(\"desisti\")\n", "TypeError"),
                   ("import time\nimport rede\n\ndef buscar(url, params=None, tentativas=4):\n    for i in range(tentativas):\n        try:\n            r = rede.get(url, params=params, timeout=5)\n            if r.status_code == 200:\n                return r.json()\n        except rede.FalhaDeRede:\n            pass\n        time.sleep(2 ** i)\n    raise RuntimeError(\"desisti\")\n", "Retry-After"),
                   ("import time\nimport rede\n\ndef buscar(url, params=None, tentativas=4):\n    for i in range(tentativas):\n        try:\n            r = rede.get(url, params=params, timeout=5)\n        except rede.FalhaDeRede:\n            time.sleep(1)\n            continue\n        if r.status_code == 200:\n            return r.json()\n        time.sleep(1)\n    raise RuntimeError(\"desisti\")\n", "tempos de espera não são"),
                   ("import time\nimport rede\n\ndef buscar(url, params=None, tentativas=4):\n    for i in range(tentativas):\n        espera = 2 ** i\n        try:\n            r = rede.get(url, params=params, timeout=5)\n            if r.status_code == 200:\n                return r.json()\n            if r.status_code == 429:\n                espera = int(r.headers[\"Retry-After\"])\n            elif r.status_code != 503:\n                raise RuntimeError(r.status_code)\n        except rede.FalhaDeRede:\n            pass\n        time.sleep(espera)\n    raise RuntimeError(\"desisti\")\n", "depois da última tentativa")]),
        programa("a12.5", ("O painel do recreio", "The break-time panel"),
            ("""Escreva o programa inteiro. Ele lê `cidades.txt` (uma cidade por linha; ignore linhas em branco) e, para cada uma, na ordem do arquivo, busca **todas as páginas** de `https://ar.exemplo/estacoes`, repetindo o `503` até 3 tentativas. Mostra a pior estação:\n\n`São José: 41.0 em Porto, recreio na sala`\n\nAté 25.0, inclusive, é `recreio no pátio`. Cidade sem estação: `Mogi: sem estações`. Cidade que falhou nas 3 tentativas ou com outro status: `Vila Muda: sem resposta`, e o programa segue. No fim, grava `resumo.json` com a lista de `{"cidade", "pior", "estacao"}`, só das que responderam com medida.""",
             """Write the whole program. It reads `cidades.txt` (one city per line; ignore blank lines) and, for each one, in the file's order, fetches **every page** of `https://ar.exemplo/estacoes`, repeating a `503` up to 3 attempts. It prints the worst station:\n\n`São José: 41.0 em Porto, recreio na sala` (break indoors)\n\nUp to 25.0, inclusive, it is `recreio no pátio` (break in the yard). City without stations: `Mogi: sem estações`. City that failed all 3 attempts or with another status: `Vila Muda: sem resposta` (no answer), and the program goes on. At the end, write `resumo.json` with the list of `{"cidade", "pior", "estacao"}` (city, worst, station), only for those that answered with a measurement."""),
            '''
            import json
            import time
            import rede

            URL = "https://ar.exemplo/estacoes"

            # Planeje as funções antes: buscar uma página, juntar todas, resumir a cidade.
            ''',
            '''
            import json
            import time
            import rede

            URL = "https://ar.exemplo/estacoes"
            LIMITE = 25.0

            class SemResposta(Exception):
                """A cidade não pôde ser consultada."""

            def buscar_pagina(cidade, pagina, tentativas=3):
                for i in range(tentativas):
                    try:
                        r = rede.get(URL, params={"cidade": cidade, "pagina": pagina}, timeout=5)
                    except rede.FalhaDeRede:
                        status = 503
                    else:
                        status = r.status_code
                    if status == 200:
                        return r.json()
                    if status != 503:
                        break
                    if i < tentativas - 1:
                        time.sleep(2 ** i)
                raise SemResposta(cidade)

            def estacoes(cidade):
                todas, pagina = [], 1
                while pagina is not None:
                    dados = buscar_pagina(cidade, pagina)
                    todas.extend(dados["itens"])
                    pagina = dados["proxima"]
                return todas

            def main():
                with open("cidades.txt", encoding="utf-8") as f:
                    cidades = [linha.strip() for linha in f if linha.strip()]
                resumo = []
                for cidade in cidades:
                    try:
                        lista = estacoes(cidade)
                    except SemResposta:
                        print(f"{cidade}: sem resposta")
                        continue
                    if not lista:
                        print(f"{cidade}: sem estações")
                        continue
                    pior = max(lista, key=lambda e: e["pm25"])
                    onde = "no pátio" if pior["pm25"] <= LIMITE else "na sala"
                    print(f"{cidade}: {pior['pm25']} em {pior['nome']}, recreio {onde}")
                    resumo.append({"cidade": cidade, "pior": pior["pm25"], "estacao": pior["nome"]})
                with open("resumo.json", "w", encoding="utf-8") as f:
                    json.dump(resumo, f, ensure_ascii=False, indent=2)

            if __name__ == "__main__":
                main()
            ''',
            [(("A pior estação pode estar na última página", "The worst station may be on the last page"), '''
              cs = {"São José": [18.4, 41.0, 9.9], "Rio Claro": [6.2, 25.0], "Mogi": [], "Alta": [30.1, 2.0, 1.0, 3.0, sorteio.randrange(50, 90) + .5]}
              r = roda(cs, "São José\\n\\nRio Claro\\nMogi\\nAlta\\n")
              mostra(r, ["São José: 41.0 em E1, recreio na sala", "Rio Claro: 25.0 em E1, recreio no pátio", "Mogi: sem estações", f"Alta: {cs['Alta'][4]} em E4, recreio na sala"],
                (lambda v: any("Alta: 30.1" in l for l in v), "Em Alta, a pior estação está na terceira página, e ela não foi lida.", "In Alta, the worst station is on the third page, and it was not read."),
                (lambda v: any("25.0 em E1, recreio na sala" in l for l in v), "25.0 ainda é pátio: o limite entra na conta.", "25.0 is still the yard: the limit is included."))
              '''),
             (("Falha passageira não derruba a cidade", "A temporary failure does not bring a city down"), '''
              r = roda({"Rio Claro": [6.2, 7.5, 8.0]}, "Rio Claro\\n", falhas="vezes in (1, 2, 4)")
              mostra(r, ["Rio Claro: 8.0 em E2, recreio no pátio"], (["Rio Claro: sem resposta"], "O servidor falhou duas vezes e responderia na terceira. São até 3 tentativas para cada página.", "The server failed twice and would answer on the third. It is up to 3 attempts for each page."))
              '''),
             (("Uma cidade muda não derruba as outras", "A silent city does not bring down the others"), '''
              cs = {"A": [1.0], "Vila Muda": [2.0], "Trancada": [2.0], "Z": [99.0]}
              r = roda(cs, "A\\nVila Muda\\nTrancada\\nZ", falhas="busca['cidade'] == 'Vila Muda'", nega="busca['cidade'] == 'Trancada'")
              mostra(r, ["A: 1.0 em E0, recreio no pátio", "Vila Muda: sem resposta", "Trancada: sem resposta", "Z: 99.0 em E0, recreio na sala"], (lambda v: "Vila Muda: sem estações" in v or "Trancada: sem estações" in v, "O servidor não respondeu, e a tela diz que a cidade não tem estações. São notícias diferentes: uma lista vazia por falha não pode parecer uma lista vazia de verdade.", "The server did not answer, and the screen says the city has no stations. They are different pieces of news: a list left empty by a failure must not look like a truly empty list."), (lambda v: len(v) == 1, "Uma cidade que falha não pode encerrar o programa: as seguintes ainda precisam ser consultadas.", "A city that fails must not end the program: the next ones still have to be queried."))
              exige(r.arquivo("vezes.txt").split() == ["1", "3", "1", "1"], "Contei os pedidos de cada cidade: o 503 pede 3 tentativas, e um 401 não se repete.", "I counted the requests for each city: a 503 calls for 3 attempts, and a 401 is not repeated.", veio=r.arquivo("vezes.txt").split(), esperado=["1", "3", "1", "1"])
              '''),
             (("resumo.json só com quem respondeu", "resumo.json with only those that answered"), '''
              r = roda({"São José": [18.4, 41.0], "Mogi": [], "Vila Muda": [1.0]}, "São José\\nMogi\\nVila Muda\\n", falhas="busca['cidade'] == 'Vila Muda'")
              igual(json.loads(r.arquivo("resumo.json")), [{"cidade": "São José", "pior": 41.0, "estacao": "E1"}], "resumo.json")
              r = roda({}, "")
              igual(json.loads(r.arquivo("resumo.json")), [], "resumo.json com cidades.txt vazio")
              ''')],
            [("Três funções dão conta: uma busca **uma** página com novas tentativas, outra junta as páginas de uma cidade, e o `main` cuida das cidades.", "Three functions do the job: one fetches **one** page with retries, another joins the pages of a city, and `main` takes care of the cities."),
             ("Crie uma exceção sua, por exemplo `SemResposta`, levantada na busca e capturada só no laço das cidades. Assim uma falha pula aquela cidade e mais nada.", "Create an exception of your own, for example `SemResposta`, raised in the fetch and caught only in the loop over cities. That way a failure skips that city and nothing else."),
             ("`max(lista, key=lambda e: e[\"pm25\"])` dá a pior estação, e quebra com lista vazia: trate esse caso antes.", "`max(lista, key=lambda e: e[\"pm25\"])` gives the worst station, and breaks with an empty list: handle that case first.")],
            ("Repare onde ficou cada decisão: a página sabe insistir, a cidade sabe juntar, e só o laço principal sabe que pode seguir sem uma delas. Falha tratada no lugar certo é o que mantém o painel no ar.",
             "Notice where each decision ended up: the page knows how to insist, the city knows how to join, and only the main loop knows it can go on without one of them. A failure handled in the right place is what keeps the panel running."),
            sozinho=True, fixos=rede(TUDO), dados={"cidades.txt": "São José\nRio Claro\n\nVila Muda\nMogi\n"}, preparo='''
def roda(cidades, lista, falhas="False", nega="False"):
    base = fonte("rede.py").split("ESTACOES = [")[0]
    serv = base + f"""
CIDADES = {cidades!r}
vezes = 0
conta = {{}}

def servidor(caminho, busca):
    global vezes
    vezes += 1
    conta[busca["cidade"]] = conta.get(busca["cidade"], 0) + 1
    with open("vezes.txt", "w") as f:
        f.write(" ".join(map(str, conta.values())))
    if {falhas}:
        return 503, "em manutenção"
    if {nega}:
        return 401, "sem senha"
    v = [{{"nome": f"E{{i}}", "cidade": busca["cidade"], "pm25": x}} for i, x in enumerate(CIDADES.get(busca["cidade"], []))]
    p = int(busca.get("pagina", 1))
    return 200, {{"itens": v[p * 2 - 2:p * 2], "proxima": p + 1 if p * 2 < len(v) else None}}
"""
    return programa(dados={"cidades.txt": lista}, arquivos={"rede.py": serv})
''',
            outras=['''
            import json, time
            import rede

            def pagina(c, p):
                for espera in (1, 2, None):
                    try:
                        r = rede.get('https://ar.exemplo/estacoes', params={'cidade': c, 'pagina': p}, timeout=9)
                        if r.status_code == 200:
                            return r.json()
                        if r.status_code != 503:
                            return None
                    except rede.FalhaDeRede:
                        pass
                    if espera:
                        time.sleep(espera)
                return None
            saida = []
            for c in open('cidades.txt', encoding='utf-8').read().split('\\n'):
                c = c.strip()
                if not c:
                    continue
                todas = []
                p = 1
                caiu = False
                while p:
                    d = pagina(c, p)
                    if d is None:
                        caiu = True
                        break
                    todas += d['itens']
                    p = d['proxima']
                if caiu:
                    print(c + ': sem resposta')
                elif not todas:
                    print(c + ': sem estações')
                else:
                    w = sorted(todas, key=lambda e: -e['pm25'])[0]
                    print(f"{c}: {w['pm25']} em {w['nome']}, recreio {('na sala' if w['pm25'] > 25 else 'no pátio')}")
                    saida.append({'cidade': c, 'estacao': w['nome'], 'pior': w['pm25']})
            with open('resumo.json', 'w', encoding='utf-8') as f:
                json.dump(saida, f)
            '''],
            erros=[('''
            import json
            import rede

            resumo = []
            for cidade in open("cidades.txt", encoding="utf-8").read().split("\\n"):
                if not cidade.strip():
                    continue
                r = rede.get("https://ar.exemplo/estacoes", params={"cidade": cidade}, timeout=5)
                if r.status_code != 200:
                    print(f"{cidade}: sem resposta")
                    continue
                itens = r.json()["itens"]
                if not itens:
                    print(f"{cidade}: sem estações")
                    continue
                p = max(itens, key=lambda e: e["pm25"])
                print(f"{cidade}: {p['pm25']} em {p['nome']}, recreio {'no pátio' if p['pm25'] <= 25 else 'na sala'}")
                resumo.append({"cidade": cidade, "pior": p["pm25"], "estacao": p["nome"]})
            with open("resumo.json", "w", encoding="utf-8") as f:
                json.dump(resumo, f)
            ''', "não foi lida"),
                   ('''
            import json
            import rede

            def tudo(cidade):
                todas, n = [], 1
                while n:
                    r = rede.get("https://ar.exemplo/estacoes", params={"cidade": cidade, "pagina": n}, timeout=5)
                    if r.status_code != 200:
                        return None
                    todas += r.json()["itens"]
                    n = r.json()["proxima"]
                return todas

            for cidade in open("cidades.txt", encoding="utf-8").read().splitlines():
                if not cidade:
                    continue
                itens = tudo(cidade)
                if itens is None:
                    print(f"{cidade}: sem resposta")
                elif not itens:
                    print(f"{cidade}: sem estações")
                else:
                    p = max(itens, key=lambda e: e["pm25"])
                    print(f"{cidade}: {p['pm25']} em {p['nome']}, recreio {'no pátio' if p['pm25'] <= 25 else 'na sala'}")
            ''', "3 tentativas para cada página")]),
    ],
    ("""A internet de brinquedo não ensina senha nem limite de uso de verdade. Chaves de API ficam em variável de ambiente, nunca no código, e toda API pública tem uma página de regras: leia antes de pedir em laço.""",
     """The toy internet does not teach real passwords or usage limits. API keys live in an environment variable, never in the code, and every public API has a rules page: read it before requesting in a loop."""),
    ("""Integrar sistemas é das tarefas mais comuns de quem programa em Python: buscar o câmbio, o frete, a previsão do tempo. O caminho feliz leva uma hora, e tratar o que falha leva o resto da semana.""",
     """Integrating systems is one of the most common tasks for Python programmers: fetching exchange rates, shipping prices, the weather forecast. The happy path takes an hour, and handling what fails takes the rest of the week."""),
    pontes=[("/tern-net/", ("O caminho do pedido pela rede: Tern.net", "The path of the request through the network: Tern.net"))],
    fontes=[("https://requests.readthedocs.io/en/latest/user/quickstart/", "requests · Quickstart"), ("https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status", "MDN · HTTP response status codes"), ("https://docs.python.org/3.12/library/urllib.parse.html", "docs.python.org · urllib.parse")])
