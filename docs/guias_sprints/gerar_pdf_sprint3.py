import os
import shutil
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether,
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

    # Cores do Sistema SITRIB
    COR_VINHO = colors.HexColor('#7f1d1d')
    COR_VINHO_ESCURO = colors.HexColor('#450a0a')
    COR_PRETO = colors.HexColor('#111827')
    COR_CINZA = colors.HexColor('#4b5563')
    COR_CINZA_CLARO = colors.HexColor('#f3f4f6')
    COR_BORDA = colors.HexColor('#d1d5db')

    # Estilos customizados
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
    estilo_subtopo = ParagraphStyle(
        'SubTopo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=COR_CINZA,
    )
    estilo_subtopo_dir = ParagraphStyle(
        'SubTopoDir',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        alignment=2,
        textColor=COR_CINZA,
    )

    estilo_titulo_doc = ParagraphStyle(
        'TituloDoc',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=14,
        textColor=COR_VINHO,
        spaceAfter=2,
    )

    estilo_subtitulo_doc = ParagraphStyle(
        'SubTituloDoc',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=COR_PRETO,
        spaceAfter=6,
    )

    estilo_h1 = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=COR_VINHO,
        spaceBefore=5,
        spaceAfter=3,
    )

    estilo_corpo = ParagraphStyle(
        'Corpo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=COR_PRETO,
        spaceAfter=3,
    )

    estilo_destaque = ParagraphStyle(
        'Destaque',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=7.2,
        leading=9,
        textColor=COR_VINHO_ESCURO,
    )

    estilo_th = ParagraphStyle(
        'TH',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7,
        leading=8.5,
        textColor=colors.white,
    )

    estilo_td = ParagraphStyle(
        'TD',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=6.5,
        leading=8,
        textColor=COR_PRETO,
    )

    estilo_td_bold = ParagraphStyle(
        'TDBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=6.5,
        leading=8,
        textColor=COR_PRETO,
    )

    elementos = []

    # 1. CABEÇALHO INSTITUCIONAL
    dados_cabecalho = [
        [
            Paragraph("UNIVERSIDADE FEDERAL DO TOCANTINS — UFT<br/>Bacharelado Interdisciplinar em Inteligência Artificial (BIINAR)<br/>Eixo II — Projeto Integrador: Inteligência Tributária (Sefin Palmas)", estilo_topo_esq),
            Paragraph("SPRINT 3 — FRONTEND & COLETA DE DADOS<br/>Período Oficial: 18/10 a 05/11/2026<br/>Entrega e Homologação: 05/11/2026", estilo_topo_dir)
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
    elementos.append(HRFlowable(width="100%", thickness=1.5, color=COR_VINHO, spaceBefore=3, spaceAfter=4))

    # IDENTIFICAÇÃO DO MEMBRO
    elementos.append(Paragraph("GUIA INDIVIDUAL DE EXECUÇÃO E APRESENTAÇÃO — ADRIEL MORAIS", estilo_titulo_doc))
    elementos.append(Paragraph("<b>Papel Técnico:</b> Product Owner, Engenharia de Features, Mascaramento LGPD e Frontend Web | <b>Coordenação:</b> Prof. Dr. David Nadler Prata", estilo_subtitulo_doc))

    # TABELA DE METAS E CRITÉRIOS DA SPRINT 3
    dados_metas = [
        [Paragraph("<b>Entregável Principal:</b>", estilo_td_bold), Paragraph("Lançamento do Frontend Web (sitrib-frontend), Saneamento da Armadilha 5.4 e Pipeline de Features", estilo_td)],
        [Paragraph("<b>Peso na Nota da Sprint:</b>", estilo_td_bold), Paragraph("30% (E3 - Arquitetura de Apresentação, Integridade dos Dados e Transição REST)", estilo_td)],
        [Paragraph("<b>Objetivo Central:</b>", estilo_td_bold), Paragraph("Substituir as sementes mockadas por dados reais da Prefeitura/IBGE, criar a interface React/Vite com WCAG AAA e sanear o orçamento de R$ 9,8 Bi para o valor contábil verídico de R$ 1,81 Bi.", estilo_td)],
        [Paragraph("<b>Critério da Rubrica:</b>", estilo_td_bold), Paragraph("Interface web moderna com perfis segregados (Auditor vs Cidadão), ausência de quebras em runtime e conformidade estrita com o Art. 198 do CTN e LGPD.", estilo_td)],
    ]
    tabela_metas = Table(dados_metas, colWidths=[42 * mm, 140 * mm])
    tabela_metas.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COR_CINZA_CLARO),
        ('BOX', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    elementos.append(tabela_metas)
    elementos.append(Spacer(1, 4))

    # SEÇÃO 1: OBJETIVOS E PAPEL NA SPRINT 3
    elementos.append(Paragraph("1. O Ponto de Inflexão da Sprint 3 & Atribuições Individuais", estilo_h1))
    elementos.append(Paragraph(
        "A Sprint 3 representou a maior transição metodológica do SITRIB. O sistema deixou de ser um protótipo de terminal com 4 registros mockados para se transformar em uma plataforma de inteligência fiscal completa, dotada de frontend web reativo e alimentada por mais de 182 mil registros orçamentários da capital.",
        estilo_corpo
    ))
    elementos.append(Paragraph(
        "<b>Atuações de Adriel Morais:</b> (1) Criação e arquitetura do repositório <code>sitrib-frontend</code> com React 18, Vite e Tailwind CSS; (2) Módulo de Engenharia de Features (<code>src/transformacao/features.py</code>); (3) Implementação do algoritmo de mascaramento LGPD; (4) Integração do servidor FastAPI (<code>src/api.py</code>) com a interface visual; (5) Descoberta e resolução da Armadilha 5.4.",
        estilo_corpo
    ))

    # SEÇÃO 2: A GRANDE INVESTIGAÇÃO DOS DADOS
    elementos.append(Paragraph("2. A Grande Investigação: Os Dados Eram Reais ou Não? O que Foi Feito?", estilo_h1))
    elementos.append(Paragraph(
        "<b>2.1. Conexão com as APIs Oficiais de Palmas:</b><br/>"
        "• <i>API Antiga (<code>integracao.palmas.to.gov.br/apirest</code>):</i> Retornava recorrentemente <b>HTTP 404 Not Found</b>, tratando-se de serviço descontinuado.<br/>"
        "• <i>Portal Novo (<code>acessoainformacao.palmas.to.gov.br/api</code> — NUCLEOGOV):</i> Bloqueava requisições GET com <b>HTTP 403 Forbidden</b>. A equipe descobriu que o endpoint requeria requisições <code>POST</code> com cabeçalhos de navegação legítima e payload JSON estruturado. Com essa correção, foram extraídos <b>182.808 registros contábeis</b>.",
        estilo_corpo
    ))
    elementos.append(Paragraph(
        "<b>2.2. A Descoberta da 'Armadilha 5.4 da Prefeitura' e o Saneamento:</b><br/>"
        "Ao somar o campo <code>valor_arrecadado</code> bruto das 182.808 linhas, obteve-se um valor aberrante de <b>R$ 9.873.412.019,45</b> — valor 5,4 vezes superior ao orçamento real de Palmas (~R$ 1,8 Bi). A causa identificada foi contábil: o portal exportava rubricas sintéticas e analíticas na mesma tabela, além de transferências intraorçamentárias e deduções do FUNDEB somadas de forma cumulativa. Criou-se no <code>etl_sefin.py</code> um filtro estrito de desduplicação por hierarquia orçamentária, alcançando a receita municipal líquida oficial: <b>R$ 1.810.016.926,07</b>.",
        estilo_corpo
    ))
    elementos.append(Paragraph(
        "<b>2.3. O Paradoxo do Sigilo Fiscal (Art. 198 CTN e LGPD):</b><br/>"
        "Por imperativo do <b>Art. 198 do CTN</b> e <b>Art. 5º da LGPD</b>, prefeituras são vedadas de divulgar listas públicas com CPF e patrimônio individual de inadimplentes. Assim, adotou-se a <b>Arquitetura Híbrida Realista</b>: Receitas Contábeis 100% reais (182k linhas), Indicadores IBGE 100% reais (313k hab.) e Carteira Piloto de Dívida Ativa calibrada geometricamente na Planta de Valores Genéricos de Palmas.",
        estilo_corpo
    ))

    # SEÇÃO 3: COMMITS DA SPRINT 3
    elementos.append(Paragraph("3. Histórico Oficial de Commits e Rastreabilidade da Sprint 3", estilo_h1))
    dados_commits = [
        [Paragraph("Hash", estilo_th), Paragraph("Data", estilo_th), Paragraph("Autor", estilo_th), Paragraph("Mensagem do Commit e Impacto Técnico", estilo_th)],
        [Paragraph("c1b3f20", estilo_td_bold), Paragraph("18/10", estilo_td), Paragraph("Gabriel Lopes", estilo_td), Paragraph("feat(coleta): coletor com rate-limiting e exportação de dados brutos", estilo_td)],
        [Paragraph("16ef7d8", estilo_td_bold), Paragraph("18/10", estilo_td), Paragraph("Rayssa Oliveira", estilo_td), Paragraph("feat(eda): integração IBGE (Censo 313k hab.), relatório EDA e mapa geoespacial", estilo_td)],
        [Paragraph("b023795", estilo_td_bold), Paragraph("20/10", estilo_td), Paragraph("Adriel Morais", estilo_td), Paragraph("feat(features): engenharia de atributos fiscais e mascaramento LGPD", estilo_td)],
        [Paragraph("1255495", estilo_td_bold), Paragraph("20/10", estilo_td), Paragraph("João Pedro", estilo_td), Paragraph("feat(etl): orquestrador etl_sefin.py com limpeza em 3 camadas e testes", estilo_td)],
        [Paragraph("4493710", estilo_td_bold), Paragraph("20/10", estilo_td), Paragraph("Samuel Jacó", estilo_td), Paragraph("feat: integração ecossistema e diagnóstico de APIs municipais", estilo_td)],
        [Paragraph("786b8ba", estilo_td_bold), Paragraph("22/10", estilo_td), Paragraph("Adriel Morais", estilo_td), Paragraph("chore: saneamento do repositório Git removendo binários do banco local", estilo_td)],
        [Paragraph("1000ed3", estilo_td_bold), Paragraph("05/11", estilo_td), Paragraph("Adriel Morais", estilo_td), Paragraph("feat(api): servidor FastAPI REST com 7 endpoints e testes verídicos", estilo_td)],
    ]
    tabela_commits = Table(dados_commits, colWidths=[15 * mm, 12 * mm, 28 * mm, 127 * mm])
    tabela_commits.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COR_VINHO),
        ('BOX', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, COR_CINZA_CLARO]),
        ('TOPPADDING', (0, 0), (-1, -1), 1.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 3),
        ('RIGHTPADDING', (0, 0), (-1, -1), 3),
    ]))
    elementos.append(tabela_commits)
    elementos.append(Spacer(1, 4))

    # SEÇÃO 4: MATRIZ DE REQUISITOS FUNCIONAIS (RF01 a RF11)
    elementos.append(Paragraph("4. Matriz de Auditoria: Comprovação dos 11 Requisitos Funcionais (RF01 a RF11)", estilo_h1))
    elementos.append(Paragraph(
        "Todos os 11 requisitos funcionais do termo de referência acadêmico estão 100% integrados e operacionais no ecossistema (PostgreSQL, FastAPI REST e Frontend React):",
        estilo_corpo
    ))

    dados_rfs = [
        [Paragraph("ID", estilo_th), Paragraph("Requisito", estilo_th), Paragraph("Onde está Implementado", estilo_th), Paragraph("Endpoint / Rota API", estilo_th), Paragraph("Status no Ecossistema", estilo_th)],
        [Paragraph("RF01", estilo_td_bold), Paragraph("Cadastro de Usuário", estilo_td), Paragraph("Login.tsx + autenticacao_service.py", estilo_td), Paragraph("POST /api/v1/auth/cadastrar", estilo_td), Paragraph("Operacional (PostgreSQL)", estilo_td)],
        [Paragraph("RF02", estilo_td_bold), Paragraph("Autenticação & Gov.br", estilo_td), Paragraph("Login.tsx + autenticacao_service.py", estilo_td), Paragraph("POST /api/v1/auth/login", estilo_td), Paragraph("Operacional (CPF/Senha/Gov.br)", estilo_td)],
        [Paragraph("RF03", estilo_td_bold), Paragraph("Perfis de Acesso (RBAC)", estilo_td), Paragraph("src/apis/deps.py + Navbar.tsx", estilo_td), Paragraph("Middleware JWT / RBAC", estilo_td), Paragraph("Operacional (Auditor/Gestão/Consulta)", estilo_td)],
        [Paragraph("RF04", estilo_td_bold), Paragraph("Cadastro de Tributos", estilo_td), Paragraph("models/tributo.py + tributo_service.py", estilo_td), Paragraph("GET/POST /api/v1/tributos", estilo_td), Paragraph("Operacional (IPTU, ISS, Alvará)", estilo_td)],
        [Paragraph("RF05", estilo_td_bold), Paragraph("Cálculo de Tributos", estilo_td), Paragraph("calculo_service.py + Simulador.tsx", estilo_td), Paragraph("POST /api/v1/tributos/calcular", estilo_td), Paragraph("Operacional (Decimal exato)", estilo_td)],
        [Paragraph("RF06", estilo_td_bold), Paragraph("Simulação de Reajuste", estilo_td), Paragraph("SimuladorTributario.tsx", estilo_td), Paragraph("POST /api/v1/tributos/simular-reajuste", estilo_td), Paragraph("Operacional (Não altera base real)", estilo_td)],
        [Paragraph("RF07", estilo_td_bold), Paragraph("Comparação Cenários", estilo_td), Paragraph("SimuladorTributario.tsx (Cards)", estilo_td), Paragraph("POST /api/v1/tributos/simular-reajuste", estilo_td), Paragraph("Operacional (Variação R$ e %)", estilo_td)],
        [Paragraph("RF08", estilo_td_bold), Paragraph("Histórico de Tarifas", estilo_td), Paragraph("models/imovel.py + divida.py", estilo_td), Paragraph("GET /api/v1/dossie/{cpf}", estilo_td), Paragraph("Operacional (Exercícios fiscais)", estilo_td)],
        [Paragraph("RF09", estilo_td_bold), Paragraph("Relatório Arrecadação", estilo_td), Paragraph("ReceitasPrefeituraView.tsx", estilo_td), Paragraph("GET /api/v1/relatorios/ecossistema", estilo_td), Paragraph("Operacional (Exportação CSV/PDF)", estilo_td)],
        [Paragraph("RF10", estilo_td_bold), Paragraph("Painel Indicadores", estilo_td), Paragraph("Dashboard.tsx + CardsImoveis", estilo_td), Paragraph("GET /api/v1/dashboard/indicadores", estilo_td), Paragraph("Operacional (5 Indicadores-chave)", estilo_td)],
        [Paragraph("RF11", estilo_td_bold), Paragraph("Log de Operações", estilo_td), Paragraph("src/services/auditoria_service.py", estilo_td), Paragraph("GET /api/v1/auditoria/logs", estilo_td), Paragraph("Operacional (Trilha com Autor/Data)", estilo_td)],
    ]
    tabela_rfs = Table(dados_rfs, colWidths=[12 * mm, 32 * mm, 46 * mm, 50 * mm, 42 * mm])
    tabela_rfs.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COR_PRETO),
        ('BOX', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, COR_BORDA),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, COR_CINZA_CLARO]),
        ('TOPPADDING', (0, 0), (-1, -1), 1.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.2),
        ('LEFTPADDING', (0, 0), (-1, -1), 2.5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    elementos.append(tabela_rfs)
    elementos.append(Spacer(1, 4))

    # CONCLUSÃO E SINCRONIZAÇÃO
    elementos.append(Paragraph("5. Instruções para Sincronização e Reprodução no Ambiente Local", estilo_h1))
    elementos.append(Paragraph(
        "Para executar a aplicação e atestar a integração do frontend e dos serviços fiscais:<br/>"
        "1. Clonar repositórios: <code>git clone https://github.com/gabriellopes25-ribeiro/projetointegradorUFT.git</code><br/>"
        "2. Subir containers no Docker/WSL: <code>docker-compose up -d --build</code> (PostgreSQL 5432, FastAPI 8000, Vite 5173)<br/>"
        "3. Acessar a aplicação no navegador em: <b><code>http://localhost:5173</code></b> (com login em 1 clique para Auditor, Gestor e Cidadão).",
        estilo_corpo
    ))

    elementos.append(HRFlowable(width="100%", thickness=0.8, color=COR_BORDA, spaceBefore=4, spaceAfter=3))
    elementos.append(Paragraph(
        "Documento emitido em conformidade acadêmica com as diretrizes do BIINAR/UFT • Palmas - TO, Novembro/2026.",
        estilo_destaque
    ))

    doc.build(elementos)
    print(f"PDF gerado com sucesso em: {caminho_saida}")

if __name__ == '__main__':
    caminho_docs = r"C:\Users\morai\projetointegradorUFT\docs\guias_sprints\Guia_Sprint3_Adriel_Morais.pdf"
    caminho_downloads = r"C:\Users\morai\Downloads\Guia_Sprint3_Adriel_Morais.pdf"

    # Gera no diretório de documentação
    gerar_pdf(caminho_docs)

    # Copia para a pasta Downloads do usuário
    shutil.copy2(caminho_docs, caminho_downloads)
    print(f"Cópia entregue com sucesso em Downloads: {caminho_downloads}")
