from .base import C, N, T, escolha, missao, programa

# Usado pelas provas: roda a suíte do aluno na versão certa e em versões com defeito.
MATA = '''
    def certa(minimo=1):
        s = pytest_com()
        exige(s.total > 0, "O pytest não achou nenhum teste. O nome da função precisa começar com `test_`.", "pytest found no tests. The function name must start with `test_`.")
        if s.falhou or s.erros:
            n = (s.falhou + s.erros)[0]
            raise Falha(f"A sua suíte reprova o código **certo**. Reveja o valor esperado em `{n}`.", f"Your suite fails the **correct** code. Review the expected value in `{n}`.", veio=s.motivos.get(n, "")[-700:], bloco=True)
        exige(len(s.passou) >= minimo, f"O pedido é de pelo menos {minimo} casos, e o pytest contou {len(s.passou)}.", f"The request is for at least {minimo} cases, and pytest counted {len(s.passou)}.")
        return s

    def mata(arquivo, codigo, pt, en):
        s = pytest_com({arquivo: codigo})
        exige(s.falhou or s.erros, "Uma versão com defeito passou por todos os seus testes. " + pt, "A faulty version went through all of your tests. " + en)

    def troca(arquivo, de, para, pt, en):
        c = fonte(arquivo)
        assert de in c, de
        mata(arquivo, c.replace(de, para), pt, en)
'''

ENTRADA = '''
def entrada(idade, estudante=False):
    """Preço da entrada do parque, em reais."""
    if idade < 0:
        raise ValueError("idade negativa")
    if idade < 6:
        return 0
    if idade >= 60 or estudante:
        return 20
    return 40
'''

SENHA = '''
def problemas(senha):
    """Devolve a lista de problemas da senha. Lista vazia quer dizer senha aceita."""
    achados = []
    if len(senha) < 10:
        achados.append("curta")
    if not any(letra.isdigit() for letra in senha):
        achados.append("sem número")
    if senha.lower() == senha or senha.upper() == senha:
        achados.append("sem mistura")
    return achados
'''

RATEIO = '''
def ratear(centavos, pessoas):
    """Divide um valor em centavos entre as pessoas.

    A soma das partes é sempre igual ao total. Quando não dá certinho, os
    primeiros da lista pagam 1 centavo a mais. pessoas < 1 ou centavos < 0:
    ValueError.
    """
    if pessoas < 1 or centavos < 0:
        raise ValueError("valores inválidos")
    parte, sobra = divmod(centavos, pessoas)
    return [parte + 1] * sobra + [parte] * (pessoas - sobra)
'''

missao(
    "a06", "ovos", 8, 45,
    ("Testes que pegam defeitos", "Tests that catch bugs"),
    ("assert, pytest, parametrize e raises", "assert, pytest, parametrize and raises"),
    ("""O parque municipal mudou a regra: quem tem 60 anos **completos** paga meia. Alguém trocou `>=` por `>` numa arrumação de código, ninguém percebeu, e durante três semanas quem fazia 60 anos pagou inteira. Um teste de uma linha teria avisado no mesmo minuto.""",
     """The city park changed the rule: anyone who has **turned** 60 pays half. Someone swapped `>=` for `>` while tidying the code, nobody noticed, and for three weeks people who had just turned 60 paid full price. A one-line test would have warned within the minute."""),
    [
        T("""`assert condição` não faz nada quando a condição é verdadeira e levanta `AssertionError` quando é falsa. Um teste é uma função que chama o seu código e confere o resultado com `assert`. O **pytest** procura arquivos `test_*.py`, roda cada função `test_*` e mostra, no que falhou, os valores dos dois lados da comparação.""",
          """`assert condition` does nothing when the condition is true and raises `AssertionError` when it is false. A test is a function that calls your code and checks the result with `assert`. **pytest** looks for `test_*.py` files, runs every `test_*` function and shows, for the failing ones, the values on both sides of the comparison."""),
        C('''
            from parque import entrada

            def test_adulto_paga_inteira():
                assert entrada(35) == 40

            def test_sessenta_anos_paga_meia():
                assert entrada(60) == 20
          ''', conferir=False, legenda=("O nome do teste conta a regra. Quando ele falha, você já sabe o que quebrou sem abrir o código.", "The test name tells the rule. When it fails, you know what broke without opening the code.")),
        T("""Que casos escolher? Os defeitos moram nas **bordas**. Se a regra muda aos 60, teste 59 e 60. Se muda aos 6, teste 5 e 6. Mais: o vazio, o zero, o maior valor permitido e o que deve dar erro. Dez testes no meio da faixa valem menos que dois na borda.""",
          """Which cases to pick? Bugs live at the **edges**. If the rule changes at 60, test 59 and 60. If it changes at 6, test 5 and 6. Then: empty, zero, the largest allowed value and whatever should raise an error. Ten tests in the middle of the range are worth less than two at the edge."""),
        T("""Para muitos casos da mesma regra, `parametrize` roda a função uma vez para cada linha da tabela. Para conferir que um erro **acontece**, use `with pytest.raises(...)`.""",
          """For many cases of the same rule, `parametrize` runs the function once for each row of the table. To check that an error **does happen**, use `with pytest.raises(...)`."""),
        C('''
            import pytest
            from parque import entrada

            @pytest.mark.parametrize("idade, preco", [(0, 0), (5, 0), (6, 40), (59, 40), (60, 20)])
            def test_faixas(idade, preco):
                assert entrada(idade) == preco

            def test_idade_negativa_e_recusada():
                with pytest.raises(ValueError):
                    entrada(-1)
          ''', conferir=False),
        N("""Aqui roda o pytest de verdade, na versão 8.1. Nesta missão a prova é ao contrário: o seu teste precisa **aprovar** o código certo e **reprovar** versões com defeitos que nós plantamos. Essa ideia tem nome, teste de mutação.""",
          """The real pytest runs here, version 8.1. In this mission the check goes the other way round: your test must **pass** the correct code and **fail** versions with bugs that we planted. This idea has a name, mutation testing."""),
    ],
    [
        programa("a06.1", ("O teste que faltou", "The missing test"),
            ("""Este teste passa, e o defeito das três semanas passaria também. Acrescente testes em `test_parque.py` para as bordas dos 6 e dos 60 anos. Não mexa em `parque.py`: ele está certo.""",
             """This test passes, and the three-week bug would pass too. Add tests in `test_parque.py` for the edges at 6 and at 60 years old. Do not touch `parque.py`: it is correct."""),
            {"test_parque.py": '''
            from parque import entrada

            def test_adulto_paga_inteira():
                assert entrada(35) == 40
            '''},
            {"test_parque.py": '''
            from parque import entrada

            def test_adulto_paga_inteira():
                assert entrada(35) == 40
                assert entrada(59) == 40

            def test_sessenta_anos_paga_meia():
                assert entrada(60) == 20

            def test_crianca_ate_cinco_nao_paga():
                assert entrada(5) == 0

            def test_seis_anos_ja_paga():
                assert entrada(6) == 40
            '''},
            [(("Aprova o código certo", "Passes the correct code"), "certa()"),
             (("Pega o defeito dos 60 anos", "Catches the bug at 60"), 'troca("parque.py", "idade >= 60", "idade > 60", "Nela, quem tem exatamente 60 paga inteira. Falta um `assert` com 60.", "In it, someone who is exactly 60 pays full price. An `assert` with 60 is missing.")\ntroca("parque.py", "idade >= 60", "idade >= 59", "Nela, quem tem 59 já paga meia. Teste também o vizinho de baixo da borda.", "In it, a 59-year-old already pays half. Test the neighbour just below the edge too.")'),
             (("Pega os defeitos dos 6 anos", "Catches the bugs at 6"), 'troca("parque.py", "idade < 6", "idade <= 6", "Nela, quem tem 6 anos entra de graça.", "In it, a 6-year-old gets in for free.")\ntroca("parque.py", "idade < 6", "idade < 5", "Nela, uma criança de 5 anos paga.", "In it, a 5-year-old pays.")')],
            [("Escreva as idades numa linha: 5, 6, 59, 60. Quanto cada uma paga?", "Write the ages on a line: 5, 6, 59, 60. How much does each pay?"),
             ("Copie a função de teste, troque o nome e os números. O nome precisa começar com `test_`.", "Copy the test function, change the name and the numbers. The name must start with `test_`."),
             ("`def test_sessenta_anos_paga_meia():` e dentro `assert entrada(60) == 20`.", "`def test_sessenta_anos_paga_meia():` and inside `assert entrada(60) == 20`.")],
            ("Cada mudança que você impediu é um defeito que um dia alguém cometeria sem querer. Um teste bom protege quem ainda nem entrou na equipe.",
             "Each change you blocked is a bug someone would one day introduce by accident. A good test protects people who have not even joined the team yet."),
            fixos={"parque.py": ENTRADA}, preparo=MATA, pacotes=["pytest"], pytest=True, principal="test_parque.py",
            outras=[{"test_parque.py": '''
            import pytest
            from parque import entrada
            @pytest.mark.parametrize("i, p", [(5, 0), (6, 40), (59, 40), (60, 20)])
            def test_bordas(i, p):
                assert entrada(i) == p
            '''}],
            erros=[({"test_parque.py": "from parque import entrada\ndef test_a():\n    assert entrada(61) == 20\n    assert entrada(59) == 40\n"}, "exatamente 60"),
                   ({"test_parque.py": "from parque import entrada\ndef test_a():\n    assert entrada(60) == 40\n"}, "reprova o código **certo**"),
                   ({"test_parque.py": "from parque import entrada\ndef sessenta():\n    assert entrada(60) == 20\n"}, "nenhum teste")]),
        programa("a06.2", ("Uma tabela de casos", "A table of cases"),
            ("""`problemas(senha)` devolve a lista de problemas de uma senha. Escreva **um** teste com `@pytest.mark.parametrize` e pelo menos 5 linhas, cobrindo: senha boa, cada problema sozinho e uma senha com dois problemas.""",
             """`problemas(senha)` returns the list of problems of a password (`curta` too short, `sem número` no digit, `sem mistura` no mix of upper and lower case). Write **one** test with `@pytest.mark.parametrize` and at least 5 rows, covering: a good password, each problem alone and a password with two problems."""),
            {"test_senha.py": '''
            import pytest
            from senha import problemas

            @pytest.mark.parametrize("senha, esperado", [
                ("Mata Atlantica 7", []),
            ])
            def test_problemas(senha, esperado):
                assert problemas(senha) == esperado
            '''},
            {"test_senha.py": '''
            import pytest
            from senha import problemas

            @pytest.mark.parametrize("senha, esperado", [
                ("Mata Atlantica 7", []),
                ("Coral12345", []),
                ("Coral1234", ["curta"]),
                ("Mata Atlantica", ["sem número"]),
                ("mata atlantica 7", ["sem mistura"]),
                ("MATA ATLANTICA 7", ["sem mistura"]),
                ("Coral", ["curta", "sem número"]),
            ])
            def test_problemas(senha, esperado):
                assert problemas(senha) == esperado
            '''},
            [(("Aprova o código certo, com 5 casos ou mais", "Passes the correct code, with 5 cases or more"), '''
              certa(5)
              exige("parametrize" in fonte("test_senha.py"), "Os casos passaram, mas o pedido é uma tabela com `@pytest.mark.parametrize`, para acrescentar um caso ser acrescentar uma linha.", "The cases passed, but the request is a table with `@pytest.mark.parametrize`, so that adding a case means adding a row.")
              '''),
             (("Pega a borda do tamanho", "Catches the length edge"), 'troca("senha.py", "< 10", "<= 10", "Nela, uma senha de exatamente 10 letras é recusada.", "In it, a password with exactly 10 characters is refused.")\ntroca("senha.py", "< 10", "< 9", "Nela, uma senha de 9 letras é aceita.", "In it, a 9-character password is accepted.")'),
             (("Pega o número e a mistura esquecidos", "Catches the forgotten digit and mix"), '''
              troca("senha.py", 'achados.append("sem número")', "pass", "Nela, ninguém confere se há número.", "In it, nobody checks for a digit.")
              troca("senha.py", " or senha.upper() == senha", "", "Nela, uma senha toda em maiúsculas passa.", "In it, an all-capitals password goes through.")
              troca("senha.py", "senha.lower() == senha or ", "", "Nela, uma senha toda em minúsculas passa.", "In it, an all-lowercase password goes through.")
              '''),
             (("Pega quem para no primeiro problema", "Catches the one that stops at the first problem"), '''
              troca("senha.py", "return achados", "return achados[:1]", "Nela, só o primeiro problema é devolvido. Falta um caso com dois problemas ao mesmo tempo.", "In it, only the first problem is returned. A case with two problems at once is missing.")
              ''')],
            [("Cada linha da tabela é uma tupla `(senha, lista_esperada)`. Conte as letras: a borda está entre 9 e 10.", "Each row of the table is a tuple `(password, expected_list)`. Count the characters: the edge is between 9 and 10."),
             ("Para testar um problema sozinho, a senha tem de estar boa em todo o resto. `\"mata atlantica 7\"` só peca na mistura.", "To test one problem alone, the password must be fine in everything else. `\"mata atlantica 7\"` only fails on the mix."),
             ("\"Sem mistura\" tem dois jeitos: tudo minúsculo e tudo maiúsculo. São duas linhas.", "\"No mix\" can happen in two ways: all lowercase and all uppercase. That is two rows.")],
            ("Uma tabela de casos é também documentação: quem chega lê as sete linhas e entende a regra. Quando um defeito aparece na vida real, ele vira a oitava linha.",
             "A table of cases is also documentation: a newcomer reads the seven rows and understands the rule. When a bug shows up in real life, it becomes the eighth row."),
            fixos={"senha.py": SENHA}, preparo=MATA, pacotes=["pytest"], pytest=True, principal="test_senha.py",
            outras=[{"test_senha.py": '''
            import pytest
            from senha import problemas
            CASOS = {"Abcdefghi1": [], "Abcdefgh1": ["curta"], "Abcdefghij": ["sem número"], "abcdefghi1": ["sem mistura"], "ABCDEFGHI1": ["sem mistura"], "": ["curta", "sem número", "sem mistura"]}
            @pytest.mark.parametrize("s", CASOS)
            def test_p(s):
                assert problemas(s) == CASOS[s]
            '''.replace("CASOS = {", "CASOS = {\n                ").replace('"abcdefghi1"', '\n                "abcdefghi1"')}],
            erros=[({"test_senha.py": '''
            import pytest
            from senha import problemas
            @pytest.mark.parametrize("s, e", [("Mata Atlantica 7", []), ("Mat1", ["curta"]), ("Mata Atlantica", ["sem número"]), ("mata atlantica 7", ["sem mistura"]), ("MATA ATLANTICA 7", ["sem mistura"])])
            def test_p(s, e):
                assert problemas(s) == e
            '''.replace("[(", "[\n                (", 1)}, "exatamente 10"), ({"test_senha.py": "from senha import problemas\ndef test_p():\n    assert problemas('Coral12345') == []\n"}, "pelo menos 5 casos")]),
        escolha("a06.3", ("100% de cobertura", "100% coverage"),
            ("""O relatório diz que os testes passaram por 100% das linhas do programa de cobrança. O diretor pergunta se dá para publicar sem mais conferência. O que esse número garante?""",
             """The report says the tests went through 100% of the lines of the billing program. The director asks whether it can go out with no further checks. What does that number guarantee?"""),
            [("Que cada linha rodou ao menos uma vez nos testes, sem dizer se alguém conferiu o resultado dela", "That each line ran at least once in the tests, without saying whether anyone checked its result", "", ""),
             ("Que não há defeitos nas linhas testadas, porque uma linha com defeito teria derrubado a suíte", "That there are no bugs in the tested lines, because a faulty line would have broken the suite",
              "Um teste sem `assert`, ou só com valores do meio da faixa, passa pela linha defeituosa sem perceber nada.", "A test with no `assert`, or only with mid-range values, goes through the faulty line without noticing a thing."),
             ("Que todas as combinações de entrada foram experimentadas, das comuns até as mais raras", "That every combination of inputs has been tried, from the common ones to the rarest",
              "Cobertura conta linhas, e não entradas. Uma linha só, `a / b`, roda com mil valores e falha num: o zero.", "Coverage counts lines, not inputs. A single line, `a / b`, runs with a thousand values and fails on one: zero."),
             ("Que a suíte pode parar de crescer, já que nenhum teste novo aumentaria a porcentagem", "That the suite can stop growing, since no new test would increase the percentage",
              "O número pode ter chegado ao teto e ainda faltarem as bordas, que são onde os defeitos moram.", "The number may have hit the ceiling with the edges still missing, and the edges are where bugs live.")],
            0, ("""Cobertura baixa mostra com certeza o que **não** foi testado. Cobertura alta não prova o contrário. Os defeitos plantados desta missão medem melhor: se eu estragar o código, alguém grita?""",
                """Low coverage shows for certain what was **not** tested. High coverage does not prove the opposite. The planted bugs of this mission measure it better: if I break the code, does anyone shout?""")),
        programa("a06.4", ("Primeiro o teste, depois o código", "Test first, code second"),
            ("""Desta vez os testes já existem e o código não. Escreva `parcelas.py` com a função `parcelar(total, vezes)` que faça a suíte passar. Leia os testes como se fossem o pedido do cliente. Nossas provas usam a mesma regra com outros números.""",
             """This time the tests already exist and the code does not. Write `parcelas.py` with the function `parcelar(total, vezes)` ("split into instalments") so that the suite passes. Read the tests as if they were the client's request. Our checks use the same rule with other numbers."""),
            {"parcelas.py": '''
            def parcelar(total, vezes):
                return []
            '''},
            {"parcelas.py": '''
            def parcelar(total, vezes):
                if vezes < 1 or vezes > 12:
                    raise ValueError("de 1 a 12 parcelas")
                parcela = round(total / vezes, 2)
                ultima = round(total - parcela * (vezes - 1), 2)
                return [parcela] * (vezes - 1) + [ultima]
            '''},
            [(("A suíte do cliente passa", "The client's suite passes"), '''
              s = pytest_com()
              if s.falhou or s.erros:
                  n = (s.falhou + s.erros)[0]
                  raise Falha(f"O teste `{n}` ainda não passa. O pytest mostra os dois lados da comparação: o que veio e o que se esperava.", f"The test `{n}` does not pass yet. pytest shows both sides of the comparison: what came and what was expected.", veio=s.motivos[n][-600:], bloco=True)
              '''),
             (("A mesma regra com outros números", "The same rule with other numbers"), '''
              P = Programa("parcelas.py")
              for _ in range(30):
                  t, v = sorteio.randrange(1000, 90000) / 100, sorteio.randrange(1, 13)
                  p = P.chama("parcelar", t, v)
                  exige(isinstance(p, list) and len(p) == v, "O número de parcelas não é o pedido. A função está respondendo só aos valores dos testes?", "The number of instalments is not the requested one. Is the function answering only the values in the tests?", chamada=f"parcelar({t}, {v})", veio=p)
                  exige(abs(sum(p) - t) < 0.005, "A soma das parcelas não dá o total. O centavo que sobra vai para a última.", "The instalments do not add up to the total. The leftover cent goes to the last one.", chamada=f"parcelar({t}, {v})", veio=p)
                  exige(len(set(p[:-1])) <= 1 and all(abs(round(x, 2) - x) < 1e-9 for x in p), "Só a última parcela pode ser diferente, e todas têm no máximo 2 casas.", "Only the last instalment may differ, and all have at most 2 decimals.", chamada=f"parcelar({t}, {v})", veio=p)
              for v in (0, 13, -1):
                  P.levanta(ValueError, "parcelar", 100, v)
              ''')],
            [("Faça um teste passar de cada vez, do mais simples ao mais difícil. É o ritmo do TDD: vermelho, verde, arrumar.", "Make one test pass at a time, from the simplest to the hardest. That is the rhythm of TDD: red, green, tidy up."),
             ("100 em 3 vezes: 33.33 + 33.33 + 33.34. A última é o total menos as anteriores.", "100 in 3 instalments: 33.33 + 33.33 + 33.34. The last one is the total minus the previous ones."),
             ("`round(total - parcela * (vezes - 1), 2)` calcula a última sem o lixo de ponto flutuante.", "`round(total - parcela * (vezes - 1), 2)` computes the last one without floating-point dust.")],
            ("Escrever o teste antes obriga a decidir o comportamento antes do código: quem fica com o centavo? E 13 vezes? O cliente responde melhor a essas perguntas do que a \"está bom assim?\".",
             "Writing the test first forces you to decide the behaviour before the code: who takes the extra cent? What about 13 instalments? Clients answer those questions better than \"is this fine?\"."),
            fixos={"test_parcelas.py": '''
            import pytest
            from parcelas import parcelar

            def test_uma_vez_e_o_total():
                assert parcelar(80, 1) == [80]

            def test_divisao_exata():
                assert parcelar(90, 3) == [30, 30, 30]

            def test_o_centavo_vai_na_ultima():
                assert parcelar(100, 3) == [33.33, 33.33, 33.34]

            def test_cada_parcela_tem_no_maximo_2_casas():
                assert parcelar(49, 3) == [16.33, 16.33, 16.34]

            @pytest.mark.parametrize("vezes", [0, 13])
            def test_de_1_a_12_vezes(vezes):
                with pytest.raises(ValueError):
                    parcelar(100, vezes)
            '''}, pacotes=["pytest"], pytest=True, principal="parcelas.py",
            outras=[{"parcelas.py": '''
            def parcelar(total, vezes):
                if vezes not in range(1, 13):
                    raise ValueError(vezes)
                centavos = round(total * 100)
                base = round(centavos / vezes)
                partes = [base] * (vezes - 1)
                return [c / 100 for c in partes + [centavos - sum(partes)]]
            '''}],
            erros=[({"parcelas.py": "def parcelar(total, vezes):\n    if not 1 <= vezes <= 12:\n        raise ValueError\n    return [round(total / vezes, 2)] * vezes\n"}, "test_o_centavo_vai_na_ultima"),
                   ({"parcelas.py": "def parcelar(total, vezes):\n    if vezes in (0, 13):\n        raise ValueError\n    return {1: [80], 3: {90: [30, 30, 30], 49: [16.33, 16.33, 16.34]}.get(total, [33.33, 33.33, 33.34])}.get(vezes, [])\n"}, "só aos valores dos testes"),
                   ({"parcelas.py": "def parcelar(total, vezes):\n    if not 1 <= vezes <= 12:\n        raise ValueError\n    p = round(total / vezes, 2)\n    return [p] * (vezes - 1) + [total - p * (vezes - 1)]\n"}, "test_cada_parcela_tem_no_maximo_2_casas")]),
        programa("a06.5", ("A suíte inteira é sua", "The whole suite is yours"),
            ("""Leia a descrição de `ratear` em `rateio.py` e escreva `test_rateio.py` do zero. A sua suíte precisa aprovar a versão certa e outra que faz a conta de um jeito diferente, e reprovar **seis** versões com defeito. A cada tentativa, o aviso descreve a primeira que escapou.""",
             """Read the description of `ratear` ("split the bill": the parts always add up to the total; when it does not divide evenly, the first ones pay 1 cent more; `pessoas < 1` or `centavos < 0` raise `ValueError`) and write `test_rateio.py` from scratch. Your suite must pass the correct version and another that computes it differently, and fail **six** faulty versions. On each attempt the message describes the first one that got away."""),
            {"test_rateio.py": '''
            # escreva a suíte
            '''},
            {"test_rateio.py": '''
            import pytest
            from rateio import ratear

            @pytest.mark.parametrize("centavos, pessoas, partes", [
                (900, 3, [300, 300, 300]),
                (1000, 3, [334, 333, 333]),
                (1001, 3, [334, 334, 333]),
                (500, 1, [500]),
                (0, 2, [0, 0]),
                (2, 4, [1, 1, 0, 0]),
            ])
            def test_partes(centavos, pessoas, partes):
                assert ratear(centavos, pessoas) == partes

            @pytest.mark.parametrize("centavos, pessoas", [(100, 0), (100, -2), (-1, 2)])
            def test_recusa_valores_sem_sentido(centavos, pessoas):
                with pytest.raises(ValueError):
                    ratear(centavos, pessoas)
            '''},
            [(("Aprova duas versões certas", "Passes two correct versions"), '''
              certa()
              s = pytest_com({"rateio.py": "def ratear(centavos, pessoas):\\n    if pessoas < 1 or centavos < 0:\\n        raise ValueError(\\"não\\")\\n    r = []\\n    for i in range(pessoas):\\n        v = -(-centavos // (pessoas - i))\\n        r.append(v)\\n        centavos -= v\\n    return r\\n"})
              exige(not s.falhou and not s.erros, "Outra versão certa foi reprovada. O teste deve olhar só o que a descrição promete, e não detalhes como o texto da mensagem.", "Another correct version was failed. The test should look only at what the description promises, not at details such as the message text.", veio="\\n".join(s.motivos.values())[-500:], bloco=True)
              '''),
             (("Pega a soma que não fecha", "Catches the sum that does not add up"), 'troca("rateio.py", "[parte + 1] * sobra + [parte] * (pessoas - sobra)", "[parte] * pessoas", "Nela, os centavos que sobram somem: 1000 entre 3 dá 999.", "In it, the leftover cents vanish: 1000 between 3 gives 999.")\ntroca("rateio.py", "[parte + 1] * sobra + [parte] * (pessoas - sobra)", "[parte + sobra] + [parte] * (pessoas - 1)", "Nela, a primeira pessoa paga **toda** a sobra. Teste um caso em que sobram 2 centavos.", "In it, the first person pays the **whole** leftover. Test a case with 2 cents left.")'),
             (("Pega a ordem trocada", "Catches the swapped order"), 'troca("rateio.py", "[parte + 1] * sobra + [parte] * (pessoas - sobra)", "[parte] * (pessoas - sobra) + [parte + 1] * sobra", "Nela, quem paga o centavo a mais são os últimos. Confira a lista na ordem, e não só a soma.", "In it, the last ones pay the extra cent. Check the list in order, not just the sum.")'),
             (("Pega as recusas que sumiram", "Catches the missing refusals"), '''
              troca("rateio.py", "pessoas < 1 or centavos < 0", "centavos < 0", "Nela, zero pessoas não é recusado do jeito combinado. Use `pytest.raises(ValueError)`.", "In it, zero people is not refused as agreed. Use `pytest.raises(ValueError)`.")
              troca("rateio.py", "pessoas < 1 or centavos < 0", "pessoas < 1", "Nela, um valor negativo é aceito.", "In it, a negative amount is accepted.")
              '''),
             (("Pega o zero recusado", "Catches the refused zero"), 'troca("rateio.py", "centavos < 0", "centavos <= 0", "Nela, dividir 0 centavos dá erro, mas a descrição só recusa valor negativo.", "In it, splitting 0 cents fails, but the description only refuses negative amounts.")')],
            [("Transforme cada frase da descrição em um teste: soma, sobra, ordem e recusas.", "Turn each sentence of the description into a test: sum, leftover, order and refusals."),
             ("Comece por uma tabela com `parametrize`: divisão exata, sobra de 1, sobra de 2, uma pessoa, zero centavos.", "Start with a `parametrize` table: even split, leftover of 1, leftover of 2, one person, zero cents."),
             ("Para as recusas: `with pytest.raises(ValueError): ratear(100, 0)`. Falta ainda o caso do valor negativo.", "For the refusals: `with pytest.raises(ValueError): ratear(100, 0)`. The negative amount is still missing.")],
            ("Repare no segundo código certo: se o seu teste reprovasse uma versão que cumpre a descrição, ele atrapalharia quem quer melhorar o código. Teste o comportamento prometido, nunca o jeito de fazer.",
             "Notice the second correct version: if your test failed a version that keeps the promise, it would get in the way of anyone improving the code. Test the promised behaviour, never the way it is done."),
            sozinho=True, fixos={"rateio.py": RATEIO}, preparo=MATA, pacotes=["pytest"], pytest=True, principal="test_rateio.py",
            outras=[{"test_rateio.py": '''
            import pytest
            from rateio import ratear

            def test_tudo():
                assert ratear(0, 1) == [0]
                assert ratear(11, 3) == [4, 4, 3]
                for ruim in [(5, 0), (-5, 1)]:
                    with pytest.raises(ValueError):
                        ratear(*ruim)
            '''}],
            erros=[({"test_rateio.py": "from rateio import ratear\ndef test_soma():\n    assert sum(ratear(1000, 3)) == 1000\n    assert sum(ratear(1001, 3)) == 1001\n"}, "**toda** a sobra"),
                   ({"test_rateio.py": "from rateio import ratear\ndef test_a():\n    assert ratear(1001, 3) == [334, 334, 333]\n"}, "zero pessoas"),
                   ({"test_rateio.py": "import pytest\nfrom rateio import ratear\ndef test_a():\n    assert ratear(1001, 3) == [334, 334, 333]\n    with pytest.raises(ValueError, match='inválidos'):\n        ratear(1, 0)\n"}, "Outra versão certa")]),
    ],
    ("""Testes mostram que os casos escolhidos funcionam, nunca que não há defeito. E teste também dá manutenção: suíte lenta ou que falha sem motivo acaba desligada. Poucos testes rápidos, nas bordas certas, valem mais.""",
     """Tests show that the chosen cases work, never that there are no bugs. And tests need upkeep too: a suite that is slow or fails for no reason ends up switched off. A few fast tests, at the right edges, are worth more."""),
    ("""Em equipe, a suíte roda sozinha a cada envio de código, e nada entra se ela falhar. O próprio Coral.py funciona assim: cada solução desta trilha é testada, junto com os erros típicos, antes de ir ao ar.""",
     """In a team, the suite runs by itself on every push, and nothing gets in if it fails. Coral.py itself works this way: each solution on this trail is tested, along with the typical mistakes, before it goes live."""),
    pontes=[("/gecko-test/", ("Estratégia de testes, dublês e testes de ponta a ponta: Gecko.test", "Test strategy, test doubles and end-to-end tests: Gecko.test")), ("/termite-cicd/", ("Rodar a suíte a cada envio: Termite.cicd", "Running the suite on every push: Termite.cicd"))],
    fontes=[("https://docs.pytest.org/en/stable/getting-started.html", "docs.pytest.org · Get Started"), ("https://docs.pytest.org/en/stable/how-to/parametrize.html", "docs.pytest.org · Parametrizing tests")])
