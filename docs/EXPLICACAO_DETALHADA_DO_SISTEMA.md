# Explicacao Detalhada do Sistema — SITRIB Palmas (Tela a Tela, Agentes, Calculos em R$ e Arquitetura)

**Sistema de Inteligencia Tributaria (SITRIB) — Prefeitura Municipal de Palmas / SEFIN**  
**Projeto Integrador: Inteligencia Tributaria e Engenharia de Software — UFT**  
**Autoria:** Adriel Morais (PO), Gabriel Lopes (SM), Joao Pedro Figueredo (Dev), Rayssa de Oliveira (Dev)  

---

## 1. O que significa a IA "Redigir a Resposta em R$"?

Quando o sistema estabelece que o Agente de Inteligencia Artificial **redige respostas fundamentadas em R$**, significa que a integracao com o modelo generativo nao produz recomendacoes genericas ou abstratas.

O processamento ocorre de forma factual e matematicamente auditavel:
1. **Consulta Direta ao Banco de Dados (PostgreSQL 16):** O agente extrai o montante consolidado do debito, a discriminacao de juros e multas moratorias e o valor venal oficial do imovel cadastrado em Palmas.
2. **Correlacao Censitaria com Microdados do IBGE:** O agente recupera a renda media domiciliar da macrorregiao correspondente (ex: R$ 2.080,00 no Jardim Aureny ou R$ 5.400,00 no Plano Diretor Sul).
3. **Execucao de Regras de Negocio e Salvaguardas Eticas:**
   * **Calculo da Razao Divida / Patrimonio:** Caso a divida represente fracao reduzida do valor venal (ex: inferior a 3% em patrimonio imobiliario de alto padrao), atesta-se a solvencia do contribuinte e a viabilidade de recuperacao integral.
   * **Teto de Comprometimento de Renda:** Em areas de maior vulnerabilidade social, a parcela sugerida e limitada ao teto etico de **10% da renda media familiar**, resguardando a dignidade humana e o minimo existencial.
4. **Emissao de Proposta Formal com Valores Explicitados em Reais (R$):**
   * *Exemplo em regiao de vulnerabilidade social (Jardim Aureny):*  
     > *"O contribuinte aufere renda media censitaria de R$ 1.412,00 e possui debito de IPTU de R$ 2.000,00. O ajuizamento de execucao judicial geraria custo medio de R$ 4.500,00 ao erario municipal. Parecer: inclusao no programa REFIS Social com reducao de 95% em juros e multas, fixando entrada de R$ 100,00 e saldo remanescente em parcelas mensais de R$ 141,20 (respeitando o limite de 10% da renda)."*
   * *Exemplo em regiao de alta solvencia (Plano Diretor Sul):*  
     > *"O imovel comercial possui valor venal avaliado em R$ 3.800.000,00 perante debito consolidado de R$ 15.000,00 (0,39% do patrimonio imobiliario). Parecer: notificacao extrajudicial com prazo de 15 dias, entrada minima obrigatoria de 20% (R$ 3.000,00) e saldo em ate 12 parcelas mensais de R$ 1.000,00 corrigidas monetariamente, com emissao imediata de CDA para protesto cartorario em caso de inercia."*

O parecer emitido possui estrutura de minuta de despacho fiscal, pronta para homologacao formal por auditor fiscal humano.

---

## 2. Explicacao Detalhada do Frontend (Tela por Tela)

O sistema disponibiliza modulos funcionais integrados para operacao fazendaria e transparencia publica:

```mermaid
flowchart TD
    Login["Tela de Acesso / Selecao de Perfil (Auditor, Gestor, Cidadao)"]
    Login --> MainLayout["Ambiente Operacional SITRIB"]
    
    subgraph Auditoria["Area 1: Auditoria Fiscal"]
        T1["1. Painel Geral (Dashboard)"]
        T2["2. Fila de Cobranca (Max-Heap)"]
        T3["3. Revisao de Multas (Saneamento)"]
        T4["4. Dossie CPF / Imovel (Busca 360)"]
    end

    subgraph Inteligencia["Area 2: Inteligencia e IA"]
        T5["5. Macrorregioes Palmas (Mapa Leaflet e Cards)"]
        T6["6. Capacidade e Negociacao (Fairness)"]
        T7["7. Central de Assistentes Fiscais IA"]
    end

    subgraph Transparencia["Area 3: Transparencia e Cidadao"]
        T8["8. Receitas Municipais (182k do Portal Novo)"]
        T9["9. Simulador de Reajuste (Aliquotas)"]
    end

    subgraph Global["Recursos Globais e Flutuantes"]
        T10["10. Assistente Fiscal IA Flutuante (Ctrl + K)"]
        T11["11. Barra de Acessibilidade (Voz, Audio, Alto Contraste)"]
    end

    MainLayout --> Auditoria & Inteligencia & Transparencia & Global
```

---

### Tela 1: Painel Geral (`Dashboard.tsx`)
* **Finalidade:** Monitoramento macrofiscal e acompanhamento de indicadores executivos da Secretaria de Financas.
* **Componentes e Metricas Exibidas:**
  * **Arrecadacao Municipal Oficial:** R$ 1.810.016.926,07 (valor liquido auditado apos expurgo de duplicidades contabeis da Armadilha 5.4).
  * **Estoque da Divida Ativa Auditada:** R$ 1.084.481,25 (21 contribuintes cadastrados no lote piloto).
  * **Composicao por Tributo:** Graficos com discriminacao de IPTU (R$ 607 mil), ISSQN (R$ 350 mil) e Taxa de Residuos/Alvaras (R$ 126 mil).
  * **Indicadores Censitarios do IBGE:** Renda media domiciliar oficial (R$ 3.250,50) e populacao municipal (313.349 habitantes).
  * **Taxa Media de Inadimplencia da Capital:** 14,8%.

---

### Tela 2: Fila de Cobranca (`FilaCobrancaView.tsx`)
* **Finalidade:** Ordenacao dinamica dos creditos tributarios municipais por relevância financeira e probabilidade de recuperacao.
* **Mecanismo Computacional:** Algoritmo **Max-Heap binario $O(\log n)$**.
* **Aplicacao Pratica:** Organiza a fila de execucao priorizando grandes devedores corporativos com garantia real de liquidez, excluindo automaticamente do ajuizamento familias em situacao de vulnerabilidade social amparadas pelo IPTU Social.

---

### Tela 3: Revisao de Multas e Defesa Previa (`MultasRevisaoView.tsx`)
* **Finalidade:** Auditoria de encargos moratorios, juros e multas tributarias desarrazoadas ou decorrentes de inconsistencias de lancamento.
* **Fundamentacao Juridica:** Art. 142 do Codigo Tributario Nacional (CTN) e Art. 20 da LGPD (Revisao Humana / Human-in-the-Loop).
* **Aplicacao Pratica:** Identifica encargos cumulativos superiores a 100% do imposto principal e calcula o valor saneado para propiciar acordos de conciliacao previa, promovendo a desjudicializacao do passivo fazendario.

---

### Tela 4: Dossie Fiscal do Contribuinte (`BuscaFiscal.tsx`)
* **Finalidade:** Consulta cadastral unificada (visao 360) de contribuintes e inscricoes imobiliarias (CCI).
* **Componentes Exibidos:**
  * Dados fisicos e cadastrais do imovel (metragem territorial, endereco e valor venal apurado pela Planta de Valores).
  * Demonstrativo discriminado de debitos em aberto e exercicios fiscais vencidos.
  * Relacao de Certidoes de Divida Ativa (CDAs) e processos de execucao ajuizados.
  * **Protecao e Sigilo Fiscal:** Aplicacao de mascara automatica em dados pessoais (Blind Inference) quando a consulta e realizada por perfis sem prerrogativa de auditoria fiscal.

---

### Tela 5: Macrorregioes Palmas e Mapa Territorial (`MacrorregioesView.tsx`)
* **Finalidade:** Inteligencia geoespacial e analise territorial das 7 macrorregioes oficiais de Palmas.
* **Abas Interativas:**
  1. **Mapa Territorial e Calor:** Mapa georreferenciado interativo em biblioteca **Leaflet**, exibindo camadas de inadimplencia, liquidez e vulnerabilidade social por quadra.
  2. **Projecoes Quinquenais:** Graficos de estimativa da receita de 2026 a 2030, contrastando o Cenario Inercial com o Cenario IA.
  3. **Perfil dos Imoveis e Indicadores:** Grade de cards analiticos com valor venal, montante em atraso e taxa de liquidez patrimonial.
  4. **Assistente Territorial Integrado:** Chat com ciclo ReAct para consultas fiscais setoriais.

---

### Tela 6: Capacidade e Negociacao / Justica Fiscal (`CapacidadeFairnessView.tsx`)
* **Finalidade:** Concretizacao do principio constitucional da Capacidade Contributiva (Art. 145, §1º da CF) e prevencao de vieses probabilisticos (Fairness).
* **Mecanismo de Segmentacao:**
  * **Segmento 1 — Alta Solvencia / Grandes Devedores (Plano Diretor e Orla Graciosa):** Devedores com alto patrimonio imobiliario. Estrategia de cobranca: notificacao extrajudicial, entrada minima de 20% e protesto em cartorio em caso de inercia.
  * **Segmento 2 — Vulnerabilidade Social Cronica (Jardim Aureny e Taquari):** Familias de baixa renda nas quais os custos operacionais de ajuizamento (R$ 4.500) superam o debito tributario. Estrategia: concessao de REFIS Social com anistia de juros de ate 95% e parcelas balizadas pelo teto de 10% da renda.

---

### Tela 7: Central dos Assistentes Fiscais IA (`AgentesView.tsx`)
* **Finalidade:** Painel executivo para inspecao e auditoria dos **4 Agentes Especializados de microsservico**.
* **Aplicacao Pratica:** Permite acompanhar o status operacional dos agentes, verificar ferramentas ativas e registrar logs de auditoria de cada consulta.

---

### Tela 8: Receitas Municipais e Transparencia (`ReceitasPrefeituraView.tsx`)
* **Finalidade:** Disponibilizacao e analise dos **182.808 registros contabeis** coletados do Portal Novo da Prefeitura de Palmas.
* **Aplicacao Pratica:** Evidencia o processo de saneamento contabil que expurgou deducoes, transferencias duplicadas do FUNDEB e lancamentos sinteticos da Armadilha 5.4, atestando a receita liquida real de R$ 1,81 bilhao perante os orgaos de controle externo (TCE-TO e Ministerio Publico).

---

### Tela 9: Simulador de Reajuste Tributario (`SimuladorTributario.tsx`)
* **Finalidade:** Analise de cenarios hipoteticos de arrecadacao mediante ajuste de aliquotas e indices municipais (IPTU e ISSQN), sem alteracao do banco de dados oficial.

---

### Tela 10: Assistente Fiscal IA Flutuante (`AgenteFlutuanteCopilot.tsx` — Atalho `Ctrl + K`)
* **Finalidade:** Copilot inteligente disponivel de forma onipresente em todas as interfaces.
* **Funcionalidades:**
  1. **Navegacao por Comandos de Linguagem Natural:** Interpretacao de instrucoes de texto ou voz para deslocamento imediato entre telas.
  2. **Consultoria Tributaria ReAct:** Acionamento do orquestrador central para responder duvidas tecnicas e gerar pareceres fiscais fundamentados.

---

## 3. Explicacao Detalhada do Backend (Microsservicos & Agentes)

O backend Python foi estruturado sob o paradigma de microsservicos desacoplados em `src/apis/`:

```text
src/apis/
├── auth_api/                        # Microsservico 1: Autenticacao, RBAC e Sigilo LGPD
│   ├── router.py                    # Endpoints /api/v1/auth/...
│   └── agente_guardiao_lgpd.py      # Agente 1: Inferencia cega e controle de acesso
├── tributario_api/                  # Microsservico 2: Divida Ativa, Fila e Multas
│   ├── router.py                    # Endpoints /api/v1/cobranca/... e /api/v1/imoveis/...
│   └── agente_auditor_tributario.py # Agente 2: Max-Heap e Art. 142 CTN
├── transparencia_coleta_api/        # Microsservico 3: Portal Novo e Auditoria Orcamentaria
│   ├── router.py                    # Endpoints /api/v1/transparencia/...
│   └── agente_inspetor_orcamento.py # Agente 3: Sentinela contra duplicidades contabeis
└── ia_predicao_api/                 # Microsservico 4: Predicao e Interface com Gemini ReAct
    ├── router.py                    # Endpoints /api/v1/agentes/... e /api/v1/predicao/...
    └── agente_capacidade_fairness.py# Agente 4: Raciocinio de solvencia e RAG local
```

### O Orquestrador Central ReAct e a Integracao Unificada

Em `src/services/orquestrador_agentes_service.py`, opera o **Orquestrador Central**, responsavel por:
* Intermediar a conexao com a API do Google Gemini atraves do servico `ServicoGemini`.
* Coordenar os 4 agentes estritos atraves do `SYSTEM_PROMPT_ORQUESTRADOR`.
* Entregar no payload de resposta os arrays estruturados de **`indicadores`** (badges executivos) e **`cards`** (cards analiticos setoriais com valores monetarios, propostas e parecer fundamentado).
* Assegurar contingencia transparente entre o banco relacional PostgreSQL conteinerizado e a camada de demonstracao local em SQLite.

---

## 4. Explicacao dos Motores de Inteligencia Artificial e Dados

O SITRIB combina duas abordagens complementares de Inteligencia Artificial:

### A) Modelo Preditivo Tabular: `Random Forest Classifier` (`models/modelo_inadimplencia_v1.joblib`)
* Treinado com split temporal estrito sem vazamento de dados futuros.
* Recebe 8 atributos cadastrais e financeiros do contribuinte e estima a probabilidade matematica de inadimplencia e o indice de recuperabilidade do credito.

### B) Modelo Generativo de Linguagem: `Google Gemini` (`src/services/gemini_service.py`)
* Conectado a API do Google Gemini com gerenciamento seguro de credenciais via variavel de ambiente.
* Opera segundo o paradigma de RAG Local (Retrieval-Augmented Generation): extrai dados factuais do PostgreSQL e do Censo IBGE, incorporando-os ao contexto de raciocinio para produzir pareceres precisos e destituidos de alucinacoes.

---

## 5. Saneamento e Consolidacao de Componentes do Frontend

Durante a evolucao arquitetural das Sprints 4 e 5, o frontend foi saneado com a remocao de componentes experimentais preliminares:
* Componentes de prototipacao inicial (`PredicaoMLView.tsx` e `TransparenciaAgentesView.tsx`) foram definitivamente substituidos pelas visoes homologadas de *Macrorregioes*, *Capacidade & Negociacao* e *Receitas Municipais*.
* O ecossistema resultante mantem integridade total de build, sem rotas orfas, com total cobertura de tipagem em TypeScript e aprovacao estrita nos testes de compilacao.
