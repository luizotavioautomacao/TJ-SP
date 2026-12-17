# Mapas — Direito Processual Civil

## Sujeitos do processo

```mermaid
flowchart TD
  J["Juiz"] --> A["Autor"]
  J --> R["Réu"]
  A --- AA["Advogado ou defensor"]
  R --- AR["Advogado ou defensor"]
  J --> MP["Ministério Público"]
  J --> T["Testemunhas"]
  J --> P["Perito"]
```

O juiz dirige o processo em relação a todos; **partes** são autor e réu; advogado, defensor e MP têm capacidade para postular.

## Escrivão × Oficial de Justiça

Atribuições do **escrivão** no [artigo 152](?doc=direito/5-direito-processual-civil#cpc-art-152) e do **oficial de justiça** no [artigo 154](?doc=direito/5-direito-processual-civil#cpc-art-154) do CPC, em ordem alfabética do tema:

| Tema | Escrivão ([artigo 152](?doc=direito/5-direito-processual-civil#cpc-art-152)) | Oficial de justiça ([artigo 154](?doc=direito/5-direito-processual-civil#cpc-art-154)) |
|---|---|---|
| Atos ordinatórios | Pratica **de ofício** os atos meramente ordinatórios | — |
| Audiências | **Comparece**; se não puder, designa servidor para substituí-lo | **Auxilia o juiz** na manutenção da ordem |
| Autocomposição | — | **Certifica**, em mandado, proposta de autocomposição apresentada por qualquer das partes, na ocasião do ato de comunicação |
| Autos | Mantém sob sua **guarda e responsabilidade** os autos, que não saem do cartório (salvo exceções legais) | — |
| Avaliações | — | Efetua avaliações, quando for o caso |
| Certidão | **Fornece** certidão de qualquer ato ou termo do processo, **independentemente de despacho**, respeitado o segredo de justiça | — |
| Citações e intimações | **Realiza** citações e intimações, além de efetivar as ordens judiciais | Faz **pessoalmente** citações, prisões, penhoras, arrestos e demais diligências do seu ofício, **sempre que possível na presença de 2 testemunhas**, certificando no mandado o lugar, o dia e a hora |
| Mandados e ofícios | **Redige**, na forma legal, ofícios, mandados, cartas precatórias e demais atos do seu ofício | **Entrega em cartório** o mandado cumprido, sob pena de responsabilidade |
| Ordens do juiz | **Efetiva** as ordens judiciais e pratica os atos atribuídos pelas normas de organização judiciária | **Executa** as ordens do juiz a que estiver subordinado |

**Macete:** o escrivão **escreve e documenta** (redige, certidão, autos); o oficial **sai a campo** (diligência pessoal, mandado, avaliação). Os dois fazem citação e intimação: o escrivão a realiza no cartório, o oficial a cumpre pessoalmente.

## Instâncias

```mermaid
flowchart LR
  PI["Petição inicial"] -->|"1ª instância: procedimento comum"| S["Sentença"]
  S -->|"1ª instância"| C["Cumprimento de sentença"]
  S -->|recurso| T["2ª instância: tribunal"]
```

Procedimento comum: artigos [318](?doc=direito/5-direito-processual-civil#cpc-art-318) a [538](?doc=direito/5-direito-processual-civil#cpc-art-538). Recursos: artigos [994](?doc=direito/5-direito-processual-civil#cpc-art-994) a 1.044. Valem para todo o processo: impedimento e suspeição, auxiliares da justiça, atos processuais e tutelas provisórias.

## Parentesco (impedimento e suspeição)

Linha **reta**: ascendentes e descendentes, sem limite. Linha **colateral**: do 2º ao 4º grau. **Consanguíneo:** mesmo tronco. **Afinidade:** casamento ou união estável.

| Colateral | Consanguíneo | Afim |
|---|---|---|
| 2º grau | Irmão | Cunhado |
| 3º grau | Tio, sobrinho | — |
| 4º grau | Primo, tio-avô, sobrinho-neto | — |

## Arguição de impedimento ou suspeição do juiz

```mermaid
flowchart TD
  F["Fato"] -->|15 dias| P["Petição específica ao juiz"]
  P -->|Juiz aceita| S["Remete ao substituto legal"]
  P -->|Juiz rejeita| AP["Autua em apartado"]
  AP -->|15 dias| D["Defesa do juiz, com documentos e testemunhas"]
  D --> T["Tribunal: distribuição"]
  T --> R["Relator declara o efeito: com ou sem suspensivo"]
  R -->|Improcedente| C["Juiz continua no processo"]
  R -->|Procedente| X["Condena o juiz em custas, remete ao substituto,<br/>anula atos praticados com o vício; juiz pode recorrer"]
```

## Arguição contra MP, auxiliares e demais sujeitos imparciais

```mermaid
flowchart LR
  A["Primeira oportunidade:<br/>petição fundamentada"] -->|"incidente separado, não suspende"| B["Arguido: 15 dias"] --> C["Juiz aceita ou rejeita"]
```

## Processo eletrônico

| Garantias ([artigo 194](?doc=direito/5-direito-processual-civil#cpc-art-194)) | Requisitos ([artigo 195](?doc=direito/5-direito-processual-civil#cpc-art-195)) |
|---|---|
| Disponibilidade (acesso sem interrupção) | Autenticidade (autoria) |
| Independência da plataforma | Integridade (conteúdo) |
| Acessibilidade | Temporalidade (data e hora) |
| Interoperabilidade entre sistemas | Não repúdio |
| | Conservação |
| | Confidencialidade no segredo de justiça |

## Contagem de prazo no Diário eletrônico

```mermaid
flowchart LR
  D["Disponibilização<br/>ex.: sexta, dia 6"] --> P["Publicação: 1º dia útil seguinte<br/>segunda, dia 9"] --> I["Começo do prazo: dia útil seguinte<br/>terça, dia 10"]
```

## Começo do prazo (artigo 231)

📖 Ver na lei: [artigo 231](?doc=direito/5-direito-processual-civil#cpc-art-231)

| Forma | Começa em |
|---|---|
| Correio | Juntada do aviso de recebimento |
| Oficial de justiça | Juntada do mandado cumprido |
| Escrivão ou chefe de secretaria | Data da ocorrência |
| Edital | Dia útil seguinte ao fim da dilação |
| Intimação eletrônica | Dia útil seguinte à consulta ou ao fim do prazo para consultar |
| Carta | Juntada do comunicado do [artigo 232](?doc=direito/5-direito-processual-civil#cpc-art-232) ou da carta cumprida |
| Diário da Justiça | Data da publicação |
| Carga dos autos | Dia da carga |
| Citação eletrônica | 5º dia útil após a confirmação |

## Tutelas provisórias

| Assunto | Artigos |
|---|---|
| Disposições gerais | [294](?doc=direito/5-direito-processual-civil#cpc-art-294) a [299](?doc=direito/5-direito-processual-civil#cpc-art-299) |
| Urgência | [300](?doc=direito/5-direito-processual-civil#cpc-art-300) a [302](?doc=direito/5-direito-processual-civil#cpc-art-302) |
| Antecipada antecedente | [303](?doc=direito/5-direito-processual-civil#cpc-art-303) e [304](?doc=direito/5-direito-processual-civil#cpc-art-304) |
| Cautelar antecedente | [305](?doc=direito/5-direito-processual-civil#cpc-art-305) a [310](?doc=direito/5-direito-processual-civil#cpc-art-310) |
| Evidência | [311](?doc=direito/5-direito-processual-civil#cpc-art-311) |

```mermaid
flowchart LR
  T["Tutela provisória"] --> U["Urgência"]
  T --> E["Evidência: dispensa perigo de dano"]
  U --> C["Cautelar: assegura o resultado útil<br/>arresto, sequestro, arrolamento, protesto"]
  U --> A["Antecipada: entrega antes o bem pretendido"]
  U --> M["Antecedente ou incidental<br/>(incidental não paga custas)"]
  U --> L["Liminar ou após justificação prévia"]
  E --> L2["Liminar nos incisos 2 e 3 do artigo 311"]
```

📖 Artigos do diagrama: [artigo 311](?doc=direito/5-direito-processual-civil#cpc-art-311)

**Requisitos da urgência:** probabilidade do direito **+** perigo de dano ou risco ao resultado útil. A antecipada ainda exige que os efeitos **não sejam irreversíveis**.

## Procedimento comum

```mermaid
flowchart TD
  PI["Petição inicial (319 a 324)"] --> RD["Registro ou distribuição (284 a 290)"]
  RD --> AU["Autuação"]
  AU -->|"conclusão: 1 dia (artigo 228)"| J{"Juiz"}
  J -->|Emenda| EM["Emendar (321)"]
  J -->|Improcedência liminar| IL["Sentença (332)"]
  J -->|Defere| AC["Audiência de conciliação ou mediação (334)"]
```

📖 Artigos do diagrama: [artigo 228](?doc=direito/5-direito-processual-civil#cpc-art-228)

O juiz também deve ser imparcial: impedimento e suspeição (artigos [144](?doc=direito/5-direito-processual-civil#cpc-art-144) a [148](?doc=direito/5-direito-processual-civil#cpc-art-148)). A audiência é marcada com **30 dias** de antecedência mínima e o réu é citado com **20**.

## Emenda e indeferimento da inicial

```mermaid
flowchart TD
  E["Juiz manda emendar"] -->|Emenda| S["Segue: audiência e citação"]
  E -->|Não emenda| I["Sentença de indeferimento (321, parágrafo único)"]
  I -->|Autor não recorre| N["Réu intimado do trânsito em julgado"]
  I -->|Autor apela| R{"Juiz se retrata?"}
  R -->|Sim| S
  R -->|Não| C["Cita o réu para responder; vai ao tribunal"]
```

## Audiência de conciliação ou mediação

- Conduzida por conciliador ou mediador; pode ser eletrônica.
- Várias sessões, até **2 meses** da primeira.
- Desinteresse: o autor diz na inicial; o réu, por petição, **10 dias** antes.

```mermaid
flowchart TD
  A["Audiência"] -->|Acordo| S["Sentença de mérito (487, 3, b)"]
  A -->|"Sem acordo: 15 dias"| C["Contestação (335 a 342)"]
  A -->|15 dias| R["Reconvenção (343)"]
  A -->|sem defesa| V["Revelia (344 a 346)"]
  C --> P["Providências preliminares e saneamento (347 a 353)"]
  R --> P
  V --> P
```

## Providências preliminares

| Situação | Providência |
|---|---|
| Revelia sem efeitos | Autor especifica provas |
| Contestação com preliminar ou fato novo | Réplica em 15 dias |
| Reconvenção | Resposta do autor em 15 dias |
| Vícios sanáveis | Correção em até 30 dias |

## Julgamento conforme o estado do processo

```mermaid
flowchart TD
  J["Julgamento conforme o estado"] --> E["Extinção (485; 487, 2 e 3)"]
  J --> A["Julgamento antecipado do mérito"]
  J --> P["Julgamento antecipado parcial"]
  J --> S["Saneamento e organização"]
  S --> PE["Perícia"] --> AIJ["Audiência de instrução (358 a 368)"] --> SE["Sentença (485 a 512)"]
```

## Julgamento parcial do mérito (artigo 356)

📖 Ver na lei: [artigo 356](?doc=direito/5-direito-processual-civil#cpc-art-356)

Cabe quando o pedido ou parte dele é **incontroverso** ou está **maduro**. A obrigação pode ser líquida ou ilíquida; liquida-se ou executa-se desde já, **sem caução**, mesmo com recurso; definitiva se houver trânsito; pode correr em autos suplementares. Recurso: **agravo de instrumento**.

## Audiência de instrução e julgamento (pública)

| Ordem | Ato |
|---|---|
| 1 | Pregão |
| 2 | Tentativa de conciliação |
| 3 | Peritos e assistentes técnicos |
| 4 | Depoimento pessoal |
| 5 | Testemunhas |
| 6 | Debates (20 + 10 minutos) ou razões escritas (15 dias) |
| 7 | Sentença na hora ou em 30 dias |

A ordem de 3 a 5 é **preferencial**.

## Provas

```mermaid
flowchart LR
  P["Provas"] --> G["Disposições gerais; produção antecipada"]
  P --> A["Ata notarial; depoimento pessoal; confissão"]
  P --> E["Exibição de documento ou coisa"]
  P --> D["Documental: força probante, falsidade, produção"]
  P --> EL["Documentos eletrônicos"]
  P --> T["Testemunhal: admissibilidade e produção"]
  P --> PI["Pericial; inspeção judicial"]
```

## Ônus da prova diverso da regra

| Fonte | Quando |
|---|---|
| Lei ou juiz ([artigo 373](?doc=direito/5-direito-processual-civil#cpc-art-373), [§ 1º](?doc=direito/5-direito-processual-civil#cpc-art-373-p-1)) | Impossibilidade, excessiva dificuldade ou maior facilidade da outra parte; decisão **fundamentada**, com contraditório, sem criar encargo impossível |
| Convenção das partes (§§ 3º e 4º) | Antes ou durante o processo, **salvo** direito indisponível ou se tornar o exercício excessivamente difícil |
| CDC, artigo 6º, 8 | A favor do consumidor, se verossímil a alegação ou hipossuficiente |

## Produção antecipada de prova

```mermaid
flowchart TD
  PI["Petição, distribuição, autuação"] -->|1 dia| J{"Juiz"}
  J -->|Indefere totalmente| R["Cabe apelação (382, § 4º)"]
  J -->|Defere| C["Cita os interessados, salvo se não houver contencioso"]
  C --> D["Não há defesa; podem pedir prova sobre o mesmo fato"]
  D --> P["Prova produzida"] --> M["Autos 1 mês em cartório, depois entregues ao requerente"]
```

## Confissão

| Espécie | Detalhe |
|---|---|
| Judicial espontânea | Pela parte ou representante com poder especial |
| Judicial provocada | No depoimento pessoal |
| Extrajudicial | Se oral, só vale quando a lei não exigir prova escrita |

- Não vale para direito indisponível; ineficaz se feita por quem não pode dispor.
- Não prejudica litisconsortes; entre cônjuges, sobre imóveis, exige os dois (salvo separação absoluta).
- **Irrevogável**, mas anulável por erro de fato ou coação (ação do confitente, transmissível aos herdeiros se já proposta).
- **Indivisível**, salvo quando o confitente acrescenta fato novo.

## Sentença

| Sem resolução do mérito (485) | Com resolução (487) |
|---|---|
| Indefere a inicial; parado mais de 1 ano; abandono por mais de 30 dias; falta de pressuposto; perempção, litispendência, coisa julgada; ilegitimidade ou falta de interesse; arbitragem; desistência; morte em ação intransmissível | Acolhe ou rejeita o pedido; decadência ou prescrição; homologa reconhecimento, transação ou renúncia |

## Cumprimento: pagamento voluntário pelo devedor

```mermaid
flowchart TD
  A["Devedor oferece o valor com memória de cálculo"] -->|"credor: 5 dias"| C{"Credor"}
  C -->|Impugna| I["Se insuficiente: multa e honorários de 10% sobre a diferença; penhora"]
  C -->|Concorda ou silencia| E["Obrigação satisfeita, processo extinto"]
```

## Cumprimento a pedido do credor

```mermaid
flowchart TD
  P["Requerimento do exequente"] --> I["Intimação para pagar em 15 dias"]
  I -->|Paga| F["Débito quitado"]
  I -->|Não paga| N["Multa 10% + honorários 10% + penhora"]
  N -->|"+15 dias"| IM["Impugnação"]
  IM -->|Rejeição liminar| X["Fim do incidente"]
  IM -->|Processada| Q["Contador e documentos"] --> D["Juiz decide"]
```

## Qual recurso cabe

| Pronunciamento | Recursos |
|---|---|
| Despacho | Nenhum |
| Decisão interlocutória | Embargos de declaração; agravo de instrumento |
| Sentença | Embargos de declaração; apelação |
| Decisão monocrática | Embargos de declaração; agravo interno |
| Acórdão | Embargos de declaração; especial, extraordinário, embargos de divergência, ordinário |

## Recurso adesivo

Quando autor e réu são vencidos. É **subordinado** ao principal, dirigido ao mesmo órgão no prazo de resposta; cabe na **apelação, no extraordinário e no especial**; não é conhecido se o principal for desistido ou inadmitido.

## Renúncia, desistência e aceitação

| Renúncia | Desistência | Aceitação |
|---|---|---|
| Independe da outra parte | A qualquer tempo, sem anuência | Expressa ou tácita; impede recorrer |

## Apelação

```mermaid
flowchart TD
  S["Sentença"] -->|15 dias| A["Apelação ao juízo de 1º grau"]
  A -->|15 dias| C["Contrarrazões"] --> T["Tribunal, sem juízo de admissibilidade na origem"]
  T --> D["Distribuição"] --> R{"Relator"}
  R --> M["Decide sozinho (932, 3 a 5)"]
  R --> V["Elabora voto para o colegiado"]
```

**Efeitos:** devolutivo e, em regra, suspensivo ([artigo 1.012](?doc=direito/5-direito-processual-civil#cpc-art-1012)). **Sem suspensivo:** divisão ou demarcação; alimentos; extinção sem mérito ou improcedência dos embargos do executado; instituição de arbitragem; tutela provisória; interdição.

## Causas do procedimento sumário do CPC de 1973 (artigo 275, 2)

Continuam podendo ir ao Juizado Cível (CPC, artigo 1.063; Lei 9.099, [artigo 3º](?doc=direito/5-direito-processual-civil#je5-art-3), [2](?doc=direito/5-direito-processual-civil#je5-art-3-inc-2)): arrendamento rural e parceria agrícola; cobrança de condômino; danos em prédio; danos em acidente de veículo; cobrança de seguro de veículo; honorários de profissionais liberais, entre outras.
