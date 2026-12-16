# Makefile da raiz: gerencia o submódulo `recursos/` (repositório recursos-TJ-SP).
# As conversões (PDF -> Markdown) ficam em tools/Makefile: make -C tools help

SUBMODULO := recursos

.PHONY: help recursos atualizar status deploy deploy-dpe-sp

help:
	@echo "Submódulo $(SUBMODULO)/ (github.com/luizotavioautomacao/recursos-TJ-SP)"
	@echo ""
	@echo "  make recursos    baixa o submódulo (primeiro clone ou depois de um git pull)"
	@echo "  make atualizar   atualiza o submódulo para o último commit da branch main do remoto"
	@echo "  make status      mostra o commit do submódulo e se há mudanças locais nele"
	@echo ""
	@echo "  make deploy      publica o DPE-SP/ em produção (opcional: MSG=\"mensagem do commit\")"
	@echo ""
	@echo "Conversões: make -C tools help"

## Baixa o submódulo no commit registrado neste repositório
recursos:
	git submodule sync -- $(SUBMODULO)
	git submodule update --init --recursive -- $(SUBMODULO)

## Atualiza para o último commit do remoto (depois, faça commit do novo ponteiro: git add recursos)
atualizar:
	git submodule sync -- $(SUBMODULO)
	git submodule update --init --remote --merge -- $(SUBMODULO)
	@git diff --quiet -- $(SUBMODULO) \
		&& echo "recursos/ já estava atualizado." \
		|| echo "recursos/ avançou. Para registrar no projeto: git add recursos && git commit -m 'chore: atualiza recursos'"

status:
	@git submodule status -- $(SUBMODULO)
	@git -C $(SUBMODULO) status --short --branch

## Publica o DPE-SP em produção: commit e push no DPE-SP/, depois registra o novo commit no TJ-SP e faz push
## (o push do TJ-SP dispara o workflow). Arquivos novos precisam de `git add` antes, para nada entrar sem querer.
MSG := atualiza DPE-SP
deploy deploy-dpe-sp:
	@novos=$$(git -C DPE-SP ls-files --others --exclude-standard); \
	[ -z "$$novos" ] || { echo "Arquivos novos no DPE-SP/ (faça git add ou apague antes):"; echo "$$novos"; exit 1; }
	git -C DPE-SP add -u
	git -C DPE-SP diff --cached --quiet || git -C DPE-SP commit -m "$(MSG)"
	git -C DPE-SP push origin HEAD:main
	git add DPE-SP
	git diff --cached --quiet -- DPE-SP || git commit -m "$(MSG)" -- DPE-SP
	git push origin main
	@echo "Enviado. Acompanhe: gh run watch  |  https://hero.gotech.education/DPE-SP/"
