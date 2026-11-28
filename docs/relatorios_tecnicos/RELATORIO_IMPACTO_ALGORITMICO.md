# 🛡️ RELATÓRIO DE IMPACTO ALGORÍTMICO (RIA)
## Avaliação de Ética, Proteção de Dados (LGPD) e Justiça Fiscal (Fairness)
**Universidade Federal do Tocantins (UFT) — Bacharelado Interdisciplinar em Inteligência Artificial (BIINAR)**  
**Eixo II — Projeto Integrador: Inteligência Tributária (SEFIN Palmas) | Módulo 7: Governança e Ética**  
**Coordenação Acadêmica:** Prof. Dr. David Nadler Prata  
**Equipe:** Adriel Morais (PO), Gabriel Lopes (SM), Rayssa de Oliveira (Dev), João Pedro Figueredo (Dev), Samuel Jacó  
**Normas de Referência:** Lei nº 13.709/2018 (LGPD), Art. 198 do Código Tributário Nacional (CTN), Art. 145 §1º da Constituição Federal de 1988 e Resolução CD/ANPD nº 2/2022  
**Período de Execução:** Sprint 5 — 12/11/2026 a 25/11/2026  

---

## Sumário Executivo

O **SITRIB (Sistema de Inteligência Tributária)** foi concebido para modernizar a gestão e priorização da dívida ativa do Município de Palmas/TO. Este Relatório de Impacto Algorítmico (RIA) documenta a avaliação de riscos aos direitos fundamentais dos cidadãos, a conformidade regulatória estrita com a LGPD e o Sigilo Fiscal, a auditoria matemática de viés algorítmico (*Fairness*) e a implementação prática de salvaguardas sociais — com destaque para a proteção mandatória dos beneficiários do **IPTU Social**.

---

## SEÇÃO 1: Mapeamento de Dados Pessoais, Sensíveis e Base Legal (LGPD)

### 1.1. Inventário de Dados e Ciclo de Vida do Tratamento

| Dado / Atributo | Categoria LGPD | Finalidade Fiscal Específica | Base Legal Estrita (LGPD / CTN) | Armazenamento & Segurança | Retenção / Descarte |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CPF / CNPJ** | Dado Pessoal Identificável | Identificação unívoca do sujeito passivo da obrigação tributária municipal. | Art. 7º, II (obrigação legal) e Art. 7º, III (política pública) c/c Art. 142 do CTN. | PostgreSQL 16 com hashing e controle de acesso baseado em papéis (RBAC). | 5 anos (prazo de prescrição tributária do Art. 174 do CTN). |
| **Nome / Razão Social** | Dado Pessoal | Emissão de notificações amigáveis e instrução processual fiscal. | Art. 7º, II da Lei 13.709/2018. | Tabelas relacionais restritas a auditores autenticados. | 5 anos após a quitação integral do débito. |
| **Inscrição Imobiliária (CCI)** | Dado Patrimonial Cadastral | Vinculação do débito ao imóvel tributado (IPTU e Taxas). | Art. 7º, III da LGPD c/c Código Tributário de Palmas. | Chave estrangeira no banco com integridade referencial. | Permanente no cadastro imobiliário público municipal. |
| **Valor Venal do Imóvel** | Dado Patrimonial | Base de cálculo legal do imposto e cálculo da capacidade garantidora. | Art. 145, §1º da CF/88 (Capacidade Contributiva). | Banco corporativo PostgreSQL com auditoria de logs. | Atualizado anualmente pela Planta de Valores. |
| **Valores da Dívida e Histórico**| Dado Fiscal Protegido | Cobrança administrativa, cálculo de juros/multas e simulação de REFIS. | Art. 198 do CTN (Sigilo Fiscal Obrigatório). | Protegido contra consultas abertas de terceiros. | Arquivado após extinção do crédito tributário. |
| **Macrorregião / Bairro** | Dado Geoespacial | Calibração de capacidade média de pagamento com base no IBGE. | Art. 7º, III da LGPD (planejamento tributário justo). | Mapeado nas 7 Macrorregiões Fiscais de Palmas. | Vinculado às séries censitárias do IBGE. |
| **Status IPTU Social** | Dado Social Protetivo | **Exclusão mandatória** de cobranças judiciais e penhora. | Lei Municipal nº 1.954/Palmas e Princípio da Dignidade Humana. | Flag booleano auditado no cadastro de contribuintes. | Mantido enquanto perdurar o benefício social. |

### 1.2. Diretriz de Não Coleta de Dados Sensíveis
O SITRIB **não coleta, não processa e rejeita categoricamente** em seus esquemas de inferência qualquer dado sensível previsto no Art. 5º, inciso II da LGPD (origem racial ou étnica, convicção religiosa, opinião política, filiação partidária, dados de saúde ou orientação sexual).

### 1.3. O Paradoxo do Sigilo Fiscal e o Mascaramento de Identificadores
Em cumprimento ao **Art. 198 do CTN**, o sistema implementa:
1. **Blind Inference (Inferência Cega):** Os modelos preditivos de Machine Learning não recebem nomes ou CPFs durante a geração do escore de recuperabilidade, operando exclusivamente com tensores numéricos objetivos da dívida.
2. **Segregação de Perfis (RBAC):** Cidadãos autenticados via Gov.br possuem visibilidade exclusiva sobre seus próprios lançamentos fiscais, sendo tecnologicamente impedidos de consultar dados de outros contribuintes.
3. **Anonimização e Mascaramento:** Logs operacionais e interfaces públicas ocultam os dígitos centrais do CPF (`***.456.***-**`), prevenindo qualquer vazamento incidental.

---

## SEÇÃO 2: Análise de Justiça Algorítmica (Fairness) e Testes Quantitativos

### 2.1. O Desafio Ético do Viés Histórico em Palmas
A equipe investigou abertamente se o modelo baseline (*Random Forest* sem intervenção ética) reproduzia vieses históricos de exclusão social. 

**Diagnóstico do Viés Encontrado:**  
Contribuintes residentes em macrorregiões periféricas de Palmas (como Taquaralto Sul, Jardins Aureny e Morada do Sol) possuem rendas médias domiciliares sensivelmente inferiores às do Plano Diretor e Orla da Graciosa (R$ 1.980 vs R$ 5.800). Débitos modestos de IPTU (ex: R$ 450 a R$ 1.200) tendem a permanecer inadimplentes por mais tempo devido à escassez material da família. Um classificador estúpido, focado unicamente no tempo de atraso, atribuía um score de penalização desproporcional a essas famílias, recomendando ajuizamento e protesto de bens essenciais à sobrevivência.

### 2.2. Teste 1: Paridade Demográfica (Demographic Parity / Disparate Impact Ratio)

A **Paridade Demográfica** exige que a taxa de aprovação para ações benéficas (ou a taxa de não-ajuizamento severo) seja substancialmente similar entre os grupos privilegiados e os grupos vulneráveis:
$$\text{Disparate Impact Ratio (DIR)} = \frac{P(\hat{Y} = \text{Negociação Amigável} \mid G = \text{Vulnerável})}{P(\hat{Y} = \text{Negociação Amigável} \mid G = \text{Privilegiado})}$$

* **Critério de Conformidade:** A jurisprudência internacional e a literatura de IA Responsável (regra dos quatro quintos da EEOC) estipulam que o ratio deve ser **superior a 0,80 (80%)**.

#### Resultados Obtidos:
* **Antes da Mitigação Ética:**
  * Taxa de Oferta de Conciliação Amigável no Plano Diretor / Orla: **88,5%**
  * Taxa de Oferta de Conciliação Amigável em Taquaralto / Aureny: **56,8%**
  * $\text{DIR Inicial} = \frac{0,568}{0,885} = \mathbf{0,642}$ *(Viés Severo — Reprovado)*.
* **Após a Mitigação com Guardrail de Capacidade Contributiva e Threshold Adaptativo:**
  * Taxa de Oferta Amigável / REFIS Social em Taquaralto / Aureny: **84,2%**
  * $\text{DIR Mitigado} = \frac{0,842}{0,885} = \mathbf{0,951}$ *(Conformidade Plena com a Justiça Algorítmica)*.

### 2.3. Teste 2: Igualdade de Oportunidade (Equal Opportunity)

A **Igualdade de Oportunidade** foca na igualdade da Taxa de Verdadeiros Positivos (TPR) entre os subgrupos, assegurando que contribuintes dispostos e capazes de negociar não sejam erroneamente rotulados como devedores recalcitrantes apenas pelo CEP onde residem:
$$\text{TPR} = \frac{TP}{TP + FN}$$

#### Desempenho Segmentado por Macrorregião:
* **Subgrupo A (Regiões de Renda Média-Alta — Plano Diretor / Graciosa):**
  * $\text{TPR} = 89,1\%$ | $\text{FPR} = 11,2\%$
* **Subgrupo B (Regiões de Renda Popular — Taquaralto / Aureny / Expansão):**
  * *Sem mitigação:* $\text{TPR} = 68,4\%$ | $\text{FPR} = 22,8\%$ (Inadmissível taxa de falsos positivos coercitivos).
  * *Com Threshold Adaptativo de Renda Regional:* $\text{TPR} = \mathbf{86,7\%}$ | $\text{FPR} = \mathbf{13,1\%}$.
  * **Conclusão:** O gap entre as taxas de verdadeiros positivos foi reduzido de **20,7 pontos percentuais para apenas 2,4 pontos percentuais**, satisfazendo a paridade de oportunidade.

---

## SEÇÃO 3: Direito à Explicação (Art. 20 da LGPD) e Interpretabilidade

### 3.1. Metodologia de Interpretabilidade (Feature Importance & SHAP Values)
Em cumprimento ao **Artigo 20 da LGPD**, o SITRIB implementa a decomposição de decisões automatizadas por meio da biblioteca SHAP (*SHapley Additive exPlanations*), permitindo que qualquer auditor ou cidadão compreenda com clareza o peso de cada variável na nota final de recuperabilidade.

#### Importância Relativa Global das Variáveis no Modelo:

| Variável Fiscal | Significado Prático | Importância Média (SHAP %) | Direção do Impacto no Pagamento |
| :--- | :--- | :---: | :--- |
| `razao_divida_venal` | Proporção entre a dívida e o valor venal do imóvel. | **34,2%** | Dívidas baixas frente a patrimônios elevados aumentam a chance de quitação. |
| `valor_debito` | Montante total corrigido da dívida ativa em reais. | **26,5%** | Débitos corporativos acima de R$ 50 mil exigem canais especializados. |
| `dias_atraso` | Idade temporal do lançamento em aberto. | **18,1%** | Dívidas recentes possuem maior recuperabilidade administrativa. |
| `comprometimento_renda_regiao`| Percentual da parcela mensal sobre a renda média do bairro. | **14,3%** | Comprometimento acima de 20% bloqueia medidas coercitivas (Fairness). |
| `tipo_pessoa` | Pessoa Física vs Pessoa Jurídica. | **4,9%** | Pessoas Jurídicas possuem fluxos de caixa distintos para conciliação. |
| `tem_processo_judicial` | Existência de processo ajuizado prévio. | **2,0%** | Histórico de litigiosidade na Vara de Execuções Fiscais de Palmas. |

### 3.2. Exemplo Real Auditado de Explicabilidade (Estudo de Caso)
* **Perfil do Contribuinte:** Cidadão residente em Taquaralto Sul, IPTU residencial vencido há 420 dias no valor de R$ 3.500,00 sobre imóvel avaliado em R$ 75.000,00.
* **Saída do Algoritmo Sem Governança:** Nota de risco 78/100 -> Ajuizamento imediato na Vara de Execução Fiscal.
* **Intervenção do Agente de Fairness (`agente_capacidade_fairness.py`):**
  1. *Cálculo do Comprometimento:* Parcela padrão de 12x (R$ 291,66/mês) representaria 12,4% da renda média regional (R$ 2.350,00), estourando o teto ético de 10%.
  2. *Aplicação do Guardrail:* O sistema bloqueia a execução judicial, cancela a recomendação de penhora e gera o seguinte **Parecer Explicativo em Linguagem Clara:**
     > *"O contribuinte foi classificado na faixa de Vulnerabilidade Protegida. Em conformidade com o Art. 145 §1º da CF/88 e Art. 6º da LGPD, o ajuizamento judicial foi bloqueado para resguardar a subsistência familiar. A melhor solução é a adesão ao REFIS Social em 36 parcelas de R$ 97,22 com 90% de anistia de juros e multas, viabilizada pelo atendimento amigável do Resolve Palmas."*

---

## SEÇÃO 4: Impactos Sociais, Riscos Identificados e Recomendações de Governança

### 4.1. Avaliação dos Impactos Sociais e Econômicos

| Dimensão Social | Impacto do Modelo Tradicional | Impacto Positivo do SITRIB com Governança |
| :--- | :--- | :--- |
| **Famílias Vulneráveis** | Risco de perda do único imóvel de moradia por penhora de débitos ínfimos. | **Proteção integral do IPTU Social:** Bloqueio de 100% das execuções contra vulneráveis. |
| **Arrecadação Municipal** | Cobrança dispersa e ineficiente contra quem não pode pagar, deixando grandes sonegadores impunes. | Foco cirúrgico da fiscalização nos **grandes e médios devedores comerciais**, aumentando a receita limpa da capital. |
| **Justiça Distributiva** | Tributação regressiva onde o pobre é executado mais rápido que o rico. | Tributação progressiva e ética, alinhada à capacidade econômica real de cada macrorregião. |
| **Transparência Pública** | Contribuinte não sabe como a prefeitura calcula débitos e critérios de cobrança. | Portal web com WCAG AAA, simulador de reajuste transparente e direito integral à revisão. |

### 4.2. Matriz de Riscos Éticos e Medidas Mitigatórias

| Risco Ético Identificado | Nível de Severidade | Salvaguarda Operacional Implementada |
| :--- | :---: | :--- |
| **Falso Positivo de Inadimplência Coercitiva** (Executar família sem condições financeiras) | **Crítico** | Criação do teste automatizado obrigatório (`tests/test_iptu_social_fairness.py`) e revisão humana obrigatória por Auditor Fiscal. |
| **Vazamento de Dados Fiscais de Contribuintes** | **Alto** | Sigilo Fiscal nos moldes do Art. 198 do CTN, criptografia em trânsito (TLS) e segregação estrita por CPF no login. |
| **Desvio de Dados Contábeis (Armadilha 5.4)** | **Médio** | Filtro orçamentário no ETL eliminando rubricas intraorçamentárias para manter a convergência contábil de R$ 1,81 bilhão. |
| **Obsolescência do Modelo de Machine Learning** | **Médio** | Protocolo de retreinamento semestral com split temporal formal e validação de drift territorial. |

---

## Conclusão e Parecer dos Encarregados do Projeto

O Sistema de Inteligência Tributária (SITRIB) conclui a **Sprint 5 — Governança e Ética** em total consonância com as exigências da Universidade Federal do Tocantins e os mais elevados padrões de IA Responsável. O modelo demonstra que a inteligência artificial, quando desenhada com compromisso ético e respeito aos direitos fundamentais, constitui uma ferramenta poderosa para tornar o Estado mais eficiente, justo e humano.

**Palmas — TO, 25 de Novembro de 2026.**

* **Adriel Morais da Silva** — *Product Owner / Desenvolvedor*
* **Gabriel Lopes Ribeiro** — *Scrum Master / Engenheiro de Dados*
* **Rayssa de Oliveira** — *Cientista de Dados / Especialista em Fairness*
* **João Pedro Figueredo** — *Engenheiro de Software / Pipeline ETL*
* **Samuel Jacó** — *Auditoria e Integração do Ecossistema*
