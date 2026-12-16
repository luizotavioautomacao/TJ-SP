# Raciocínio Lógico — Equivalências e Negações — Tabela de revisão

> **Legenda (como ler as fórmulas):**
> - **1** e **2** são as duas afirmações (nos livros: **1 = p** e **2 = q**).  
 Exemplo: p = "chove", q = "a rua molha". (livros)  
 Exemplo: 1 = "chove", 2 = "a rua molha". (números são mais fáceis de entender)  
> - **&** é o conectivo **"e"** (nos livros: ∧).
> - **Ou** é o conectivo **"ou"** (nos livros: ∨).
> - **→** é **"se… então"**
> - **↔** é **"se e somente se"**
> - **Ou²** é **"ou… ou…"** (exclusivo; nos livros: ⊻)
> - **\~** é **"não"** (nega a afirmação).
>
> Teoria completa, exemplos e exercícios em `historias/raciocinio-logico.md`.

## Regras gerais

- **Negar é o mínimo para deixar de ser verdade.**   
Ex: "As 100 bolas são vermelhas" fica falsa se **uma só** não for vermelha. A negação de "todos" é "**pelo menos um não**".
- **Equivalente** = diz a **mesma coisa** com outras palavras (mesma tabela-verdade). 
- **Negação** = diz o **contrário** (tabela-verdade oposta).
- **Decore o "ou… ou…" (⊻) e o resto sai:** o **"ou"** (∨) é o **mesmo símbolo sem o traço** embaixo, e o **"e"** (&, nos livros ∧) é o **contrário** (o V de cabeça para baixo). Ou seja: ⊻ → tira o traço → ∨ → vira de cabeça para baixo → ∧.
- **"Vera Fischer" (V → F) é falso:** a condicional **só é falsa** quando a primeira é **V** e a segunda é **F**. Nos outros três casos é verdadeira.

---

## 1. Equivalências de afirmação (mesma coisa, outras palavras)

| Nº | Nome | Conectivo | Forma original | Equivalente | Macete |
|---|---|---|---|---|---|
| 1 | **conjunção** | **e** (&) | 1 & 2 | **2 & 1** | Comutativa: a ordem não importa |
| 2 | **disjunção** | **ou** (Ou) | 1 Ou 2 | **2 Ou 1** | Comutativa: a ordem não importa |
| 3 | **condicional** | **se… então** (→) | 1 → 2 | **\~2 → \~1** | **Inverte, Nega, Nega** (contrapositiva) |
| 4 | **condicional** | **se… então** (→) | 1 → 2 | **\~1 Ou 2** | **NeOuMa**: **Ne**ga a 1ª, troca por **Ou**, **Ma**ntém a 2ª |
| 5 | **bicondicional** | **se e somente se** (↔) | 1 ↔ 2 | **(1 → 2) & (2 → 1)** | Condicional de **ida e volta** |

> **Não são equivalentes a 1 → 2:** a **recíproca** (2 → 1) e a **inversa** (\~1 → \~2). É a pegadinha das alternativas erradas.

---

## 2. Equivalentes da negação (o contrário)

| Nº | Conectivo | Negação de… | É equivalente a… | Macete |
|---|---|---|---|---|
| 1 | **e** (&) | \~(1 & 2) | **\~1 Ou \~2** | **NeNe, troca o sinal**: nega as duas e troca **&** por **Ou** |
| 2 | **ou** (Ou) | \~(1 Ou 2) | **\~1 & \~2** | **NeNe, troca o sinal**: nega as duas e troca **Ou** por **&** |
| 3 | **se… então** (→) | \~(1 → 2) | **1 & \~2** | **MaNe**: **Ma**ntém a 1ª, **&**, **Ne**ga a 2ª |
| 4 | **ou… ou…** (Ou²) | \~(1 Ou² 2) | **1 ↔ 2** | **Ma↔Ma**: mantém as duas e põe "se e somente se" |
| 5 | **se e somente se** (↔) | \~(1 ↔ 2) | **1 Ou² 2** = **(1 & \~2) Ou (2 & \~1)** | Um acontece **sem** o outro (vice-versa do 4) |

> **Cuidado (MaNe):** "1 & \~2" **não** é equivalente a "se 1 então 2". Ela é a **negação** dele. A negação de uma condicional **nunca** é outra condicional.

### De onde vem a negação do bicondicional (linha 5)

| Passo | Expressão | Regra |
|---|---|---|
| 1 | \~(1 ↔ 2) | negar o bicondicional |
| 2 | \~[(1 → 2) & (2 → 1)] | o ↔ é "ida **e** volta" |
| 3 | \~(1 → 2) Ou \~(2 → 1) | **NeNe** no "&" |
| 4 | **(1 & \~2) Ou (2 & \~1)** | **MaNe** em cada condicional = **1 Ou² 2** |

---

## 3. Resumo para decorar

| Se a questão pede… | Faça… |
|---|---|
| Equivalente de **1 → 2** | **Inverte-Nega-Nega** (\~2 → \~1) ou **NeOuMa** (\~1 Ou 2) |
| Negação de **&** ou **Ou** | **NeNe**: nega tudo e troca o conectivo |
| Negação de **1 → 2** | **MaNe**: 1 & \~2 |
| Negação de **↔** | **ou… ou…** (Ou²) |
| Negação de **ou… ou…** | **↔** (se e somente se) |
