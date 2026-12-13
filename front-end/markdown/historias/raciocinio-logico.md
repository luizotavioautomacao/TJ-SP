# Raciocínio Lógico — proposições, negações e equivalências (com Matemática)

> Material de fixação para o Bloco III (Raciocínio Lógico, 7 questões). Tem três partes: **teoria com macetes**, **histórias** e **exercícios com gabarito comentado**. Todos os exemplos usam conteúdos de **Matemática do edital** (porcentagem, MMC/MDC, médias, juros simples, equações, geometria).
>
> **Notação:** **~p** = "não p" (nas suas anotações, "−1" e "−2"). **∧** = "e". **∨** = "ou". **→** = "se… então". **↔** = "se e somente se". **⊻** = "ou… ou…" (exclusivo). **≡** = "é equivalente a".

---

## Parte 1 — Teoria e macetes

### 1. O que é uma proposição

**Proposição** é uma frase **declarativa** que pode ser julgada como **verdadeira (V)** ou **falsa (F)**, e só uma das duas coisas. Ela não pode ser as duas ao mesmo tempo (**princípio da não contradição**), nem uma terceira coisa (**princípio do terceiro excluído**).

> **Cuidado com o nome:** em lógica, o termo é **pro**posição (uma afirmação). **Pre**posição é a classe gramatical do Português (*a, de, em, por, com...*). A Vunesp não confunde os dois, e o candidato também não deve.

| Frase | É proposição? | Valor lógico |
|---|---|---|
| "12 é múltiplo de 4." | sim | **V** (12 = 4 × 3) |
| "20% de 50 é 15." | sim | **F** (20% de 50 = 10) |
| "A média aritmética de 6 e 8 é 7." | sim | **V** ((6 + 8) ÷ 2 = 7) |
| "√16 = 5." | sim | **F** (√16 = 4) |
| "Quanto é 15% de 200?" | **não**: é pergunta | — |
| "Calcule o MMC de 4 e 6." | **não**: é ordem | — |
| "Que conta difícil!" | **não**: é exclamação | — |
| "x + 3 = 10." | **não**: é **sentença aberta**, cujo valor depende de x | — |
| "Esta frase é falsa." | **não**: é **paradoxo**; se for V, é F, e se for F, é V | — |

**Simples x composta.** "12 é múltiplo de 4" é **simples**. "12 é múltiplo de 4 **e** 20% de 50 é 15" é **composta**: duas proposições ligadas por um **conectivo**.

**Quando a composta é V ou F (tabela-verdade resumida):**

| Conectivo | Só é **V** quando... | Só é **F** quando... | Macete |
|---|---|---|---|
| **p ∧ q** (e) | as duas são V | basta uma ser F | "**e** exige tudo" |
| **p ∨ q** (ou) | basta uma ser V | as duas são F | "**ou** se contenta com uma" |
| **p → q** (se… então) | em todos os outros casos | **p é V e q é F** | "**V**era **F**ischer é **F**alsa": V → F = F |
| **p ⊻ q** (ou… ou…) | os valores são **diferentes** | os valores são **iguais** | "um ou outro, nunca os dois" |
| **p ↔ q** (se e somente se) | os valores são **iguais** | os valores são **diferentes** | "os dois juntos ou nenhum" |

> **Pegadinha:** a condicional com antecedente falso é **verdadeira**. "Se 2 + 2 = 5, então o MMC de 3 e 4 é 12" é **V**, porque a promessa só é quebrada quando a primeira parte acontece e a segunda não.

---

### 2. "Para ser falsa, basta o mínimo" (quantificadores)

Uma afirmação com **"todo"** é muito exigente: para derrubá-la, basta **um único contraexemplo**. Por isso, a negação de "todo" é **"algum… não"**, e não "nenhum".

- *"Todo número primo é ímpar."* É **F**: basta o **2**, que é primo e par.
  - **Negação:** *"Algum número primo não é ímpar"* (= existe pelo menos um primo par). É **V**.
- *"Nenhum múltiplo de 6 é ímpar."* É **V**.
  - Para ser F, bastaria **um** múltiplo de 6 ímpar. **Negação:** *"Algum múltiplo de 6 é ímpar."* É **F**.

| Proposição | Negação | Como pensar |
|---|---|---|
| **Todo** A é B | **Algum** A **não** é B | basta um A que não seja B |
| **Nenhum** A é B | **Algum** A é B | basta um A que seja B |
| **Algum** A é B | **Nenhum** A é B | a única forma de "algum" ser falso é não existir nenhum |
| **Algum** A **não** é B | **Todo** A é B | idem, do outro lado |

> **Erro clássico:** negar "Todo A é B" com "Nenhum A é B". As duas podem ser **falsas ao mesmo tempo**. Em "todo aluno acertou" e "nenhum aluno acertou", basta metade da turma acertar para as duas serem falsas. Negação de verdade tem valor **sempre oposto**.
>
> Sinônimos que a Vunesp usa: "algum" = "pelo menos um" = "existe" = "há". "Todo" = "qualquer que seja" = "cada".

---

### 3. Equivalências (dizem a mesma coisa com outras palavras)

#### 3.1 Inverte-Nega-Nega (contrapositiva)

> **p → q ≡ ~q → ~p**
> **Inverte** a ordem de p e q, **nega** as duas e **mantém** o "se… então".

*"Se um número é múltiplo de 6, então ele é múltiplo de 3."*
≡ *"Se um número **não** é múltiplo de 3, então ele **não** é múltiplo de 6."*

#### 3.2 NeOuMa (Nega, Ou, Mantém)

> **p → q ≡ ~p ∨ q**
> **Nega** a primeira, troca por **ou** e **mantém** a segunda.

*"Se um número é múltiplo de 6, então ele é múltiplo de 3."*
≡ *"Um número **não** é múltiplo de 6 **ou** é múltiplo de 3."*

#### 3.3 O que **não** é equivalente (as alternativas erradas da prova)

| Forma | Nome | Equivale a p → q? |
|---|---|---|
| q → p | recíproca | **não** ("se é múltiplo de 3, é múltiplo de 6" é falso: o 9 é contraexemplo) |
| ~p → ~q | inversa | **não** ("se não é múltiplo de 6, não é múltiplo de 3" é falso: o 9 de novo) |
| ~q → ~p | contrapositiva | **sim** (Inverte-Nega-Nega) |
| ~p ∨ q | — | **sim** (NeOuMa) |

---

### 4. Negações (dizem o contrário)

#### 4.1 NeNe- para "ou" e para "e" (leis de De Morgan)

> **Nega**, **Nega** e **inverte o conectivo** (o "−" do macete).
> **~(p ∨ q) ≡ ~p ∧ ~q** · **~(p ∧ q) ≡ ~p ∨ ~q**

- *"O MMC de 4 e 6 é 12 **ou** o MDC de 4 e 6 é 2."*
  - Negação: *"O MMC de 4 e 6 **não** é 12 **e** o MDC de 4 e 6 **não** é 2."*
- *"30% de 90 é 27 **e** a média de 7 e 9 é 8."*
  - Negação: *"30% de 90 **não** é 27 **ou** a média de 7 e 9 **não** é 8."*

#### 4.2 MaNe para "se… então"

> **~(p → q) ≡ p ∧ ~q**
> **Ma**ntém a primeira, troca por **e** e **Ne**ga a segunda.

Nas suas anotações: "Se 1 então 2 → 1 e −2". Atenção: **1 ∧ ~2 não é igual** a "se 1 então 2", **é a negação** dela. A negação de uma condicional **nunca** é outra condicional.

*"Se o desconto é de 20%, então o preço de R$ 50 cai para R$ 40."*
→ Negação: *"O desconto é de 20% **e** o preço de R$ 50 **não** cai para R$ 40."*

#### 4.3 "Ou… ou…" x "se e somente se": um é a negação do outro

> **~(p ↔ q) ≡ p ⊻ q** e **~(p ⊻ q) ≡ p ↔ q** (vice-versa)
> Forma expandida: **~(p ↔ q) ≡ (p ∧ ~q) ∨ (q ∧ ~p)**

**Como se chega à forma expandida, passo a passo:**

| Passo | Expressão | Regra usada |
|---|---|---|
| 1 | p ↔ q ≡ **(p → q) ∧ (q → p)** | o bicondicional é a condicional "de ida **e** de volta" |
| 2 | ~(p ↔ q) ≡ **~[(p → q) ∧ (q → p)]** | negar os dois lados |
| 3 | ≡ **~(p → q) ∨ ~(q → p)** | **NeNe-** no "e" do meio: nega cada parte e troca **e** por **ou** |
| 4 | ≡ **(p ∧ ~q) ∨ (q ∧ ~p)** | **MaNe** em cada condicional |
| 5 | = "p acontece sem q, **ou** q acontece sem p" = **ou p ou q** | é a definição do "ou… ou…": exatamente **um** dos dois |

**Conferência pela tabela-verdade:**

| p | q | p ↔ q | p ⊻ q | (p ∧ ~q) ∨ (q ∧ ~p) |
|---|---|---|---|---|
| V | V | **V** | F | F |
| V | F | F | **V** | **V** |
| F | V | F | **V** | **V** |
| F | F | **V** | F | F |

As duas últimas colunas são **idênticas** (equivalentes) e são sempre o **oposto** de p ↔ q (negação).

*"Um triângulo é retângulo **se e somente se** tem um ângulo de 90°."*
→ Negação: *"**Ou** o triângulo é retângulo, **ou** tem um ângulo de 90°."*
≡ *"O triângulo é retângulo e não tem ângulo de 90°, **ou** tem ângulo de 90° e não é retângulo."*

### Resumo dos macetes

| Situação | Regra | Macete |
|---|---|---|
| Equivalente de p → q | ~q → ~p | **Inverte-Nega-Nega** |
| Equivalente de p → q | ~p ∨ q | **NeOuMa** |
| Negação de p ∨ q | ~p ∧ ~q | **NeNe-** (troca ou por e) |
| Negação de p ∧ q | ~p ∨ ~q | **NeNe-** (troca e por ou) |
| Negação de p → q | p ∧ ~q | **MaNe** |
| Negação de p ↔ q | p ⊻ q = (p ∧ ~q) ∨ (q ∧ ~p) | ida e volta → NeNe- → MaNe |
| Negação de p ⊻ q | p ↔ q | vice-versa |
| Negação de "todo A é B" | algum A não é B | basta um contraexemplo |
| Negação de "nenhum A é B" | algum A é B | basta um exemplo |

---

## Parte 2 — Histórias

## História 1 — O cartaz da papelaria do fórum (condicional, MaNe, Inverte-Nega-Nega e NeOuMa)

Na entrada do fórum de Vila Esperança, a papelaria pendurou um cartaz:

> **"Se a sua compra passar de R$ 100, então você ganha 10% de desconto."**

Na segunda-feira, Luiz Otávio comprou R$ 120 em canetas e pastas e pagou os R$ 120 cheios. Voltou ao cartório indignado.

— O cartaz mentiu! — disse ele.

Lais, que estudava lógica naquela semana, conferiu.

— Mentiu mesmo. A condicional só é falsa num caso: quando **a primeira parte acontece e a segunda não**. Sua compra passou de R$ 100 **e** você **não** ganhou o desconto. É exatamente a negação pelo **MaNe**: *mantém* a primeira, troca por *e*, *nega* a segunda.

— E se eu tivesse comprado só R$ 80 e ganhasse desconto mesmo assim?

— Aí o cartaz não teria mentido. Ele não diz nada sobre compras de até R$ 100. Antecedente falso deixa a condicional **verdadeira**, ganhando desconto ou não.

No dia seguinte, o dono da papelaria corrigiu o caixa e, para se redimir, escreveu o desconto de outros dois jeitos no quadro:

> *"Se você não ganhou 10% de desconto, então a sua compra não passou de R$ 100."* (**Inverte-Nega-Nega**)
> *"A sua compra não passou de R$ 100 ou você ganha 10% de desconto."* (**NeOuMa**)

Luiz Otávio fez as contas da compra refeita: 10% de R$ 120 são R$ 12, e ele pagou **R$ 108**.

Um estagiário, tentando ajudar, escreveu embaixo: *"Se você ganhou desconto, então a sua compra passou de R$ 100."* Lais apagou.

— Essa é a **recíproca**. Não é equivalente. O dono pode dar desconto em outras situações, para um cliente antigo, por exemplo, sem desmentir o cartaz.

> **Fixe**
> - p → q só é **F** em **V → F**. Antecedente falso → condicional **V**.
> - **Negação** (MaNe): p ∧ ~q. "Passou de R$ 100 **e** não ganhou o desconto."
> - **Equivalentes:** ~q → ~p (Inverte-Nega-Nega) e ~p ∨ q (NeOuMa).
> - **Recíproca** (q → p) e **inversa** (~p → ~q) **não** são equivalentes.
> - 10% de 120 = 12 → paga 108 (fator **0,9**).

### ✍️ Português Vunesp — oração condicional e conjunções

**Período:** *"Se a sua compra passar de R$ 100, então você ganha 10% de desconto."*

- **"Se a sua compra passar de R$ 100"** é **oração subordinada adverbial condicional**. *Se* é **conjunção subordinativa condicional**, e o verbo fica no **futuro do subjuntivo** (*passar*).
- **"(então) você ganha 10% de desconto"** é a **oração principal**. *Então* reforça a consequência e pode ser omitido sem mudar o sentido.
- **Conjunções condicionais equivalentes** na reescrita: *caso* (com presente do subjuntivo: *"Caso a compra **passe** de R$ 100..."*), *desde que*, *contanto que*.
  - Não confunda com o *se* **integrante** (*"Não sei **se** ganhei desconto"*: oração substantiva) nem com o *se* pronome (*"Vende-**se** caneta"*).
- **Regência:** *passar **de*** (exceder um valor): *passar **de** R$ 100*.

---

## História 2 — A fila de senhas e o grupo de estudos (sequências e diagramas lógicos)

No balcão do Juizado, as senhas de atendimento preferencial seguiam um padrão estranho: **3, 7, 11, 15, 19...** Uma senhora quis saber qual seria a **50ª senha** do dia.

Lais percebeu o padrão: começa em 3 e soma 4 a cada vez.

— É uma progressão aritmética. A senha da posição *n* é 3 + (n − 1) × 4. Na 50ª: 3 + 49 × 4 = 3 + 196 = **199**.

O painel acima do balcão piscava em cores, sempre na mesma ordem: **azul, verde, amarelo, vermelho, azul, verde...** Luiz Otávio desafiou Lais:

— Que cor aparece na 50ª piscada?

— O ciclo tem **4 cores**. Divido 50 por 4: dá 12, com **resto 2**. Resto 2 corresponde à **2ª cor** do ciclo: **verde**. Se o resto fosse 0, seria a última cor, o vermelho.

À noite, no grupo de estudos, Luiz Otávio propôs um problema de diagramas:

> *"Todos os escreventes do grupo estudaram porcentagem. Alguns dos que estudaram porcentagem também estudaram geometria. Lais é escrevente do grupo."*

— O que se pode concluir com certeza?

— Que Lais estudou porcentagem — respondeu Lais. — O círculo dos escreventes está **dentro** do círculo da porcentagem. Mas **não** dá para concluir que eu estudei geometria. "Alguns" que estudaram porcentagem estudaram geometria, e eu posso estar fora dessa parte.

Luiz Otávio tentou um último argumento:

> *"Todo múltiplo de 4 é par. O número 18 é par. Logo, 18 é múltiplo de 4."*

— **Inválido** — disse Lais. — Estar dentro do círculo dos pares não coloca o 18 dentro do círculo dos múltiplos de 4, que é menor. Isso é **afirmar o consequente**. Tanto que 18 ÷ 4 = 4,5.

> **Fixe**
> - **Sequência aritmética:** termo da posição n = primeiro + (n − 1) × razão. 3, 7, 11... → 50º termo = **199**.
> - **Sequência cíclica (cores, figuras, dias):** divida a posição pelo tamanho do ciclo e use o **resto**. Resto 0 = último elemento do ciclo.
> - **Diagramas:** "todo A é B" põe A **dentro** de B. "Algum A é B" = intersecção não vazia. Conclua só o que é **obrigatório** em todos os desenhos possíveis.
> - **Argumento inválido clássico:** p → q, q, logo p (afirmar o consequente). Válidos: p → q, p, logo q (*modus ponens*); p → q, ~q, logo ~p (*modus tollens*).

### ✍️ Português Vunesp — "mas" (adversativa) e valor semântico das conjunções

**Período:** *"Lais estudou porcentagem, mas não dá para concluir que ela estudou geometria."*

- **Mas** é conjunção **coordenativa adversativa**: liga duas orações com ideia de **oposição** ou **quebra de expectativa**. Sinônimos na reescrita: *porém, contudo, todavia, no entanto, entretanto*.
  - Com *porém, contudo* e *todavia*, a conjunção pode se deslocar, ficando entre vírgulas: *"Não dá, **porém**, para concluir..."*. *Mas* sempre fica no início da oração.
- **"que ela estudou geometria"** é **oração subordinada substantiva objetiva direta**: completa o verbo *concluir* (concluir **o quê?**). *Que* é **conjunção integrante**.
- **Valores semânticos que a Vunesp cobra nas conjunções:**

| Valor | Conjunções | Exemplo lógico |
|---|---|---|
| adição | e, nem, não só… mas também | p ∧ q |
| alternância | ou, ou… ou, ora… ora | p ∨ q, p ⊻ q |
| condição | se, caso, desde que | p → q |
| conclusão | logo, portanto, por isso | "Logo, 18 é múltiplo de 4" |
| adversidade | mas, porém, contudo | quebra de expectativa |

---

## Parte 3 — Exercícios aplicados à Matemática

> Tente resolver antes de olhar o **gabarito**, no fim do arquivo.

**E1. (Proposição)** Quais das frases abaixo são proposições?
- (a) "O MDC de 12 e 18 é 6."
- (b) "Qual é a área de um quadrado de lado 5 cm?"
- (c) "2x − 4 = 0."
- (d) "Todo número par é divisível por 4."
- (e) "Resolva o sistema x + y = 10 e x − y = 2."
- (f) "A média ponderada de 6 (peso 1) e 9 (peso 2) é 8."

**E2. (Valor lógico)** Dê o valor lógico (V ou F) das proposições do E1 que forem proposições.

**E3. (Basta o mínimo)** A proposição *"Todo número primo é ímpar"* é V ou F? Justifique com o **menor contraexemplo** possível e escreva a negação.

**E4. (Negação de "todo")** Negue: *"Todo múltiplo de 10 é múltiplo de 5."* Qual é o valor lógico da proposição e da negação?

**E5. (Negação de "nenhum")** Negue: *"Nenhum número elevado ao quadrado dá resultado negativo"* (considere os números reais).

**E6. (Estilo Vunesp)** A negação de *"Todos os candidatos acertaram a questão de porcentagem"* é:
- (A) Nenhum candidato acertou a questão de porcentagem.
- (B) Todos os candidatos erraram a questão de porcentagem.
- (C) Pelo menos um candidato não acertou a questão de porcentagem.
- (D) Alguns candidatos acertaram a questão de porcentagem.
- (E) Nenhum candidato errou a questão de porcentagem.

**E7. (Inverte-Nega-Nega)** Escreva a contrapositiva de: *"Se x = 3, então x² = 9."*

**E8. (NeOuMa e pegadinha da recíproca)** É equivalente a *"Se o desconto foi de 25%, então o preço de R$ 100 passou a R$ 75"*:
- (A) Se o preço passou a R$ 75, então o desconto foi de 25%.
- (B) Se o desconto não foi de 25%, então o preço não passou a R$ 75.
- (C) O desconto não foi de 25% ou o preço de R$ 100 passou a R$ 75.
- (D) O desconto foi de 25% e o preço não passou a R$ 75.
- (E) O desconto foi de 25% ou o preço passou a R$ 75.

**E9. (NeNe- no "ou")** Negue e dê o valor lógico da original e da negação: *"O MMC de 4 e 6 é 12 ou o MDC de 4 e 6 é 2."*

**E10. (NeNe- no "e")** Negue: *"A média aritmética de 7 e 9 é 8 e 30% de 90 é 27."*

**E11. (MaNe)** Negue: *"Se um capital de R$ 1.000 for aplicado a juros simples de 2% ao mês, então em 5 meses renderá R$ 100 de juros."* A proposição original é V ou F?

**E12. (Condicional com antecedente falso)** Qual é o valor lógico de *"Se 2 + 2 = 5, então o MMC de 3 e 4 é 12"*? E de *"Se o MMC de 3 e 4 é 12, então 2 + 2 = 5"*?

**E13. (Negação do bicondicional)** Negue de duas formas: *"Um triângulo é retângulo se e somente se tem um ângulo de 90°."*

**E14. (Negação do "ou… ou")** Negue: *"Ou o aumento foi de 10%, ou o preço de R$ 50 passou a R$ 55."* A original é V ou F, supondo que o aumento foi de 10% e o preço passou a R$ 55?

**E15. (Valor lógico de compostas)** Sabendo que p: *"15% de 200 é 30"* e q: *"a área de um retângulo 3 × 4 é 14"*, dê o valor de:
- (a) p ∧ q
- (b) p ∨ q
- (c) p → q
- (d) q → p
- (e) p ↔ q
- (f) p ⊻ q

**E16. (Argumento)** Avalie: *"Se um número é múltiplo de 9, então a soma dos seus algarismos é múltiplo de 9. A soma dos algarismos de 252 é 9. Logo, 252 é múltiplo de 9."* O argumento é válido? A conclusão é verdadeira?

---

## Gabarito comentado

**E1.** São proposições: **(a), (d), (f)**.
- (b) é pergunta, e (e) é ordem.
- (c) é **sentença aberta**: só vira V ou F quando se dá valor a x.

**E2.**
- (a) **V**: os divisores comuns de 12 e 18 são 1, 2, 3 e 6, e o maior é 6.
- (d) **F**: basta o 2 (ou o 6), que é par e não é divisível por 4.
- (f) **V**: (6 × 1 + 9 × 2) ÷ (1 + 2) = 24 ÷ 3 = 8.

**E3.** **F**. O menor contraexemplo é o **2**, primo e par. Negação: *"Algum número primo não é ímpar"* (é **V**).

**E4.** Negação: *"Algum múltiplo de 10 não é múltiplo de 5."* A original é **V** (10k = 5 × 2k), então a negação é **F**.

**E5.** Negação: *"Algum número elevado ao quadrado dá resultado negativo."* A original é **V** nos reais, e a negação é **F**. A negação de "nenhum" é "algum", e não "todo".

**E6.** **C**. A negação de "todos acertaram" exige só **um** que não acertou.
- (A) e (B) são **contrárias**: podem ser falsas junto com a original.
- (D) é compatível com a original.
- (E) diz o mesmo que a original.

**E7.** *"Se x² ≠ 9, então x ≠ 3."* Inverte, nega, nega. Atenção: *"Se x ≠ 3, então x² ≠ 9"* (a **inversa**) é falsa, porque x = −3 dá x² = 9.

**E8.** **C** (NeOuMa).
- (A) é a recíproca.
- (B) é a inversa.
- (D) é a **negação** (MaNe).
- (E) não tem relação de equivalência.
- Conta: 25% de 100 = 25 → 100 − 25 = **75**, então a proposição é V.

**E9.** Negação (NeNe-): *"O MMC de 4 e 6 **não** é 12 **e** o MDC de 4 e 6 **não** é 2."* MMC(4, 6) = 12 e MDC(4, 6) = 2: a original é **V** (as duas partes são V), e a negação é **F**.

**E10.** *"A média de 7 e 9 **não** é 8 **ou** 30% de 90 **não** é 27."* A original é V ((7 + 9) ÷ 2 = 8; 0,3 × 90 = 27), então a negação é F.

**E11.** Negação (MaNe): *"Um capital de R$ 1.000 é aplicado a juros simples de 2% ao mês **e** em 5 meses **não** rende R$ 100 de juros."* A original é **V**: J = C × i × t = 1.000 × 0,02 × 5 = **100**.

**E12.**
- A primeira é **V**: o antecedente (2 + 2 = 5) é F, e a condicional com antecedente falso é sempre V.
- A segunda é **F**: o antecedente é V (MMC(3, 4) = 12) e o consequente é F. É o caso V → F.

**E13.**
- Forma 1: *"**Ou** o triângulo é retângulo, **ou** tem um ângulo de 90°."*
- Forma 2: *"O triângulo é retângulo e não tem ângulo de 90°, **ou** tem um ângulo de 90° e não é retângulo."*
- Passos: ida e volta → NeNe- → MaNe.

**E14.** Negação: *"O aumento foi de 10% **se e somente se** o preço de R$ 50 passou a R$ 55."* Se as duas partes são V (10% de 50 = 5 → 55), o "ou… ou" é **F**, porque exige valores **diferentes**. A negação (↔) é **V**.

**E15.** p = **V** (0,15 × 200 = 30). q = **F** (3 × 4 = **12**).
- (a) p ∧ q = **F**
- (b) p ∨ q = **V**
- (c) p → q = **F** (V → F)
- (d) q → p = **V** (antecedente F)
- (e) p ↔ q = **F** (valores diferentes)
- (f) p ⊻ q = **V** (valores diferentes)

**E16.** **Inválido**. É "afirmar o consequente": p → q, q, logo p. A regra dada só garante a ida. A **conclusão** é verdadeira (252 = 9 × 28), mas por outro motivo, já que a soma dos algarismos múltipla de 9 é critério de divisibilidade nos dois sentidos. **Validade é da forma do argumento, não do valor da conclusão**, e a Vunesp explora essa diferença.
