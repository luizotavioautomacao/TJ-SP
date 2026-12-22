#!/usr/bin/env python3
"""Pós-processa docs/architecture.html: no painel do diagrama, "Índice de nós" fica
acima dos cards e, em desktop, abre com o painel à direita. O archify não tem opção para isso.
Idempotente. Rode depois de cada `archify finalize`:
    python3 .github/scripts/architecture_rail.py [docs/architecture.html]
"""
import sys

ARQ = sys.argv[1] if len(sys.argv) > 1 else 'docs/architecture.html'
MARCA = 'data-arquitetura-ordem-painel'
CSS = f'''<style {MARCA}>
/* Índice de nós acima dos cards (Sem build, Fonte privada) */
html[data-reader-rail="bottom"] .reader-rail {{ grid-template-areas: "index" "cards"; }}
html:is([data-reader-rail="true"], [data-reader-rail="overlay"]) .rail-controls {{ order: -2; }}
html:is([data-reader-rail="true"], [data-reader-rail="overlay"]) .node-outline:not([hidden]) {{
  order: -1; margin-top: 0; margin-bottom: 0.25rem; border-top: 0; border-bottom: 1px solid var(--panel-border);
}}
</style>
'''
# Desktop abre com o painel à direita; só vai para baixo se o leitor escolheu "bottom" (ou tela < 1280)
ANTES = "readPreference(RAIL_PLACEMENT_KEY) !== 'right'"
DEPOIS = "readPreference(RAIL_PLACEMENT_KEY) === 'bottom'"
s = open(ARQ, encoding='utf-8').read()
feito = []
if MARCA not in s:
    assert s.count('</head>') == 1
    s = s.replace('</head>', CSS + '</head>', 1); feito.append('css')
if ANTES in s:
    assert s.count(ANTES) == 1
    s = s.replace(ANTES, DEPOIS, 1); feito.append('painel à direita por padrão')
assert DEPOIS in s
open(ARQ, 'w', encoding='utf-8').write(s)
print('aplicado: ' + ', '.join(feito) if feito else 'já aplicado')
