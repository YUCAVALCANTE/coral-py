# Coral.py

Jogo grátis e open source para aprender Python do zero, em português e inglês. Uma lição por vez, no estilo 8-bit, com a cobra-coral como guia.

**Jogar:** https://yucavalcante.com/coral-py/

*English below.*

## O que tem

- 16 mundos e 48 lições: do `print` a pandas, gráficos e árvore de decisão, com dados reais (Comex Stat e ANAC).
- Exercícios de escolher, digitar, montar o código com blocos, completar lacunas e **mini desafios** com Python de verdade dentro das lições.
- **Desafios** no fim de cada mundo, com Python de verdade rodando no navegador (Pyodide).
- **Nível avançado, a trilha do rio**: 15 missões e 69 etapas com casos de trabalho (texto, erros, testes com pytest, arquivos, geradores, decoradores, classes, projeto em módulos, API, pandas e um projeto inteiro). O código é conferido por testes de comportamento, e cada engano comum tem uma explicação própria. As missões abrem conforme os mundos 7, 8, 9 e 11 terminam, e ficam todas abertas para quem concluiu o curso. É um extra: tem selo e contagem à parte e não muda o certificado.
- **Treinar**: revisão espaçada das perguntas que você já viu, no momento certo para não esquecer.
- **Teste de nivelamento** para quem já sabe um pouco e quer pular o começo.
- **Para não desistir**: meta do dia, proteção da sequência (ganha a cada 7 dias seguidos), lembrete diário na sua agenda, corações que não obrigam a recomeçar a lição, dicas em degraus antes da solução e erros do Python explicados em português.
- A primeira lição é livre, sem conta. Para continuar, entre com Google, Microsoft ou GitHub: é grátis, e o progresso fica salvo na nuvem.
- Funciona offline depois da primeira visita, tem fonte legível opcional e certificado de conclusão. Com a conta, o certificado sai com código de validação e QR code, que qualquer pessoa confere em [yucavalcante.com/code-fauna/validar/](https://yucavalcante.com/code-fauna/validar/).

## Como está organizado

```
index.html            a página do jogo
css/jogo.css          visual do jogo
js/cenarios.js        os cenários em pixel de cada mundo, desenhados por código
js/jogo.js            o motor (telas, exercícios, progresso, login)
js/python-worker.js   roda o Python dos desafios fora da página
js/rio/               a trilha do rio (nível avançado)
  cena.js               a paisagem da nascente ao mar, desenhada por código
  editor.js             o editor de código com vários arquivos
  rio.js                as telas das missões e o progresso delas
  oficina.js            roda o Python das missões fora da página
  provas.py             confere o programa do aluno (o mesmo arquivo roda no navegador e nos testes)
conteudo/             as lições, em JSON (é aqui que se escreve conteúdo)
  indice.json           ordem dos mundos
  mundos/NN-nome.json   um arquivo por mundo
  dados.json            dados dos gráficos
  avancado/             as 15 missões do nível avançado (geradas, não edite à mão)
  ids-publicados.txt    ids que já existem e não podem sumir
  avancado-ids.txt      o mesmo, para o nível avançado
ferramentas/          geradores
  avancado/             a fonte das missões avançadas, um arquivo Python por missão
  gerar_avancado.py     transforma a fonte em conteudo/avancado/
  gerar_paginas.py      texto para os buscadores e páginas por mundo
testes/               conferências automáticas (rodam em cada pull request)
supabase/esquema.sql  banco de dados: progresso, apagar conta, métricas anônimas
```

## Rodar localmente

Qualquer servidor estático serve:

```
python -m http.server 8000
```

e abra http://localhost:8000/. O login só funciona no endereço publicado; no `localhost`, todas as lições ficam abertas sem conta.

## Testes

```
pip install -r testes/requisitos.txt
python testes/verificar_conteudo.py     # estrutura, traduções, ids
python ferramentas/gerar_paginas.py     # texto para buscadores e páginas por mundo (mundos/)
python testes/verificar_respostas.py    # roda o código de cada exercício e confere a resposta
python ferramentas/gerar_avancado.py --conferir   # missões avançadas em dia com a fonte
python testes/avancado.py               # soluções passam, enganos típicos falham com o retorno certo

npm i --no-save playwright axe-core      # os testes no navegador, com o jogo servido na porta 8000
node testes/rio.mjs http://localhost:8000/
node testes/acessibilidade.mjs http://localhost:8000/
```

O `verificar_respostas.py` roda de verdade cada pergunta do tipo "o que aparece na tela?", cada lacuna e a solução de cada desafio, e compara com a resposta marcada como certa.

O `avancado.py` usa Python 3.12, a versão que roda no navegador (Pyodide 0.27.2). O `rio.mjs` joga as missões na tela, com o Python do navegador, e confere que o progresso de quem já jogava continua igual.

## Banco de dados (Supabase)

Rode `supabase/esquema.sql` no SQL Editor do projeto. Ele cria:

- `progresso`: uma linha por pessoa logada, que só ela lê e grava (RLS);
- `apagar_minha_conta()`: apaga a conta e o progresso de quem chamou (LGPD);
- `eventos`: métricas anônimas, só de escrita; os números saem agregados por `painel()` (página `numeros.html`) e `saude()` (verificação diária em `.github/workflows/saude.yml`).

A chave que aparece no código é a chave **publicável** do Supabase, feita para ficar no navegador. Quem protege os dados são as regras de RLS.

## Privacidade

Sem conta, nada sai do navegador. As métricas são anônimas, sem cookies, e respeitam Do Not Track e Global Privacy Control. Detalhes em [privacidade.html](privacidade.html).

## Contribuir

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Erros em lições, traduções e novos exercícios são muito bem-vindos.

## Licenças

- Código: [AGPL-3.0](LICENSE). Pode estudar, modificar e redistribuir, mas quem publicar uma cópia ou versão modificada, mesmo só hospedando num site, precisa manter o código aberto sob a mesma licença.
- Conteúdo (`conteudo/`) e arte original (`img/`): [CC BY-NC-SA 4.0](conteudo/LICENSE). Use em aulas e projetos sem fins lucrativos, citando a fonte. Uso comercial não é permitido.
- Nomes e logos da Code Fauna e do Coral.py: [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).
- Versões publicadas até 12/12/2026 seguem sob MIT e CC BY 4.0 ([decisão 0009](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0009-licencas-da-colecao.md)).
- Créditos de dados, fontes e bibliotecas: [creditos.html](creditos.html).

"Python" é marca registrada da Python Software Foundation; o Coral.py é um projeto independente.

---

## English

Free, open source game to learn Python from scratch, in Portuguese and English: 16 worlds, 48 lessons, real-Python challenges in the browser (Pyodide), an advanced level (15 missions based on real work, checked by behaviour tests), spaced-repetition practice, a placement test, optional sign-in with Google, Microsoft or GitHub, offline play and a completion certificate.

- Lessons live in `conteudo/` as JSON, with `{ "pt": ..., "en": ... }` texts.
- The advanced missions are written in `ferramentas/avancado/` and generated with `ferramentas/gerar_avancado.py`; `testes/avancado.py` runs every solution and typical mistake.
- `testes/verificar_respostas.py` runs every exercise’s code and checks the marked answer.
- Code is AGPL-3.0; content and art are CC BY-NC-SA 4.0 (no commercial use); names and logos follow the [trademark policy](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md). See [CONTRIBUTING.md](CONTRIBUTING.md) to help.
