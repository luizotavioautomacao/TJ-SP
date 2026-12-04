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


def main():
    base = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else PADRAO)
    itens, secoes = [], {}
    for nome in sorted(os.listdir(base)):
        cfg = os.path.join(base, nome, 'secao.json')
        if os.path.isfile(cfg):
            with open(cfg, encoding='utf-8') as f:
                secoes[nome] = json.load(f)
    for pasta, subpastas, arquivos in os.walk(base):
        subpastas[:] = sorted(d for d in subpastas if d not in IGNORAR and not d.startswith('.'))
        for nome in sorted(arquivos):
            if not nome.lower().endswith('.md') or nome.lower() == 'readme.md':
                continue
            caminho = os.path.join(pasta, nome)
            with open(caminho, encoding='utf-8') as f:
                texto = f.read()
            rel = os.path.relpath(caminho, base).replace(os.sep, '/')
            m = TITULO.search(texto)
            # histórias (## 📖 ...) antes do gabarito: o site pode mostrar cada uma como conjunto de questões
            corpo = re.split(r'^#\s.*Gabarito', texto, maxsplit=1, flags=re.M)[0]
            blocos = re.split(r'^##\s+(📖.*)$', corpo, flags=re.M)
            historias = [{'titulo': blocos[k].strip(), 'questoes': len(QUESTAO.findall(blocos[k + 1]))}
                         for k in range(1, len(blocos) - 1, 2)]
            itens.append({
                'arquivo': rel,
                'pasta': rel.split('/')[0] if '/' in rel else '',
                # o título vira o texto de um link no site: tira links e ênfase do Markdown
                'titulo': re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(1)).replace('**', '') if m else os.path.splitext(nome)[0],
                'questoes': len(QUESTAO.findall(texto)),
                **({'historias': historias} if historias else {}),
            })
    saida = os.path.join(base, 'index.json')
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump({'arquivos': itens, 'secoes': secoes}, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{os.path.relpath(saida, RAIZ)}: {len(itens)} arquivos'
          + (f", seções configuradas por secao.json: {', '.join(secoes)}" if secoes else ''))


if __name__ == '__main__':
    main()
