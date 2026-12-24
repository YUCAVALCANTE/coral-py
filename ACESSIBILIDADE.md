# Acessibilidade do Coral.py

Este arquivo registra o que já foi conferido, o que foi corrigido e o que ainda falta. Ele **não é uma declaração de conformidade** com a WCAG: é o registro de uma auditoria automática e de conferências à mão, seguindo o mesmo padrão do Silk.web.

## Auditoria automática de 13/12/2026

**Como foi feita:** axe-core 4.14 no Chromium (Playwright), com as regras WCAG 2.0, 2.1 e 2.2 A/AA e as boas práticas do axe. Rodou em três tamanhos: computador (1280 × 900), celular emulado (iPhone 13) e tela estreita de 320 px. Além do axe, o teste confere a rolagem horizontal (reflow, WCAG 1.4.10) e os alvos de toque menores que 24 px (WCAG 2.5.8; links no meio do texto são exceção). O script está em `testes/acessibilidade.mjs` e roda no GitHub a cada envio e a cada pull request (job "acessibilidade").

**Telas auditadas:** mapa da trilha, lembrete diário, lição (nova ideia, exercício, ajuda da Coral depois de um erro, fim da fase), teste "Já sei um pouco de Python", mapa em inglês, privacidade, termos, créditos, números abertos e uma página de mundo (`mundos/variaveis/`). A boas-vindas com login aparece só quando o Supabase carrega; o teste a audita quando ela aparece.

### O que foi encontrado e corrigido

| Problema | Critério | Correção |
|---|---|---|
| Na tela de 320 px, os nomes das paradas da trilha passavam 7 px da borda e a página rolava para o lado | 1.4.10 | O nome da parada fica com no máximo 40% da largura da tela. |
| A marca "Coral.py" no topo e os links do rodapé (Termos, Créditos, Números abertos, Code Fauna, GitHub) tinham menos de 24 px de altura | 2.5.8 | Altura mínima de 24 px. |
| O seletor de idioma das páginas de texto (Português · English) tinha menos de 24 px | 2.5.8 | Altura mínima de 24 px. |
| As telas da lição, do fim da fase, do teste de nível e do desafio não tinham título de nível 1 | 1.3.1, 2.4.6 (boa prática) | Título de nível 1 só para leitores de tela, com o nome do jogo e da lição. |
| Nas páginas de mundo, os blocos de código com rolagem lateral não recebiam foco pelo teclado | 2.1.1 | Os blocos `<pre>` recebem foco (`tabindex="0"`) e mostram contorno; a mudança foi feita no gerador `ferramentas/gerar_paginas.py`. |

**Resultado depois das correções:** 0 problemas nas 13 telas, nos três tamanhos.

## Nível avançado, 24/12/2026

A trilha do rio entrou na mesma auditoria, nos três tamanhos: a entrada no mapa, a paisagem com os 15 lugares (em português e em inglês), a explicação de uma missão, a decisão com retorno de erro, o editor com entrada digitada, com dicas e solução abertas, com vários arquivos, e a chegada com e sem o selo.

| Problema | Critério | Correção |
|---|---|---|
| Os exemplos da explicação tinham todos o mesmo nome para o leitor de tela | boa prática | Cada exemplo e cada saída ganhou um número. |
| Na tela de 320 px, a paisagem passava 1 px da borda e um título comprido passava 5 px | 1.4.10 | A paisagem para na borda e palavras compridas quebram. |

**Resultado depois das correções:** 0 problemas nas 23 telas, nos três tamanhos.

A paisagem é um desenho decorativo. Cada lugar é um botão com nome, situação e, quando fechado, o mundo que o abre. No editor, Tab recua e Esc seguido de Tab sai; o teste `testes/rio.mjs` confere os dois. Com "reduzir movimento", a água fica parada.

### Conferido à mão

- **Teclado:** o jogo tem atalhos (1 a 4 nas opções, Enter para verificar, Ctrl+Enter no editor) e o editor explica como sair com Esc e Tab. Elementos focados mostram contorno.
- **Movimento:** as animações respeitam a preferência "reduzir movimento" do sistema.
- **Som:** o botão de som no topo liga e desliga os efeitos e fica salvo neste navegador.
- **Fonte:** a opção "Fonte: legível" troca a fonte pixelada por uma fonte comum, para quem tem dificuldade de leitura.

## O que ainda falta

1. **Leitor de tela de verdade:** testar com NVDA, VoiceOver e TalkBack, principalmente o editor de Python e os blocos de montar.
2. **Teste com pessoas**, incluindo quem usa só teclado, ampliação de tela ou leitor de tela.
3. **Celular real:** o teste usa emulação.
4. **Python de verdade:** os desafios e as missões precisam do Pyodide (CDN) e a auditoria automática roda sem rede externa. Nela, a etapa de código aparece com o aviso de que o Python não abriu; o retorno de uma prova é conferido só por `testes/rio.mjs`.

## Como rodar

```
python -m http.server 8000
npm i --no-save playwright axe-core
node testes/acessibilidade.mjs http://localhost:8000/
```
