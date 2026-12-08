# memoria — Jogos da Memória

Cada `.md` desta pasta é um jogo. O jogo é montado pelo módulo `front-end/assets/memoria.js` (lógica e CSS próprios, carregado só nas páginas que têm um jogo) a partir de uma tabela de Markdown.

## Criar um jogo novo
1. Crie `memoria/<nome>.md` com um título, uma frase de contexto e a linha:
   ```
   <!-- memoria: flash-cards/direito-penal.md | Resumo de frações de aumento | Fração, Onde -->
   ```
   - 1º campo: arquivo (dentro de `markdown/`) onde está a tabela — fonte única, o jogo acompanha as correções do flash card. Vazio = usa a tabela da própria página.
   - 2º campo: parte do título (`## …`) da seção; o jogo usa a **primeira tabela** depois dele. Coluna 1 = carta A, coluna 2 = carta B.
   - 3º campo (opcional): rótulos das duas cartas.
2. (Opcional) Uma ou mais questões por par (um bloco `###` repetindo a carta para cada uma; o ideal é uma por uso do número), no fim do mesmo `.md`, entre `<!-- memoria-questoes -->` e `<!-- /memoria-questoes -->` (esse trecho não aparece na página; cada jogo sorteia 3 pares e, 3 s depois de fechá-los, as questões aparecem uma por vez no alto do jogo com o layout comum das questões, `front-end/assets/questao.js`):
   ```
   ### 8 / 40 horas            ← texto exato da carta A (coluna 1 da tabela, sem negrito)
   Enunciado da questão…
   - A) …
   - B) …   (até E)
   > ✅ **C** — comentário com o artigo.
   ```
   Confira que todo par tem questão: `Memoria.questoesDoMarkdown(md)` deve ter as mesmas chaves que `Memoria.paresDaTabela(...)`.
3. Acrescente título, desc, ordem e tags em `secao.json` e rode `python3 .github/scripts/indice_markdown.py`.

## Módulo
`Memoria.montar(el, pares, { id, titulos, questoes })`, `Memoria.paresDaTabela(markdown, titulo)` e `Memoria.questoesDoMarkdown(markdown)`; pode ser usado em qualquer página do site.
