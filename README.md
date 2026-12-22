# Coral.py

Jogo grátis e open source para aprender Python do zero, em português e inglês. Uma lição por vez, no estilo 8-bit, com a cobra-coral como guia.

**Jogar:** https://yucavalcante.com/coral-py/

*English below.*

## O que tem

- 16 mundos e 48 lições: do `print` a pandas, gráficos e árvore de decisão, com dados reais (Comex Stat e ANAC).
- Exercícios de escolher, digitar, montar o código com blocos, completar lacunas e **mini desafios** com Python de verdade dentro das lições.
- **Desafios** no fim de cada mundo, com Python de verdade rodando no navegador (Pyodide).
- **Treinar**: revisão espaçada das perguntas que você já viu, no momento certo para não esquecer.
- **Teste de nivelamento** para quem já sabe um pouco e quer pular o começo.
- **Para não desistir**: meta do dia, proteção da sequência (ganha a cada 7 dias seguidos), lembrete diário na sua agenda, corações que não obrigam a recomeçar a lição, dicas em degraus antes da solução e erros do Python explicados em português.
- Jogue sem conta, ou entre com Google, Microsoft ou GitHub para guardar o progresso na nuvem.
- Funciona offline depois da primeira visita, tem fonte legível opcional e certificado de conclusão. Com a conta, o certificado sai com código de validação e QR code, que qualquer pessoa confere em [yucavalcante.com/code-fauna/validar/](https://yucavalcante.com/code-fauna/validar/).

## Como está organizado

```
index.html            a página do jogo
css/jogo.css          visual do jogo
js/cenarios.js        os cenários em pixel de cada mundo, desenhados por código
js/jogo.js            o motor (telas, exercícios, progresso, login)
js/python-worker.js   roda o Python dos desafios fora da página
conteudo/             as lições, em JSON (é aqui que se escreve conteúdo)
  indice.json           ordem dos mundos
  mundos/NN-nome.json   um arquivo por mundo
  dados.json            dados dos gráficos
  ids-publicados.txt    ids que já existem e não podem sumir
testes/               conferências automáticas (rodam em cada push)
supabase/esquema.sql  banco de dados: progresso, apagar conta, métricas anônimas
```

## Rodar localmente

Qualquer servidor estático serve:

```
python -m http.server 8000
```

e abra http://localhost:8000/. O login só funciona no endereço publicado; jogar sem conta funciona em qualquer lugar.

## Testes

```
pip install -r testes/requisitos.txt
python testes/verificar_conteudo.py     # estrutura, traduções, ids
python ferramentas/gerar_paginas.py     # texto para buscadores e páginas por mundo (mundos/)
python testes/verificar_respostas.py    # roda o código de cada exercício e confere a resposta
```

O `verificar_respostas.py` roda de verdade cada pergunta do tipo "o que aparece na tela?", cada lacuna e a solução de cada desafio, e compara com a resposta marcada como certa.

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

Free, open source game to learn Python from scratch, in Portuguese and English: 16 worlds, 48 lessons, real-Python challenges in the browser (Pyodide), spaced-repetition practice, a placement test, optional sign-in with Google, Microsoft or GitHub, offline play and a completion certificate.

- Lessons live in `conteudo/` as JSON, with `{ "pt": ..., "en": ... }` texts.
- `testes/verificar_respostas.py` runs every exercise’s code and checks the marked answer.
- Code is AGPL-3.0; content and art are CC BY-NC-SA 4.0 (no commercial use); names and logos follow the [trademark policy](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md). See [CONTRIBUTING.md](CONTRIBUTING.md) to help.
