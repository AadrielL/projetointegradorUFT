"""
Inicializa o banco de dados PostgreSQL do SITRIB (a partir de schema.sql)
e o popula com:
  1. Massa cadastral e histórica de Dívida Ativa de Palmas (seeds/mock_data.py)
  2. Coleta ao vivo das APIs da Prefeitura de Palmas (Portal Novo NUCLEOGOV e API Antiga)
     ou carga instantânea em lote a partir dos arquivos em data/bruto/.

Uso: python -m scripts.popular_banco [--coletar-tudo]
"""

import sys
from pathlib import Path
from typing import Optional
from sqlalchemy import text
from sqlalchemy.engine import Engine

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from seeds.mock_data import (
    CONTRIBUINTES_SEED,
    IMOVEIS_SEED,
    DIVIDAS_SEED,
    PROCESSOS_SEED,
)
from src.database import criar_engine_postgres, inicializar_schema_postgres


def criar_banco(database_url: Optional[str] = None) -> Engine:
    """Inicializa e limpa as tabelas de Dívida Ativa no PostgreSQL."""
    engine = criar_engine_postgres(database_url)
    inicializar_schema_postgres(engine)
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE processo, divida, imovel, contribuinte RESTART IDENTITY CASCADE;"))
    return engine


def popular_banco_postgres(engine: Engine) -> dict:
    """Popula as 4 tabelas de Dívida Ativa no PostgreSQL com transações em lote."""
    inicializar_schema_postgres(engine)

    with engine.begin() as conn:
        conn.execute(text("ALTER TABLE contribuinte ADD COLUMN IF NOT EXISTS beneficiario_iptu_social BOOLEAN DEFAULT FALSE;"))
        conn.execute(text("ALTER TABLE contribuinte ADD COLUMN IF NOT EXISTS categoria_protegida VARCHAR(50) DEFAULT 'NENHUMA';"))
        conn.execute(text("TRUNCATE TABLE processo, divida, imovel, contribuinte RESTART IDENTITY CASCADE;"))

        id_contribuinte_por_cpf = {}
        for c in CONTRIBUINTES_SEED:
            res = conn.execute(
                text(
                    """INSERT INTO contribuinte (cpf_cnpj, nome, tipo_pessoa, email, telefone, beneficiario_iptu_social, categoria_protegida)
                       VALUES (:cpf, :nome, :tipo, :email, :tel, :iptu_soc, :cat_prot)
                       ON CONFLICT (cpf_cnpj) DO UPDATE SET 
                           nome = EXCLUDED.nome,
                           beneficiario_iptu_social = EXCLUDED.beneficiario_iptu_social,
                           categoria_protegida = EXCLUDED.categoria_protegida
                       RETURNING id_contribuinte"""
                ),
                {
                    "cpf": c["cpf_cnpj"],
                    "nome": c["nome"],
                    "tipo": c.get("tipo_pessoa", "FISICA"),
                    "email": c["email"],
                    "tel": c["telefone"],
                    "iptu_soc": c.get("beneficiario_iptu_social", False),
                    "cat_prot": c.get("categoria_protegida", "NENHUMA"),
                },
            ).fetchone()
            id_contribuinte_por_cpf[c["cpf_cnpj"]] = res[0]

        id_imovel_por_cci = {}
        for i in IMOVEIS_SEED:
            id_c = id_contribuinte_por_cpf[i["cpf_cnpj_proprietario"]]
            res = conn.execute(
                text(
                    """INSERT INTO imovel (inscricao_imobiliaria, id_contribuinte, endereco, bairro, cep, tipo_imovel, valor_venal)
                       VALUES (:cci, :id_c, :end, :bairro, :cep, :tipo, :venal)
                       ON CONFLICT (inscricao_imobiliaria) DO UPDATE SET valor_venal = EXCLUDED.valor_venal
                       RETURNING id_imovel"""
                ),
                {
                    "cci": i["inscricao_cci"],
                    "id_c": id_c,
                    "end": i["endereco"],
                    "bairro": i.get("bairro", "Plano Diretor"),
                    "cep": i.get("cep", "77000-000"),
                    "tipo": i.get("tipo_imovel", "RESIDENCIAL"),
                    "venal": float(i.get("valor_venal") or 0.0),
                },
            ).fetchone()
            id_imovel_por_cci[i["inscricao_cci"]] = res[0]

        id_divida_por_codigo = {}
        for d in DIVIDAS_SEED:
            id_i = id_imovel_por_cci[d["inscricao_cci"]]
            valor_atualizado = round(float(d["valor_original"]) + float(d["juros_multa"]), 2)
            data_vencimento = f"{d['ano_exercicio']}-12-31"
            res = conn.execute(
                text(
                    """INSERT INTO divida (id_imovel, exercicio_ano, valor_original, valor_atualizado, tipo_tributo, status_divida, data_vencimento)
                       VALUES (:id_i, :ano, :orig, :atu, :trib, :status, :venc)
                       RETURNING id_divida"""
                ),
                {
                    "id_i": id_i,
                    "ano": int(d["ano_exercicio"]),
                    "orig": float(d["valor_original"]),
                    "atu": valor_atualizado,
                    "trib": d.get("tipo_tributo", "IPTU"),
                    "status": d.get("status", "ATIVO"),
                    "venc": data_vencimento,
                },
            ).fetchone()
            id_divida_por_codigo[d["codigo_debito"]] = res[0]

        for p in PROCESSOS_SEED:
            id_d = id_divida_por_codigo.get(p["codigo_debito"])
            if not id_d:
                continue
            conn.execute(
                text(
                    """INSERT INTO processo (numero_processo, id_divida, vara_judicial, status_processo, data_ajuizamento)
                       VALUES (:num, :id_d, :vara, :status, :data)
                       ON CONFLICT (numero_processo) DO NOTHING"""
                ),
                {
                    "num": p["numero_processo"],
                    "id_d": id_d,
                    "vara": p["vara"],
                    "status": p.get("status_processo", "EM_ANDAMENTO"),
                    "data": p["data_autuacao"],
                },
            )

        totais = {
            tabela: conn.execute(text(f"SELECT COUNT(*) FROM {tabela}")).scalar() or 0
            for tabela in ("contribuinte", "imovel", "divida", "processo", "prefeitura_receitas", "prefeitura_historico_api_antiga")
        }
    return totais


def popular_banco(engine_ou_conn: Engine) -> dict:
    """Wrapper compatível com chamadas existentes."""
    if hasattr(engine_ou_conn, "begin"):
        return popular_banco_postgres(engine_ou_conn)
    engine = criar_engine_postgres()
    return popular_banco_postgres(engine)


def executar_populacao_continua(
    duracao_minutos: float = 30.0,
    intervalo_segundos: int = 120,
    coletar_tudo: bool = False,
    database_url: Optional[str] = None,
) -> None:
    """
    Executa a carga e sincronização autônoma contínua do banco PostgreSQL por um tempo determinado (padrão: 30 minutos).
    Mantém o pipeline ETL ativo, monitorando novas receitas e atualizando indicadores fiscais.
    """
    import time
    from datetime import datetime

    tempo_inicio = time.time()
    tempo_limite = tempo_inicio + (duracao_minutos * 60)
    ciclo = 1

    print("=" * 80)
    print(f"🚀 INICIANDO SCRIPT DE POPULAÇÃO E MONITORAMENTO AUTÔNOMO SITRIB — {duracao_minutos:.0f} MINUTOS")
    print(f"Início: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')} | Intervalo entre ciclos: {intervalo_segundos}s")
    print("=" * 80)

    engine = criar_engine_postgres(database_url)
    from src.coleta.coletor_prefeitura import ColetorSefinPalmasDual
    from src.repositories.postgres_repository import RepositorioPostgreSQL

    repo = RepositorioPostgreSQL(database_url=database_url)
    coletor = ColetorSefinPalmasDual()

    while time.time() < tempo_limite:
        agora = time.time()
        decorrido = int(agora - tempo_inicio)
        restante = max(0, int(tempo_limite - agora))

        m_dec, s_dec = divmod(decorrido, 60)
        m_rest, s_rest = divmod(restante, 60)

        print(f"\n[CICLO #{ciclo:02d}] Horário: {datetime.now().strftime('%H:%M:%S')} | Decorrido: {m_dec:02d}m{s_dec:02d}s | Restante: {m_rest:02d}m{s_rest:02d}s")

        # 1. Popula e assegura integridade cadastral de contribuintes, imóveis, dívidas e processos
        totais = popular_banco_postgres(engine)
        print(f"  -> Tabelas de Dívida Ativa sincronizadas: {totais}")

        # 2. Ingestão e sincronização das APIs da Prefeitura
        max_pag = None if coletar_tudo else 5
        try:
            print(f"  -> Ingestão Portal Novo (sgreceitas/listar - max_pag={max_pag or 'TODAS'})...")
            rec = coletor.consumir_portal_novo(recurso="receitas", tamanho_pagina=1000, max_paginas=max_pag)
            qtd_rec = repo.inserir_receitas_portal_novo_em_lote(rec, limpar_antes=(ciclo == 1))
            print(f"     [OK] {qtd_rec} receitas municipais gravadas/auditadas.")
        except Exception as e:
            print(f"     [AVISO] Ingestão Portal Novo em modo resiliente: {e}")

        try:
            print(f"  -> Ingestão API Antiga (arrecadacao - max_pag={max_pag or 'TODAS'})...")
            hist = coletor.consumir_api_antiga(endpoint="arrecadacao", max_paginas=max_pag)
            qtd_ant = repo.inserir_historico_api_antiga_em_lote(hist, endpoint_origem="arrecadacao", limpar_antes=(ciclo == 1))
            print(f"     [OK] {qtd_ant} lançamentos históricos gravados.")
        except Exception as e:
            print(f"     [AVISO] Ingestão API Antiga em modo resiliente: {e}")

        # 3. Estatísticas de saúde do PostgreSQL
        with engine.connect() as conn:
            contagem = {
                t: conn.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar() or 0
                for t in ("contribuinte", "imovel", "divida", "processo", "prefeitura_receitas", "prefeitura_historico_api_antiga")
            }
            soma_arrecadado = conn.execute(
                text("SELECT COALESCE(SUM(valor_arrecado_periodo), 0) FROM prefeitura_receitas WHERE nivel_hierarquico = 1")
            ).scalar() or 0.0

        print(f"  -> Saúde do Banco: {contagem}")
        print(f"  -> Total Arrecadado Líquido (Nível 1 - Sem Armadilha 5.4): R$ {float(soma_arrecadado):,.2f}")

        # Verifica se ainda há tempo para aguardar o próximo ciclo
        tempo_atual = time.time()
        if tempo_atual >= tempo_limite:
            break

        tempo_espera = min(intervalo_segundos, int(tempo_limite - tempo_atual))
        print(f"  -> Aguardando {tempo_espera}s para o próximo ciclo de sincronização...")
        try:
            time.sleep(tempo_espera)
        except KeyboardInterrupt:
            print("\n[INTERRUPÇÃO] Execução autônoma interrompida pelo usuário.")
            return

        ciclo += 1

    print("\n" + "=" * 80)
    print(f"✅ SUCESSO: SCRIPT CONCLUIU OS {duracao_minutos:.0f} MINUTOS DE EXECUÇÃO AUTÔNOMA!")
    print(f"Total de ciclos de sincronização executados: {ciclo}")
    print(f"Término: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 80)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Popular e sincronizar banco PostgreSQL do SITRIB.")
    parser.add_argument("--duracao", type=float, default=0.0, help="Duração da execução contínua em minutos (ex: --duracao 30).")
    parser.add_argument("--intervalo", type=int, default=120, help="Intervalo em segundos entre ciclos na execução contínua (padrão: 120s).")
    parser.add_argument("--sem-api", action="store_true", help="Não consome as APIs externas da Prefeitura.")
    parser.add_argument("--coletar-tudo", action="store_true", help="Consome todas as 182k+ receitas sem limite de páginas.")
    parser.add_argument("--loop-30min", action="store_true", help="Atalho para rodar continuamente por 30 minutos.")

    args = parser.parse_args()

    duracao = 30.0 if args.loop_30min else args.duracao

    if duracao > 0:
        executar_populacao_continua(
            duracao_minutos=duracao,
            intervalo_segundos=args.intervalo,
            coletar_tudo=args.coletar_tudo,
        )
        return

    coletar_prefeitura = not args.sem_api
    coletar_tudo_182k = args.coletar_tudo

    engine = criar_engine_postgres()
    totais = popular_banco_postgres(engine)
    print(f"[POSTGRESQL] Seeds de Dívida Ativa carregadas: {totais}")

    if coletar_prefeitura:
        from src.coleta.coletor_prefeitura import ColetorSefinPalmasDual
        from src.repositories.postgres_repository import RepositorioPostgreSQL

        repo = RepositorioPostgreSQL()
        coletor = ColetorSefinPalmasDual()

        max_pag_novo = None if coletar_tudo_182k else 5
        print(f"\n[COLETA PREFEITURA -> POSTGRESQL] Baixando receitas reais do Portal Novo (max_paginas={max_pag_novo or 'TODAS (182k+)'})...")
        receitas = coletor.consumir_portal_novo(
            recurso="receitas",
            tamanho_pagina=1000,
            max_paginas=max_pag_novo,
        )
        qtd_rec = repo.inserir_receitas_portal_novo_em_lote(receitas, limpar_antes=True)
        print(f"[POSTGRESQL] {qtd_rec} registros reais de Receitas inseridos em `prefeitura_receitas`!")

        print("\n[COLETA PREFEITURA -> POSTGRESQL] Baixando arrecadação histórica da API Antiga...")
        historico = coletor.consumir_api_antiga(
            endpoint="arrecadacao",
            max_paginas=None if coletar_tudo_182k else 5,
        )
        qtd_ant = repo.inserir_historico_api_antiga_em_lote(historico, endpoint_origem="arrecadacao", limpar_antes=True)
        print(f"[POSTGRESQL] {qtd_ant} registros históricos inseridos em `prefeitura_historico_api_antiga`!")


if __name__ == "__main__":
    main()
