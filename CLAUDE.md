# TJ-SP — contexto para agentes de AI

Site e material de estudo para o concurso de **Escrevente Técnico Judiciário do TJ-SP** (banca Vunesp). Prova em **14/03/2027** (70 questões objetivas + redação). Meta: ~80% de acertos. Idioma de tudo (conteúdo, commits, respostas): **português do Brasil**.

## O que é cada parte

| Caminho | O que é |
|---|---|
| `front-end/index.html` | Site estático **sem build**: um único HTML+CSS+JS que lê os `.md` de `front-end/markdown/` por `fetch` e monta simulados, provas, flash cards e histórias (correção automática, respostas no `localStorage`) |
| `front-end/markdown/<pasta>/` | **Cada pasta é uma seção do site.** `secao.json` na pasta dá título, tipo e ordem. Veja `front-end/README.md` |
| `front-end/assets/` | `questao.js`, `memoria.js`, `ampulheta.js`, áudios e `gotech/` (visual da landing) |
| `index.html` (raiz) | **Landing** de hero.gotech.education. Os CTAs levam a `front-end/` |
| `docs/architecture/architecture.html` | Diagrama de arquitetura (skill `archify`). O deploy o publica em `/architecture/` (`build.sh`). Para regerar, use a skill e depois rode `python3 .github/scripts/architecture_rail.py` (põe o "Índice de nós" acima dos cards); os `*.json` ao lado são os recibos da geração |
| `recursos/planos/` | **Privado** (não fica neste repositório público): cronogramas, regra 80/20 (`regra-pareto.md`), `temas-alta-probabilidade.md` e `temas-complementares.md` (estudado em aula, sem sinal de que cai sempre; só vai para os outros dois com evidência de frequência). Os da DPE-SP ficam em `recursos/planos/dpe-sp/`. Não recrie `planos/` na raiz nem copie esse conteúdo para o site |
| `.github/` | `workflows/pages.yml` (deploy) e `scripts/` (`indice_markdown.py`, `build.sh`, `audios_*`, `serve.py`) |
| `.claude/skills/` | Skills do projeto: links simbólicos para `recursos/.claude/skills/` |
| `.promptlog/` | Registro de qualidade de prompts (skill `/prompt-qa`); fora do git |

### Submódulos (`.gitmodules`)

- **`recursos/`** — repositório **privado** `recursos-TJ-SP`: edital, provas, apostilas, Revisões Farol, estudo de benchmark (*benchmarking*) das aulas da plataforma de cursos (`benchmark/`), cronogramas. É a **fonte** do conteúdo. Sem ele (ou no CI) o site continua funcionando.
- **`DPE-SP/`** — outro site (concurso da DPE-SP), público. Publicação: `make deploy`.
- **`agent-build-gte/`** — projeto à parte (agente de engenharia de software), com `vendor/` de referências. Não faz parte do site.

Baixar: `make recursos` · atualizar: `make atualizar` · ver: `make status`.

## Seções do site (`front-end/markdown/`)

`estudar/` (histórias numeradas em romanos, "Comece aqui") · `fixacao/` (quadro de cada história) · `aprofundamento/` · `direito/` (lei seca com `<a id>` por artigo) · `flash-cards/` (tabelas de revisão) · `exercicios/` (questões por matéria) · `simulados/` · `redacao/` (módulo: proposta + redação resolvida, importado nos simulados por `<!-- redacao: tema -->`) · `provas/` (oficiais, geradas dos PDFs) · `edital/` · `mapas/` · `memoria/` · `revisao/` · `historias/`.

## Comandos

```bash
python3 .github/scripts/indice_markdown.py     # regenera front-end/markdown/index.json (rode após criar/apagar/renomear .md)
python3 .github/scripts/serve.py 8000         # servidor local (com Range, para os áudios) → http://localhost:8000/front-end/ (pode já estar rodando; reinicie após mudar o serve.py). Também serve `/architecture` → `docs/architecture/architecture.html`, como no deploy
node recursos/.claude/skills/questao-tjsp/scripts/proxima.js                      # próximo número romano de história
node recursos/.claude/skills/simulado-tjsp/scripts/validar.js <arquivo.md>         # valida questões e gabarito
```

`make -C tools …` aparece nos READMEs, mas **`tools/` está no `.gitignore` e pode não existir** no clone: use os comandos acima. `index.json` está sendo versionado: inclua-o no commit quando mudar.

## Formato das questões (o parser do site, `parse()` em `front-end/index.html`, é a referência)

```
**XII-1.** {Matéria} enunciado            ← id: letras-número (LP-3, DP-12, XII-5); {Matéria} só nas histórias
> 📚 dica   > 🔎 **CPC, artigo 218:** onde ler   > 💡 regra de lei que a conta exige
- [ ] A) …   (5 alternativas A–E)
# ✅ Gabarito comentado
| XII-1 | **C** | por quê, com o artigo |
```

Regras: questões **originais** (não copiar provas nem apostilas); gabarito distribuído entre A–E; fatos conferidos no flash card ou na lei seca (**fonte de verdade jurídica: lei seca de `recursos/…/material/`**); pessoas e lugares fictícios (Fórum de Vila Esperança). Histórias: `estudar/<nº>-historia-<romano>.md` + `fixacao/historia-<romano>.md` + entrada em `fixacao/secao.json`; use as skills `/questao-tjsp` e `/simulado-tjsp`. Uma história entra em qualquer `.md` com `<!-- historia: XII -->`. Numere os períodos da história como `(1) … (2) …` e cite na questão "período (N)": o site copia o período para dentro da questão.

## Prioridade de estudo (marcas nos flash cards)

🔴 = alta probabilidade (`recursos/planos/temas-alta-probabilidade.md`) · ⭐ = núcleo 80/20 (`recursos/planos/regra-pareto.md`). Artigo em **negrito** em tabela = núcleo. Nas questões das histórias (`estudar/`) a marca vem depois de `{Matéria}`: `**XII-5.** {Direito Processual Civil} ⭐🔥 enunciado` (⭐ núcleo 80/20, 🔥 alta probabilidade; o site mostra ao lado da matéria). Só marque se o tema está nos dois planos; o que está só em `recursos/planos/temas-complementares.md` fica sem marca.

## Deploy

`git push` na `main` dispara `pages.yml`: faz checkout **sem** `recursos/`, baixa só `DPE-SP/`, roda `indice_markdown.py` + `build.sh` e publica `index.html` e `front-end/` no GitHub Pages (hero.gotech.education). Nada que dependa de `recursos/` aparece no site publicado.

## Regras de trabalho

- **Não faça commit nem push sem pedido.** Nunca `git push --force`. Não mexa em arquivos que não são do pedido: o usuário edita em paralelo (há mudanças pendentes em `DPE-SP`, `agent-build-gte`).
- **Ampulheta única:** `front-end/assets/ampulheta.js` é a única cópia; `DPE-SP/index.html` o carrega por `../front-end/assets/` e o `build.sh` troca o caminho para `../TJ-SP/assets/` no site publicado. Não recrie `DPE-SP/assets/ampulheta.js`. A barra da prova (Resetar, Conferir, diálogo) ainda existe em cada `index.html`.
- **`index.html` da raiz (landing) é editado à mão pelo usuário.** Altere sempre o arquivo atual, confira o hash (`cmp`) antes de gravar e nunca o regere por scripts.
- **Raciocínio Lógico:** nos flash cards use **1 e 2** no lugar de p e q, **&** para "e" e **Ou** para "ou" (**Ou²** para "ou… ou…"), com legenda citando a notação dos livros.
- Em `front-end/index.html`, mexa só nas linhas necessárias (há catálogos como `SECOES`, `EXTRA` e `LEIS`); confira o resultado com o parser antes de dar por pronto.
- Conteúdo jurídico: se o pedido divergir do flash card ou da lei seca, avise antes de gravar. Não invente prazos, percentuais nem listas.
- **Registro de prompts:** pedidos feitos com `/prompt-qa` geram `.promptlog/runs/AAAA-MM-DD/HHMMSS-<slug>.md` e uma linha em `.promptlog/index.jsonl`.
- Dados pessoais: não grave CPF, e-mail nem nomes de alunos em arquivos versionados (os PDFs da plataforma trazem a licença do aluno no rodapé).

Mais detalhes: `README.md` (visão geral e planos), `front-end/README.md` (site), `recursos/README.md` (fontes) e `recursos/docs/` (arquitetura, backlog de histórias).
