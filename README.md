# Sistema Integrado de Inteligencia Tributaria (SITRIB)

> **🌐 Aplicação Online em Produção (Frontend / Portfólio):** https://sitrib-novo.srv2141829.hstgr.cloud/  
> **📘 Documentação Final e Portfólio Consolidado (Sprints 1–5):** [`docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.md`](./docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.md) | [`docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.pdf`](./docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.pdf)

Projeto desenvolvido para a disciplina de Projeto Integrador do curso de Inteligencia Artificial da Universidade Federal do Tocantins (UFT), aplicando Engenharia de Requisitos, Metodologias Ageis (Scrum), Estruturas de Dados Avancadas, Engenharia de Dados (ETL), Machine Learning Preditivo, Modelos de Linguagem (LLM) com Ciclo ReAct e Governanca Etica de Dados (LGPD).

---

## Identificacao da Equipe e Repositorios

| Integrante | Matricula | GitHub | E-mail Institucional | Papel Scrum Oficial |
| :--- | :--- | :--- | :--- | :--- |
| Adriel Morais | 2026112033 | @AadrielL | adriel.morais@mail.uft.edu.br | Product Owner (PO) |
| Gabriel Lopes | 2026111910 | @gabriellopes25-ribeiro | gabriel.lopes1@mail.uft.edu.br | Scrum Master (SM) |
| Joao Pedro Figueredo da Cunha | 2026112216 | @406561 | cunha.joao@mail.uft.edu.br | Desenvolvedor |
| Rayssa de Oliveira Santos | 2026111525 | @rayssa-oliveira05 | rayssa.oliveira@mail.uft.edu.br | Desenvolvedora |
| Samuel Jaco | - | @samueljaco | - | Integrante Convidado |

* **Aplicacao Web / Portfolio Online em Producao (Frontend):** https://sitrib-novo.srv2141829.hstgr.cloud/  
* **Repositorio Oficial do Backend e Sistema:** https://github.com/gabriellopes25-ribeiro/projetointegradorUFT *(fork sincronizado do PO: https://github.com/AadrielL/projetointegradorUFT)*  
* **Repositorio Desacoplado do Frontend:** https://github.com/AadrielL/sitrib-frontend  
* **Instituicao:** Universidade Federal do Tocantins (UFT) — Campus Universitario de Palmas  
* **Coordenacao Academica:** Prof. Dr. David Nadler Prata  

---

## Visao Estrutural do Projeto: Causa, Solucao, Construcao e Solucao Final

O desenvolvimento do SITRIB orientou-se pelo ciclo completo de engenharia de software e inteligencia artificial aplicada a administracao publica, estruturado em quatro pilares fundamentais:

### 1. A Causa: O Problema Publico e Fiscal de Palmas/TO
A Secretaria de Financas de Palmas (SEFIN) enfrentava quatro entraves cronicos na gestao fazendaria municipal:
* **Ineficiencia e Custo Predatorio de Cobranca:** Ajuizar uma Execucao Fiscal em Palmas custa em media R$ 4.500,00 aos cofres publicos. Executar judicialmente debitos de IPTU de R$ 1.500 a R$ 2.000 em bairros populares gera deficit operacional ao erario e agrava o desamparo social.
* **Injustica Fiscal e Tratamento Linear Indevido:** Tratar devedores corporativos de alta solvencia no Plano Diretor e Orla Graciosa da mesma forma que familias de baixa renda nos Jardins Aureny e Taquari viola a Capacidade Contributiva (Art. 145, §1º da CF) e o Principio do Nao-Confisco (Art. 150, IV da CF).
* **A Armadilha Contabil 5.4 nos Portais da Prefeitura:** As fontes abertas de dados orcamentarios do municipio reportavam receitas de forma cumulativa e despadronizada, inflando os registros em mais de R$ 9,8 bilhoes por duplicidade de rubricas sinteticas, analiticas e transferencias do FUNDEB.
* **Paradoxo do Sigilo Fiscal e LGPD:** A legislacao brasileira (Art. 198 do CTN e Lei 13.709/2018) impede a divulgacao publica de nomes e CPFs nominais em portais de transparencia, exigindo mecanismos cientificos de inferencia cega (*Blind Inference*).

### 2. A Solucao: O Conceito do Ecossistema SITRIB
Para responder a essas causas, a equipe projetou o SITRIB como uma plataforma integrada de decisao fiscal orientada a dados:
* **Inteligencia Territorial e Censitária:** Cruzamento dos setores cadastrais do municipio com os microdados do Censo IBGE (313.349 habitantes e rendas medias das 7 macrorregioes de Palmas).
* **Estrategia Bifurcada de Cobranca:** Conciliacao formal com entrada de 20% e notificacao pre-CDA para devedores de alta capacidade patrimonial versus adesao facilitada ao REFIS Social com parcelas limitadas a 10% da renda nas zonas vulneraveis.
* **Saneamento Contabil no ETL:** Algoritmo de filtragem hierarquica que expurgou 81% de duplicidades e convergiu os dados exatamente para os R$ 1,81 bilhao liquidos do orcamento municipal.
* **Protecao Formal do IPTU Social:** Imunizacao automatica de idosos, pessoas com deficiencia e pensionistas de baixa renda contra acoes de execucao judicial.

### 3. Como Construir essa Solucao: A Engenharia Passo a Passo (As 5 Sprints)
A solucao foi erguida de forma incremental e auditavel em cinco entregas oficiais:
* **Sprint 1 (Fundacao e Modelagem):** Levantamento de requisitos funcionais (RF01 a RF11) e nao-funcionais (RNF01 a RNF05), matriz MoSCoW, papeis ageis e contratos de dominio em Python 3.12+ com `decimal.Decimal` para garantir precisao monetaria centesimal estrita.
* **Sprint 2 (Estruturas em Memoria e Persistencia):** Implementacao de algoritmos classicos de alta performance — Tabela Hash para busca indexada de debitos em $O(1)$, Max-Heap binario para ordenacao logaritmica $O(\log n)$ dos maiores devedores e Grafo de vinculos socio-patrimoniais. Primeira camada de persistencia relacional com SQLite e criacao do modulo de seeds sintéticas.
* **Sprint 3 (Frontend Web e Ingestao de Dados):** Lançamento da aplicacao Frontend em React 18, Vite e Tailwind CSS (`sitrib-frontend`), desenvolvimento do coletor automatizado com rate-limiting, ingestao de 182.808 receitas do Portal Novo de Palmas, superacao da Armadilha 5.4, enriquecimento com dados do Censo IBGE e pipeline ETL em tres camadas com mascaramento LGPD.
* **Sprint 4 (Machine Learning, Microsservicos e Gemini ReAct):** Treinamento do classificador `Random Forest` com split temporal estrito sem vazamento de dados futuros, metricas de Fairness por subgrupo, migracao definitiva para PostgreSQL 16 conteinerizado com base 100% higienizada, organizacao em 4 microsservicos e integracao com a LLM Google Gemini via ciclo ReAct.
* **Sprint 5 (Governanca, Model Card, RIA e IPTU Social):** Redacao do Model Card oficial no padrao Mitchell et al. (2019), Relatorio de Impacto Algoritmico (RIA em 4 secoes), testes matematicos de paridade (*DIR* e *TPR*), guardrail etico no codigo protegendo o IPTU Social com 100% de testes aprovados, banner de consentimento de cookies e modal de termos de privacidade.

### 4. A Solucao Final: O Ecossistema Integrado de Producao
O resultado entregue e um ambiente de producao profissional que une microsservicos conteinerizados, modelos preditivos, governanca de dados e um orquestrador cognitivo:
* **Persistencia em PostgreSQL 16:** Gerenciado via Docker Compose com volume persistente e integridade referencial auditada (zero nulos, zero negativos).
* **4 Microsservicos Governamentais:** Isolados na pasta `src/apis/`, cada qual com escopo restrito por principio do menor privilegio (*Least Privilege Tool-Calling*).
* **Orquestrador Central ReAct com Gemini:** Nucleo inteligente que centraliza as chamadas de ferramentas, executa pensamento em 6 etapas e devolve respostas contextualizadas.
* **Respostas Ricas no Chat (Indicadores e Cards):** Emissao simultanea de texto fundamentado, badges de indicadores-chave e cards analiticos de negociacao e diagnostico.
* **Frontend MVP Completo:** Interface web com Mapa Territorial Leaflet georreferenciado nas 7 macrozonas de Palmas, grade de cards com calculo de liquidez e acessibilidade universal WCAG AAA (navegacao por comando de voz, leitor em audio e alto contraste).

---

## Como Funciona o Sistema com os Agentes

O SITRIB adota uma arquitetura multiagente governada pelo **Orquestrador Central (`OrquestradorAgentesService`)**, localizado em `src/services/orquestrador_agentes_service.py`.

```text
Usuario (Texto ou Voz no Chat)
          │
          ▼
Orquestrador Central ReAct (src/services/orquestrador_agentes_service.py)
   │ 1. Validacao de Parametros (Blind Inference LGPD)
   │ 2. Hipotese & Pensamento (Thought)
   │ 3. Invocacao Seletiva de Ferramentas (Action)
   ├──────────────────────────┬──────────────────────────┬──────────────────────────┐
   ▼                          ▼                          ▼                          ▼
Agente 1: Guardiao LGPD    Agente 2: Auditor Tributario  Agente 3: Inspetor Orcamento Agente 4: Capacidade & Fairness
(src/apis/auth_api)        (src/apis/tributario_api)     (src/apis/transparencia)     (src/apis/ia_predicao_api)
• Checagem de RBAC         • Carteira de R$ 1,08M        • 182k receitas do Portal    • Modelo Random Forest
• Anonimizacao estrita     • Max-Heap O(log n)           • Anti-Armadilha 5.4         • 7 Macrorregioes IBGE
• Sigilo Art. 198 CTN      • Protecao IPTU Social        • R$ 1,81 bilhao saneado     • Teto etico de 10% da renda
   │                          │                          │                          │
   └──────────────────────────┴──────────────────────────┴──────────────────────────┘
          │
          ├─► 4. Observacao dos Fatos Reais do PostgreSQL e IBGE
          ├─► 5. Revisao Critica de Nao-Confisco e Homologacao Humana
          │
          ▼
API do Google Gemini (gemini-3.1-flash-lite / ServicoGemini)
          │
          ▼
Resposta Estruturada para o Chat (Texto Fundamentado + Indicadores + Cards)
```

### O Catalogo dos 4 Agentes Estritos:

1. **Agente Guardiao LGPD (`src/apis/auth_api`):**
   * *Responsabilidade:* Gestao de perfis de operadores (RBAC), emissao de tokens seguros e aplicacao do protocolo de inferencia cega (*Blind Inference*).
   * *Regra Inegociavel:* Nenhum dado pessoal identificavel (Nome, CPF, Telefone ou E-mail) e transmitido para os modelos de IA preditivos ou generativos.

2. **Agente Auditor Tributario (`src/apis/tributario_api`):**
   * *Responsabilidade:* Diagnostico dos R$ 1.084.481,25 de divida ativa cadastrada no PostgreSQL (IPTU, ISSQN e Taxas) e organizacao da fila de cobranca via Max-Heap binario $O(\log n)$.
   * *Regra Inegociavel:* Exclusao sumaria de familias vulneraveis e inscritos no IPTU Social de qualquer acao coercitiva de ajuizamento.

3. **Agente Inspetor do Orcamento Municipal (`src/apis/transparencia_coleta_api`):**
   * *Responsabilidade:* Auditoria dos 182.808 registros contabeis do Portal Novo da Prefeitura de Palmas e aplicacao do filtro anti-duplicidade da Armadilha 5.4.
   * *Regra Inegociavel:* Nao acessa cadastros nominais de pessoas fisicas, atuando exclusivamente sobre contas publicas orcamentarias agregadas.

4. **Agente de Capacidade Contributiva & Fairness (`src/apis/ia_predicao_api`):**
   * *Responsabilidade:* Invocacao do classificador `Random Forest` serializado (`modelo_inadimplencia_v1.joblib`), cruzamento com a renda media censitaria das 7 macrozonas de Palmas e geracao de propostas de parcelamento viavel.
   * *Regra Inegociavel:* A parcela mensal de cobranca nao pode exceder o teto etico de 10% da renda familiar nas macrorregioes de alta vulnerabilidade (Jardins Aureny, Taquari e Taquaralto).

---

## O Laco ReAct Central e as Respostas com Indicadores e Cards

Ao receber qualquer comando ou pergunta pelo chat (`POST /api/v1/agentes/chat-assistente-fiscal`), o Orquestrador processa o **Ciclo ReAct em 6 Etapas Auditaveis**:

1. **Etapa 1 — Validacao de Parametros:** Extrai entidades mencionadas (bairros de Palmas, valores monetarios, tipos de tributo e intencao) sob mascara de protecao da LGPD.
2. **Etapa 2 — Hipotese & Pensamento (Thought):** O Orquestrador analisa o contexto e define formalmente quais dos 4 agentes devem ser acionados para responder com precisao.
3. **Etapa 3 — Acao & Invocacao de Ferramentas (Action):** Executa dinamicamente as ferramentas dos agentes de destino pelo principio do menor privilegio.
4. **Etapa 4 — Observacao dos Dados Fatuais (Observation):** Consolida os numeros e registros reais retornados pelo banco de dados PostgreSQL e indicadores do IBGE.
5. **Etapa 5 — Revisao Critica & Salvaguardas Eticas (Review):** Avalia os limites constitucionais da capacidade contributiva (Art. 145, §1º CF), nao-confisco (Art. 150, IV CF) e necessidade de homologacao pelo auditor fiscal humano (Art. 142 CTN e Art. 20 LGPD).
6. **Etapa 6 — Parecer Final Fundamentado (Final Answer):** Utiliza a conexao unificada com a API do Google Gemini para redigir o parecer executivo fundamentado em valores em reais (R$).

### Estruturas Visuais Retornadas no Chat:
Alem do parecer textual fundamentado, o Orquestrador entrega estruturas dinamicas renderizadas nativamente na interface:
* **Indicadores em Badges:** Metricas sintetizadas exibidas em destaque (ex: Divida Ativa sob Gestao: R$ 1.084.481,25; Receita Liquida Oficial: R$ 1,81 Bilhao; Renda Media Domiciliar IBGE: R$ 3.250,50/mes; Acuracia do Modelo: 100%).
* **Cards Analiticos:** Caixas visuais executivas contendo identificacao setorial, montante do debito, percentual de entrada exigido, prazos de parcelamento compativeis, teto etico de comprometimento de renda e parecer de conformidade juridica.

### Integracao Tecnica nos Repositorios:

1. **No Backend (`projetointegradorUFT`):**
   * `src/services/orquestrador_agentes_service.py`: Implementacao do Laco ReAct Central com `SYSTEM_PROMPT_ORQUESTRADOR` coordenando os 4 agentes estritos (Guardiao LGPD, Auditor Tributario, Inspetor do Orcamento e Capacidade & Fairness), conexao unificada com a API do Google Gemini via `ServicoGemini`, geracao dinamica de indicadores e cards analiticos, e fallback gracioso com dados censitarios para operacao continua offline.
   * `src/apis/ia_predicao_api/router.py`: Roteamento do endpoint oficial `POST /api/v1/agentes/chat-assistente-fiscal` diretamente para `orquestrador_agentes.executar_chat_react(...)`.
   * `src/apis/deps.py` e `src/repositories/postgres_repository.py`: Camada de contingencia transparente mantendo o sistema funcional tanto em PostgreSQL 16 conteinerizado quanto em demonstracao local.

2. **No Frontend (`sitrib-frontend`):**
   * `src/components/AgenteFlutuanteCopilot.tsx`: Tipos e estados atualizados para captura de indicadores e cards, renderizacao de badges de indicadores corporativos sutis e renderizacao de cards analiticos com valores em destaque e parecer fundamentado.
   * `src/pages/MacrorregioesView.tsx`: Integracao idêntica dos componentes visuais de indicadores e cards no chat territorial setorial da pagina de macrorregioes.

---

## Especificacao de Requisitos Funcionais (RF)

| ID | Requisito | Descricao | Criterio de Aceite Testavel |
| :--- | :--- | :--- | :--- |
| RF01 | Cadastro de Usuario | Registro de servidores e auditores com perfis restritos. | Validacao obrigatoria de e-mail institucional, tamanho de senha e CPF valido. |
| RF02 | Autenticacao | Controle de acesso via sessao com tokens protegidos. | Credenciais validas liberam acesso; credenciais invalidas bloqueiam e registram alerta. |
| RF03 | Perfis de Acesso (RBAC) | Diferenciacao de permissoes entre Administrador, Auditor e Consulta Publica. | Administrador e Auditor acessam dados restritos; Consulta Publica visualiza apenas agregados. |
| RF04 | Cadastro de Tributos | Gestao de tributos municipais (IPTU, ISS, Taxas de Alvaras). | Identificacao unívoca por categoria e aliquota em precisao decimal estrita. |
| RF05 | Calculo de Tributos | Calculo do montante devido aplicando aliquotas sobre a base de calculo. | Calculo com precisao decimal sem perdas de arredondamento de ponto flutuante. |
| RF06 | Simulacao de Reajuste | Simulacao de reajustes e impactos fiscais sem alterar dados historicos. | Aplicacao de taxa percentual sobre o exercicio, exibindo comparativo antes/depois. |
| RF07 | Comparacao de Cenarios | Comparacao de diferentes hipoteses de arrecadacao lado a lado. | Exibicao grafica e numerica de diferenca absoluta e percentual entre projecoes. |
| RF08 | Historico de Tarifas | Rastreabilidade de alteracoes em aliquotas e plantas de valores. | Gravacao imutavel de data, usuario responsavel e valor anterior/novo. |
| RF09 | Relatorio de Arrecadacao | Consolidacao fiscal por periodo, categoria e macrorregiao. | Agregacoes contabeis exportaveis nos formatos CSV e JSON. |
| RF10 | Painel de Indicadores | Metricas de liquidez, inadimplencia e volume total arrecadado. | Carregamento assincrono de dados higienizados e indicadores em tempo real. |
| RF11 | Log de Auditoria | Registro de todas as acoes sensiveis executadas por servidores e agentes. | Registro com timestamp UTC, identificador do operador e descricao da operacao. |

---

## Requisitos Nao-Funcionais (RNF)

| ID | Categoria | Descricao da Restricao | Metrica de Validacao |
| :--- | :--- | :--- | :--- |
| RNF01 | Backend | Desenvolvido na linguagem Python versao 3.12 ou superior. | Interpretador Python 3.12+ em conformidade estrita. |
| RNF02 | Portabilidade | Isolamento total de dependencias e configuracao modular. | Gestao estrita de dependencias via requirements.txt e conteinerizacao Docker. |
| RNF03 | Usabilidade | Interface fluida com acessibilidade universal inclusiva. | Conformidade com padroes de acessibilidade WCAG AAA (comando de voz e alto contraste). |
| RNF04 | Documentacao | Documentacao tecnica detalhada que assegure reprodutibilidade integral. | Guias detalhados de requisitos, arquitetura e historico de cada Sprint. |
| RNF05 | Seguranca | Protecao de credenciais e sigilo fiscal estrito. | Armazenamento de senhas com hashing criptografico e dados pessoais sob mascara LGPD. |

---

## Matriz de Priorizacao MoSCoW

* **Must Have:** RF01, RF02, RF03, RF04, RF05, RF06, RNF01, RNF02, RNF05.
* **Should Have:** RF07, RF08, RF10, RNF03, RNF04.
* **Could Have:** RF09, mapas territoriais interativos, assistente de navegacao por voz.
* **Won't Have:** Execucao automatica de cobranca judicial sem homologacao do auditor humano.

---

## Arquitetura Geral do Repositorio

```text
projetointegradorUFT/
├── docker-compose.yml                  # Orquestracao dos containers (postgres, backend, frontend)
├── Dockerfile.backend                  # Imagem conteinerizada do backend Python 3.12
├── requirements.txt                    # Dependencias consolidadas do ecossistema Python
├── schema.sql                          # DDL formal relacional do PostgreSQL 16
├── etl_sefin.py                        # Pipeline ETL orquestrado (Bronze, Prata, Ouro)
├── modelo.py                           # Modulo utilitario para predicoes
│
├── docs/                               # Documentacao tecnica e governanca
│   ├── MODEL_CARD.md                   # Model Card formal (Mitchell et al., 2019)
│   ├── RELATORIO_IMPACTO_ALGORITMICO.md# Relatorio de Impacto Algoritmico (RIA em 4 secoes)
│   ├── RIA.md                          # Copia de conveniencia do relatorio de impacto
│   ├── EXPLICACAO_DETALHADA_DO_SISTEMA.md
│   ├── MANUAL_SISTEMA_PRATICO.md
│   ├── arquitetura/                    # Analise evolutiva e comparativos
│   ├── guias_sprints/                  # Guias detalhados das Sprints 1 a 5
│   │   ├── Guia_Sprint_1.md
│   │   ├── Guia_Sprint_2.md
│   │   ├── Guia_Sprint_3.md
│   │   ├── Guia_Sprint_4.md
│   │   ├── Guia_Sprint_5.md
│   │   └── Apresentacao_Geral_Sprints.md
│   └── uml/                            # Diagramas de Casos de Uso, Classes, Sequencia e ER
│
├── models/                             # Modelos de Machine Learning serializados
│   └── modelo_inadimplencia_v1.joblib  # Classificador Random Forest treinado com split temporal
│
├── scripts/                            # Scripts de carga, baselines e auditoria
│   ├── sprint4_baseline.py             # Split temporal e avaliacao de modelos
│   ├── limpar_e_cruzar_dados.py        # Saneamento contabil das 182k receitas e cruzamento IBGE
│   ├── validar_e_repopular_banco.py    # Auditoria de integridade (zero nulos, zero negativos)
│   └── popular_banco.py                # Povoamento do banco relacional
│
├── seeds/                              # Geracao de dados simulados representativos
│   └── mock_data.py                    # DTOs, massa cadastral de Palmas e injecao de testes
│
├── src/                                # Codigo-fonte do backend
│   ├── api.py                          # Gateway principal da API REST (FastAPI)
│   ├── database.py                     # Configuracao do pool SQLAlchemy e conexoes
│   ├── apis/                           # Microsservicos com Agentes Especializados
│   │   ├── auth_api/                   # Microsservico 1: Agente Guardiao LGPD
│   │   ├── tributario_api/             # Microsservico 2: Agente Auditor Tributario e Max-Heap
│   │   ├── transparencia_coleta_api/   # Microsservico 3: Agente Inspetor do Orcamento
│   │   └── ia_predicao_api/            # Microsservico 4: Agente de Capacidade & Fairness
│   ├── estruturas/                     # Estruturas de dados em memoria
│   │   ├── fila_cobranca.py            # Max-Heap binario O(log n)
│   │   ├── grafo.py                    # Grafo de vinculos socio-patrimoniais
│   │   └── tabela_hash.py              # Tabela Hash O(1) com encadeamento
│   ├── repositories/                   # Persistencia relacional com contingencia transparente
│   │   ├── postgres_repository.py
│   │   └── sqlite_repository.py
│   └── services/                       # Servicos de negocio e orquestracao
│       ├── gemini_service.py           # Conexao com API Google Gemini e fallback
│       ├── orquestrador_agentes_service.py # Orquestrador Central ReAct com Cards e Indicadores
│       └── predicao_service.py         # Inferencia do modelo Random Forest serializado
│
├── tests/                              # Suite abrangente de testes automatizados
│   ├── test_tributo.py                 # Precisao decimal e regras de aliquotas
│   ├── test_usuario.py                 # Seguranca e hash de senhas
│   ├── test_tabela_hash.py             # Testes de busca em tempo medio O(1)
│   ├── test_fila_cobranca.py           # Testes de ordenacao no Max-Heap
│   ├── test_grafo.py                   # Relacionamento de redes em grafo
│   ├── test_busca_validacao.py         # Testes de integracao e dossie fiscal
│   └── test_iptu_social_fairness.py    # Testes de regressao etica do IPTU Social
│
└── frontend/                           # Aplicacao Web desacoplada (sitrib-frontend)
    ├── src/
    │   ├── App.tsx                     # Roteamento e gerenciamento de abas
    │   ├── components/                 # Componentes de interface, mapas e acessibilidade
    │   │   ├── MapaPalmasReal.tsx      # Mapa geoespacial interativo em Leaflet
    │   │   ├── CardsImoveisAnalitico.tsx# Cards com liquidez e filtros por macrorregiao
    │   │   ├── AgenteFlutuanteCopilot.tsx# Copilot ReAct flutuante com Cards e Indicadores
    │   │   ├── AcessibilidadeBar.tsx   # Acessibilidade universal WCAG AAA
    │   │   ├── CookieConsentBanner.tsx # Banner de consentimento e gestao de cookies LGPD
    │   │   └── TermosPrivacidadeModal.tsx# Modal formal de governanca e sigilo fiscal
    │   └── pages/                      # Visoes consolidadas do sistema
    │       ├── Dashboard.tsx           # Indicadores gerais de arrecadacao
    │       ├── MacrorregioesView.tsx   # Analise territorial das 7 macrozonas com chat ReAct
    │       └── CapacidadeFairnessView.tsx# Painel de solvencia e justiça fiscal
```

---

## Resumo Tecnico Consolidado das 5 Sprints

| Dimensao | Sprint 1 (Set/26) | Sprint 2 (Out/26) | Sprint 3 (Out-Nov/26) | Sprint 4 (Nov/26) | Sprint 5 (Nov/26 - Final) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Arquitetura** | Esqueleto modular em camadas | Modulos desacoplados com Repository Pattern | Monolito FastAPI + Frontend React 18 | 4 Microsservicos conteinerizados via Docker Compose | Orquestrador Central ReAct coordenando os 4 microsservicos |
| **Persistencia** | Apenas em memoria (sem banco) | SQLite local persistente (`sitrib.db`) | SQLite + Camadas ETL (Bronze, Prata, Ouro) | PostgreSQL 16 Conteinerizado com volume persistente | PostgreSQL 16 com campos de protecao social e contingencia |
| **Interface (UI)** | Terminal CLI demonstrativo | Terminal CLI com execucao de estruturas | Web React inicial com Dashboard basico | MVP Completo com Mapa Leaflet e Acessibilidade WCAG | Interface completa com Cards Analiticos e Badges de Indicadores |
| **Origem dos Dados** | Tipos nativos do Python | 4 seeds simuladas piloto (R$ 32,4k) | 182k receitas do Portal Novo + Censo IBGE | Base 100% higienizada (zero nulos, zero negativos) | Base higienizada com sinalizacao de IPTU Social vulneravel |
| **Estruturas de Dados**| Nenhuma | Hash $O(1)$, Max-Heap $O(\log n)$, Grafo | Estruturas integradas a endpoints REST | Orquestracao das estruturas nos Microsservicos | Max-Heap com exclusao mandatoria de beneficiarios sociais |
| **Inteligencia Artificial**| Nenhuma | Nenhuma | Engenharia de Atributos e agregacoes | Random Forest Classifier + Gemini LLM ReAct | Model Card (Mitchell), RIA (4 secoes), Fairness e ReAct unificado |
| **Conformidade LGPD** | Nao abordada | Diretrizes conceituais iniciais | Mascaramento de dados sensiveis no ETL | Autenticacao RBAC e Blind Inference no agente | Conformidade integral: Model Card, RIA, Cookies e Termos |

---

## Status do Projeto

* **Sprint 1 — Fundacao, Requisitos e Contratos Base:** Concluida
* **Sprint 2 — Estruturas de Dados Avancadas e Persistencia:** Concluida
* **Sprint 3 — Frontend Web, Conexao de APIs e Pipeline ETL:** Concluida
* **Sprint 4 — Machine Learning, Microsservicos, Gemini e MVP:** Concluida
* **Sprint 5 — Governanca Etica, Model Card, Fairness e IPTU Social:** Concluida

---

## Indice da Documentacao Tecnica do Repositorio

Para aprofundamento nos modulos e entregas especificas, consulte a documentacao dedicada na pasta `docs/`:

* **Documentacao Final e Portfolio Consolidado (Sprints 1 a 5):**
  * [Documentacao Final Consolidada (Markdown)](./docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.md)
  * [Documentacao Final Consolidada (PDF Institucional)](./docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.pdf)
* **Governanca e Modelos:**
  * [Model Card Oficial do Classificador](./docs/MODEL_CARD.md)
  * [Relatorio de Impacto Algoritmico (RIA)](./docs/RELATORIO_IMPACTO_ALGORITMICO.md)
* **Guias Executivos de Cada Sprint:**
  * [Guia de Apresentacao da Sprint 1](./docs/guias_sprints/Guia_Sprint_1.md)
  * [Guia de Apresentacao da Sprint 2](./docs/guias_sprints/Guia_Sprint_2.md)
  * [Guia de Apresentacao da Sprint 3](./docs/guias_sprints/Guia_Sprint_3.md)
  * [Guia de Apresentacao da Sprint 4](./docs/guias_sprints/Guia_Sprint_4.md)
  * [Guia de Apresentacao da Sprint 5](./docs/guias_sprints/Guia_Sprint_5.md)
  * [Roteiro Geral Consolidado das Sprints](./docs/guias_sprints/Apresentacao_Geral_Sprints.md)
* **Arquitetura e Requisitos:**
  * [Comparativo Arquitetural Antes vs Depois](./docs/arquitetura/arquitetura_antes_depois.md)
  * [Manual Pratico do Sistema](./docs/MANUAL_SISTEMA_PRATICO.md)
  * [Explicacao Detalhada do Sistema e Componentes](./docs/EXPLICACAO_DETALHADA_DO_SISTEMA.md)
