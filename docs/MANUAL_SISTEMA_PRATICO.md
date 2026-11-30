# Manual Pratico do SITRIB — Funcionamento do Sistema, Agentes de IA, Ciclo ReAct e Guia das Ferramentas

**Sistema de Inteligencia Tributaria (SITRIB) — Prefeitura Municipal de Palmas / SEFIN**  
**Projeto Integrador: Inteligencia Tributaria e Engenharia de Software — UFT**  
**Autoria:** Adriel Morais (PO), Gabriel Lopes (SM), Joao Pedro Figueredo (Dev), Rayssa de Oliveira (Dev)  

---

## 1. Como o Sistema Funciona na Pratica (Fluxo Operacional)

O SITRIB e uma plataforma web voltada para a auditoria tributaria, recuperacao eficiente de creditos fiscais e promocao da justica fiscal. O fluxo operacional integra tres camadas:

```mermaid
flowchart TD
    subgraph Frontend["1. Camada de Apresentacao (Frontend React 18 / Vite / Tailwind)"]
        UI["Interface Web<br/>Painel, Fila, Dossie, Mapa Leaflet, Cards e Copilot"]
    end

    subgraph Backend["2. Camada de Orquestracao e Microsservicos (FastAPI / Python 3.12)"]
        GW["API Gateway Central"]
        A1["auth_api • Agente Guardiao LGPD"]
        A2["tributario_api • Agente Auditor Tributario"]
        A3["transparencia_coleta_api • Agente Inspetor do Orcamento"]
        A4["ia_predicao_api • Agente Capacidade & Fairness"]
    end

    subgraph Inteligencia["3. Camada de Inteligencia e Persistencia"]
        DB[(PostgreSQL 16 Multi-Container<br/>Divida Ativa e 182k Receitas Reais)]
        ML["Random Forest Classifier (.joblib)<br/>Scoring de Inadimplencia e Recuperabilidade"]
        LLM["Google Gemini LLM<br/>Raciocinio Generativo com Ciclo ReAct"]
    end

    UI <-->|HTTP REST / JSON / JWT| GW
    GW --> A1 & A2 & A3 & A4
    A1 & A2 & A3 & A4 <--> DB
    A4 <--> ML
    A4 <--> LLM
```

### O Ciclo de Execucao no Sistema:
1. O usuario (Auditor, Gestor ou Cidadao) seleciona uma ferramenta na interface ou envia uma consulta no Assistente Flutuante (`Ctrl + K`).
2. A requisicao e encaminhada ao API Gateway do FastAPI (`/api/v1/...`).
3. O Gateway despacha a requisicao para o servico responsavel ou para o Orquestrador Central ReAct.
4. Os agentes realizam a consulta a base relacional PostgreSQL 16, executam algoritmos em memoria (Max-Heap, Tabela Hash, Random Forest) ou invocam a API do Google Gemini.
5. A resposta retorna estruturada com parecer executivo, badges de indicadores e cards analiticos.

---

## 2. Os 4 Agentes Especializados: Atribuicoes e Ferramentas

Os agentes seguem o principio do menor privilegio (*Least Privilege Tool-Calling*), no qual cada agente opera exclusivamente sobre seu escopo de microsservico:

```mermaid
flowchart LR
    subgraph AG1["Agente Guardiao LGPD"]
        F1["src/apis/auth_api"]
        T1["tool_verificar_permissao_consulta<br/>tool_auditar_conformidade_lgpd"]
    end

    subgraph AG2["Agente Auditor Tributario"]
        F2["src/apis/tributario_api"]
        T2["tool_extrair_prioridades_heap<br/>tool_auditar_anomalias_multas<br/>tool_diagnosticar_carteira"]
    end

    subgraph AG3["Agente Inspetor do Orcamento"]
        F3["src/apis/transparencia_coleta_api"]
        T3["tool_auditar_receitas_portal_novo<br/>tool_eliminar_armadilha_5_4<br/>tool_sincronizar_coleta"]
    end

    subgraph AG4["Agente Capacidade & Fairness"]
        F4["src/apis/ia_predicao_api"]
        T4["tool_avaliar_quem_pode_pagar<br/>tool_mapear_estrategia_por_regiao<br/>tool_responder_chat_assistente_fiscal"]
    end
```

### 1. Agente Guardiao LGPD & Identidade (`auth_api`)
* **Missao:** Assegurar a seguranca de acesso, autenticacao e conformidade juridica com a LGPD e o Art. 198 do CTN (Sigilo Fiscal).
* **Ativacao:** No controle de sessoes e consultas cadastrais, aplicando a inferencia cega (*Blind Inference*) para mascarar dados pessoais (`***.456.789-**`) perante operadores sem prerrogativa fiscal.
* **Ferramentas Estritas:** `tool_verificar_permissao_consulta` e `tool_auditar_conformidade_lgpd`.

### 2. Agente Auditor Tributario (`tributario_api`)
* **Missao:** Monitorar o estoque da Divida Ativa municipal, ordenar devedores por urgencia e sanear encargos abusivos.
* **Ativacao:** Na ordenacao da Fila de Cobranca via Max-Heap binario $O(\log n)$ e no saneamento de multas e encargos moratorios desarrazoados para propiciar acordos de conciliacao (Art. 142 CTN).
* **Ferramentas Estritas:** `tool_extrair_prioridades_heap` e `tool_diagnosticar_carteira_iptu_issqn`.

### 3. Agente Inspetor do Orcamento (`transparencia_coleta_api`)
* **Missao:** Auditar os 182.808 registros contabeis do Portal Novo da Prefeitura de Palmas e eliminar distorcoes da Armadilha Contabil 5.4.
* **Ativacao:** Na auditoria da receita publica municipal, demonstrando que a arrecadacao liquida real do municipio e de R$ 1,81 bilhao.
* **Ferramentas Estritas:** `tool_auditar_receitas_portal_novo` e `tool_eliminar_dupla_contagem_contabil`.

### 4. Agente de Capacidade Contributiva & Fairness (`ia_predicao_api`)
* **Missao:** Aplicar o principio constitucional da Capacidade Contributiva (Art. 145, §1º da CF), proteger cidadaos vulneraveis e acionar a predicao de insolvencia.
* **Ativacao:** No cruzamento do valor venal com a renda censitaria do IBGE e na geracao de planos de parcelamento viaveis balizados pelo teto etico de 10% da renda.
* **Ferramentas Estritas:** `tool_avaliar_quem_pode_pagar_com_fairness`, `tool_mapear_estrategia_por_regiao_palmas` e `tool_responder_chat_assistente_fiscal`.

---

## 3. Gestao da API Key e o Raciocinio ReAct com Gemini

O orquestrador do SITRIB implementa a integracao com modelos de linguagem com dados reais e auditaveis.

### 3.1. Gerenciamento Seguro de Credenciais
* A credencial da API do Google Gemini e mantida exclusivamente nas variaveis de ambiente do servidor backend (`.env`).
* O servico `ServicoGemini` inicializa a comunicacao via SDK oficial em tempo de execucao.
* A chave nunca e exposta ao cliente web ou enviada em requisicoes do navegador.
* O sistema conta com mecanismo gracioso de contingencia com dados censitarios para garantir resposta ininterrupta mesmo em ambientes offline.

---

### 3.2. O Laço ReAct em 6 Etapas

Ao receber uma consulta fiscal pelo endpoint `POST /api/v1/agentes/chat-assistente-fiscal`, o orquestrador executa o ciclo ReAct em seis fases:

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Auditor / Gestor
    participant Copilot as Copilot Frontend (Ctrl+K)
    participant Orquestrador as Orquestrador Central ReAct
    participant DB as PostgreSQL 16 & IBGE
    participant Gemini as Google Gemini API

    Auditor->>Copilot: Envia consulta em linguagem natural
    Copilot->>Orquestrador: POST /api/v1/agentes/chat-assistente-fiscal
    Note over Orquestrador: 1. Validacao de Parametros e Mascaramento LGPD
    Note over Orquestrador: 2. Hipotese e Pensamento (Thought)
    Orquestrador->>DB: 3. Acao: Consulta debitos e dados censitarios (Action)
    DB-->>Orquestrador: Retorna registros faticos (Observation)
    Note over Orquestrador: 4. Consolidacao dos Fatos Reais
    Note over Orquestrador: 5. Revisao Critica: Nao-Confisco e Limites Eticos (Review)
    Orquestrador->>Gemini: 6. Envio de Contexto Enriquecido (RAG)
    Gemini-->>Orquestrador: Devolve Parecer Fundamentado
    Orquestrador-->>Copilot: Retorna Parecer + Badges de Indicadores + Cards
    Copilot-->>Auditor: Renderiza Parecer, Indicadores e Cards no Chat
```

* **Etapa 1 — Validacao de Parametros:** Sanitizacao das entidades sob regras de sigilo fiscal da LGPD.
* **Etapa 2 — Hipotese e Pensamento (Thought):** Analise do cenario socioeconomico do contribuinte ou macrorregiao consultada.
* **Etapa 3 — Acao (Action):** Disparo seletivo das ferramentas dos 4 microsservicos.
* **Etapa 4 — Observacao (Observation):** Avaliacao dos registros cadastrais e dos limites de custo de ajuizamento.
* **Etapa 5 — Revisao Critica (Review):** Verificacao das salvaguardas constitucionais de capacidade contributiva e nao-confisco.
* **Etapa 6 — Parecer Final (Final Answer):** Redacao do parecer técnico acompanhado da emissao de indicadores e cards analiticos.

---

## 4. Guia Funcional das Ferramentas do Sistema

| Ferramenta / Aba | Area | Finalidade Operacional | Publico-Alvo |
| :--- | :---: | :--- | :--- |
| **Painel Geral** (`Dashboard`) | Auditoria | Visao executiva da arrecadacao liquida (R$ 1,81 bilhao), estoque da divida ativa (R$ 1,08 milhao) e taxa de inadimplencia da capital. | Auditores e Gestores |
| **Fila de Cobranca** (`FilaCobrancaView`) | Auditoria | Ordenacao dinamica pelo algoritmo Max-Heap binario O(log n), priorizando grandes devedores solventes com exclusao automatica de inscritos no IPTU Social. | Auditores Fiscais |
| **Revisao de Multas** (`MultasRevisaoView`) | Auditoria | Deteccao de encargos moratorios desproporcionais e calculo do valor saneado para conciliacao extrajudicial (Art. 142 CTN). | Auditores e Gestores |
| **Dossie CPF / Imovel** (`BuscaFiscal`) | Auditoria | Consulta cadastral 360 graus por CPF, CNPJ ou Inscricao Imobiliaria, com mascaramento de dados sensiveis sob a LGPD. | Todos os perfis |
| **Macrorregioes Palmas** (`MacrorregioesView`) | Inteligencia | Analise territorial com mapa Leaflet, grade de cards de imoveis com liquidez patrimonial e assistente setorial integrado. | Auditores e Gestores |
| **Capacidade e Negociacao** (`CapacidadeFairnessView`) | Inteligencia | Painel de justica fiscal que segmenta grandes devedores de familias vulneraveis amparadas pelo REFIS Social. | Auditores e Gestores |
| **Assistentes Fiscais IA** (`AgentesView`) | Inteligencia | Painel executivo para inspecao de ferramentas ativas e logs operacionais dos 4 microsservicos de agentes. | Auditores e Gestores |
| **Receitas Municipais** (`ReceitasPrefeituraView`) | Transparencia | Painel de transparencia com os 182.808 registros contabeis do Portal Novo saneados contra a Armadilha 5.4. | Todos os perfis |
| **Simulador de Reajuste** (`SimuladorTributario`) | Transparencia | Simulacao parametrica de impactos na arrecadacao decorrentes de variacao de aliquotas e indices municipais. | Todos os perfis |
| **Assistente Fiscal IA** (`AgenteFlutuanteCopilot`) | Global | Copilot flutuante global (`Ctrl + K`) com navegacao assistida e consultoria generativa com cards e indicadores. | Todos os perfis |

---

## 5. Consolidacao e Padronizacao da Interface

A interface do usuario passou por um processo de saneamento e consolidacao:
* Telas preliminares de prototipacao foram substituidas pelas interfaces definitivas de *Macrorregioes* e *Capacidade & Negociacao*.
* Todos os paineis adotam terminologia fazendaria oficial da SEFIN de Palmas.
* Botoes de alternancia de perfil e retorno estao integrados de forma visivel na barra superior de acessibilidade e no menu de navegacao.
