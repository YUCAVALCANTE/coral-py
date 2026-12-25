"""Coral.py, nível avançado: roda o programa do aluno e confere pelo comportamento.

O mesmo arquivo roda no navegador (Pyodide, dentro do worker) e no teste do CI (CPython 3.12).
Entrada e saída são JSON. Cada prova é um trecho de Python que chama o código do aluno com vários
casos; quando algo não bate, ela levanta Falha com um retorno próprio, em português e inglês.
"""
import ast
import builtins
import copy
import importlib
import inspect
import io
import json
import linecache
import operator
import os
import random
import shutil
import sys
import tempfile
import time
import traceback
import types

MAX_LINHAS = 1_000_000   # linhas do aluno executadas antes de declarar "laço que não termina"
MAX_SAIDA = 60_000       # letras escritas na tela
sys.dont_write_bytecode = True
_dorme = time.sleep


class LacoSemFim(BaseException):
    """O programa executou linhas demais: quase sempre é um laço que não termina."""


class MuitaSaida(BaseException):
    """O programa escreveu texto demais."""


class Falha(Exception):
    """Uma prova que não passou, com o retorno para o aluno."""

    def __init__(self, pt, en, **extra):
        super().__init__(pt)
        self.fb = {"pt": pt, "en": en}
        self.extra = extra


class _Tela(io.StringIO):
    def write(self, s):
        if self.tell() > MAX_SAIDA:
            raise MuitaSaida("saída demais")
        return super().write(s)


def _soneca(sonos):
    """`time.sleep` de mentira: anota a espera sem parar o navegador, e recusa o mesmo que o de verdade recusa."""
    def dormir(segundos, /):
        if not isinstance(segundos, float):
            operator.index(segundos)  # texto levanta o mesmo TypeError do Python
        if segundos < 0:
            raise ValueError("sleep length must be non-negative")
        sonos.append(segundos)
    return dormir


class _Vigia:
    """Conta as linhas executadas nos arquivos do aluno e para o laço que não termina."""

    def __init__(self, pasta):
        self.pasta, self.n, self.linha, self.locais, self.parou = pasta, 0, None, {}, False

    def __call__(self, quadro, evento, _):
        if not quadro.f_code.co_filename.startswith(self.pasta):
            return None
        if evento == "line":
            self.n += 1
            if self.n > MAX_LINHAS:
                if not self.parou:
                    self.parou, self.linha = True, quadro.f_lineno
                    self.arquivo = os.path.basename(quadro.f_code.co_filename)
                    self.locais = {k: _curto(v, 60) for k, v in list(quadro.f_locals.items())[:40]
                                   if not k.startswith("__") and not isinstance(v, (types.ModuleType, types.FunctionType, type))}
                raise LacoSemFim(str(self.linha))
        return self


def _curto(v, n=300):
    try:
        t = repr(v)
    except Exception:
        t = f"<{type(v).__name__}>"
    return t if len(t) <= n else t[:n - 1] + "…"


class Corrida:
    """O resultado de rodar um programa inteiro."""

    def __init__(self):
        self.saida, self.erro, self.exc, self.ns, self.pasta, self.sonos = "", None, None, {}, "", []

    @property
    def linhas(self):
        return [l.rstrip() for l in self.saida.strip().splitlines()]

    def existe(self, nome):
        return os.path.exists(os.path.join(self.pasta, nome))

    def arquivo(self, nome):
        if not self.existe(nome):
            raise Falha(f"O programa terminou e o arquivo `{nome}` não foi criado.",
                        f"The program finished and the file `{nome}` was not created.")
        with open(os.path.join(self.pasta, nome), encoding="utf-8", newline="") as f:
            return f.read()


_pastas = []
_montagem = {"arquivos": {}, "principal": "programa.py", "dados": {}}


def _limpa_modulos():
    for nome, m in list(sys.modules.items()):
        arq = getattr(m, "__file__", None) or ""
        if any(arq.startswith(p) for p in _pastas):
            del sys.modules[nome]
    importlib.invalidate_caches()
    linecache.clearcache()


def _descreve(exc, vigia, pasta):
    """Erro do Python em dados: tipo, mensagem, linha do aluno e o traceback só com os arquivos dele."""
    if isinstance(exc, LacoSemFim):
        return {"tipo": "LacoSemFim", "msg": "", "linha": vigia.linha, "arquivo": getattr(vigia, "arquivo", None), "locais": vigia.locais, "tb": ""}
    if isinstance(exc, MuitaSaida):
        return {"tipo": "MuitaSaida", "msg": "", "linha": None, "tb": ""}
    linha = arquivo = None
    tb = exc.__traceback__
    while tb:
        if tb.tb_frame.f_code.co_filename.startswith(pasta):
            linha, arquivo = tb.tb_lineno, os.path.basename(tb.tb_frame.f_code.co_filename)
        tb = tb.tb_next
    if isinstance(exc, SyntaxError) and exc.filename and str(exc.filename).startswith(pasta):
        linha, arquivo = exc.lineno, os.path.basename(exc.filename)
    te = traceback.TracebackException.from_exception(exc)

    def so_dele(t, visto=0):
        if t is None or visto > 6:
            return
        t.stack = traceback.StackSummary.from_list([q for q in t.stack if q.filename.startswith(pasta)])
        so_dele(t.__cause__, visto + 1)
        so_dele(t.__context__, visto + 1)
    so_dele(te)
    texto = "".join(te.format()).replace(pasta + os.sep, "").strip()
    return {"tipo": type(exc).__name__, "msg": str(exc), "linha": linha, "arquivo": arquivo, "tb": texto[-3000:]}


def rodar(arquivos=None, dados=None, entrada=(), principal=None, como="__main__"):
    """Roda o programa do aluno numa pasta nova. `dados` são os arquivos que ele encontra; `entrada`, o que é digitado."""
    m = _montagem
    r, pasta = Corrida(), os.path.realpath(tempfile.mkdtemp(prefix="rio"))
    r.pasta = pasta
    _pastas.append(pasta)
    todos = {**m["arquivos"], **(arquivos or {}), **m["dados"], **(dados or {})}  # None num arquivo quer dizer: ele não existe
    for nome, texto in todos.items():
        if texto is None:
            continue
        alvo = os.path.join(pasta, nome)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
    principal = principal or m["principal"]
    caminho = os.path.join(pasta, principal)
    _limpa_modulos()
    antes = (os.getcwd(), sys.path[:], sys.stdout, sys.stderr, sys.stdin, sys.modules.get("__main__"), sys.gettrace(), sys.argv)
    tela, vigia = _Tela(), _Vigia(pasta)
    mod = types.ModuleType(como)
    mod.__file__ = caminho
    r.ns = mod.__dict__
    try:
        os.chdir(pasta)
        sys.path.insert(0, pasta)
        sys.argv = [principal]
        sys.stdout = sys.stderr = tela
        sys.stdin = io.StringIO("".join(f"{x}\n" for x in entrada))
        sys.modules[como] = mod
        time.sleep = _soneca(r.sonos)
        try:
            codigo = compile(todos[principal], caminho, "exec")
            sys.settrace(vigia)
            exec(codigo, mod.__dict__)
        except SystemExit:
            pass
        finally:
            sys.settrace(antes[6])
    except KeyboardInterrupt:
        raise
    except BaseException as e:
        r.exc, r.erro = e, _descreve(e, vigia, pasta)
    finally:
        time.sleep = _dorme
        os.chdir(antes[0])
        sys.path[:] = antes[1]
        sys.stdout, sys.stderr, sys.stdin, sys.argv = antes[2], antes[3], antes[4], antes[7]
        if antes[5] is not None:
            sys.modules["__main__"] = antes[5]
    r.saida = tela.getvalue()
    return r


# ---------- o que as provas usam ----------
def _parou(erro, onde_pt, onde_en, chamada=None):
    raise Falha(onde_pt, onde_en, erro=erro, chamada=chamada)


class Programa:
    """O programa do aluno carregado como módulo, para chamar as funções dele uma a uma."""

    def __init__(self, principal=None, arquivos=None, dados=None):
        self.r = rodar(arquivos=arquivos, dados=dados, principal=principal, como="programa_do_aluno")
        self.nome = principal or _montagem["principal"]
        if self.r.erro:
            _parou(self.r.erro, f"`{self.nome}` parou antes de terminar de carregar.", f"`{self.nome}` stopped before it finished loading.")

    def pega(self, nome):
        if nome not in self.r.ns:
            parecidos = [k for k in self.r.ns if k.lower().replace("_", "") == nome.lower().replace("_", "")]
            if parecidos:
                raise Falha(f"Encontrei `{parecidos[0]}`, mas o combinado é `{nome}`. Maiúsculas e sublinhados contam.",
                            f"I found `{parecidos[0]}`, but the agreed name is `{nome}`. Capitals and underscores matter.")
            raise Falha(f"Não encontrei `{nome}` em `{self.nome}`. Confira se o nome está igual ao do pedido.",
                        f"I could not find `{nome}` in `{self.nome}`. Check that the name matches the request.")
        return self.r.ns[nome]

    def tem(self, nome):
        return nome in self.r.ns

    def dentro(self, fazer, chamada=None):
        """Executa algo do aluno na pasta dele, com vigia e tela próprias."""
        return _dentro(self.r.pasta, fazer, chamada, self.r)

    def chama(self, nome, *args, **kw):
        f = self.pega(nome) if isinstance(nome, str) else nome
        rot = nome if isinstance(nome, str) else getattr(f, "__name__", "f")
        txt = f"{rot}({', '.join([_curto(a, 120) for a in args] + [f'{k}={_curto(v, 60)}' for k, v in kw.items()])})"
        return self.dentro(lambda: f(*args, **kw), txt)

    def caso(self, nome, args, esperado, *tipicos, **kw):
        """Chama e compara. `tipicos` são (valor errado comum, retorno pt, retorno en)."""
        copias = copy.deepcopy(args)
        veio = self.chama(nome, *copias, **kw)
        txt = f"{nome}({', '.join([_curto(a, 160) for a in args] + [f'{k}={_curto(v, 60)}' for k, v in kw.items()])})"
        igual(veio, esperado, txt, *tipicos)
        return veio

    def levanta(self, tipo, nome, *args, **kw):
        """A chamada precisa levantar `tipo`. Devolve a exceção, para conferir a mensagem."""
        txt = f"{nome}({', '.join(_curto(a, 120) for a in args)})"
        f = self.pega(nome)
        guarda = {}

        def tenta():
            try:
                guarda["veio"] = f(*args, **kw)
            except tipo as e:
                guarda["exc"] = e
            except (LacoSemFim, MuitaSaida, Falha, KeyboardInterrupt):
                raise
            except BaseException as e:
                guarda["outra"] = e
                raise
        try:
            self.dentro(tenta, txt)
        except Falha as f:
            if "outra" not in guarda:
                raise
            veio = type(guarda["outra"]).__name__
            raise Falha(f"Esta chamada levantou `{veio}`, e o pedido é `{tipo.__name__}`.", f"This call raised `{veio}`, and the request is `{tipo.__name__}`.", **f.extra) from None
        if "exc" not in guarda:
            raise Falha(f"Esta chamada deveria levantar `{tipo.__name__}`, mas terminou como se estivesse tudo bem.",
                        f"This call should raise `{tipo.__name__}`, but it ended as if all was well.",
                        chamada=txt, veio=_curto(guarda["veio"]), esperado=tipo.__name__)
        return guarda["exc"]


def _dentro(pasta, fazer, chamada, corrida=None):
    vigia, tela = _Vigia(pasta), _Tela()
    antes = (os.getcwd(), sys.path[:], sys.stdout, sys.stdin, sys.gettrace())
    sonos = corrida.sonos if corrida else []
    try:
        os.chdir(pasta)
        sys.path.insert(0, pasta)
        sys.stdout, sys.stdin = tela, io.StringIO("")
        time.sleep = _soneca(sonos)
        sys.settrace(vigia)
        try:
            return fazer()
        finally:
            sys.settrace(antes[4])
    except (Falha, KeyboardInterrupt):
        raise
    except BaseException as e:
        _parou(_descreve(e, vigia, pasta), "O código parou com um erro neste caso.", "The code stopped with an error in this case.", chamada)
    finally:
        time.sleep = _dorme
        os.chdir(antes[0])
        sys.path[:] = antes[1]
        sys.stdout, sys.stdin = antes[2], antes[3]


def _mesmo(a, b):
    if isinstance(a, bool) != isinstance(b, bool):
        return False
    if isinstance(a, float) or isinstance(b, float):
        try:
            return a == b or abs(a - b) <= 1e-9 * max(1, abs(a), abs(b))
        except TypeError:
            return False
    if type(a) is not type(b):
        return False
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_mesmo(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_mesmo(a[k], b[k]) for k in a)
    return a == b


def igual(veio, esperado, chamada=None, *tipicos):
    if _mesmo(veio, esperado):
        return
    extra = {"chamada": chamada, "veio": _curto(veio), "esperado": _curto(esperado)}
    for valor, pt, en in tipicos:
        if valor(veio) if callable(valor) else _mesmo(veio, valor):
            raise Falha(pt, en, **extra)
    if veio is None:
        raise Falha("A função terminou sem devolver nada, e o Python entregou `None`. Falta um `return`, ou ele está no lugar errado.",
                    "The function ended without returning anything, so Python handed back `None`. A `return` is missing or in the wrong place.", **extra)
    if type(veio) is not type(esperado) and not (isinstance(veio, (int, float)) and isinstance(esperado, (int, float))):
        raise Falha(f"O pedido é um valor do tipo `{type(esperado).__name__}`, e veio `{type(veio).__name__}`.",
                    f"The request is a `{type(esperado).__name__}` value, and a `{type(veio).__name__}` came back.", **extra)
    raise Falha("O resultado não bate neste caso.", "The result does not match in this case.", **extra)


def exige(cond, pt, en, **extra):
    if not cond:
        raise Falha(pt, en, **{k: v if isinstance(v, str) else _curto(v) for k, v in extra.items()})


def programa(dados=None, entrada=(), arquivos=None, principal=None):
    """Roda o programa inteiro do aluno com outros dados. Erro no meio vira retorno."""
    r = rodar(arquivos=arquivos, dados=dados, entrada=entrada, principal=principal)
    if r.erro:
        extra = {}
        if entrada:
            extra["chamada"] = "input: " + " ⏎ ".join(map(str, entrada))
        elif dados:
            extra["dados"] = "\n".join(f"{n}\n{(t or '')[:400]}" for n, t in dados.items())
        raise Falha("O programa parou com um erro quando rodou com outros dados.", "The program stopped with an error when it ran with other data.", erro=r.erro, **extra)
    return r


def mostra(r, linhas, *tipicos, dados=None):
    """A saída do programa precisa ser exatamente estas linhas."""
    veio = r.linhas
    if veio == list(linhas):
        return
    extra = {"veio": "\n".join(veio) or "(nada)", "esperado": "\n".join(linhas) or "(nada)", "bloco": True}
    if dados:
        extra["dados"] = dados
    for teste, pt, en in tipicos:
        if teste(veio) if callable(teste) else veio == list(teste):
            raise Falha(pt, en, **extra)
    if not veio:
        raise Falha("O programa rodou e não mostrou nada. Falta o `print`?", "The program ran and printed nothing. Is the `print` missing?", **extra)
    if [l.lower().split() for l in veio] == [l.lower().split() for l in linhas]:
        raise Falha("Os valores estão certos, mas o texto não está igual. Confira maiúsculas, espaços e pontuação.", "The values are right, but the text is not the same. Check capitals, spaces and punctuation.", **extra)
    raise Falha("A saída não é a esperada com estes dados.", "The output is not the expected one with this data.", **extra)


def sem_fim(valor=lambda i: i, limite=3000):
    """Uma fonte que não acaba. Quem tenta ler até o fim recebe o aviso em vez de travar o navegador."""
    i = 0
    while True:
        if i > limite:
            raise Falha("Esta fonte não tem fim, e o seu código tentou ler tudo antes de entregar o primeiro resultado. Procure um `list(...)`, um `len(...)` ou uma fatia.",
                        "This source never ends, and your code tried to read it all before handing over the first result. Look for a `list(...)`, a `len(...)` or a slice.")
        yield valor(i)
        i += 1


def fonte(nome=None):
    return _montagem["arquivos"].get(nome or _montagem["principal"]) or ""


def arvore(nome=None):
    return ast.parse(fonte(nome))


def usa(no, nome=None):
    """Há um nó deste tipo na árvore do código? Usado só quando a prova é sobre a forma pedida."""
    return any(isinstance(n, no) for n in ast.walk(arvore(nome)))


class Suite:
    """O resultado de uma rodada do pytest."""

    def __init__(self):
        self.passou, self.falhou, self.erros, self.motivos = [], [], [], {}

    @property
    def total(self):
        return len(self.passou) + len(self.falhou) + len(self.erros)


class _Anota:
    def __init__(self, s):
        self.s = s

    def pytest_runtest_logreport(self, report):
        nome = report.nodeid.split("::", 1)[-1]
        if report.failed:
            (self.s.falhou if report.when == "call" else self.s.erros).append(nome)
            self.s.motivos[nome] = report.longreprtext[-1500:]
        elif report.passed and report.when == "call":
            self.s.passou.append(nome)

    def pytest_collectreport(self, report):
        if report.failed:
            self.s.erros.append(report.nodeid or "?")
            self.s.motivos[report.nodeid or "?"] = report.longreprtext[-1500:]


def pytest_com(arquivos=None):
    """Roda o pytest de verdade na pasta do aluno, trocando alguns arquivos (uma versão com defeito, por exemplo)."""
    import pytest
    todos = {**_montagem["arquivos"], **_montagem["dados"], **(arquivos or {})}
    pasta = os.path.realpath(tempfile.mkdtemp(prefix="rio"))
    _pastas.append(pasta)
    for nome, texto in todos.items():
        alvo = os.path.join(pasta, nome)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
    _limpa_modulos()
    s, tela, vigia = Suite(), io.StringIO(), _Vigia(pasta)
    antes = (os.getcwd(), sys.path[:], sys.stdout, sys.stderr, sys.gettrace())
    try:
        os.chdir(pasta)
        sys.path.insert(0, pasta)
        sys.stdout = sys.stderr = tela
        time.sleep = _soneca([])
        sys.settrace(vigia)
        try:
            pytest.main(["-q", "-p", "no:cacheprovider", "--capture=sys", "--tb=short", "--rootdir", pasta, pasta], plugins=[_Anota(s)])
        finally:
            sys.settrace(antes[4])
    except LacoSemFim as e:
        s.erros.append("laço sem fim")
        s.motivos["laço sem fim"] = _descreve(e, vigia, pasta)["tipo"]
    finally:
        time.sleep = _dorme
        os.chdir(antes[0])
        sys.path[:] = antes[1]
        sys.stdout, sys.stderr = antes[2], antes[3]
    s.tela = tela.getvalue().replace(pasta + os.sep, "").replace(pasta, ".")
    return s


API = {"Programa": Programa, "programa": programa, "rodar": rodar, "igual": igual, "exige": exige, "mostra": mostra, "Falha": Falha, "sem_fim": sem_fim, "fonte": fonte,
       "arvore": arvore, "usa": usa, "pytest_com": pytest_com, "ast": ast, "json": json, "inspect": inspect, "random": random, "curto": _curto}


def atender(pedido):
    """pedido (JSON): arquivos, principal, dados, entrada, preparo, provas, conferir, semente. Devolve JSON."""
    p = json.loads(pedido)
    _montagem.update(arquivos=p["arquivos"], principal=p.get("principal") or "programa.py", dados=p.get("dados") or {})
    fora = {"saida": "", "erro": None, "provas": [], "ok": False}
    try:
        if p.get("pytest"):
            s = pytest_com()
            fora["saida"] = s.tela
            quebrou = [e for e in s.erros]
            fora["erro"] = {"tipo": "Coleta", "msg": "", "linha": None, "tb": ""} if quebrou and not s.passou and not s.falhou else None
        else:
            r = rodar(entrada=p.get("entrada") or ())
            fora["saida"], fora["erro"] = r.saida, r.erro
            fora["criados"] = {n: r.arquivo(n)[:2000] for n in sorted(os.listdir(r.pasta))
                               if n not in p["arquivos"] and n not in (p.get("dados") or {}) and os.path.isfile(os.path.join(r.pasta, n))}
        if p.get("conferir") and not fora["erro"]:
            for i, prova in enumerate(p["provas"]):
                ns = dict(API, sorteio=random.Random(p.get("semente", 1) + i))
                res = {"ok": True}
                try:
                    exec(compile((p.get("preparo") or "") + "\n" + prova, f"<prova {i + 1}>", "exec"), ns)
                except Falha as f:
                    res = {"ok": False, "fb": f.fb, **{k: v for k, v in f.extra.items() if v is not None}}
                except KeyboardInterrupt:
                    raise
                except BaseException as e:
                    # o código do aluno devolveu algo que a prova nem consegue comparar
                    res = {"ok": False, "fb": {"pt": f"O valor devolvido não tem a forma pedida ({type(e).__name__}: {e}).",
                                               "en": f"The returned value does not have the requested shape ({type(e).__name__}: {e})."}, "interno": True}
                fora["provas"].append(res)
                if not res["ok"]:
                    break
            fora["ok"] = len(fora["provas"]) == len(p["provas"]) and all(x["ok"] for x in fora["provas"])
    finally:
        _limpa_modulos()
        for pasta in _pastas:
            shutil.rmtree(pasta, ignore_errors=True)
        _pastas.clear()
    return json.dumps(fora, ensure_ascii=False, default=str)
