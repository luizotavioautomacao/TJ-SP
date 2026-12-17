# Mapas — Direito Processual Penal

## Persecução e ação penal

**Persecução penal** = investigação + processo.

```mermaid
flowchart LR
  A["Ação penal"] --> P["Pública: denúncia do MP"]
  A --> V["De iniciativa privada: queixa do querelante, por advogado"]
  P --> I["Incondicionada"]
  P --> C["Condicionada"]
  C --> R["à representação"]
  C --> M["à requisição do Ministro da Justiça"]
```

## Ritos

```mermaid
flowchart LR
  R["Ritos"] --> E["Especial"]
  R --> C["Comum"]
  C --> O["Ordinário: pena máxima igual ou superior a 4 anos"]
  C --> S["Sumário: pena máxima inferior a 4 anos"]
  C --> SS["Sumaríssimo: contravenções e crimes de até 2 anos"]
```

## Da denúncia à absolvição sumária

```mermaid
flowchart LR
  A["Denúncia ou queixa"] --> B["Distribuição"] --> J{"Juiz"}
  J -->|Rejeita| R["Recurso em sentido estrito"]
  J -->|Recebe| C["Resposta à acusação em 10 dias"] --> D["Análise da absolvição sumária"]
```

**Absolvição sumária:** excludente manifesta da ilicitude; excludente manifesta da culpabilidade (**salvo inimputabilidade**); fato que evidentemente não é crime; punibilidade extinta.

## Ordem da audiência (OTEI)

| Letra | Ato |
|---|---|
| **O** | Ofendido |
| **T** | Testemunhas (acusação, depois defesa) |
| **E** | Esclarecimentos de peritos, acareações e reconhecimento |
| **I** | Interrogatório do réu |

## Ordinário × sumário

| | Ordinário | Sumário |
|---|---|---|
| Audiência em até | 60 dias | 30 dias |
| Testemunhas por parte | até 8 | até 5 |
| Alegações | Orais; escritas por complexidade ou número de réus ([artigo 403](?doc=direito/4-direito-processual-penal#cpp-art-403), [§ 3º](?doc=direito/4-direito-processual-penal#cpp-art-403-p-3)) | Orais (as escritas são alvo de divergência) |

```mermaid
flowchart TD
  A["Recebimento e resposta à acusação"] --> B["Audiência"]
  A --> S["Absolvição sumária: sentença"]
  B --> C["Diligências (artigo 402)"] --> E["Alegações escritas"] --> F["Sentença"]
  B --> D["Alegações finais orais"] --> F
```

📖 Artigos do diagrama: [artigo 402](?doc=direito/4-direito-processual-penal#cpp-art-402)

## Júri: decisões da primeira fase

| Decisão | Natureza | Recurso |
|---|---|---|
| Pronúncia | Não terminativa | RESE |
| Impronúncia | Terminativa | Apelação |
| Absolvição sumária | Definitiva | Apelação |
| Desclassificação | Não terminativa | RESE |

## Júri: preparação

```mermaid
flowchart TD
  A["Juiz presidente recebe os autos"] --> B["Intimação do MP ou querelante e do defensor"]
  B --> C["Em 5 dias: até 5 testemunhas e pedido de diligências"]
  C --> D["Juiz ordena diligências, faz relatório sucinto e inclui em pauta"]
```

Os autos preparados devem estar com o juiz competente até **5 dias antes** do sorteio.

## Desaforamento

```mermaid
flowchart TD
  A["Pedido: MP, assistente, querelante, acusado; ou representação do juiz"] --> B["Motivos: ordem pública, imparcialidade do júri,<br/>segurança do acusado, excesso de serviço (artigo 428)"]
  B --> C["Distribuição no tribunal"] --> D["Relator pode suspender o julgamento"]
```

📖 Artigos do diagrama: [artigo 428](?doc=direito/4-direito-processual-penal#cpp-art-428)

O juiz presidente é ouvido quando não for o autor do pedido. **Não se admite** com recurso contra a pronúncia pendente, nem depois do julgamento (salvo fato ocorrido durante ou após julgamento anulado).

## Plenário

```mermaid
flowchart TD
  A["25 jurados sorteados; mínimo de 15 presentes"] --> B["Conselho de Sentença: 7"] --> C["Compromisso"]
  C --> D["Instrução: ofendido, testemunhas, esclarecimentos, interrogatório (algemas vedadas, em regra)"]
  D --> E["Debates"] --> F["Sentença condenatória ou absolutória"]
```

Os jurados perguntam **por intermédio do juiz presidente**.

| Debates ([artigo 477](?doc=direito/4-direito-processual-penal#cpp-art-477)) | Tempo |
|---|---|
| Acusação | 1h30 |
| Defesa | 1h30 |
| Réplica | 1h |
| Tréplica | 1h |

Mais de um acusado: **+1h** nos debates e **dobro** na réplica e tréplica. Vários acusadores ou defensores dividem o tempo.

## Restauração de autos

```mermaid
flowchart TD
  A["Autos extraviados, sem cópia autêntica"] --> B["Escrivão certifica o que lembra;<br/>requisitam-se cópias; partes citadas (edital de 10 dias)"]
  B --> C["Oitiva das partes"] --> D["Diligências em 20 dias"] --> E["Julgada a restauração: valem como originais"]
```

Conclusos para sentença, o juiz pode requisitar esclarecimentos em 5 dias.

## Recursos: noções

Princípios: **voluntariedade** e **interesse recursal**. Efeitos: devolutivo, suspensivo, regressivo e extensivo.

## Recurso em sentido estrito

| Item | Regra |
|---|---|
| Cabimento | Rol do [artigo 581](?doc=direito/4-direito-processual-penal#cpp-art-581) |
| Interposição | 5 dias (lista de jurados: 20) |
| Razões / contrarrazões | 2 dias / 2 dias |
| Retratação | 2 dias |

## Apelação: CPP × JECrim

| | CPP | JECrim |
|---|---|---|
| Cabimento | Sentença definitiva; decisões definitivas sem RESE; decisões do Júri | Rejeição da denúncia ou queixa; sentença; homologação da transação |
| Interposição | 5 dias (ofendido, na inércia do MP: 15) | 10 dias, com razões |
| Razões | 8 dias (contravenção: 3) | Junto da interposição |
| Contrarrazões | 8 dias (contravenção: 3) | 10 dias |

## Julgamento nos tribunais

| | RESE (salvo HC) e apelação de contravenção ou detenção | Apelação em crime de reclusão |
|---|---|---|
| Procurador-geral | 5 dias | 10 dias |
| Relator | 5 dias | 10 dias |
| Revisor | — | 10 dias |
| Sustentação | 10 minutos | 15 minutos |

Depois: pedido de dia, pregão, relatório e decisão por maioria.

## Embargos infringentes e de nulidade

| Item | Regra |
|---|---|
| Cabimento | Decisão de 2º grau **não unânime** e **desfavorável ao réu** (exclusivo da defesa) |
| Prazo | 10 dias, com razões; contrarrazões em 10 |

## Embargos de declaração

| | CPP | JECrim | CPC |
|---|---|---|---|
| Cabimento | Obscuridade, contradição, ambiguidade, omissão | Obscuridade, contradição, omissão | Obscuridade, contradição, omissão, erro material |
| Prazo | 2 dias | 5 dias | 5 dias |

No JECrim: por escrito ou oralmente, **interrompem** o prazo de recurso e o erro material pode ser corrigido de ofício.

## Carta testemunhável

Cabe da decisão que **denega** o recurso ou que, admitindo-o, **impede o seguimento**. Prazo de **48 horas**; sem efeito suspensivo.

## Revisão criminal

Ação autônoma de impugnação, em favor do condenado (não há revisão em favor da sociedade). Alcança condenação e absolvição imprópria transitadas em julgado, **a qualquer tempo**.

**Cabimento:** sentença contrária à lei ou à evidência dos autos; fundada em prova falsa; novas provas de inocência ou de diminuição da pena.

```mermaid
flowchart TD
  A["Pedido com certidão do trânsito e peças"] --> B["Relator que não tenha decidido no processo"]
  B -->|Indefere de plano| R["Cabe recurso"]
  B --> C["Apensa os autos originais"] --> D["Procurador-geral: 10 dias"] --> E["Relator e revisor: 10 dias cada"] --> F["Julgamento: sustentação de 15 minutos"]
```

No empate, prevalece a decisão mais favorável ao réu.

## Habeas corpus

Pode ser **liberatório** ou **preventivo**.

```mermaid
flowchart LR
  I["Impetrante"] -->|impetra| HC["Habeas corpus"]
  C["Coator"] -->|coação ilegal| P["Paciente"]
```

```mermaid
flowchart TD
  A["Petição ao secretário, que a envia ao presidente"] --> B["Em ordem: pode requisitar informações ao coator"]
  A --> C["Faltam requisitos: manda completar"]
  A --> D["Caso de indeferimento liminar: leva ao colegiado"]
  B --> E["Julgado na primeira sessão, adiável para a seguinte"]
```

## Juizados Especiais

```mermaid
flowchart TD
  S["Sistema dos Juizados"] --> CR["Criminal"]
  S --> CI["Cível"]
  S --> F["Fazenda Pública"]
```

**Critérios (CESIO):** celeridade, economia processual, simplicidade, informalidade, oralidade.

## JECrim: fase preliminar

```mermaid
flowchart TD
  TC["Termo circunstanciado: autor e vítima"] --> AP["Audiência preliminar"]
  AP -->|Acordo| C["Composição civil homologada: irrecorrível,<br/>executável no juízo cível"]
  AP -->|Sem acordo| M{"MP"}
  M --> AR["Arquivamento"]
  M --> DI["Diligências"]
  M --> TR["Transação penal"]
  M --> DE["Denúncia"]
  TR -->|Aceita| H["Juiz homologa"]
  TR -->|Recusada| DE
```

## JECrim: rito sumaríssimo

```mermaid
flowchart TD
  A["Denúncia oral"] --> B["Citação"] --> C["Audiência: resposta oral da defesa"] --> J{"Juiz"}
  J -->|Não recebe| AP["Apelação"]
  J -->|Recebe| S{"Suspensão condicional do processo"}
  S -->|Aceita e cumpre| X["Extinção da punibilidade"]
  S -->|Recusada| I["Vítima, testemunhas, réu, debates"]
  I --> F["Sentença sem relatório: apelação ou embargos"]
```
