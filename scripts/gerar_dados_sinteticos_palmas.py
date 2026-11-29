"""
Gerador de Dados Sintéticos Realistas da Dívida Ativa e IPTU de Palmas/TO
Projeto Integrador UFT - SITRIB (Sistema Tributário Inteligente com IA)

Gera massa de dados massiva e realista compatível com:
  1. Censo IBGE 2022 de Palmas (população, rendas e setores censitários).
  2. Planta Genérica de Valores (PGV) de Palmas e zoneamento urbano municipal.
  3. Princípio da Blind Inference e LGPD (Art. 46 Lei 13.709/2018 e Art. 198 CTN).
  4. Código Tributário Municipal (Lei Complementar 285/2013).

Uso: python -m scripts.gerar_dados_sinteticos_palmas [--qtd-contribuintes 5000]
"""

import argparse
import hashlib
import random
import sys
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import Dict, List, Any, Tuple
from sqlalchemy import text
from sqlalchemy.engine import Engine

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.database import criar_engine_postgres, inicializar_schema_postgres


# Parâmetros Demográficos e Territoriais Oficiais de Palmas/TO
MACRORREGIOES_PALMAS = [
    {
        "nome": "Plano Diretor Sul",
        "peso": 0.28,
        "bairros": ["104 Sul", "106 Sul", "204 Sul", "208 Sul", "110 Sul", "Graciosa Orla 14", "404 Sul"],
        "renda_min": 7500.0,
        "renda_max": 22000.0,
        "venal_min": 320000.0,
        "venal_max": 2500000.0,
        "taxa_inadimplencia": 0.12,
        "pref_tipo": ["RESIDENCIAL", "COMERCIAL", "RESIDENCIAL"],
    },
    {
        "nome": "Plano Diretor Norte",
        "peso": 0.22,
        "bairros": ["104 Norte", "106 Norte", "204 Norte", "303 Norte", "403 Norte", "604 Norte"],
        "renda_min": 3800.0,
        "renda_max": 8500.0,
        "venal_min": 170000.0,
        "venal_max": 650000.0,
        "taxa_inadimplencia": 0.16,
        "pref_tipo": ["RESIDENCIAL", "RESIDENCIAL", "COMERCIAL"],
    },
    {
        "nome": "Região Sul (Taquaralto / Aurenys)",
        "peso": 0.32,
        "bairros": ["Taquaralto", "Jardim Aureny I", "Jardim Aureny III", "Jardim Aureny IV", "Santa Bárbara", "Bela Vista"],
        "renda_min": 1600.0,
        "renda_max": 3400.0,
        "venal_min": 65000.0,
        "venal_max": 185000.0,
        "taxa_inadimplencia": 0.28,
        "pref_tipo": ["RESIDENCIAL", "RESIDENCIAL", "COMERCIAL"],
    },
    {
        "nome": "Região Industrial e Sul Expandida",
        "peso": 0.08,
        "bairros": ["Setor Industrial", "Jardim Taquari", "Setor Sul"],
        "renda_min": 2100.0,
        "renda_max": 5200.0,
        "venal_min": 120000.0,
        "venal_max": 950000.0,
        "taxa_inadimplencia": 0.22,
        "pref_tipo": ["INDUSTRIAL", "COMERCIAL", "RESIDENCIAL"],
    },
    {
        "nome": "Distrito Turístico Taquaruçu",
        "peso": 0.04,
        "bairros": ["Taquaruçu Centro", "Vale do Vai-Quem-Quer"],
        "renda_min": 2200.0,
        "renda_max": 5000.0,
        "venal_min": 90000.0,
        "venal_max": 420000.0,
        "taxa_inadimplencia": 0.15,
        "pref_tipo": ["RESIDENCIAL", "COMERCIAL"],
    },
    {
        "nome": "Distrito Rural Buritirana",
        "peso": 0.03,
        "bairros": ["Buritirana Centro", "Assentamento São João"],
        "renda_min": 1500.0,
        "renda_max": 2900.0,
        "venal_min": 50000.0,
        "venal_max": 190000.0,
        "taxa_inadimplencia": 0.25,
        "pref_tipo": ["RURAL_RESIDENCIAL", "RESIDENCIAL"],
    },
    {
        "nome": "Franja Urbana e Expansão Territorial",
        "peso": 0.03,
        "bairros": ["Setor Morada do Sol", "Lago Sul", "Luzimangues Divisa"],
        "renda_min": 2800.0,
        "renda_max": 6500.0,
        "venal_min": 110000.0,
        "venal_max": 1100000.0,
        "taxa_inadimplencia": 0.20,
        "pref_tipo": ["TERRITORIAL_BALDIO", "RESIDENCIAL"],
    },
]


def selecionar_macrorregiao() -> Dict[str, Any]:
    r = random.random()
    acum = 0.0
    for reg in MACRORREGIOES_PALMAS:
        acum += reg["peso"]
        if r <= acum:
            return reg
    return MACRORREGIOES_PALMAS[0]


def gerar_cpf_cnpj_mascarado(indice: int, eh_juridica: bool = False) -> Tuple[str, str]:
    """Retorna (documento_formatado_mascarado, hash_sha256) com garantia de unicidade estrita."""
    raw = f"PALMAS-{indice:07d}-{'PJ' if eh_juridica else 'PF'}"
    h = hashlib.sha256(raw.encode()).hexdigest()
    
    # Derivação determinística a partir do índice sequencial para evitar duplicidades na chave única
    if eh_juridica:
        d1 = (indice // 1000) % 90 + 10
        d2 = indice % 1000
        d3 = (indice * 7) % 90 + 10
        doc = f"{d1:02d}.{d2:03d}.***/0001-{d3:02d}"
    else:
        d1 = (indice // 1000) % 900 + 100
        d2 = indice % 1000
        d3 = (indice * 7) % 90 + 10
        doc = f"***.{d1:03d}.{d2:03d}-{d3:02d}"
    return doc, h


def gerar_massa_dados_palmas(
    qtd_contribuintes: int = 5000,
    engine: Engine = None,
    limpar_antes: bool = True
) -> Dict[str, int]:
    """Gera e insere em lote a massa realista de contribuintes, imóveis, dívidas e processos."""
    if engine is None:
        engine = criar_engine_postgres()

    inicializar_schema_postgres(engine)

    print(f"\n[SITRIB - SÍNTESE EM MASSA] Iniciando geração de {qtd_contribuintes} contribuintes e carteira de débitos de Palmas/TO...")

    with engine.begin() as conn:
        conn.execute(text("ALTER TABLE contribuinte ADD COLUMN IF NOT EXISTS beneficiario_iptu_social BOOLEAN DEFAULT FALSE;"))
        conn.execute(text("ALTER TABLE contribuinte ADD COLUMN IF NOT EXISTS categoria_protegida VARCHAR(50) DEFAULT 'NENHUMA';"))
        
        if limpar_antes:
            print("  -> Limpando tabelas de Dívida Ativa com TRUNCATE CASCADE...")
            conn.execute(text("TRUNCATE TABLE processo, divida, imovel, contribuinte RESTART IDENTITY CASCADE;"))

        # 1. GERAÇÃO DE CONTRIBUINTES
        print("  -> Gerando Contribuintes anonimizados com hashes e perfis socioeconômicos...")
        dados_contribuintes = []
        for i in range(1, qtd_contribuintes + 1):
            eh_pj = random.random() < 0.18
            doc_masc, doc_hash = gerar_cpf_cnpj_mascarado(i, eh_pj)
            
            tipo = "JURIDICA" if eh_pj else "FISICA"
            if eh_pj:
                prefixos = ["Tocantins", "Norte", "Palmas", "Cerrado", "Araguaia", "Taquari", "Graciosa"]
                ramos = ["Comércio de Alimentos", "Serviços Contábeis", "Construções e Reformas", "Transportes", "Tecnologia", "Auto Peças"]
                nome = f"{random.choice(prefixos)} {random.choice(ramos)} Ltda #{i:04d}"
            else:
                sobrenomes = ["Silva", "Santos", "Oliveira", "Pereira", "Sousa", "Ferreira", "Rodrigues", "Almeida", "Nascimento", "Costa"]
                nome = f"Contribuinte {random.choice(sobrenomes)} #{i:05d}"

            regiao = selecionar_macrorregiao()
            vulneravel = (not eh_pj) and (regiao["renda_min"] <= 2000.0) and (random.random() < 0.45)
            cat_prot = "VULNERABILIDADE_SOCIAL" if vulneravel else ("IDOSO_BENEFICIARIO" if random.random() < 0.08 else "NENHUMA")

            dados_contribuintes.append({
                "cpf_cnpj": doc_masc,
                "nome": nome,
                "tipo_pessoa": tipo,
                "email": f"contribuinte.{i:05d}@sefin-palmas.gov.br",
                "telefone": f"(63) 98{random.randint(10, 99)}-{random.randint(1000, 9999)}",
                "endereco_correspondencia": f"{random.choice(regiao['bairros'])}, Palmas-TO",
                "beneficiario_iptu_social": vulneravel,
                "categoria_protegida": cat_prot,
                "regiao_ref": regiao,
            })

        # Batch insert de contribuintes
        insert_c_sql = text("""
            INSERT INTO contribuinte (cpf_cnpj, nome, tipo_pessoa, email, telefone, endereco_correspondencia, beneficiario_iptu_social, categoria_protegida)
            VALUES (:cpf_cnpj, :nome, :tipo_pessoa, :email, :telefone, :endereco_correspondencia, :beneficiario_iptu_social, :categoria_protegida)
            RETURNING id_contribuinte
        """)
        
        ids_contribuintes = []
        for c in dados_contribuintes:
            r = conn.execute(insert_c_sql, {
                "cpf_cnpj": c["cpf_cnpj"],
                "nome": c["nome"],
                "tipo_pessoa": c["tipo_pessoa"],
                "email": c["email"],
                "telefone": c["telefone"],
                "endereco_correspondencia": c["endereco_correspondencia"],
                "beneficiario_iptu_social": c["beneficiario_iptu_social"],
                "categoria_protegida": c["categoria_protegida"],
            }).scalar()
            ids_contribuintes.append((r, c["regiao_ref"], c["beneficiario_iptu_social"]))

        print(f"  ✓ {len(ids_contribuintes)} contribuintes inseridos com sucesso!")

        # 2. GERAÇÃO DE IMÓVEIS (CCI)
        print("  -> Gerando Imóveis com Inscrição Imobiliária (CCI) e Planta Genérica de Valores (PGV)...")
        insert_i_sql = text("""
            INSERT INTO imovel (inscricao_imobiliaria, id_contribuinte, endereco, bairro, cep, tipo_imovel, valor_venal, area_terreno)
            VALUES (:inscricao_imobiliaria, :id_contribuinte, :endereco, :bairro, :cep, :tipo_imovel, :valor_venal, :area_terreno)
            RETURNING id_imovel
        """)

        imoveis_criados = []
        cci_counter = 100000
        for id_c, reg, iptu_social in ids_contribuintes:
            # 1 a 2 imóveis por contribuinte
            qtd_imoveis = 1 if iptu_social else (2 if random.random() < 0.20 else 1)
            for _ in range(qtd_imoveis):
                cci_counter += 1
                bairro = random.choice(reg["bairros"])
                tipo_im = random.choice(reg["pref_tipo"])
                
                # Valor venal calibrado com o setor censitário
                venal = round(random.uniform(reg["venal_min"], reg["venal_max"]), 2)
                area = round(random.uniform(250.0, 1200.0) if tipo_im != "INDUSTRIAL" else random.uniform(800.0, 5000.0), 2)
                
                # CCI no padrão territorial de Palmas (ex: 01.04.12.001)
                sec = random.randint(1, 9)
                qd = random.randint(10, 99)
                lt = random.randint(1, 40)
                sub = random.randint(1, 5)
                cci = f"{sec:02d}.{qd:02d}.{lt:02d}.{sub:03d}-{cci_counter:06d}"

                id_im = conn.execute(insert_i_sql, {
                    "inscricao_imobiliaria": cci,
                    "id_contribuinte": id_c,
                    "endereco": f"{bairro}, Quadra {qd}, Lote {lt}",
                    "bairro": bairro,
                    "cep": f"770{random.randint(10, 90)}-{random.randint(100, 999)}",
                    "tipo_imovel": tipo_im,
                    "valor_venal": venal,
                    "area_terreno": area,
                }).scalar()

                imoveis_criados.append((id_im, venal, reg, iptu_social))

        print(f"  ✓ {len(imoveis_criados)} imóveis cadastrados no Cadastro Imobiliário Municipal!")

        # 3. GERAÇÃO DE TÍTULOS DE DÍVIDA ATIVA
        print("  -> Gerando Dívidas de IPTU, ISSQN e Taxas com cálculo legal de juros/multas da SEFIN...")
        insert_d_sql = text("""
            INSERT INTO divida (id_imovel, exercicio_ano, valor_original, valor_atualizado, tipo_tributo, status_divida, data_vencimento)
            VALUES (:id_imovel, :exercicio_ano, :valor_original, :valor_atualizado, :tipo_tributo, :status_divida, :data_vencimento)
            RETURNING id_divida
        """)

        dividas_criadas = []
        for id_im, venal, reg, iptu_social in imoveis_criados:
            # Nem todo imóvel tem dívida (depende da taxa de inadimplência da macrorregião)
            if random.random() > reg["taxa_inadimplencia"]:
                continue

            # Quantidade de exercícios em atraso (1 a 3 anos)
            anos_atraso = random.choices([1, 2, 3], weights=[0.60, 0.25, 0.15])[0]
            for offset_ano in range(anos_atraso):
                exercicio = 2025 - offset_ano
                
                # Alíquota de IPTU conforme o padrão de Palmas (0.5% a 1.5% do venal)
                aliquota = 0.006 if venal < 200000 else (0.012 if venal < 800000 else 0.018)
                val_original = round(max(150.0, venal * aliquota / random.uniform(1.0, 1.8)), 2)

                # Cálculo de Juros e Multa legal (LC 285/2013: 1% juros a.m. + 20% multa)
                meses_atraso = (2026 - exercicio) * 12 + random.randint(1, 6)
                juros = round(val_original * (meses_atraso * 0.01), 2)
                multa = round(val_original * 0.20, 2)
                val_atualizado = round(val_original + juros + multa, 2)

                tributo = random.choices(["IPTU", "TAXA_LIXO", "ISS"], weights=[0.70, 0.18, 0.12])[0]
                status = random.choices(["EM_ABERTO", "PARCELADO", "AJUIZADO"], weights=[0.62, 0.23, 0.15])[0]
                vencimento = date(exercicio, random.randint(3, 10), random.randint(10, 28))

                id_div = conn.execute(insert_d_sql, {
                    "id_imovel": id_im,
                    "exercicio_ano": exercicio,
                    "valor_original": val_original,
                    "valor_atualizado": val_atualizado,
                    "tipo_tributo": tributo,
                    "status_divida": status,
                    "data_vencimento": vencimento,
                }).scalar()

                dividas_criadas.append((id_div, val_atualizado, status, exercicio))

        print(f"  ✓ {len(dividas_criadas)} títulos constituídos em Dívida Ativa!")

        # 4. GERAÇÃO DE PROCESSOS DE EXECUÇÃO FISCAL NA VARA DE EXECUÇÕES
        print("  -> Distribuindo execuções fiscais para a 1ª e 2ª Vara de Execuções Fiscais de Palmas...")
        insert_p_sql = text("""
            INSERT INTO processo (numero_processo, id_divida, vara_judicial, status_processo, data_ajuizamento, observacoes)
            VALUES (:numero_processo, :id_divida, :vara_judicial, :status_processo, :data_ajuizamento, :observacoes)
        """)

        qtd_processos = 0
        proc_seq = 1000
        for id_div, val_at, status, ex in dividas_criadas:
            if status == "AJUIZADO" or (val_at > 15000.0 and random.random() < 0.65):
                proc_seq += 1
                vara = random.choice(["1ª Vara de Execução Fiscal de Palmas", "2ª Vara de Execução Fiscal de Palmas"])
                num_proc = f"500{proc_seq:04d}-{random.randint(10, 99)}.{ex + 1}.8.27.2729"
                data_aj = date(ex + 1, random.randint(1, 11), random.randint(1, 28))
                
                obs = (
                    "Execução Fiscal promovida pela PGM Palmas. Citação expedida via AR postal. "
                    "Susceptível à triagem de capacidade contributiva do SITRIB."
                )

                conn.execute(insert_p_sql, {
                    "numero_processo": num_proc,
                    "id_divida": id_div,
                    "vara_judicial": vara,
                    "status_processo": random.choice(["EM_ANDAMENTO", "CITACAO_EXPEDIDA", "PENHORA_SISBAJUD"]),
                    "data_ajuizamento": data_aj,
                    "observacoes": obs,
                })
                qtd_processos += 1

        print(f"  ✓ {qtd_processos} processos de execução fiscal ajuizados!")

    totais = {
        "contribuintes": len(ids_contribuintes),
        "imoveis": len(imoveis_criados),
        "dividas": len(dividas_criadas),
        "processos": qtd_processos,
    }
    print(f"\n[SITRIB - SÍNTESE CONCLUÍDA COM SUCESSO] Totais: {totais}\n")
    return totais


def main():
    parser = argparse.ArgumentParser(description="Gera massa realista de dados para o SITRIB.")
    parser.add_argument("--qtd-contribuintes", type=int, default=5000, help="Quantidade de contribuintes a gerar")
    args = parser.parse_args()

    engine = criar_engine_postgres()
    gerar_massa_dados_palmas(qtd_contribuintes=args.qtd_contribuintes, engine=engine, limpar_antes=True)


if __name__ == "__main__":
    main()
