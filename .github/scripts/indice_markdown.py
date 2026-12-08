#!/usr/bin/env python3
"""Gera front-end/markdown/index.json: a lista dos .md que o site mostra.

O GitHub Pages (e qualquer servidor estático) não deixa o navegador listar pastas,
então o front-end lê esta lista. Cada subpasta de markdown/ vira uma seção do site;
os arquivos soltos na raiz de markdown/ entram na seção "Outros".

Uma pasta pode ter um `secao.json` opcional com a configuração da própria seção, que é
copiada para o índice. Assim, uma pasta fora do git (no .gitignore) leva a sua configuração
junto e o index.html não precisa citá-la:
    {"titulo": "...", "tipo": "doc" | "simulado" | "auto", "ordem": "desc",
     "arquivos": {"nome.md": {"titulo": "...", "desc": "...", "id": "..."}}}

Saída: {"arquivos": [...], "secoes": {"pasta": {...secao.json}}}

Fica em .github/scripts/ porque o deploy (pages.yml) roda este script, e a pasta tools/
não vai para o repositório.

Uso: python3 .github/scripts/indice_markdown.py [pasta_markdown]
"""
import json
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PADRAO = os.path.join(RAIZ, 'front-end', 'markdown')
QUESTAO = re.compile(r'^\*\*[A-Z]+-?\d+\.\*\*', re.M)
TITULO = re.compile(r'^#\s+(.+?)\s*$', re.M)
IGNORAR = {'img'}  # pastas de figuras
# Seções que moram no submódulo privado `recursos/`: só entram no índice quando ele está baixado (no deploy, não está)
EXTERNAS = {'material': 'recursos/markdown/material/tjsp-esquematizada-especificas',
            'mapas': 'recursos/markdown/mapas'}

# Histórias reutilizáveis: uma linha "<!-- historia: R -->" em qualquer .md (prova, simulado, aula) inclui
# estudar/historia-r.md (texto + linhas do gabarito). O leitor (front-end/index.html) faz a mesma composição.
INC = re.compile(r'^[ \t]*<!--\s*historia:\s*([IVXLCDM]+)\s*-->[ \t]*$', re.M)
GAB = re.compile(r'^#\s.*Gabarito.*$', re.M)


def partes_historia(s):
    m = GAB.search(s)
    corpo, gab = (s[:m.start()], s[m.end():]) if m else (s, '')
    i = corpo.find('\n## 📖')
    corpo = corpo[i + 1:] if i >= 0 else corpo
    corpo = re.sub(r'(\s*\n---\s*)+$', '', corpo.rstrip()).rstrip()
    f = re.search(r'^##\s+Fontes', gab, re.M)
    gab = (gab[:f.start()] if f else gab).strip()
    return corpo, corpo.split('\n', 1)[0].replace('## 📖', '').strip(), gab


def compor(texto, base):
    rs = INC.findall(texto)
    if not rs:
        return texto
    hs = {}
    for r in rs:
        pasta = os.path.join(base, 'estudar')
        nome = next((n for n in os.listdir(pasta) if re.fullmatch(rf'(\d+-)?historia-{r.lower()}\.md', n)), f'historia-{r.lower()}.md')
        p = os.path.join(pasta, nome)
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                hs[r] = partes_historia(f.read())
        else:
            print(f'aviso: história {r} não encontrada ({os.path.relpath(p, RAIZ)})')
            hs[r] = (f'> ⚠️ História {r} não encontrada.', f'História {r}', '')
    texto = INC.sub(lambda m: hs[m.group(1)][0], texto)
    ins = '\n\n'.join(f'## {hs[r][1]}\n\n{hs[r][2]}' for r in dict.fromkeys(rs) if hs[r][2])
    m = GAB.search(texto)
    if not m:
        return texto.rstrip() + '\n\n# ✅ Gabarito comentado\n\n' + ins + '\n'
    return texto[:m.end()] + '\n\n' + ins + '\n\n' + texto[m.end():].lstrip('\n')


def main():
    base = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else PADRAO)
    itens, secoes = [], {}
    for nome in sorted(os.listdir(base)):
        cfg = os.path.join(base, nome, 'secao.json')
        if os.path.isfile(cfg):
            with open(cfg, encoding='utf-8') as f:
                secoes[nome] = json.load(f)
    achados = []  # (caminho no disco, caminho no índice, endereço para o leitor se estiver fora de markdown/)
    for pasta, subpastas, arquivos in os.walk(base):
        subpastas[:] = sorted(d for d in subpastas if d not in IGNORAR and not d.startswith('.'))
        for nome in sorted(arquivos):
            caminho = os.path.join(pasta, nome)
            achados.append((caminho, os.path.relpath(caminho, base).replace(os.sep, '/'), None))
    for secao, origem in EXTERNAS.items() if base == PADRAO else []:
        pasta = os.path.join(RAIZ, origem)
        if not os.path.isdir(pasta):
            continue
        cfg = os.path.join(pasta, 'secao.json')
        if os.path.isfile(cfg):
            with open(cfg, encoding='utf-8') as f:
                secoes[secao] = json.load(f)
        for dentro, subpastas, arquivos in os.walk(pasta):  # uma pasta por matéria
            subpastas[:] = sorted(d for d in subpastas if d not in IGNORAR)
            for n in sorted(arquivos):
                r = os.path.relpath(os.path.join(dentro, n), pasta).replace(os.sep, '/')
                achados.append((os.path.join(dentro, n), f'{secao}/{r}', f'../{origem}/{r}'))
    for caminho, rel, endereco in achados:
        nome = os.path.basename(caminho)
        if not nome.lower().endswith('.md') or nome.lower() == 'readme.md':
            continue
        with open(caminho, encoding='utf-8') as f:
            texto = f.read()
        m = TITULO.search(texto)
        inclui = list(dict.fromkeys(INC.findall(texto)))
        # <!-- tags: A, B --> da própria história (não das incluídas): etiquetas do cartão
        tags = [t.strip() for m2 in re.findall(r'<!--\s*tags:\s*(.+?)\s*-->', texto) for t in m2.split(',') if t.strip()]
        texto = compor(texto, base)
        itens.append({
            'arquivo': rel,
            **({'file': endereco} if endereco else {}),
            'pasta': rel.split('/')[0] if '/' in rel else '',
            # o título vira o texto de um link no site: tira links e ênfase do Markdown
            'titulo': re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(1)).replace('**', '') if m else os.path.splitext(nome)[0],
            'questoes': len(QUESTAO.findall(texto)),
            **({'inclui': inclui} if inclui else {}),
            **({'tags': list(dict.fromkeys(tags))} if tags else {}),
        })
    # em quais arquivos cada história está incluída (o site mostra "no Simulado 3" no Comece aqui)
    for it in itens:
        m = re.match(r'estudar/(?:\d+-)?historia-([ivxlcdm]+)\.md$', it['arquivo'])
        if m:
            usos = [o['titulo'].split(' — ')[0] for o in itens if m.group(1).upper() in o.get('inclui', [])]
            if usos:
                it['usada_em'] = usos
    saida = os.path.join(base, 'index.json')
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump({'arquivos': itens, 'secoes': secoes}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{os.path.relpath(saida, RAIZ)}: {len(itens)} arquivos'
          + (f", seções configuradas por secao.json: {', '.join(secoes)}" if secoes else ''))


if __name__ == '__main__':
    main()
