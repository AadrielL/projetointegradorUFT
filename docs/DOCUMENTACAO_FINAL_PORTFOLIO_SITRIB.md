# UNIVERSIDADE FEDERAL DO TOCANTINS (UFT)
**Bacharelado Interdisciplinar em Inteligência Artificial — BIINAR**  
**Eixo II — Projeto Integrador: Inteligência Tributária (SEFIN Palmas-TO) | Período 2026/2**

# DOCUMENTAÇÃO FINAL E PORTFÓLIO CONSOLIDADO — SITRIB (SPRINTS 1 A 5)
**Sistema Integrado de Inteligência Tributária com Microsserviços, Orquestrador ReAct (Google Gemini), Fairness e Proteção do IPTU Social**

> **🌐 Aplicação Web / Portfólio Online em Produção:** [`https://sitrib-novo.srv2141829.hstgr.cloud/`](https://sitrib-novo.srv2141829.hstgr.cloud/)  
> **💻 Repositório Oficial (Backend, Microsserviços, IA e Docs):** [`https://github.com/gabriellopes25-ribeiro/projetointegradorUFT`](https://github.com/gabriellopes25-ribeiro/projetointegradorUFT) *(fork sincronizado do PO: [`AadrielL/projetointegradorUFT`](https://github.com/AadrielL/projetointegradorUFT))*  
> **🎨 Repositório do Frontend Desacoplado (React 19 + TypeScript + Vite + Tailwind CSS v4):** [`https://github.com/AadrielL/sitrib-frontend`](https://github.com/AadrielL/sitrib-frontend)

---

## Ficha Institucional e Links Oficiais do Portfólio

| Item | Detalhamento Oficial |
|---|---|
| **Sistema / Produto** | **SITRIB** — Sistema Integrado de Inteligência Tributária (Priorização da Cobrança da Dívida Ativa de Palmas-TO — Opção D) |
| **Instituição / Curso** | Universidade Federal do Tocantins (UFT) — Bacharelado Interdisciplinar em Inteligência Artificial (BIINAR), Câmpus de Palmas |
| **Coordenação Acadêmica** | Prof. Dr. David Nadler Prata |
| **Órgão Destinatário (Acadêmico)** | Secretaria Municipal de Finanças de Palmas-TO (SEFIN Palmas) |
| **Site / Portfólio Online (Frontend)** | [`https://sitrib-novo.srv2141829.hstgr.cloud/`](https://sitrib-novo.srv2141829.hstgr.cloud/) |
| **Repositório Backend & Documentação** | [`https://github.com/gabriellopes25-ribeiro/projetointegradorUFT`](https://github.com/gabriellopes25-ribeiro/projetointegradorUFT) *(sincronizado com [`AadrielL/projetointegradorUFT`](https://github.com/AadrielL/projetointegradorUFT))* |
| **Repositório Frontend (React / Vite)** | [`https://github.com/AadrielL/sitrib-frontend`](https://github.com/AadrielL/sitrib-frontend) |
| **Equipe Executora** | • **Adriel Morais** (`2026112033`, `@AadrielL`) — Product Owner (PO), Microsserviços, Orquestrador ReAct, IPTU Social & Frontend/LGPD<br>• **Gabriel Lopes** (`2026111910`, `@gabriellopes25-ribeiro`) — Scrum Master (SM), Engenharia de Features, Split Temporal & Model Card<br>• **Rayssa de Oliveira Santos** (`2026111525`, `@rayssa-oliveira05`) — Scoring de Recuperabilidade, Fairness (`DIR`/`TPR`) & RIA<br>• **João Pedro Figueredo da Cunha** (`2026112216`, `@406561`) — Pipeline ETL Medalhão, Modelagem ML & Testes Éticos<br>• **Samuel Jacó** (`@samueljaco`) — Integrante convidado (Apoio em diagnóstico de APIs e inventário LGPD) |
| **Status Consolidado** | Sprints 1 a 5 concluídas; **4 microsserviços FastAPI + PostgreSQL 16 + Frontend React/Leaflet** publicados em produção no endereço oficial |

---

## 1. Guia Rápido de Acesso e Demonstração no Site Online

O portfólio web em produção do **SITRIB** encontra-se disponível para acesso imediato pela banca avaliadora e pelo público em:  
👉 **[https://sitrib-novo.srv2141829.hstgr.cloud/](https://sitrib-novo.srv2141829.hstgr.cloud/)**

### 1.1. Autenticação Tripla (`Login.tsx`) e Conformidade LGPD
Na tela inicial do site, a equipe implementou:
1. **Três modos de entrada:** Login institucional por **E-mail ou CPF**, **Login Único Gov.br** (validação de vínculo servidor da SEFIN vs. cidadão contribuinte, com selos `Ouro`, `Prata` e `Bronze`) e **Cadastro de Contribuinte** com *checkbox* impeditivo de aceite aos **Termos de Uso e Política de Privacidade LGPD** (`TermosPrivacidadeModal.tsx`).
2. **Gestão de Cookies (`CookieConsentBanner.tsx`):** Notificação interativa para escolha granular entre *"Apenas Essenciais"* e *"Concordar e Aceitar"*, com persistência local.
3. **Acessos Diretos de Homologação (1-Clique) e Credenciais:**

| Perfil de Homologação (`Login.tsx`) | Identificador (CPF / E-mail) | Senha | Escopo de Acesso (RBAC) |
|---|---|---|---|
| **Auditor Fiscal (Adriel)** | `0865743101` | `109924303` | Painel Geral, Fila Max-Heap, Revisão de Multas, Dossiê e Central dos 4 Agentes IA |
| **Gestor Tributário (Diretoria SEFIN)** | `gestor@sefin.palmas.to.gov.br` | `sefin123` | Visão executiva por macrorregiões, Capacidade & Fairness e Arrecadação |
| **Cidadão Contribuinte (Trava LGPD)** | `carlos.siqueira@email.com` *(CPF `123.456.789-01`)* | `cidadao123` | Acesso restrito exclusivamente ao próprio Dossiê Fiscal (Sigilo Art. 198 CTN), Transparência e Simulador |

### 1.2. Roteiro pelas 9 Telas Operacionais, Copilot ReAct e Acessibilidade WCAG AAA
O frontend (`AadrielL/sitrib-frontend`, construído em **React 19 + TypeScript + Vite 8 + Tailwind CSS v4**) oferece **9 visões funcionais**, além de dois recursos globais presentes em todas as telas:

1. **Painel Geral (`Dashboard.tsx`):** Indicadores macrofiscais de Palmas-TO — receita líquida oficial saneada de **R$ 1,81 bilhão** (após filtro da Armadilha Contábil 5.4 sobre **182.808** registros), carteira piloto de dívida ativa (**R$ 1.084.481,25**), composição por tributo (IPTU, ISSQN e Taxas) e indicadores do Censo IBGE (**313.349 habitantes** e renda média de **R$ 3.250,50**).
2. **Fila de Cobrança Prioritária (`FilaCobrancaView.tsx`):** Ordenação dinâmica por **Max-Heap binário ($O(\log n)$)** priorizando grandes devedores solventes e **excluindo automaticamente** beneficiários protegidos do IPTU Social.
3. **Revisão de Multas e Defesa Previa (`MultasRevisaoView.tsx`):** Saneamento de encargos moratórios superiores a `100%` do tributo original (Art. 142 CTN e Art. 20 LGPD) para conciliação e desjudicialização.
4. **Dossiê Fiscal Unificado (`BuscaFiscal.tsx`):** Consulta 360º por CPF, CNPJ ou Inscrição Imobiliária (CCI) com mascaramento automático (*Blind Inference*) fora do perfil de auditor.
5. **Macrorregiões Palmas (`MacrorregioesView.tsx`):** Mapa vetorial interativo em **Leaflet** (`MapaPalmasReal.tsx`), demonstrativo de médias e totais das macrorregiões de Palmas, grade analítica de imóveis (`CardsImoveisAnalitico.tsx`), projeções 2026–2030 e chat territorial integrado.
6. **Capacidade & Justiça Fiscal (`CapacidadeFairnessView.tsx`):** Estratégia bifurcada comparando conciliação extrajudicial com entrada de `20%` (alta solvência no Plano Diretor/Orla) versus **REFIS Social** com teto ético de **10% da renda familiar** nas macrorregiões vulneráveis.
7. **Central dos Assistentes Fiscais (`AgentesView.tsx`):** Painel de auditoria dos **4 Agentes Especializados de microsservico**, pareceres individuais e **leitor/auditor multimodal de documentos PDF** com Google Gemini e `pypdf`.
8. **Receitas da Prefeitura (`ReceitasPrefeituraView.tsx`):** Portal de transparência com os **182.808 lançamentos contábeis** extraídos do Portal Novo da Prefeitura de Palmas (NUCLEOGOV).
9. **Simulador Tributário (`SimuladorTributario.tsx`):** Simulação paramétrica de alíquotas e cenários de arrecadação para IPTU e ISSQN sem alterar a base produtiva.
* **Recursos Globais:**
  * **Assistente Flutuante Copilot ReAct (`AgenteFlutuanteCopilot.tsx` — `Ctrl + K`) & Agente Guia por Voz:** Aciona o ciclo ReAct de 6 etapas via endpoint `POST /api/v1/agentes/chat-assistente-fiscal`, retornando pareceres fundamentados em reais (R$), *badges* de indicadores, *cards* analíticos, comandos de navegação por voz e transcrição multimodal de áudio.
  * **Barra de Acessibilidade Universal WCAG AAA (`AcessibilidadeBar.tsx`):** Comando de voz (`Alt + V`), leitor de tela em áudio (`Alt + L`), modo alto contraste (`Alt + C`), redimensionamento tipográfico (`80%` a `150%`) e layout responsivo mobile com *sidebar drawer*.

---

## 2. Arquitetura Multiagente, Microsserviços e Consolidação (Sprints 1 a 5)

### 2.1. Sprint 1 — Engenharia de Requisitos e Contratos de Domínio
* **Escopo:** Definição de **11 Requisitos Funcionais (`RF01`–`RF11`)**, **5 Requisitos Não Funcionais (`RNF01`–`RNF05`)**, matriz MoSCoW, papéis Scrum, diagramas UML em [`docs/uml/`](./uml/) e contratos em Python 3.12+ com `decimal.Decimal` para precisão monetária estrita.

### 2.2. Sprint 2 — Estruturas de Dados Clássicas e Persistência Inicial
* **Estruturas em Memória (`src/estruturas/`):**
  * **Tabela Hash (`tabela_hash.py`):** Indexação e consulta cadastral de débitos em tempo médio $O(1)$.
  * **Max-Heap Binário (`fila_cobranca.py`):** Fila de prioridade em $O(\log n)$ para ordenação de créditos tributários por recuperabilidade.
  * **Grafo de Relações (`grafo.py`):** Mapeamento de vínculos sócio-patrimoniais entre contribuintes e imóveis.
* **Persistência:** Primeira camada relacional em SQLite (`src/repositories/sqlite_repository.py`) e massa inicial de dados (`seeds/mock_data.py`).

### 2.3. Sprint 3 — Frontend React, Coleta Oficial, Armadilha 5.4 e Pipeline ETL
* **Saneamento da Armadilha Contábil 5.4 (`scripts/limpar_e_cruzar_dados.py`, `etl_sefin.py`):** Ao ingerir **182.808** registros do Portal Novo da Prefeitura de Palmas (NUCLEOGOV) via [`src/coleta/coletor_prefeitura.py`](../src/coleta/coletor_prefeitura.py), a equipe identificou duplicidade acumulada de rubricas sintéticas, analíticas e deduções intraorçamentárias que inflavam o total bruto para mais de `R$ 9,8 bilhões`. O filtro hierárquico no ETL expurgou `81%` das duplicidades e convergiu exatamente para a receita líquida oficial de **R$ 1,81 bilhão** (`R$ 1.810.016.926,07`).
* **Enriquecimento Censitário IBGE (`src/enriquecimento/integracao_ibge.py`):** Cruzamento com os indicadores de Palmas/TO (município `1721000`, `313.349` habitantes e renda média das macrorregiões) e mascaramento LGPD nas camadas Bronze, Prata e Ouro.
* **Lançamento do Frontend Desacoplado (`sitrib-frontend`):** Interface em React/Vite/Tailwind comunicando-se via API REST.

### 2.4. Sprint 4 — Machine Learning, PostgreSQL 16, 4 Microsserviços e Orquestrador ReAct
* **Modelo Preditivo `SITRIB-Recupera v1.0` (`models/modelo_inadimplencia_v1.joblib`):** Classificador **Random Forest** treinado com split temporal estrito *anti-data leakage* (`2021–2023` treino / `2024` teste; `scripts/sprint4_baseline.py`), alcançando no teste temporal: **Acurácia `84,2%`**, **Precisão `81,6%`**, **Recall `87,4%`** (priorizado para reduzir falsos negativos de grandes devedores solventes) e **ROC-AUC `0,885`**.
* **Arquitetura em 4 Microsserviços FastAPI (`src/apis/`) + PostgreSQL 16 (`docker-compose.yml`, `schema.sql`):**
  1. **`auth_api` — Agente Guardião LGPD (`agente_guardiao_lgpd.py`):** RBAC, autenticação CPF/Senha e Gov.br com checagem de vínculo servidor vs. cidadão, e *Blind Inference* (bloqueando nome, CPF, telefone e e-mail dos modelos).
  2. **`tributario_api` — Agente Auditor Tributário (`agente_auditor_tributario.py`):** Gestão da carteira de dívida ativa (`R$ 1.084.481,25`), Max-Heap $O(\log n)$, revisão de multas (Art. 142 CTN) e guardrail do IPTU Social.
  3. **`transparencia_coleta_api` — Agente Inspetor do Orçamento (`agente_inspetor_orcamento.py`):** Auditoria dos `182.808` registros do Portal Novo e prevenção contínua contra duplicidades da Armadilha 5.4.
  4. **`ia_predicao_api` — Agente de Capacidade & Fairness (`agente_capacidade_fairness.py`):** Inferência no modelo `Random Forest`, cruzamento com renda média IBGE e aplicação do teto ético de comprometimento de renda (`10%` a `12%`).
* **Orquestrador Central ReAct com Google Gemini (`src/services/orquestrador_agentes_service.py` + `gemini_service.py`):** Processa requisições do chat (`POST /api/v1/agentes/chat-assistente-fiscal`) em **6 etapas auditáveis** (*Validação de Parâmetros → Thought → Action → Observation → Revisão Crítica / Não-Confisco → Final Answer com Gemini 3.1 Flash-Lite*), retornando parecer fundamentado em R$, *badges* e *cards* analíticos.

### 2.5. Sprint 5 — Governança, Model Card, Fairness, RIA e Proteção do IPTU Social
* **E1 — Model Card Completo ([`docs/MODEL_CARD.md`](./MODEL_CARD.md)):** Seguindo o padrão **Mitchell et al. (2019)**, detalha `SITRIB-Recupera v1.0`, usos pretendidos, **4 usos proibidos** (cobrança coercitiva de vulneráveis, decisões 100% automatizadas sem auditor humano, uso de variáveis sensíveis e publicização vexatória), métricas globais e desagregação por macrorregião:

| Macrorregião de Palmas (`MODEL_CARD.md`) | Renda Média (IBGE) | Precisão | Recall | Taxa de Falsos Positivos (FPR) | Status Ético |
|---|---:|---:|---:|---:|---|
| **Plano Diretor Sul / Orla** | `R$ 5.800,00` | `85,2%` | `89,1%` | `11,2%` | Padrão Comercial |
| **Distrito Industrial / TO-050** | `R$ 5.900,00` | `88,4%` | `91,0%` | `8,7%` | Padrão Grandes Devedores |
| **Taquaralto Sul** | `R$ 2.350,00` | `79,4%` | `83,5%` | `18,3%` | Viés Moderado de Renda |
| **Jardins Aureny (I a IV)** | `R$ 2.080,00` | `77,1%` | `82,0%` | `19,8%` | Protegido com Threshold |
| **Morada do Sol / Taquari** | `R$ 1.980,00` | `74,5%` | `80,2%` | `21,5%` | **IPTU Social Obrigatório** |

* **E2 — Relatório de Impacto Algorítmico — RIA ([`docs/RELATORIO_IMPACTO_ALGORITMICO.md`](./RELATORIO_IMPACTO_ALGORITMICO.md) e [`docs/RIA.md`](./RIA.md)):**
  * **Seção 1 (Mapeamento LGPD & CTN):** Base legal no **Art. 7º, II e III da LGPD**, **Sigilo Fiscal (Art. 198 do CTN)**, retenção prescricional de **5 anos (Art. 174 do CTN)**, *Blind Inference* e vedação à coleta de dados sensíveis do Art. 5º, II.
  * **Seção 2 (Testes Quantitativos de Fairness):**
    * *Paridade Demográfica (Disparate Impact Ratio — DIR):* Elevado de **`0,642`** (`56,8%` vs. `88,5%` — reprovado antes da mitigação) para **`0,951`** (`84,2%` vs. `88,5%`) após aplicação do *Guardrail* de Capacidade Contributiva e *Threshold* Adaptativo.
    * *Igualdade de Oportunidade (TPR):* Redução do *gap* entre regiões de renda média-alta (`89,1%`) e regiões populares de **20,7 p.p.** (`68,4%` sem mitigação) para **2,4 p.p.** (`86,7%` com *Threshold* Adaptativo), reduzindo a FPR em zonas vulneráveis de `22,8%` para `13,1%`.
  * **Seção 3 (Direito à Explicação — Art. 20 da LGPD):** Decomposição das variáveis por importância **SHAP** (`razao_divida_venal` `34,2%`, `valor_debito` `26,5%`, `dias_atraso` `18,1%`, `comprometimento_renda_regiao` `14,3%`, `tipo_pessoa` `4,9%`, `tem_processo_judicial` `2,0%`) e estudo de caso real auditado em **Taquaralto Sul** (IPTU de `R$ 3.500,00` bloqueado de execução judicial e convertido em **REFIS Social** de `36x R$ 97,22` com `90%` de anistia de juros e multas).
  * **Seção 4 (Impactos Sociais e Matriz de Riscos):** Salvaguardas contra falsos positivos coercitivos, vazamento de dados fiscais, desvios contábeis e obsolescência do modelo.
* **E3 — Proteção Formal do IPTU Social no Código ([`src/apis/tributario_api/router.py`](../src/apis/tributario_api/router.py) e [`tests/test_iptu_social_fairness.py`](../tests/test_iptu_social_fairness.py)):**
  * *Guardrail* explícito na geração da fila Max-Heap bloqueando as categorias **`IDOSO_BAIXA_RENDA`**, **`PCD_BAIXA_RENDA`**, **`PENSIONISTA_VULNERAVEL`** e **`APOSENTADO`**.
  * Rota dedicada de auditoria social **`GET /api/v1/cobranca/protegidos-iptu-social`**.
  * **4/4 testes automatizados aprovados (`100% passed`)** em `tests/test_iptu_social_fairness.py` (comprovando exclusão da fila de cobrança, listagem no endpoint de auditoria social, ativação do *guardrail* em Taquaralto e *schema* sem atributos sensíveis em *Blind Inference*).
* **E4 — Portfólio Revisado e Governança Web:** Banner de Cookies (`CookieConsentBanner.tsx`), Modal de Termos (`TermosPrivacidadeModal.tsx`), aceite obrigatório no cadastro (`Login.tsx`) e publicação online em `https://sitrib-novo.srv2141829.hstgr.cloud/`.

---

## 3. Qualidade, Testes e Guia de Execução

### 3.1. Cobertura de Testes Verificada Localmente
A execução da suíte de governança ética e das suítes unitárias de domínio/estruturas/relatórios no repositório principal (`python -m pytest`) confirmou:
* **Suíte Obrigatória da Sprint 5 (`tests/test_iptu_social_fairness.py`):** **4/4 testes aprovados (`100% passed`)** (`test_exclusao_formal_iptu_social_fila_cobranca`, `test_endpoint_auditoria_protegidos_iptu_social`, `test_fairness_bloqueio_penhora_regioes_vulneraveis`, `test_blind_inference_schema_lgpd`).
* **Suítes Unitárias de Domínio, Estruturas e Serviços (`tests/test_fila_cobranca.py`, `test_grafo.py`, `test_tabela_hash.py`, `test_tributo.py`, `test_calculo.py`, `test_relatorio.py`, `test_usuario.py`):** **24 aprovados, 1 ignorado (`SKIPPED` em `test_calculo.py`) e 20 subtestes aprovados** — totalizando **`28 passed, 1 skipped, 20 subtests passed`** nas 8 suítes combinadas.
* *Observação de transparência técnica:* Na execução completa do diretório `tests/`, `tests/test_etl.py` apresentou erro de coleta (`DB_PATH` removido após refatoração de `etl_sefin.py` para PostgreSQL), e `5` testes de integração SQLite/API legados falharam em ambiente local sem o schema piloto inicializado — não afetando os módulos de governança, o servidor em produção (`https://sitrib-novo.srv2141829.hstgr.cloud/`) nem os `28` testes aprovados de governança ética, estruturas e domínio.

### 3.2. Índice de Documentação em `/docs`
* **Documentação Final e Portfólio Consolidado (este documento):** [`docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.md`](./DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.md) | [`docs/DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.pdf`](./DOCUMENTACAO_FINAL_PORTFOLIO_SITRIB.pdf)
* **Model Card (`E1`) e RIA (`E2`):** [`docs/MODEL_CARD.md`](./MODEL_CARD.md) | [`docs/RELATORIO_IMPACTO_ALGORITMICO.md`](./RELATORIO_IMPACTO_ALGORITMICO.md) | [`docs/RIA.md`](./RIA.md)
* **Guias de Sprints (`1` a `5`):** [`docs/guias_sprints/Apresentacao_Geral_Sprints.md`](./guias_sprints/Apresentacao_Geral_Sprints.md) e [`docs/guias_sprints/Guia_Sprint_5.md`](./guias_sprints/Guia_Sprint_5.md)
* **Manuais Arquiteturais e Operacionais:** [`docs/EXPLICACAO_DETALHADA_DO_SISTEMA.md`](./EXPLICACAO_DETALHADA_DO_SISTEMA.md), [`docs/MANUAL_SISTEMA_PRATICO.md`](./MANUAL_SISTEMA_PRATICO.md) e [`docs/DECISAO_ARQUITETURAL_E_ORCAMENTO_APRESENTACAO_DTI.md`](./DECISAO_ARQUITETURAL_E_ORCAMENTO_APRESENTACAO_DTI.md)

### 3.3. Comandos para Execução e Verificação
```powershell
# 1. Subir todo o ecossistema conteinerizado (PostgreSQL 16 + Backend FastAPI + Frontend)
docker compose up -d --build

# 2. Executar os testes obrigatórios de Governança, IPTU Social e Fairness (Sprint 5)
python -m pytest tests/test_iptu_social_fairness.py -v

# 3. Executar as suítes unitárias de estruturas, regras fiscais e relatórios
python -m pytest tests/test_fila_cobranca.py tests/test_grafo.py tests/test_tabela_hash.py tests/test_tributo.py tests/test_calculo.py tests/test_relatorio.py tests/test_usuario.py -v

# 4. Iniciar o backend FastAPI localmente (sem Docker)
uvicorn src.api:app --reload --port 8000
```
