# Histórias de fixação — Informática, Matemática e Raciocínio Lógico

> Narrativas curtas para fixar o que o Simulado 4 começou: funções do Excel, razão e proporção e negação de proposições. Cada história termina com um **Fixe** e um bloco de **Português Vunesp**.
> Personagens, lugares e valores são fictícios (Fórum de Vila Esperança).

---

## História 1 — A planilha dos prazos (Excel: contar, somar com condição e travar referência)

Otávia ensinou Lais a fechar o mês numa planilha:

| | A | B | C |
|---|---|---|---|
| **1** | Vara | Processos | Situação |
| **2** | 1ª | 120 | ok |
| **3** | 2ª | 80 | atraso |
| **4** | 3ª | 100 | ok |
| **5** | 4ª | | |

— Quero o total e a média — pediu Lais.

`=SOMA(B2:B4)` deu **300**. `=MÉDIA(B2:B5)` deu **100**, porque a célula vazia ficou fora da conta.

— E o maior número? `=MÁXIMO(B2:B5)` dá **120**; `=MÍNIMO(B2:B5)`, **80**. `=MAIOR(B2:B5;2)` traz o **segundo** maior: **100**.

— Quantas varas têm número lançado? `=CONT.NÚM(B2:B5)` responde **3**. `=CONT.VALORES(A2:A5)` conta tudo o que não está vazio: **4**. `=CONTAR.VAZIO(B2:B5)`: **1**.

Depois ela quis somar só os processos das varas em dia: `=SOMASE(C2:C4;"ok";B2:B4)` deu **220**. E marcar quem passou de 90: em D2, `=SE(B2>90;"cheia";"normal")`.

Por fim, Lais colocou a meta, 100, em F1 e arrastou `=B2/$F$1` para baixo.

— O **cifrão trava** — explicou Otávia. — Sem ele, F1 viraria F2, F3, F4, e as contas dariam erro.

> **Fixe**
> - `SOMA`, `MÉDIA` (ignora vazia, conta zero), `MÁXIMO`, `MÍNIMO`, `MAIOR(intervalo;k)`, `MENOR(intervalo;k)`.
> - `CONT.NÚM` (só números), `CONT.VALORES` (não vazias), `CONTAR.VAZIO`.
> - `SOMASE(onde procuro; critério; o que somo)`.
> - `SE(teste; se verdadeiro; se falso)`.
> - `$A$1` absoluta; `$A1` trava a coluna; `A$1` trava a linha.

### ✍️ Português Vunesp — crase: regra geral

**Teste:** troque a palavra feminina por uma masculina. Se aparecer **ao**, há crase.

| Frase | Troca |
|---|---|
| *Otávia ensinou Lais **a** fechar o mês.* | antes de verbo, nunca há crase |
| *Entregou a planilha **à** chefe.* | ao chefe |
| *Somou **as** varas em dia.* | somou os cartórios: só artigo |
| *Chegou **às** 9h.* | hora determinada: há crase |

---

## História 2 — Dois mutirões e uma frase mal negada (razão, proporção e negação)

No mutirão, Lais e Davi dividiram **240 processos** na razão de **3 para 5**.

— Oito partes ao todo — disse Davi. — Cada uma vale 30. Você fica com **90** e eu com **150**.

Seu Zé quis saber quanto tempo levariam **6 servidores** para uma tarefa que **4** faziam em **9 horas**.

— Mais gente, menos tempo: é **inversa**. 4 × 9 = 6 × t, então **t = 6 horas**.

Já as etiquetas eram **direta**: se 5 pastas usam 20 etiquetas, 12 pastas usam **48**.

À saída, Seu Zé anunciou:

— **Todos** os processos foram conferidos.

Davi abriu uma gaveta e achou um esquecido.

— Então é falso: **pelo menos um** processo **não** foi conferido.

— Ou seja, nenhum foi? — brincou Lais.

— Não. Para negar "todos", basta **um** que escape.

> **Fixe**
> - **Razão a/b:** parte = total ÷ (a + b).
> - **Direta:** multiplica em cruz. **Inversa:** o produto é constante.
> - **Negações:** *todo A é B* → *algum A não é B*; *algum A é B* → *nenhum A é B*.
> - *P e Q* → *não P ou não Q*; *P ou Q* → *não P e não Q*; *se P, então Q* → *P e não Q*.

### ✍️ Português Vunesp — concordância com "todos", "nenhum" e "algum"

| Frase | Concordância |
|---|---|
| ***Nenhum** dos processos **foi** conferido.* | singular |
| ***Algum** de nós **sabe**.* | singular |
| ***Alguns** de nós **sabemos*** / ***sabem**.* | as duas valem |
| ***Pelo menos um** processo **ficou** de fora.* | singular |
| ***Seis horas bastam**.* | *bastar* concorda com o sujeito |

---

## História 3 — O e-mail de Davi (Cc, Cco e porcentagem)

Davi precisava avisar três pessoas sobre o mutirão. Pôs o chefe em **Para**, a colega Lais em **Cc** e o diretor em **Cco**.

— Quem vê o quê? — perguntou Lais.

— Todos veem quem está em **Para** e em **Cc**. Quem está em **Cco**, a cópia **oculta**, não aparece para os outros destinatários.

Lais clicou em **Responder a todos**. A resposta foi para Davi e para o chefe, mas o diretor, oculto, não a recebeu. Depois ela **encaminhou** a mensagem a Otávia: o **anexo** seguiu junto, o que não aconteceria numa simples resposta.

No relatório do mutirão havia 400 processos. Foram sentenciados **35%**, ou seja, **140**. Na semana seguinte, a meta de 140 subiu **10%**, para **154**. Na outra, caiu **10%**.

— Voltou a 140 — disse Lais.

— Não: 10% de 154 são 15,4. Ficou em **138,6**. Os fatores se **multiplicam**: 1,10 × 0,90 = 0,99, uma queda de **1%**.

> **Fixe**
> - **Cc:** cópia visível. **Cco:** cópia oculta.
> - **Responder:** só o remetente. **Responder a todos:** remetente, Para e Cc. **Encaminhar:** leva os anexos.
> - Aumento de p%: × (1 + p). Desconto: × (1 − p).
> - Aumentos e descontos sucessivos **não se somam**.

### ✍️ Português Vunesp — concordância com porcentagem e "anexo"

| Frase | Regra |
|---|---|
| *35% **dos processos foram** sentenciados.* | concorda com o especificador |
| *1% **foi** perdido.* | 1%: singular |
| *Seguem **anexas** as planilhas.* | *anexo* é adjetivo: concorda |
| *Seguem **em anexo** as planilhas.* | locução invariável |
