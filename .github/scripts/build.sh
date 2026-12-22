#!/usr/bin/env bash
# Monta _site/ para o GitHub Pages (domínio hero.gotech.education): landing na raiz, o app (front-end/)
# em /TJ-SP/ e os endereços antigos /front-end/... encaminhados. No repositório nada muda de lugar.
set -euo pipefail
rm -rf _site
mkdir -p _site/TJ-SP _site/front-end
cp -r front-end/. _site/TJ-SP/
cp .nojekyll _site/

# Áudios: os MP3 ficam num release do GitHub (não no git). Baixa cada um para o lugar que o audios.json indica.
# Se um MP3 já existe em front-end/assets/audios (máquina local), não baixa de novo.
AUDIOS_TAG="${AUDIOS_TAG:-audios-v1}"
REPO="${GITHUB_REPOSITORY:-luizotavioautomacao/TJ-SP}"
python3 - <<'PY' | while read -r arquivo asset; do
import json
for a in json.load(open('front-end/assets/audios/audios.json', encoding='utf-8')):
    print(a['arquivo'], a['asset'])
PY
  destino="_site/TJ-SP/$arquivo"
  [ -s "$destino" ] && continue
  mkdir -p "$(dirname "$destino")"
  curl -fsSL --retry 3 -o "$destino" "https://github.com/$REPO/releases/download/$AUDIOS_TAG/$asset"
done
# "front-end/" vira "TJ-SP/" na landing e nos metadados de compartilhamento
sed 's#front-end/#TJ-SP/#g' index.html > _site/index.html
sed -i 's#hero\.gotech\.education/front-end/#hero.gotech.education/TJ-SP/#g' _site/TJ-SP/index.html

cat > _site/front-end/index.html <<'HTML'
<!doctype html><meta charset="utf-8"><title>Estudos TJ-SP</title>
<script>location.replace('/TJ-SP/' + location.search + location.hash);</script>
<noscript><meta http-equiv="refresh" content="0; url=/TJ-SP/"></noscript>
<a href="/TJ-SP/">Ir para os estudos</a>
HTML

# demais endereços antigos (arquivos): o Pages serve 404.html, que troca "front-end" por "TJ-SP"
cat > _site/404.html <<'HTML'
<!doctype html><meta charset="utf-8"><title>Página não encontrada</title>
<script>
  const novo = location.pathname.replace('/front-end/', '/TJ-SP/');
  if (novo !== location.pathname) location.replace(novo + location.search + location.hash);
</script>
<p>Página não encontrada. <a href="/TJ-SP/">Ir para os estudos</a></p>
HTML

# diagrama de arquitetura (docs/architecture/architecture.html, gerado com a skill archify) em /architecture/
if [ -f docs/architecture/architecture.html ]; then
  mkdir -p _site/architecture
  cp docs/architecture/architecture.html _site/architecture/index.html
fi

# app da DPE-SP (submódulo) em /DPE-SP/
mkdir -p _site/DPE-SP
cp -r DPE-SP/index.html DPE-SP/assets DPE-SP/markdown _site/DPE-SP/
# a ampulheta é uma só (front-end/assets/ampulheta.js): no repositório o caminho é ../front-end/, no site publicado o app está em /TJ-SP/
sed -i 's#\.\./front-end/assets/#../TJ-SP/assets/#g' _site/DPE-SP/index.html
