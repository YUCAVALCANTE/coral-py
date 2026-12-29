'''Os comentários e as documentações dentro do código das missões, em inglês. O código em si é o mesmo nos dois idiomas.

O gerador para se aparecer um comentário novo sem tradução aqui. Para um comentário que não precisa de tradução, repita o texto.
'''
import re

EN = {
    '"""Soma dois números."""': '"""Adds two numbers."""',
    '"""Valor da conta em reais, com 2 casas."""': '"""Amount of the bill in reais, with 2 decimals."""',
    "# escreva fechar_dia(texto) e confira:": "# write fechar_dia(texto) and check:",
    "# {'Recife': (2, 13.3), 'Natal': (1, 3.0)}": "# {'Recife': (2, 13.3), 'Natal': (1, 3.0)}",
    "# escreva viagens(pesos, limite)": "# write viagens(pesos, limite)",
    "# escreva ranking(vendas, quantos)": "# write ranking(vendas, quantos)",
    '# pega também o "nan", que float() aceita': '# also catches "nan", which float() accepts',
    "# escreva importar(linhas, categorias)": "# write importar(linhas, categorias)",
    '"""O argumento é o motivo da recusa."""': '"""The argument is the reason for the refusal."""',
    '"""Preço da entrada do parque, em reais."""': '"""Price of the park ticket, in reais."""',
    '"""Devolve a lista de problemas da senha. Lista vazia quer dizer senha aceita."""': '"""Returns the list of problems with the password. An empty list means it was accepted."""',
    '''"""Divide um valor em centavos entre as pessoas.

    A soma das partes é sempre igual ao total. Quando não dá certinho, os
    primeiros da lista pagam 1 centavo a mais. pessoas < 1 ou centavos < 0:
    ValueError.
    """''': '''"""Splits an amount in cents among the people.

    The parts always add up to the total. When it does not divide evenly, the
    first ones in the list pay 1 cent more. pessoas < 1 or centavos < 0:
    ValueError.
    """''',
    "# escreva a suíte": "# write the suite",
    '# float("nan") não levanta erro': '# float("nan") raises no error',
    "# leituras.csv  ->  resumo.json + rejeitadas.csv": "# leituras.csv  ->  resumo.json + rejeitadas.csv",
    '"""Devolve (valor, None) ou (None, motivo)."""': '"""Returns (value, None) or (None, reason)."""',
    "# escreva media_movel(valores, n) e primeiro_alerta(valores, n, limite)": "# write media_movel(valores, n) and primeiro_alerta(valores, n, limite)",
    '"""Empresta um livro."""': '"""Lends a book."""',
    "# escreva guardar(segundos, relogio)": "# write guardar(segundos, relogio)",
    "# escreva Lotado e Viagem(trecho, poltronas)": "# write Lotado and Viagem(trecho, poltronas)",
    '"""Não há poltrona livre nesta viagem."""': '"""There is no free seat on this trip."""',
    "# a conta vem para cá": "# the calculation comes here",
    "# o que os dois dividem vem para cá": "# what both share comes here",
    "# contas e constantes": "# calculations and constants",
    "# como cada linha aparece": "# how each line is shown",
    '"""Conta de luz solidária do bairro."""': '"""The neighbourhood\'s community power bill."""',
    '"""Lê uma casa digitada como `nome;kwh`."""': '"""Reads one house typed as `name;kwh`."""',
    '"""Lê as casas, mostra uma linha para cada e o rodapé."""': '"""Reads the houses, prints one line for each and the footer."""',
    '"""Regras de cobrança: a faixa social paga menos."""': '"""Billing rules: the social band pays less."""',
    '"""Devolve o valor em reais, com desconto até o fim da faixa social."""': '"""Returns the amount in reais, with a discount up to the end of the social band."""',
    '"""Como o relatório aparece na tela."""': '"""How the report looks on the screen."""',
    '"""Uma casa em uma linha."""': '"""One house in one line."""',
    '"""Total e, se houver casas, quem pagou mais."""': '"""The total and, if there are houses, who paid the most."""',
    '"""Uma internet de brinquedo. As respostas têm a mesma forma das da biblioteca requests."""': '"""A toy internet. The answers have the same shape as those of the requests library."""',
    "# tudo o que o seu programa pediu, na ordem": "# everything your program requested, in order",
    '"""Ninguém respondeu: cabo solto, servidor caído ou tempo esgotado."""': '"""Nobody answered: loose cable, server down or time out."""',
    "# Planeje as funções antes: buscar uma página, juntar todas, resumir a cidade.": "# Plan the functions first: fetch one page, join them all, sum up the city.",
    '"""A cidade não pôde ser consultada."""': '"""The city could not be queried."""',
    "# Transforme cada viagem em dois eventos: uma saída e uma chegada.": "# Turn each trip into two events: a departure and an arrival.",
    "# no empate de horário, a chegada vem primeiro": "# in a time tie, the arrival comes first",
    '"""Lê a régua do rio."""': '"""Reads the river gauge."""',
    '"""Lê a régua do rio: cada linha boa vira uma Leitura, e cada linha ruim vira um problema."""': '"""Reads the river gauge: each good row becomes a Leitura, and each bad row becomes a problem."""',
    '"""O nível do rio, em centímetros, num dia."""': '"""The river level, in centimetres, on one day."""',
    '"""Devolve (leituras em ordem de dia, problemas). Dia repetido: vale a última linha."""': '"""Returns (readings in day order, problems). Repeated day: the last row counts."""',
    '"""Perguntas sobre as leituras do rio."""': '"""Questions about the river readings."""',
    '"""Perguntas sobre as leituras: que dias faltam e quando houve cheia."""': '"""Questions about the readings: which days are missing and when there were floods."""',
    '"""Dias sem leitura entre a primeira e a última."""': '"""Days without a reading between the first and the last."""',
    '"""Períodos de dias seguidos com nível na cota ou acima: lista de (início, fim, pico)."""': '"""Periods of consecutive days at or above the threshold: list of (start, end, peak)."""',
    '"""Cria leituras em dias seguidos a partir de 1º de março. None: dia sem leitura."""': '"""Creates readings on consecutive days from 1 March on. None: a day without a reading."""',
    '"""Previsão do nível de amanhã."""': '"""Forecast of tomorrow\'s level."""',
    '"""O seu modelo. Dica do rio: água que está subindo costuma continuar subindo."""': '"""Your model. A hint from the river: water that is rising tends to keep rising."""',
    '"""Previsão do nível de amanhã, medida contra a mais simples possível."""': '"""Forecast of tomorrow\'s level, measured against the simplest possible one."""',
    '"""Amanhã será igual a hoje."""': '"""Tomorrow will be the same as today."""',
    '"""Continua o movimento de ontem para hoje, com um freio."""': '"""Carries on the movement from yesterday to today, with a brake."""',
    '"""Erro absoluto médio, prevendo cada dia só com os dias anteriores a ele."""': '"""Mean absolute error, forecasting each day only with the days before it."""',
    '"""Relatório diário da régua do rio."""': '"""Daily report of the river gauge."""',
    '"""Previsão com os dois erros, ou None quando há poucas leituras."""': '"""Forecast with both errors, or None when there are few readings."""',
    '"""A pergunta extra: a maior subida de um dia para o outro."""': '"""The extra question: the largest rise from one day to the next."""',
    '"""Monta o relatório inteiro, pronto para virar JSON."""': '"""Builds the whole report, ready to become JSON."""',
    '"""Lê os arquivos, grava o relatório e avisa quem mora na foz."""': '"""Reads the files, writes the report and warns the people at the river mouth."""',
}
NOTA = re.compile(r'(?<=\n)( *)(""".*?""")|^()(""".*?""")|()(#[^\n]*)', re.S)  # documentação abre a linha; texto com três aspas no meio dela é dado


def bilingue(c):
    """Código com comentário vira {"pt":..., "en":...}; sem comentário para traduzir, continua um texto só."""
    if isinstance(c, dict):
        return c

    def troca(m):
        recuo, nota = [g for g in m.groups() if g is not None]
        if nota not in EN:
            raise SystemExit(f"Comentário sem tradução em ferramentas/avancado/comentarios.py: {nota}")
        return recuo + EN[nota]
    en = NOTA.sub(troca, c)
    return c if en == c else {"pt": c, "en": en}
