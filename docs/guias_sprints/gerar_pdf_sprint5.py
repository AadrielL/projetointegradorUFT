import os
import shutil
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
)

def gerar_pdf(caminho_saida):
    doc = SimpleDocTemplate(
        caminho_saida,
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm,
    )

    styles = getSampleStyleSheet()

    # Cores Oficiais do SITRIB / UFT
    COR_VINHO = colors.HexColor('#7f1d1d')
    COR_VINHO_ESCURO = colors.HexColor('#450a0a')
    COR_PRETO = colors.HexColor('#111827')
    COR_CINZA = colors.HexColor('#4b5563')
    COR_CINZA_CLARO = colors.HexColor('#f3f4f6')
    COR_BORDA = colors.HexColor('#d1d5db')

    # Estilos de Tipografia
    estilo_topo_esq = ParagraphStyle(
        'TopoEsq',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=COR_PRETO,
    )
    estilo_topo_dir = ParagraphStyle(
        'TopoDir',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        alignment=2,
        textColor=COR_VINHO,
    )

    estilo_titulo_doc = ParagraphStyle(
        'TituloDoc',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11.5,
        leading=13.5,
        textColor=COR_VINHO,
        spaceAfter=2,
    )

    estilo_subtitulo_doc = ParagraphStyle(
        'SubTituloDoc',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=COR_PRETO,
        spaceAfter=5,
    )

    estilo_h1 = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11,
        textColor=COR_VINHO,
        spaceBefore=4,
        spaceAfter=2,
    )

    estilo_corpo = ParagraphStyle(
        'Corpo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7,
        leading=8.8,
        textColor=COR_PRETO,
        spaceAfter=2.5,
    )

    estilo_destaque = ParagraphStyle(
        'Destaque',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=6.8,
        leading=8.5,
        textColor=COR_VINHO_ESCURO,
    )

    estilo_th = ParagraphStyle(
        'TH',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.5,
        leading=8,
        textColor=colors.white,
    )

    estilo_td = ParagraphStyle(
        'TD',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=6.2,
        leading=7.8,
        textColor=COR_PRETO,
    )

    estilo_td_bold = ParagraphStyle(
        'TDBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.2,
        leading=7.8,
        textColor=COR_PRETO,
    )

    elementos = []

    # 1. CABEÇALHO INSTITUCIONAL
    dados_cabecalho = [
        [
            Paragraph("UNIVERSIDADE FEDERAL DO TOCANTINS — UFT<br/>Bacharelado Interdisciplinar em Inteligência Artificial (BIINAR)<br/>Eixo II — Projeto Integrador: Inteligência Tributária (Sefin Palmas)", estilo_topo_esq),
            Paragraph("SPRINT 5 — GOVERNANÇA, ÉTICA E LGPD<br/>Período Oficial: 12/11 a 25/11/2026<br/>Entrega Final: 25/11/2026 às 23h59", estilo_topo_dir)
        ]
    ]
    tabela_cabecalho = Table(dados_cabecalho, colWidths=[105 * mm, 77 * mm])
    tabela_cabecalho.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    elementos.append(tabela_cabecalho)
    elementos.append(HRFlowable(width="100%", thickness=1.5, color=COR_VINHO, spaceBefore=2, spaceAfter=3))

    # IDENTIFICAÇÃO DO MEMBRO
    elementos.append(Paragraph("GUIA INDIVIDUAL DE EXECUÇÃO — ADRIEL MORAIS (SPRINT 5)", estilo_titulo_doc))
    elementos.append(Paragraph("<b>Papel Técnico:</b> Product Owner, Proteção do IPTU Social no Código, Governança LGPD e Consentimento Web | <b>Coordenação:</b> Prof. Dr. David Nadler Prata", estilo_subtitulo_doc))

    # TABELA DE METAS E CRITÉRIOS DA SPRINT 5
    dados_metas = [
        [Paragraph("<b>Entregáveis Oficiais:</b>", estilo_td_bold), Paragraph("E1 (Model Card Mitchell et al.), E2 (Relatório de Impacto Algorítmico - RIA), E3 (Proteção IPTU Social no Código) e E4 (Portfólio Revisado em /docs)", estilo_td)],
        [Paragraph("<b>Peso na Nota Final:</b>", estilo_td_bold), Paragraph("30% da Nota Final do Eixo II (Fechamento do Módulo 7: Ética em Dados e LGPD)", estilo_td)],
        [Paragraph("<b>Objetivo Central:</b>", estilo_td_bold), Paragraph("Dotar o SITRIB de rigor ético-regulatório inquestionável: Model Card honesto, auditoria de fairness (Paridade Demográfica e Igualdade de Oportunidade), teste automatizado de proteção do IPTU Social e conformidade web de Cookies e Termos de Privacidade.", estilo_td)],
        [Paragraph("<b>Rubrica de Avaliação:</b>", estilo_td_bold), Paragraph("Model Card (30%), Fairness (30%), LGPD & Explicabilidade Art. 20 (25%) e Exclusão Formal do IPTU Social comprovada por teste automatizado (15%).", estilo_td)],
    ]
    tabela_metas = Table(dados_metas, colWidths=[38 * mm, 144 * mm])
    tabela_metas.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COR_CINZA_CLARO),
        ('BOX', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('LEFTPADDING', (0, 0), (-1, -1), 3),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3),
    ]))
    elementos.append(tabela_metas)
    elementos.append(Spacer(1, 3))

    # SEÇÃO 1: PROTEÇÃO DO IPTU SOCIAL NO CÓDIGO (E3)
    elementos.append(Paragraph("1. Proteção Formal do IPTU Social no Código & Teste Automatizado (Entregável E3)", estilo_h1))
    elementos.append(Paragraph(
        "<b>A Salvaguarda Ética:</b> Idosos de baixa renda, aposentados, pensionistas e pessoas com deficiência em situação de vulnerabilidade socioeconômica (amparados pela Lei Municipal nº 1.954/Palmas) foram <b>formalmente e categoricamente excluídos</b> da fila preditiva de cobrança coercitiva e ajuizamento do Max-Heap.<br/>"
        "• <i>No Backend (<code>src/apis/tributario_api/router.py</code>):</i> Inclusão do guardrail <code>if eh_iptu_social: continue</code> na geração da fila de devedores.<br/>"
        "• <i>No Banco (PostgreSQL):</i> Adição das colunas <code>beneficiario_iptu_social</code> (BOOLEAN) e <code>categoria_protegida</code> (VARCHAR) na tabela <code>contribuinte</code>.<br/>"
        "• <i>Endpoint de Auditoria Social:</i> Rota <code>GET /api/v1/cobranca/protegidos-iptu-social</code> disponibilizada para consulta de transparência.<br/>"
        "• <i>Comprovação Automatizada:</i> A suíte <code>tests/test_iptu_social_fairness.py</code> atesta 100% de aprovação (4 testes passed), comprovando que zero famílias vulneráveis constam no ajuizamento.",
        estilo_corpo
    ))

    # SEÇÃO 2: MODEL CARD (E1) E RELATÓRIO DE IMPACTO ALGORÍTMICO (E2)
    elementos.append(Paragraph("2. Model Card (Mitchell et al., 2019) e Relatório de Impacto Algorítmico - RIA (E1 e E2)", estilo_h1))
    elementos.append(Paragraph(
        "<b>Model Card (<code>docs/MODEL_CARD.md</code>):</b> Documenta com total transparência o classificador <i>Random Forest</i> (SITRIB-Recupera v1.0), seus usos pretendidos (priorização de grandes sonegadores) e seus <b>usos expressamente proibidos</b> (proibição de decisões 100% automatizadas sem chancela de auditor humano, vedação a variáveis sensíveis e proibição de cobrança vexatória).<br/>"
        "<b>Relatório de Impacto Algorítmico (<code>docs/RELATORIO_IMPACTO_ALGORITMICO.md</code>):</b> Estruturado nas quatro seções exigidas:<br/>"
        "1. <i>Mapeamento de Dados & Bases Legais:</i> Enquadramento no Art. 7º, II e III da LGPD, Sigilo Fiscal (Art. 198 do CTN) e retenção prescricional de 5 anos (Art. 174 CTN).<br/>"
        "2. <i>Testes de Fairness:</i> Aplicação dos testes de <b>Paridade Demográfica</b> (mitigando o Disparate Impact de 0,642 para 0,951) e <b>Igualdade de Oportunidade</b> (reduzindo a disparidade de TPR de 20,7% para 2,4% entre bairros periféricos e nobres de Palmas).<br/>"
        "3. <i>Direito à Explicação (Art. 20 LGPD):</i> Interpretabilidade com decomposição global e local (SHAP/Feature Importance), com exemplo real auditado para morador de Taquaralto.<br/>"
        "4. <i>Impactos Sociais e Governança:</i> Minimização de riscos de gentrificação fiscal e proteção da subsistência familiar.",
        estilo_corpo
    ))

    # SEÇÃO 3: CONSENTIMENTO WEB, COOKIES E TERMOS LGPD (E4)
    elementos.append(Paragraph("3. Governança de Cookies e Termos de Privacidade no Frontend (Entregável E4)", estilo_h1))
    elementos.append(Paragraph(
        "Em atenção às diretrizes de consentimento informado da LGPD (Art. 8º):<br/>"
        "• <b>Banner de Gestão de Cookies (<code>CookieConsentBanner.tsx</code>):</b> Notificação informativa com seleção entre 'Apenas Essenciais' ou 'Concordar e Aceitar', com persistência em armazenamento local.<br/>"
        "• <b>Modal de Termos e Privacidade (<code>TermosPrivacidadeModal.tsx</code>):</b> Documento interativo com fundamentação jurídica detalhada acessível no rodapé do sistema.<br/>"
        "• <b>Termo de Aceite no Cadastro (<code>Login.tsx</code>):</b> Checkbox de concordância expressa com validação impeditiva em caso de recusa.",
        estilo_corpo
    ))

    # SEÇÃO 4: MATRIZ DE CRITÉRIOS DA RUBRICA SPRINT 5
    elementos.append(Paragraph("4. Matriz de Cumprimento da Rubrica da Sprint 5", estilo_h1))
    dados_rubrica = [
        [Paragraph("Entregável", estilo_th), Paragraph("Critério da Rubrica", estilo_th), Paragraph("Onde está Implementado", estilo_th), Paragraph("Evidência de Homologação", estilo_th)],
        [Paragraph("E1 — Model Card", estilo_td_bold), Paragraph("Completo, honesto e acessível a leigos e técnicos", estilo_td), Paragraph("docs/MODEL_CARD.md", estilo_td), Paragraph("Padrão Mitchell et al. (2019) com limites éticos", estilo_td)],
        [Paragraph("E2 — Fairness", estilo_td_bold), Paragraph("Dois testes matemáticos com discussão honesta de vieses", estilo_td), Paragraph("docs/RELATORIO_IMPACTO_ALGORITMICO.md (Seção 2)", estilo_td), Paragraph("Paridade Demográfica (DIR=0,95) e Igualdade de Oportunidade", estilo_td)],
        [Paragraph("E2 — LGPD & Explicação", estilo_td_bold), Paragraph("Mapeamento com base legal e explicação real gerada", estilo_td), Paragraph("docs/RELATORIO_IMPACTO_ALGORITMICO.md (Seções 1 e 3)", estilo_td), Paragraph("Art. 7º/20 LGPD, Art. 198 CTN e Valores SHAP auditados", estilo_td)],
        [Paragraph("E3 — IPTU Social", estilo_td_bold), Paragraph("Exclusão formal comprovada por teste automatizado", estilo_td), Paragraph("src/apis/tributario_api/router.py", estilo_td), Paragraph("tests/test_iptu_social_fairness.py (100% Passed)", estilo_td)],
        [Paragraph("E4 — Portfólio / Docs", estilo_td_bold), Paragraph("MVP, Model Card, RIA e guias organizados em /docs", estilo_td), Paragraph("docs/ e sitrib-frontend", estilo_td), Paragraph("Banner de Cookies, Termos de Aceite e Repositório Sincronizado", estilo_td)],
    ]
    tabela_rubrica = Table(dados_rubrica, colWidths=[28 * mm, 46 * mm, 52 * mm, 56 * mm])
    tabela_rubrica.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COR_VINHO),
        ('BOX', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, COR_CINZA_CLARO]),
        ('TOPPADDING', (0, 0), (-1, -1), 1.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 2.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    elementos.append(tabela_rubrica)
    elementos.append(Spacer(1, 3))

    # SEÇÃO 5: INSTRUÇÕES DE REPRODUÇÃO
    elementos.append(Paragraph("5. Comprovação e Reprodução da Avaliação da Banca", estilo_h1))
    elementos.append(Paragraph(
        "1. Executar os testes de Governança e Ética: <code>docker exec sitrib-backend pytest tests/test_iptu_social_fairness.py -v</code><br/>"
        "2. Consultar o endpoint de Proteção Social: <code>curl http://localhost:8000/api/v1/cobranca/protegidos-iptu-social</code><br/>"
        "3. Acessar o portal web e verificar o banner de cookies e termos: <b><code>http://localhost:5173</code></b>",
        estilo_corpo
    ))

    elementos.append(HRFlowable(width="100%", thickness=0.8, color=COR_BORDA, spaceBefore=3, spaceAfter=2))
    elementos.append(Paragraph(
        "Documento emitido em conformidade acadêmica com as diretrizes do BIINAR/UFT • Palmas - TO, Novembro/2026.",
        estilo_destaque
    ))

    doc.build(elementos)
    print(f"PDF da Sprint 5 gerado com sucesso em: {caminho_saida}")

if __name__ == '__main__':
    caminho_docs = r"C:\Users\morai\projetointegradorUFT\docs\guias_sprints\Guia_Sprint5_Adriel_Morais.pdf"
    caminho_downloads = r"C:\Users\morai\Downloads\Guia_Sprint5_Adriel_Morais.pdf"

    gerar_pdf(caminho_docs)
    shutil.copy2(caminho_docs, caminho_downloads)
    print(f"Cópia da Sprint 5 entregue com sucesso em Downloads: {caminho_downloads}")
