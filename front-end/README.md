# Front-end — Simulados TJ-SP

Site estático: um único `index.html` (HTML + CSS + JS, sem build e sem dependências para instalar) que lê os arquivos de `markdown/` e monta os simulados, as provas oficiais, os flash cards e a leitura do edital.

Publicado em: **https://luizotavioautomacao.github.io/TJ-SP/**

## Rodar em localhost

A página carrega os `.md` com `fetch`, então **não funciona abrindo o arquivo direto** (`file://`): o navegador bloqueia a leitura. É preciso servir a pasta por HTTP.

A partir da raiz do repositório (`TJ-SP/`):

```bash
make -C tools servir            # gera markdown/index.json e sobe o servidor na porta 8000
make -C tools servir PORTA=8080 # outra porta
```

Abra **http://localhost:8000/front-end/** (ou só http://localhost:8000/: o `index.html` da raiz redireciona para `front-end/`, como no GitHub Pages). Para parar: `Ctrl+C`.

Sem `make`, é o mesmo que:

```bash
python3 .github/scripts/indice_markdown.py   # atualiza a lista de arquivos
python3 -m http.server 8000
```

Qualquer outro servidor estático também funciona (`npx serve .`, extensão *Live Server* do VS Code).

### Requisitos

- Python 3.
- Internet: o Markdown é renderizado pela biblioteca `marked`, carregada do CDN jsDelivr, e as fontes vêm do Google Fonts. Sem internet a página não renderiza o conteúdo.

## Como o conteúdo é organizado

Cada pasta de `markdown/` é uma seção da página inicial:

| Pasta | Seção | Abre como |
|---|---|---|
| `edital/` | Edital | documento (com sumário) |
| `provas/` | Provas anteriores (oficiais), da mais nova para a mais antiga | simulado (questões + gabarito) |
| `simulados/` | Simulados autorais | simulado |
| `flash-cards/` | Flash cards | documento |
| outra pasta qualquer | seção nova com o nome da pasta | automático |
| arquivos soltos na raiz de `markdown/` | **Outros** | automático |

"Automático": se o arquivo tem questões no formato dos simulados (`**Q1.**`, alternativas `- A) ...` e uma seção `# Gabarito`), abre como simulado; senão, como documento.

### `markdown/index.json`

O `index.json` **não é versionado** (está no `.gitignore`): é gerado no deploy e localmente.

O GitHub Pages não deixa o navegador listar o conteúdo de uma pasta, então o site lê a lista de arquivos de `markdown/index.json`. Ela é gerada por `.github/scripts/indice_markdown.py`, que guarda de cada `.md` a pasta, o título (primeira linha `# `) e o número de questões.

- O deploy (`.github/workflows/pages.yml`) gera a lista antes de publicar, então no site publicado ela está sempre em dia.
- Em localhost, `make -C tools servir` gera a lista ao subir. Se criar ou apagar um `.md` com o servidor rodando, rode `make -C tools indice` e recarregue a página.
- `make -C tools provas` e `make -C tools edital` também atualizam a lista.

### Adicionar conteúdo

1. Coloque o `.md` na pasta da seção (ou crie uma pasta nova para uma seção nova).
2. Rode `make -C tools indice`.

Uma pasta pode ter um **`secao.json`** com título, tipo e títulos e descrições dos arquivos da seção. O gerador copia essa configuração para o índice. Útil para pastas que ficam fora do git: a configuração vai junto com a pasta, e o site publicado simplesmente não mostra a seção.

Opcional: no `index.html`, a constante `EXTRA` permite dar a um arquivo um título curto, uma descrição ou um `id` fixo. Sem entrada em `EXTRA`, o título é o `# ` do arquivo, a descrição é o número de questões e o `id` é o caminho sem `.md` (ex.: `?doc=flash-cards/direito-penal`). O campo `ordem` (número) fixa a posição do arquivo na seção (1 = primeiro); sem ele, vale a ordem alfabética do índice. Título, ordem e tipo de cada seção ficam na constante `SECOES`.

Tabelas largas: no leitor de documentos, a tabela que não cabe na coluna de texto (760px) se estende até a largura da janela (máx. 1400px). Se ainda assim não couber, como no celular, fica numa caixa com rolagem, cabeçalho fixo e o aviso "↔ Tabela larga" (função `alargaTabelas`).

Imagens: caminhos relativos no Markdown são relativos à pasta do arquivo. As figuras das provas ficam em `provas/img/TJ-SP-<ano>/`.

Editar um `.md` existente não exige regerar nada: salve e recarregue a página.

## Rotas

| URL | O que abre |
|---|---|
| `/front-end/` | Página inicial com todas as seções |
| `/front-end/?s=<id>` | Simulado ou prova (ex.: `?s=tjsp2025`, `?s=simulado1`) |
| `/front-end/?doc=<id>` | Documento (ex.: `?doc=edital`, `?doc=flash-cards/direito-penal`) |

## Respostas salvas

As respostas ficam no `localStorage` do navegador, guardadas pelo `id` do simulado e separadas por origem. Por isso `localhost:8000` e o site publicado guardam respostas diferentes, e trocar a porta também começa do zero. Os `id`s antigos (`tjsp2025`, `simulado1`...) estão fixados em `EXTRA`, para os links e as respostas salvas continuarem valendo. O botão **Resetar** (clicar duas vezes para confirmar) apaga as respostas do simulado aberto.

## Publicação

O workflow `.github/workflows/pages.yml` publica no GitHub Pages a cada push na `main`: gera `markdown/index.json`, copia o `index.html` da raiz e a pasta `front-end/` (sem baixar o submódulo privado `recursos/`).
