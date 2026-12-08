# Mapa do Direito — como os ramos se ligam e em que ordem estudar

> Guia de estudo para o TJ-SP Escrevente. Os casos práticos são **hipotéticos**, criados para mostrar como um mesmo fato gera consequências em várias esferas.

---

## 1. Existe uma ordem certa?

Existe uma **lógica**, que é a mesma usada nas faculdades de Direito:

1. **Constituição primeiro.** Ela é a base de todos os outros ramos. Nenhuma lei pode contrariá-la.
2. **Direito material antes do processual.** O direito *material* diz **o que** é proibido ou garantido (ex.: o Código Penal diz o que é crime). O direito *processual* diz **como** isso é aplicado na Justiça (ex.: o Código de Processo Penal diz como o crime é investigado e julgado). Estudar processo antes do material é como aprender as regras de um jogo sem saber qual é o jogo.
3. **Parte geral antes da parte especial.** No Penal, por exemplo, primeiro entenda dolo, culpa e funcionário público (parte geral), depois os crimes em espécie (peculato, concussão).

### Ordem sugerida para o TJ-SP

```mermaid
flowchart LR
    A["1. Constitucional<br/>artigo 5º e artigos 37 a 41"] --> B["2. Administrativo<br/>Lei 10.261 e Improbidade"]
    B --> C["3. Penal<br/>crimes contra a Administração"]
    C --> D["4. Processo Penal<br/>JECrim, citação, recursos"]
    A --> E["5. Processo Civil<br/>prazos, atos, citação"]
    D --> F["6. Legislação Interna<br/>Corregedoria, eproc, teletrabalho"]
    E --> F
```

**Por que essa ordem funciona:**
- Constitucional (artigos 37 a 41) já introduz servidor público, que é a base de **Administrativo**.
- Administrativo explica quem é funcionário público, o que prepara para os **crimes funcionais** do Penal.
- Penal vem antes de **Processo Penal**.
- **Legislação Interna** fica por último porque descreve a rotina do cartório, que só faz sentido depois de conhecer o processo.

---

## 2. Como os ramos do Direito se ligam

### Legenda

```mermaid
flowchart LR
    L1["Cai na prova do TJ-SP"]
    L2["Não cai na prova"]
    L3["Órgão de controle<br/>não é ramo do Direito"]
    A1["Ramo"] -->|"dá origem a"| A2["Ramo"]
    B1["Ramo"] -.->|"aplica, julga<br/>ou fiscaliza"| B2["Ramo ou órgão"]
    classDef edital fill:#dbeafe,stroke:#1d4ed8,stroke-width:2px,color:#0b1f4d
    classDef fora fill:#f3f4f6,stroke:#9ca3af,color:#374151
    classDef orgao fill:#fef3c7,stroke:#b45309,color:#451a03
    class L1 edital
    class L2,A1,A2,B1,B2 fora
    class L3 orgao
```

| Elemento | Significado |
|---|---|
| 🟦 Bloco **azul** | **Cai na prova do TJ-SP** |
| ⬜ Bloco **cinza** | Não cai na prova (ou é só uma categoria, como "Direito Público") |
| 🟨 Bloco **amarelo** | **Órgão** de controle (Tribunal de Contas), que não é um ramo do Direito |
| **Linha cheia** | "dá origem a": o ramo de baixo nasce do de cima |
| **Linha tracejada** | "aplica, julga ou fiscaliza": ligação entre ramos ou órgãos |

### Mapa

```mermaid
flowchart TD
    CF["Constituição Federal<br/>Direito Constitucional<br/>a base de tudo"]

    CF --> PUB["Direito Público<br/>relação com o Estado"]
    CF --> PRIV["Direito Privado<br/>relação entre particulares"]

    PUB --> PEN["Penal<br/>crimes contra a Administração"]
    PUB --> ADM["Administrativo<br/>Estatuto SP + Improbidade"]
    PUB --> FIN["Financeiro<br/>orçamento e gastos públicos"]
    PUB --> TRIB["Tributário<br/>arrecadação de tributos"]
    PUB --> OUT["Eleitoral, Ambiental<br/>e outros"]

    PRIV --> CIV["Civil"]
    PRIV --> OUT2["Empresarial, Trabalho<br/>e outros"]

    PEN -.->|"aplicado pelo"| PP["Processo Penal<br/>CPP + Juizados Criminais"]
    ADM -.->|"improbidade é julgada pelo"| PC["Processo Civil<br/>CPC + Juizados Cíveis"]
    CIV -.->|"aplicado pelo"| PC
    FIN --> TC["Tribunal de Contas<br/>multa e débito"]
    ADM -.->|"gestão fiscalizada pelo"| TC

    PP -.->|"rotina no cartório"| LI["Legislação Interna do TJ-SP<br/>Regimento, Corregedoria, eproc,<br/>teletrabalho, Plano de Cargos"]
    PC -.->|"rotina no cartório"| LI

    classDef edital fill:#dbeafe,stroke:#1d4ed8,stroke-width:2px,color:#0b1f4d
    classDef fora fill:#f3f4f6,stroke:#9ca3af,color:#374151
    classDef orgao fill:#fef3c7,stroke:#b45309,color:#451a03

    class CF,ADM,PEN,PP,PC,LI edital
    class PUB,PRIV,FIN,TRIB,OUT,CIV,OUT2 fora
    class TC orgao
```

> **Tribunal de Contas** fica no **Direito Financeiro** (como o Estado **gasta**), e não no Tributário (como o Estado **arrecada**). Ele auxilia o Poder **Legislativo** e **não faz parte do Judiciário** (artigo 92 da CF).
>
> **Legislação Interna** fica abaixo das leis: são normas do próprio TJ-SP que organizam a rotina dos processos e dos servidores.

### Três ideias para guardar

| Ideia | O que significa |
|---|---|
| **Hierarquia** | A Constituição está acima das leis, que estão acima dos atos internos (resoluções, normas da Corregedoria). |
| **Material × processual** | Cada ramo material tem um "irmão" processual que o coloca em prática. |
| **Independência das instâncias** | Um **mesmo fato** pode gerar processos **ao mesmo tempo** em várias esferas: penal, civil, administrativa, de improbidade, eleitoral e de contas. |

---

## 3. Um fato, várias esferas

```mermaid
flowchart TD
    F["Um único fato<br/>ex.: servidor desvia dinheiro público"]

    F --> P["Esfera PENAL<br/>crime: peculato<br/>pena: prisão"]
    F --> A["Esfera ADMINISTRATIVA<br/>processo disciplinar<br/>pena: demissão"]
    F --> I["IMPROBIDADE<br/>Lei 8.429<br/>perda da função, multa,<br/>suspensão de direitos políticos"]
    F --> C["Esfera CIVIL<br/>ressarcimento<br/>devolver o dinheiro"]
    F --> T["CONTAS<br/>Tribunal de Contas<br/>multa e débito"]
```

### Quando uma esfera influencia a outra

As esferas são independentes, **com uma exceção importante**:

| Resultado no processo penal | Efeito nas outras esferas |
|---|---|
| Absolvição porque **o fato não existiu** | ✅ Vincula: o servidor também não pode ser punido nas outras esferas |
| Absolvição porque **o réu não foi o autor** | ✅ Vincula |
| Absolvição por **falta de provas** | ❌ Não vincula: ele ainda pode ser punido administrativamente ou condenado a indenizar |

---

## 4. Casos práticos (hipotéticos)

### Caso 1 — O prefeito e a verba do show

O município recebe verba federal para obras de infraestrutura. O prefeito, conscientemente, usa o dinheiro para pagar um show na festa da cidade.

| Esfera | O que acontece | Base |
|---|---|---|
| **Penal** | Crime de responsabilidade de prefeito: aplicar verba em desacordo com o fim a que se destina | Decreto-Lei 201/1967 (ou artigo 315 do CP) |
| **Penal (se houver propina ou superfaturamento)** | Vira peculato-desvio | Artigo 312 do CP |
| **Improbidade** | Prejuízo ao erário, com dolo | Lei 8.429/1992, artigo 10 |
| **Político-administrativa** | Cassação do mandato pela Câmara Municipal | DL 201/1967 |
| **Contas** | Tribunal de Contas julga as contas irregulares e manda devolver | CF, artigos 70 a 75 |
| **Eleitoral** | Contas rejeitadas podem deixá-lo inelegível | Lei da Ficha Limpa |

### Caso 2 — O notebook do cartório

Uma escrevente leva para casa um notebook que estava sob sua guarda e passa a usá-lo como se fosse seu.

| Esfera | O que acontece | Base |
|---|---|---|
| **Penal** | Peculato-apropriação (ela tinha a posse em razão do cargo) | Artigo 312 do CP |
| **Administrativa** | Processo disciplinar, com possível demissão | Lei 10.261/1968 (Estatuto SP) |
| **Improbidade** | Enriquecimento ilícito | Lei 8.429/1992, artigo 9º |
| **Civil** | Devolver o bem ou pagar o valor | Código Civil |

### Caso 3 — O policial que não multou

Um policial rodoviário deixa de autuar um motorista porque o motorista pediu, sem oferecer nada.

| Esfera | O que acontece | Base |
|---|---|---|
| **Penal** | Corrupção passiva privilegiada (cedeu a pedido de outra pessoa) | Artigo 317, § 2º, do CP |
| **Administrativa** | Processo disciplinar por descumprir dever funcional | Lei 8.112/1990 (servidor federal) |
| **Improbidade** | Possível, se houver dolo e enquadramento na lei | Lei 8.429/1992 |

> **Pegadinha:** se ele deixasse de multar por **pena ou amizade** (sentimento próprio), seria **prevaricação** (artigo 319). Se aceitasse **dinheiro**, seria **corrupção passiva** comum, com pena aumentada.

### Caso 4 — Atropelamento com embriaguez

Um motorista embriagado atropela e mata um pedestre.

| Esfera | O que acontece | Base |
|---|---|---|
| **Penal** | Homicídio culposo na direção de veículo, com pena maior por embriaguez | Código de Trânsito, artigo 302 |
| **Administrativa** | Multa e suspensão da CNH, aplicadas pelo Detran | Código de Trânsito |
| **Civil** | Indenização à família: danos morais, materiais e pensão | Código Civil |

> **Repare:** aqui não há servidor público, mas o mesmo fato ainda gera três processos independentes.

#### E se o motorista fosse servidor público?

Apesar de ser **agente público**, o atropelamento **não vira crime funcional** (crime contra a Administração). Continua sendo crime de trânsito comum, porque o fato não decorre do exercício do cargo. As três esferas continuam independentes; o que muda depende de ele estar ou não em serviço:

| Situação | Penal | Civil | Administrativa |
|---|---|---|---|
| **Fora do serviço** (carro próprio) | O mesmo crime (artigo 302 do CTB). Com embriaguez, a pena é de 5 a 8 anos; como passa de 4 anos, o juiz **pode** decretar a perda do cargo, desde que de forma motivada na sentença (CP, artigo 92, I, *b*) | Ele mesmo indeniza a família, como qualquer pessoa | Em regra não há falta funcional por um fato da vida privada; a perda do cargo, se vier, vem da sentença penal |
| **Em serviço** (viatura oficial) | O mesmo crime (artigo 302 do CTB) | O **Estado** indeniza a família sem precisar provar culpa e depois cobra do servidor em ação de regresso (CF, artigo 37, § 6º) | Além das medidas de trânsito, **processo disciplinar** pelo estatuto (em SP, Lei 10.261/1968) |

> **Pegadinha:** ser servidor público não transforma todo crime em crime funcional. Só é crime contra a Administração quando o fato tem relação com o cargo (ex.: peculato, concussão, prevaricação).

### Caso 5 — A empresa de coleta de lixo que poluiu o rio

Uma empresa privada **contratada pelo município para a coleta de lixo** (um serviço público) despeja o chorume do aterro em um rio. O diretor sabia.

| Esfera | Réu | O que acontece | Base |
|---|---|---|---|
| **Penal** | **A empresa** e **o diretor** | Crime ambiental (poluição). A pessoa jurídica também pode ser ré. | Lei 9.605/1998, artigo 54 |
| **Administrativa (ambiental)** | A empresa | Multa e embargo aplicados pelo órgão ambiental | Lei 9.605/1998 |
| **Administrativa (contrato)** | A empresa | O município aplica as sanções do contrato (advertência, multa, impedimento de licitar ou declaração de inidoneidade) e pode extinguir o contrato | Lei 14.133/2021, artigo 156 |
| **Civil** | A empresa (e o município, se falhou na fiscalização) | Ação civil pública do Ministério Público para reparar o dano. Como presta serviço público, a empresa responde **sem precisar provar culpa** (responsabilidade objetiva). O município responde junto se foi omisso, mas só paga se a empresa não pagar | Lei 7.347/1985 · CF, artigo 37, § 6º · STJ, Súmula 652 |

> **Repare:** este caso tem **dois réus** e mostra que **empresa pode responder por crime** quando o crime é ambiental.

> **Função pública:** quem trabalha em empresa contratada para executar atividade típica da Administração é **equiparado a funcionário público para fins penais** (CP, artigo 327, § 1º). Mas a equiparação só pesa nos crimes contra a Administração: se o diretor desviasse dinheiro do contrato, seria **peculato** (artigo 312); a poluição continua sendo **crime ambiental**.

---

## 5. Resumo para a prova

- **Constituição** é a base. Estude-a primeiro.
- **Material** (o que é proibido) vem antes do **processual** (como se aplica).
- Um mesmo fato gera processos **independentes** em várias esferas.
- A absolvição penal só vincula as outras esferas quando **nega o fato ou a autoria**, nunca por falta de provas.
- Ser **agente público** não torna todo crime funcional: só os ligados ao cargo. Já quem trabalha em empresa que **presta serviço público** contratado é equiparado a funcionário público para fins penais (artigo 327, § 1º, do CP).
- **Improbidade** exige **dolo** e independe da aprovação das contas pelo Tribunal de Contas.