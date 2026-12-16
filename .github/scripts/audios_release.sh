#!/usr/bin/env bash
# Publica (ou atualiza) os MP3 de front-end/assets/audios como assets de um release do GitHub.
# Uso (da raiz do projeto):  bash .github/scripts/audios_release.sh [TAG=audios-v1] [--dry]
# Os assets do release não têm pastas: cada MP3 sobe com o nome "asset" do audios.json (ex.: historias-direito-penal.mp3).
# Release novo (v2) = outra TAG; o monta_site.sh baixa a TAG definida em AUDIOS_TAG (padrão audios-v1).
set -euo pipefail
TAG="${1:-audios-v1}"; DRY="${2:-}"
cd "$(git rev-parse --show-toplevel)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
python3 - "$TMP" <<'PY'
import json, os, sys
tmp = sys.argv[1]
for a in json.load(open('front-end/assets/audios/audios.json', encoding='utf-8')):
    os.symlink(os.path.abspath('front-end/' + a['arquivo']), os.path.join(tmp, a['asset']))
PY
ls "$TMP" | sed 's/^/  /'; echo "$(ls "$TMP" | wc -l) arquivos, $(du -shL "$TMP" | cut -f1)"
[ "$DRY" = "--dry" ] && { echo "(simulação: nada foi publicado)"; exit 0; }
if gh release view "$TAG" >/dev/null 2>&1; then
  gh release upload "$TAG" "$TMP"/* --clobber
else
  gh release create "$TAG" "$TMP"/* --title "Áudios de estudo ($TAG)" --notes "MP3 do site (voz Francisca, edge-tts). Servidos pelo GitHub Pages no deploy."
fi
