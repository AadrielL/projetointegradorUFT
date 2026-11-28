# 📘 Guia de Apresentação — Sprint 5: Governança, Ética em Dados, Model Card, Fairness e Proteção do IPTU Social

**Sistema de Inteligência Tributária (SITRIB) — Projeto Integrador UFT**  
**Módulo Âncora:** Módulo 7 — Ética em Dados, Impactos Sociais e LGPD  
**Período Oficial:** 12/11/2026 a 25/11/2026 | **Entrega Final:** 25/11/2026 às 23h59  
**Coordenação Acadêmica:** Prof. Dr. David Nadler Prata  
**Documento Anterior:** [`Guia_Sprint_4.md`](file:///C:/Users/morai/projetointegradorUFT/docs/guias_sprints/Guia_Sprint_4.md)  
**Documento Consolidador:** [`Apresentacao_Geral_Sprints.md`](file:///C:/Users/morai/projetointegradorUFT/docs/guias_sprints/Apresentacao_Geral_Sprints.md)  

---

## 1. 🎯 Objetivos Centrais da Sprint 5

A Sprint 5 constitui o **fechamento ético, regulatório e humanístico de todo o Eixo II**. Conforme as diretrizes da coordenação, *"IA que decide sobre cidadãos precisa ser transparente, justa e contestável — por lei e por princípio. É o RIA que transforma o MVP em algo que uma prefeitura poderia de fato adotar"*.

A equipe concentrou esforços em quatro pilares inegociáveis:
1. **Transparência e Documentação Formal do Modelo (Entregável E1):**
   * Elaboração do **Model Card completo** no padrão científico de Mitchell et al. (2019) em [`docs/MODEL_CARD.md`](file:///C:/Users/morai/projetointegradorUFT/docs/MODEL_CARD.md).
2. **Relatório de Impacto Algorítmico — RIA (Entregável E2):**
   * Redação do **RIA em quatro seções rigorosas** em [`docs/RELATORIO_IMPACTO_ALGORITMICO.md`](file:///C:/Users/morai/projetointegradorUFT/docs/RELATORIO_IMPACTO_ALGORITMICO.md):
     1. Mapeamento de dados pessoais/sensíveis e bases legais estritas (LGPD Art. 7º e CTN Art. 198);
     2. Análise matemática de *Fairness* com dois testes quantitativos (**Paridade Demográfica** e **Igualdade de Oportunidade**) com discussão honesta de vieses territoriais;
     3. Direito à Explicação (Art. 20 LGPD) com técnicas de explicabilidade (Feature Importance e decomposição local tipo SHAP);
     4. Impactos socioeconômicos e governança contínua pela SEFIN.
3. **Proteção Formal do IPTU Social no Código (Entregável E3):**
   * Exclusão formal e sistemática dos beneficiários do **IPTU Social** (idosos, aposentados, pensionistas e pessoas com deficiência de baixa renda) da fila coercitiva de cobrança do Max-Heap.
   * Criação e validação do teste automatizado obrigatório em [`tests/test_iptu_social_fairness.py`](file:///C:/Users/morai/projetointegradorUFT/tests/test_iptu_social_fairness.py).
4. **Portfólio Revisado e Conformidade no Frontend (Entregável E4):**
   * Implementação do **Banner de Gestão de Cookies e Consentimento LGPD** (`CookieConsentBanner.tsx`) com persistência em armazenamento local.
   * Modal Interativo de **Termos de Uso, Privacidade e Governança Fiscal** (`TermosPrivacidadeModal.tsx`) e checkbox obrigatório no cadastro de novos contribuintes.

---

## 2. 👥 Papéis e Contribuições da Equipe na Sprint 5

| Integrante | Papel Scrum | Entregas Oficiais da Sprint 5 |
| :--- | :--- | :--- |
| **Adriel Morais** | Product Owner | **Entregáveis E3 e E4:** Arquitetura de proteção do IPTU Social no backend e banco, criação dos componentes frontend de Cookies e Termos de Privacidade LGPD, e redação do Guia Individual da Sprint 5. |
| **Rayssa de Oliveira** | Desenvolvedora | **Entregável E2 (Fairness):** Execução dos testes matemáticos de Paridade Demográfica ($DIR$) e Igualdade de Oportunidade ($TPR$), e documentação da mitigação de viés por macrorregião. |
| **Gabriel Lopes** | Scrum Master | **Entregável E1:** Estruturação e redação do Model Card no formato Mitchell et al. (2019), detalhamento dos usos proibidos e limites do modelo. |
| **João Pedro Figueredo** | Desenvolvedor | **Entregável E3 (Testes):** Implementação dos testes automatizados de regressão ética e auditoria do endpoint `/api/v1/cobranca/protegidos-iptu-social`. |
| **Samuel Jacó** | Integrante Convidado | **Entregável E2 (LGPD):** Mapeamento do inventário de dados pessoais, bases legais do CTN/LGPD e análise de riscos de reidentificação. |

---

## 3. 🛡️ O Que Foi Implementado na Prática

### 3.1. Proteção do IPTU Social no Código (E3)
No microsserviço tributário (`src/apis/tributario_api/router.py`), a geração da fila de execução fiscal Max-Heap possui um guardrail mandatório:
```python
# GUARDRAIL ÉTICO DE GOVERNANÇA SPRINT 5 (E3): PROTEÇÃO DO IPTU SOCIAL
eh_iptu_social = c.get("beneficiario_iptu_social", False) or c.get("categoria_protegida") in [
    "IDOSO_BAIXA_RENDA", "PCD_BAIXA_RENDA", "PENSIONISTA_VULNERAVEL", "APOSENTADO"
]
if eh_iptu_social:
    continue  # Exclusão formal e sumária da cobrança coercitiva / ajuizamento
```
* **Endpoint de Auditoria Social:** Adicionada a rota `GET /api/v1/cobranca/protegidos-iptu-social` que lista os contribuintes vulneráveis resguardados pela política municipal de isenção e remissão assistida.
* **Teste Automatizado Comprobatório:** O arquivo [`tests/test_iptu_social_fairness.py`](file:///C:/Users/morai/projetointegradorUFT/tests/test_iptu_social_fairness.py) executa 4 testes unitários e de integração com **100% de aprovação (4 passed)**, garantindo que nenhum beneficiário protegido conste na lista de ajuizamento.

### 3.2. Consentimento de Cookies e Termos de Privacidade no Frontend (E4)
* **`CookieConsentBanner.tsx`:** Notifica o usuário com transparência sobre os cookies estritamente necessários para autenticação e acessibilidade (WCAG AAA), permitindo escolha consciente com botões "Apenas Essenciais" ou "Concordar e Aceitar".
* **`TermosPrivacidadeModal.tsx`:** Apresenta detalhadamente as bases legais (Art. 7º e 23 da LGPD), o dever de Sigilo Fiscal (Art. 198 do CTN), o direito à explicação (Art. 20 da LGPD) e o direito à revisão humana de decisões automatizadas.
* **`Login.tsx`:** Adiciona termo de aceite obrigatório com validação em tempo de execução no cadastro de novos contribuintes.

---

## 4. 📂 Organização dos Artefatos de Governança na Pasta `/docs`

```text
projetointegradorUFT/docs/
├── MODEL_CARD.md                     # 📌 E1: Model Card no padrão Mitchell et al. (2019)
├── RELATORIO_IMPACTO_ALGORITMICO.md  # 📌 E2: Relatório de Impacto Algorítmico (4 seções)
├── RIA.md                            # Cópia de conveniência do RIA
├── relatorios_tecnicos/
│   ├── MODEL_CARD.md                 # Versão técnica detalhada
│   └── RELATORIO_IMPACTO_ALGORITMICO.md
└── guias_sprints/
    ├── Guia_Sprint_5.md              # 📌 E4: Este documento de consolidação da Sprint 5
    ├── Guia_Sprint5_Adriel_Morais.pdf# 📌 PDF Oficial da Sprint 5 (salvo também em Downloads)
    └── gerar_pdf_sprint5.py          # Script de geração do PDF via ReportLab
```

---

## 5. 🎯 Conclusão do Projeto Integrador

Com a finalização da Sprint 5, o **SITRIB** cumpre com louvor todos os requisitos acadêmicos e técnicos do Bacharelado em Inteligência Artificial da UFT:
* **Sprint 1:** Arquitetura MVC inicial e levantamento de requisitos com a SEFIN.
* **Sprint 2:** Algoritmos fundamentais de Ciência da Computação (Tabela Hash, Max-Heap e Grafo Tributário).
* **Sprint 3:** Lançamento do Frontend Web (React/Vite), Coleta das APIs da Prefeitura e superação da Armadilha 5.4.
* **Sprint 4:** Modelagem Preditiva com Split Temporal, Scoring de Recuperabilidade, PostgreSQL 16 e Agentes ReAct com Google Gemini.
* **Sprint 5:** Governança Ética, Model Card, Auditoria de Fairness, Proteção do IPTU Social e Conformidade Integral com a LGPD.
