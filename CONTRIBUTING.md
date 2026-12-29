# Como contribuir

Obrigado por querer ajudar! *English summary at the end.*

## Achou um erro numa lição?

Abra uma [issue](https://github.com/YUCAVALCANTE/coral-py/issues) dizendo o mundo, a lição, a pergunta e o que está errado.

## Mudar ou criar conteúdo

Todo o conteúdo fica em `conteudo/mundos/`, um JSON por mundo. Cada texto tem as duas línguas:

```json
{ "pt": "Olá", "en": "Hello" }
```

Tipos de exercício (`tipo`):

| tipo | o que a pessoa faz | campos |
|---|---|---|
| `escolha` | escolhe uma opção | `opcoes`, `certa` (índice) |
| `digitar` | digita a resposta | `resposta` |
| `montar` | monta o código com blocos | `blocos` (na ordem certa), `extras` |
| `lacuna` | completa os `___` do código | `codigo` com `___`, `lacunas`, `extras`, `saida` |
| `python` | mini desafio: escreve e roda Python de verdade dentro da lição | `inicial`, `solucao`, `saida` (a saída que a solução imprime) |

Uma lacuna que depende de algo criado antes (um DataFrame, uma série) pode ter `preparo`: código que só o teste roda antes dela, para que ela também seja conferida.

Regras importantes:

1. **Nunca troque nem apague o `id` de um exercício ou lição que já foi publicado.** É ele que guarda o progresso e a revisão das pessoas. Para mudar muito uma pergunta, crie uma nova com outro id. O teste `verificar_conteudo.py` impede que um id da lista `ids-publicados.txt` suma.
2. Escreva em português simples, frases curtas, e sempre com a versão em inglês.
3. Se a pergunta mostra código, a resposta precisa ser exatamente o que o Python imprime. O teste `verificar_respostas.py` confere rodando.

Antes de abrir o pull request:

```
pip install -r testes/requisitos.txt
python testes/verificar_conteudo.py
python testes/verificar_respostas.py
```

Se você criou exercícios novos, registre os ids com `python testes/verificar_conteudo.py --atualizar`.

Depois de mudar o conteúdo, rode `python ferramentas/gerar_paginas.py`: ele atualiza o texto que o Google lê no `index.html` e as páginas de cada mundo em `mundos/`. O CI confere se você esqueceu.

### Nível avançado (a trilha do rio)

As 15 missões são escritas em `ferramentas/avancado/`, um arquivo Python por missão, e geradas em `conteudo/avancado/`. Não edite o JSON à mão. Cada etapa de código leva o enunciado, o código inicial, as provas, três dicas em degraus e a solução. Escreva também outras soluções certas (`outras`) e enganos típicos (`erros`), com um pedaço do retorno que cada um deve receber: o teste roda todos.

```
python ferramentas/gerar_avancado.py
python testes/avancado.py a05          # só uma missão; sem nada, confere todas (Python 3.12)
```

O nível avançado não conta para o certificado nem muda a ordem das lições. Os ids ficam em `conteudo/avancado-ids.txt` e também não podem sumir (`python testes/avancado.py --atualizar` registra os novos).

Se o número de lições mudar, atualize o mínimo do certificado em `supabase/certificado.sql` e rode o arquivo de novo no Supabase. Sem isso, quem terminar a trilha não consegue emitir o certificado com código (o teste de conteúdo avisa).

## Mudar o código

O jogo é HTML, CSS e JavaScript puros, sem etapa de build. Rode `python -m http.server 8000` e abra http://localhost:8000/. Teste no celular (ou com a tela estreita) e só com o teclado.

## Licença das contribuições

Ao contribuir, você concorda que o código entra sob a licença AGPL-3.0 e o conteúdo e a arte sob CC BY-NC-SA 4.0, como o resto do projeto.

---

**English.** Lessons are JSON files in `conteudo/mundos/`, with `{ "pt", "en" }` texts. Never change or remove a published exercise `id` (it stores people’s progress). Run both scripts in `testes/` before opening a pull request. Code contributions are AGPL-3.0; content and art contributions are CC BY-NC-SA 4.0.
