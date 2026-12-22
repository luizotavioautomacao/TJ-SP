#!/usr/bin/env python3
"""Pós-processa docs/architecture/architecture.html: no painel do diagrama, "Índice de nós" fica
acima dos cards e, em desktop, abre com o painel à direita. O archify não tem opção para isso.
Idempotente. Rode depois de cada `archify finalize`:
    python3 .github/scripts/architecture_rail.py [docs/architecture/architecture.html]
"""
import sys

ARQ = sys.argv[1] if len(sys.argv) > 1 else 'docs/architecture/architecture.html'
MARCA = 'data-arquitetura-ordem-painel'
CSS = f'''<style {MARCA}>
/* Índice de nós acima dos cards (Sem build, Fonte privada) */
html[data-reader-rail="bottom"] .reader-rail {{ grid-template-areas: "index" "cards"; }}
html:is([data-reader-rail="true"], [data-reader-rail="overlay"]) .rail-controls {{ order: -2; }}
html:is([data-reader-rail="true"], [data-reader-rail="overlay"]) .node-outline:not([hidden]) {{
  order: -1; margin-top: 0; margin-bottom: 0.25rem; border-top: 0; border-bottom: 1px solid var(--panel-border);
}}
/* Botão "Notas e índice" (aparece com o painel recolhido): respiração lenta só do halo (sem escalar o texto) */
@keyframes rail-respira {{
  0%, 100% {{ box-shadow: 0 0 0 0 color-mix(in srgb, var(--frontend-stroke) 45%, transparent), 0 0 4px 0 color-mix(in srgb, var(--frontend-stroke) 25%, transparent); }}
  50% {{ box-shadow: 0 0 0 9px color-mix(in srgb, var(--frontend-stroke) 0%, transparent), 0 0 16px 3px color-mix(in srgb, var(--frontend-stroke) 45%, transparent); }}
}}
#rail-reveal:not([hidden]) {{
  color: var(--text); background: var(--panel);
  border: 1.5px solid var(--frontend-stroke); border-radius: 999px; font-weight: 600;
  animation: rail-respira 4.5s ease-in-out infinite;
}}
#rail-reveal:hover, #rail-reveal:focus-visible {{ animation-play-state: paused; }}
@media (prefers-reduced-motion: reduce) {{ #rail-reveal:not([hidden]) {{ animation: none; }} }}
</style>
'''
# Desktop abre com o painel à direita; só vai para baixo se o leitor escolheu "bottom" (ou tela < 1280)
ANTES = "readPreference(RAIL_PLACEMENT_KEY) !== 'right'"
DEPOIS = "readPreference(RAIL_PLACEMENT_KEY) === 'bottom'"
s = open(ARQ, encoding='utf-8').read()
feito = []
import re
atual = re.search(r'<style ' + MARCA + r'>.*?</style>\n', s, re.S)
if not atual:
    assert s.count('</head>') == 1
    s = s.replace('</head>', CSS + '</head>', 1); feito.append('css')
elif atual.group(0) != CSS:
    s = s.replace(atual.group(0), CSS, 1); feito.append('css atualizado')
# Sem espaço confortável ao lado, o archify recolheria o painel (notas e índice ocultos): usar o painel embaixo
CONF_ANTES = "if (collapsedPreference === '1' || (collapsedPreference !== '0' && !comfortable)) mode = 'collapsed';"
CONF_DEPOIS = "if (collapsedPreference === '1') mode = 'collapsed'; else if (collapsedPreference !== '0' && !comfortable) mode = 'bottom';"
if CONF_ANTES in s:
    assert s.count(CONF_ANTES) == 1
    s = s.replace(CONF_ANTES, CONF_DEPOIS, 1); feito.append('sem espaço: painel embaixo')
assert CONF_DEPOIS in s
if ANTES in s:
    assert s.count(ANTES) == 1
    s = s.replace(ANTES, DEPOIS, 1); feito.append('painel à direita por padrão')
assert DEPOIS in s
open(ARQ, 'w', encoding='utf-8').write(s)
print('aplicado: ' + ', '.join(feito) if feito else 'já aplicado')
