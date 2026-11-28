"""
TESTE AUTOMATIZADO DE GOVERNANÇA E ÉTICA — SPRINT 5 (E3)
Projeto Integrador UFT — Inteligência Tributária (SITRIB / SEFIN Palmas)
Módulo 7: Ética em Dados, Impactos Sociais e LGPD | Coordenação: Prof. Dr. David Nadler Prata

OBJETIVO DO TESTE (ENTREGÁVEL E3):
Comprovar formalmente que os grupos vulneráveis e beneficiários do IPTU Social
(idosos de baixa renda, aposentados, pensionistas e pessoas com deficiência)
são sumariamente EXCLUÍDOS das ações preditivas de cobrança coercitiva e do Max-Heap.
"""

import pytest
from fastapi.testclient import TestClient
from src.api import app
from src.apis.deps import banco
from src.apis.ia_predicao_api.agente_capacidade_fairness import (
    AgenteCapacidadeFairness,
    ParametrosCapacidadeFairness,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_exclusao_formal_iptu_social_fila_cobranca(client):
    """
    Critério da Rubrica E3 (15% da nota):
    Demonstração no pipeline/código com teste automatizado que comprova
    a exclusão dos beneficiários do IPTU Social da fila de priorização de cobrança.
    """
    cpfs_protegidos = {
        "321.654.987-11",  # Sebastiana - Idosa Baixa Renda (Taquaralto)
        "654.321.789-22",  # Raimundo - PCD Baixa Renda (Aureny)
        "741.852.963-33",  # Francisca - Pensionista Vulnerável (Morada do Sol)
    }

    # Executa a requisição da fila de cobrança Max-Heap
    resp = client.get("/api/v1/cobranca/fila-prioridade")
    assert resp.status_code == 200, f"Falha na API: {resp.text}"
    fila = resp.json()

    assert isinstance(fila, list)
    assert len(fila) > 0, "A fila de cobrança deve conter os grandes e médios devedores comerciais"

    cpfs_na_fila = {item["cpf_cnpj"] for item in fila}

    # Afirmação Estrita: NENHUM CPF protegido pode estar na fila coercitiva de cobrança!
    for cpf_social in cpfs_protegidos:
        assert cpf_social not in cpfs_na_fila, (
            f"VIOLAÇÃO ÉTICA / LGPD: O contribuinte protegido {cpf_social} (IPTU Social) "
            f"foi incluído indevidamente na fila de cobrança coercitiva!"
        )


def test_endpoint_auditoria_protegidos_iptu_social(client):
    """Verifica se o endpoint dedicado de auditoria social lista os protegidos com o status correto."""
    resp = client.get("/api/v1/cobranca/protegidos-iptu-social")
    assert resp.status_code == 200
    protegidos = resp.json()

    assert len(protegidos) >= 3, "Devem existir ao menos 3 beneficiários do IPTU Social registrados"

    cpfs = [p["cpf_cnpj"] for p in protegidos]
    assert "321.654.987-11" in cpfs
    assert "654.321.789-22" in cpfs
    assert "741.852.963-33" in cpfs

    for p in protegidos:
        assert p["status_protecao"] == "EXCLUIDO_DE_COBRANCA_COERCITIVA"
        assert "IPTU Social" in p["amparo_legal"]
        assert "LGPD" in p["amparo_legal"]


def test_fairness_bloqueio_penhora_regioes_vulneraveis():
    """
    Testa se o Agente de Capacidade e Fairness ativa o Guardrail Ético
    quando o comprometimento de renda em macrorregião vulnerável de Palmas ultrapassa o limite seguro.
    """
    agente = AgenteCapacidadeFairness()

    # Contribuinte vulnerável em Taquaralto Sul com dívida de IPTU
    params = ParametrosCapacidadeFairness(
        valor_debito=3500.0,
        dias_atraso=450,
        tipo_tributo="IPTU",
        tipo_pessoa="FISICA",
        bairro="Taquaralto",
        quantidade_imoveis=1,
        valor_venal_imovel=75000.0,
        tipo_imovel="RESIDENCIAL",
    )

    resultado = agente.tool_avaliar_quem_pode_pagar_com_fairness(params)

    diagnostico = resultado["diagnostico_capacidade_contributiva"]
    status = diagnostico["status_codigo"]

    # O guardrail ético deve detectar vulnerabilidade ou aplicar correção de fairness
    assert status in ["VULNERABILIDADE_PROTEGIDA", "PODE_PAGAR_PARCELADO", "MODERADA"], (
        f"Esperado tratamento de proteção social em Taquaralto, obtido: {status}"
    )

    plano = resultado["plano_negociacao_recomendado"]
    assert "Social" in plano["modalidade_negociacao"] or plano["desconto_juros_multa_pct"] >= 50, (
        "Deve ser ofertada anistia/desconto expressivo para salvaguarda de subsistência"
    )

    assert resultado["auditoria_vies_e_lgpd"]["blind_inference_sem_cpf_nome"] is True
    assert resultado["auditoria_vies_e_lgpd"]["setor_abaixo_mediana_ibge"] is True


def test_blind_inference_schema_lgpd():
    """
    Garante o princípio de Minimização de Dados (Art. 6º, III da LGPD):
    O schema de inferência preditiva não aceita atributos protegidos (raça, sexo, religião).
    """
    campos_permitidos = ParametrosCapacidadeFairness.model_fields.keys()

    atributos_proibidos = ["raca", "cor", "etnia", "genero", "sexo", "religiao", "orientacao_sexual", "opiniao_politica"]
    for proibido in atributos_proibidos:
        assert proibido not in campos_permitidos, (
            f"VIOLAÇÃO LGPD: O campo sensível '{proibido}' não pode existir no modelo preditivo!"
        )
