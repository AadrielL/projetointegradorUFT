# 📋 MODEL CARD: SITRIB-Recupera v1.0
### Modelo de Propensão ao Pagamento e Priorização Justa da Dívida Ativa
**Universidade Federal do Tocantins (UFT) — Bacharelado Interdisciplinar em Inteligência Artificial (BIINAR)**  
**Eixo II — Projeto Integrador: Inteligência Tributária (SEFIN Palmas) | Módulo 7: Governança e Ética**  
**Padrão Metodológico:** Mitchell et al. (2019), *Model Cards for Model Reporting*  
**Período de Homologação:** Sprint 5 — 12/11/2026 a 25/11/2026  

---

## 1. 🔍 Detalhes do Modelo (Model Details)

| Atributo | Descrição Técnica |
| :--- | :--- |
| **Nome Oficial** | **SITRIB-Recupera** (Módulo Preditivo de Recuperabilidade da Dívida Ativa) |
| **Versão** | `v1.0.0` (Serializado em `models/modelo_inadimplencia_v1.joblib`) |
| **Tipo de Algoritmo** | *Random Forest Classifier* (50 estimadores, profundidade balanceada, critério Gini) integrado a uma estrutura de ordenação em *Max-Heap* com *Guardrail de Fairness*. |
| **Equipe de Desenvolvimento** | • **Gabriel Lopes:** Split Temporal, Engenharia de Features e Modelos Baseline.<br/>• **Rayssa de Oliveira:** Scoring de Recuperabilidade, Fairness por Subgrupo e Serialização.<br/>• **Adriel Morais:** PO, Arquitetura de Apresentação, Mascaramento LGPD e Proteção IPTU Social.<br/>• **João Pedro Figueredo:** Orquestrador ETL em 3 Camadas e Testes Unitários.<br/>• **Samuel Jacó:** Integração do Ecossistema e Diagnóstico de APIs. |
| **Coordenação Acadêmica** | Prof. Dr. David Nadler Prata (UFT / BIINAR) |
| **Data de Emissão** | 25 de Novembro de 2026 |
| **Licença e Destinação** | Licença de Uso Público Municipal — Exclusivo para a Secretaria de Finanças de Palmas/TO. |

---

## 2. 🎯 Uso Pretendido e Limitações (Intended Use & Out-of-Scope)

### 2.1. Usos Pretendidos (Intended Uses)
* **Triagem Administrativa e Eficiência Fiscal:** Auxiliar a Diretoria de Arrecadação e os Auditores Fiscais da SEFIN Palmas a priorizar a carteira de débitos fiscais (IPTU, ISS, Taxa de Resíduos Sólidos), focando esforços de cobrança nos **grandes e médios devedores com capacidade financeira de pagamento**.
* **Personalização Ética de Acordos:** Sugerir planos de conciliação fiscal e anistia (REFIS Palmas) cujas parcelas mensais respeitem o **teto de comprometimento da renda média da macrorregião** do contribuinte (calibrado pelo Censo IBGE).
* **Prevenção à Prescrição Tributária:** Identificar créditos tributários de alta relevância prestes a prescrever, alertando a equipe fiscal para emissão amigável de CDA (Certidão de Dívida Ativa).

### 2.2. Usos Proibidos e Não Autorizados (Out-of-Scope / Prohibited Uses)
* 🚫 **Cobrança Coercitiva de Vulneráveis:** É terminantemente **proibida** a utilização deste modelo para ajuizamento automático, protesto em cartório ou penhora de bens de famílias cadastradas em programas sociais ou beneficiárias do **IPTU Social** (Lei Municipal nº 1.954/Palmas).
* 🚫 **Decisões 100% Automatizadas sem Supervisão Humana:** O modelo atua unicamente como **sistema de apoio à decisão**. Nenhuma medida constritiva ou negativação de crédito pode ser emitida sem a chancela individual de um Auditor Fiscal humano (Art. 20 da LGPD).
* 🚫 **Uso de Variáveis Sensíveis:** É vedado o uso de raça, etnia, gênero, religião, orientação sexual, deficiência ou dados biométricos como features de entrada.
* 🚫 **Publicização Vexatória:** Proibida a publicação em portais abertos de listas individualizadas de cidadãos devedores com valores e CPFs, resguardando o **Sigilo Fiscal (Art. 198 do CTN)**.

---

## 3. ⚖️ Fatores Relevantes e Fatores de Variação (Factors)

O desempenho e as decisões do modelo variam de acordo com:
1. **Macrorregião Socioeconômica de Palmas (7 Regiões Fiscais):**
   * *Regiões 1 a 3 (Plano Diretor Sul, Norte e Orla da Graciosa):* Renda média de R$ 4.800 a R$ 6.800; prevalência de devedores comerciais e imóveis de alto valor venal.
   * *Regiões 5 a 7 (Taquaralto Sul, Jardins Aureny e Expansão Morada do Sol):* Renda média de R$ 1.980 a R$ 2.350; prevalência de moradias populares e maior vulnerabilidade socioeconômica.
2. **Razão Dívida / Valor Venal (`razao_divida_venal`):** Relação percentual entre o montante do débito e o patrimônio imobiliário garantidor.
3. **Tempo de Atraso Temporal:** Dívidas recentes (< 365 dias) vs Dívidas judicializadas (> 1.200 dias).

---

## 4. 📊 Métricas de Avaliação e Desempenho por Subgrupo (Metrics & Subgroups)

Para evitar que métricas globais escondam disparidades territoriais, o modelo foi auditado por subgrupos socioeconômicos de Palmas:

### 4.1. Métricas Globais do Classificador (Split Temporal 2021-2023 / Teste 2024)
* **Acurácia Geral:** 84,2%
* **Precisão (Bom Pagador):** 81,6%
* **Recall / Sensibilidade (Inadimplente):** 87,4%  
  *(Na fiscalização tributária, um Falso Negativo — classificar devedor capaz como vulnerável — é mais custoso aos cofres públicos, justificando a priorização do Recall).*
* **ROC-AUC Score:** 0,885

### 4.2. Auditoria de Desempenho por Macrorregião (Fairness Disaggregation)

| Macrorregião de Palmas | Renda Média (IBGE) | Precisão | Recall | Taxa de Falsos Positivos (FPR) | Status Ético |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Plano Diretor Sul / Orla** | R$ 5.800,00 | 85,2% | 89,1% | 11,2% | Padrão Comercial |
| **Distrito Industrial / TO-050**| R$ 5.900,00 | 88,4% | 91,0% | 8,7% | Padrão Grandes Devedores |
| **Taquaralto Sul** | R$ 2.350,00 | 79,4% | 83,5% | 18,3% | Viés Moderado de Renda |
| **Jardins Aureny (I a IV)** | R$ 2.080,00 | 77,1% | 82,0% | 19,8% | Protegido com Threshold |
| **Morada do Sol / Taquari** | R$ 1.980,00 | 74,5% | 80,2% | 21,5% | **IPTU Social Obrigatório** |

---

## 5. 🗃️ Dados de Treinamento e Sub-representações (Data & Sub-representations)

### 5.1. Origem dos Dados
* **Receitas Orçamentárias Contábeis:** 182.808 registros públicos extraídos do Portal Novo da Prefeitura de Palmas (NUCLEOGOV) para os exercícios de 2023 e 2024, após saneamento rigoroso da **Armadilha 5.4 da Prefeitura** (filtragem de rubricas sintéticas e estorno de deduções intraorçamentárias para consolidar R$ 1,81 bilhão).
* **Indicadores Censitários:** Censo Demográfico do IBGE (Município 1721000 — Palmas/TO — 313.349 habitantes).
* **Carteira Piloto da Dívida Ativa:** Amostra estratificada representativa dos cadastros imobiliários municipais, geometrizada com a Planta de Valores Genéricos de Palmas.

### 5.2. Sub-representações e Limitações Conhecidas
* **Setores em Regularização Fundiária:** Áreas recém-incorporadas ao perímetro urbano e assentamentos informais possuem menor densidade cadastral na base municipal, podendo gerar imputações baseadas na média regional do setor.
* **Sazonalidade do Agronegócio e Comércio Regional:** Arrecadações de ISS e taxas do agronegócio tocantinense sofrem variações sazonais acentuadas no primeiro semestre (colheita de grãos), exigindo reavaliação periódica do scoring.

---

## 6. 🛡️ Análise de Viés e Mitigação Algorítmica (Bias & Ethical Mitigation)

### 6.1. O Risco de Viés Histórico
Em sistemas tributários clássicos, devedores de bairros periféricos tendem a acumular débitos de valores nominais baixos (R$ 300 a R$ 1.500) por períodos prolongados, devido à escassez de renda. Se um algoritmo priorizar apenas "tempo de atraso", ele tenderá a punir desproporcionalmente a população de baixa renda com execuções judiciais que consomem o mínimo existencial da família.

### 6.2. Estratégias de Mitigação Implementadas no SITRIB
1. **Guardrail de Capacidade Contributiva (Fairness Guard):**
   Antes de emitir qualquer recomendação, o sistema cruza o valor da parcela proposta com a renda média regional do IBGE. Se o comprometimento da renda familiar ultrapassar o teto ético (10% a 12% nas regiões vulneráveis), o ajuizamento é **imediatamente bloqueado**, convertendo a ação em proposta de *REFIS Social* com até 95% de desconto em juros e multas e até 60 parcelas sem entrada.
2. **Blind Inference (Inferência Cega):**
   O modelo preditivo não recebe nome, CPF, sexo, raça ou histórico processual cível/criminal não tributário do contribuinte. Opera estritamente com atributos objetivos da obrigação tributária.
3. **Exclusão Sumária do IPTU Social (Código E3):**
   Todos os contribuintes qualificados como idosos de baixa renda, aposentados, pensionistas e pessoas com deficiência beneficiárias do IPTU Social são **automaticamente expurgados da fila de cobrança coercitiva do Max-Heap**.

---

## 7. ⚖️ Explicabilidade e Direito à Revisão (Art. 20 LGPD)

Em atendimento ao **Artigo 20 da Lei Geral de Proteção de Dados (Lei 13.709/2018)**:
* O sistema disponibiliza para cada contribuinte a discriminação exata das variáveis que compuseram seu score preditivo (Valor Venal do Imóvel, Razão Dívida/Patrimônio, Faixa de Renda Setorial e Histórico de Parcelamentos Cumpridos).
* O contribuinte pode requerer a **Revisão Humana** de seu enquadramento na Fila de Priorização diretamente no portal ou presencialmente na SEFIN Palmas.

---

## 8. 📬 Contato e Governança Institucional

* **Encarregado de Proteção de Dados (DPO) / SEFIN Palmas:** `dpo.fazenda@palmas.to.gov.br`
* **Ouvidoria Geral do Município de Palmas:** `ouvidoria@palmas.to.gov.br` | Telefone: 0800-646-4011
* **Coordenação Técnica do Projeto:** Coordenação do BIINAR — Universidade Federal do Tocantins (UFT), Câmpus de Palmas.
