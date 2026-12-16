# Uso (de dentro de front-end/):  make up
# ou, da raiz do projeto:         make -C front-end up
#
# Serve a raiz do projeto, como o deploy do GitHub Pages:
#   http://localhost:8000/             landing (index.html da raiz)
#   http://localhost:8000/front-end/   app de estudos

ROOT   := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
PYTHON ?= python3
PORTA  ?= 8000
# Comando que abre a URL no navegador (xdg-open no Linux, open no macOS). ABRIR= (vazio) não abre.
ABRIR  ?= $(shell command -v xdg-open || command -v open)

.DEFAULT_GOAL := help
INDICE := $(ROOT)/front-end/markdown/index.json

.PHONY: help up indice

help:
	@echo "make up [PORTA=8000]   sobe o site e abre a landing (index.html da raiz) em http://localhost:8000/ (Ctrl+C para parar; ABRIR= não abre o navegador)"
	@echo "make indice            regenera markdown/index.json (rode depois de criar ou apagar um .md)"

# index.json é versionado e não lista as pastas locais fora do git (ex.: historias/);
# por isso o 'up' só o gera se não existir, e 'make indice' regenera de propósito.
indice:
	$(PYTHON) $(ROOT)/.github/scripts/indice_markdown.py $(ROOT)/front-end/markdown

$(INDICE):
	$(MAKE) indice

up: $(INDICE)
	@echo ""
	@echo "Landing:  http://localhost:$(PORTA)/"
	@echo "App:      http://localhost:$(PORTA)/front-end/   (Ctrl+C para parar)"
	@echo ""
	@[ -z "$(ABRIR)" ] || ( sleep 1; $(ABRIR) http://localhost:$(PORTA)/ >/dev/null 2>&1 ) &
	cd $(ROOT) && $(PYTHON) .github/scripts/serve.py $(PORTA) --bind 127.0.0.1   # com Range (áudio com tempo e avanço/retorno)
