# Mapas — Direito Administrativo

## Direito administrativo sancionador

Expressão do poder de punir do Estado, exercido por meio da Administração Pública em face do particular ou administrado.

## Quem pode ser vítima do ato de improbidade (Lei 8.429/1992)

| Administração direta | Administração indireta |
|---|---|
| União, Estados, DF e Municípios, nos três Poderes e no Ministério Público | Autarquias, fundações, empresas públicas e sociedades de economia mista |

## Atos de improbidade e sanções

```mermaid
flowchart LR
  A["Enriquecimento ilícito<br/>artigo 9º (doloso)"] --> A1["Perda dos bens e da função<br/>Suspensão de direitos até 14 anos<br/>Multa equivalente ao acréscimo<br/>Proibição de contratar até 14 anos"]
  B["Prejuízo ao erário<br/>artigo 10 (doloso)"] --> B1["Perda dos bens e da função<br/>Suspensão de direitos até 12 anos<br/>Multa equivalente ao dano<br/>Proibição de contratar até 12 anos"]
  C["Contra os princípios<br/>artigo 11 (doloso)"] --> C1["Multa até 24 vezes a remuneração<br/>Proibição de contratar até 4 anos"]
```

📖 Artigos do diagrama: [artigo 9º](?doc=direito/2-direito-administrativo#lia-art-9), [artigo 10](?doc=direito/2-direito-administrativo#lia-art-10), [artigo 11](?doc=direito/2-direito-administrativo#lia-art-11)

## Esferas de responsabilização

| Esfera | Observação |
|---|---|
| Criminal | Independente |
| Administrativa | Independente |
| Civil | Independente |
| Ação de improbidade | Sancionatória, de natureza civil |

## Quem pode propor a ação

> O STF reconheceu a **legitimidade concorrente** do Ministério Público e da pessoa jurídica prejudicada para propor a ação e celebrar acordo de não persecução civil (ADIs 7.042 e 7.043, 2022).

## Petição inicial: indeferimento (CPC, artigo 330)

📖 Ver na lei: [artigo 330](?doc=direito/5-direito-processual-civil#cpc-art-330)

| Indeferida quando | É inepta quando |
|---|---|
| For inepta | Faltar pedido ou causa de pedir |
| A parte for manifestamente ilegítima | O pedido for indeterminado, fora dos casos de pedido genérico |
| Faltar interesse processual | Dos fatos não decorrer logicamente a conclusão |
| Não atendidos os artigos 106 e [321](?doc=direito/5-direito-processual-civil#cpc-art-321) | Houver pedidos incompatíveis |

## Rito da ação de improbidade

```mermaid
flowchart TD
  A["Petição inicial"] --> B(["Juízo de admissibilidade<br/>(prelibação)"]) --> C["Autuação"] --> D["Citação"]
  D --> E{"Solução consensual?<br/>interrompe o prazo de contestação por até 90 dias"}
  E -->|Acordo| F["Formalização e extinção do processo"]
  E -->|Sem acordo| G["Contestação em até 30 dias<br/>o réu pode suscitar preliminares"]
  G -->|"Se o juiz rejeitar as preliminares"| H["Agravo de instrumento"]
  G --> I["Réplica do MP"] --> J["Decisão que tipifica a conduta"] --> K["Intimação para produzir provas"]
```

## Prescrição

```mermaid
flowchart LR
  F["Fato ímprobo"] -->|"máximo 8 anos"| P["Propositura da ação<br/>zera a contagem"]
  P -->|"máximo 4 anos"| S["Sentença publicada<br/>zera"]
  S -->|"máximo 4 anos"| A1["Acórdão que confirma a sentença<br/>zera"]
  A1 -->|"máximo 4 anos"| A2["Decisão que confirma o acórdão<br/>zera"]
  IC["Inquérito civil: 365 + 365 dias<br/>suspende por até 180 dias<br/>ação em 30 dias após concluído"] -.-> F
```

## Ponto de atenção sobre assentamentos

O STF declarou inconstitucional o artigo 170 da Lei 8.112/1990 (federal), que mandava registrar nos assentamentos do servidor a falta já prescrita (MS 23.262).
