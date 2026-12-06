# fixacao — quadro de revisão de cada história

Um arquivo por história de `estudar/`: `historia-<romano>.md`, com `# Fixação — História R — título`, uma frase com links para a história e para o aprofundamento, e o quadro:

```
## 🧠 Fixe

> - **Regra:** … (um item por linha, negrito no que deve ser lembrado)
```

- **Fonte única:** a história não copia o quadro. No `## 🧠 Fixe` dela fica só `<!-- fixacao: historia-r -->`, e o site embute ali o bloco `> - …` deste arquivo, com o link "🧠 Abrir na seção Fixação →". Corrigir aqui corrige a história e todo simulado que a inclui.
- Título, descrição, ordem e **tags** ficam em `secao.json` (tags da história + "História R").
