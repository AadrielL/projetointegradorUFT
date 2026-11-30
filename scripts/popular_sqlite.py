"""
Inicializa o banco de dados SQLite local (sitrib.db) com o schema e seeds oficiais,
permitindo execucao completa no Windows sem necessidade de PostgreSQL/Docker.
"""

import sqlite3
from pathlib import Path
from seeds.mock_data import CONTRIBUINTES_SEED, IMOVEIS_SEED, DIVIDAS_SEED, PROCESSOS_SEED

DB_PATH = Path(__file__).resolve().parent.parent / "sitrib.db"

def popular_sqlite():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS contribuinte (
        id_contribuinte INTEGER PRIMARY KEY AUTOINCREMENT,
        cpf_cnpj TEXT NOT NULL UNIQUE,
        nome TEXT NOT NULL,
        tipo_pessoa TEXT DEFAULT 'FISICA',
        email TEXT,
        telefone TEXT,
        endereco_correspondencia TEXT,
        beneficiario_iptu_social BOOLEAN DEFAULT 0,
        categoria_protegida TEXT DEFAULT 'NENHUMA',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS imovel (
        id_imovel INTEGER PRIMARY KEY AUTOINCREMENT,
        inscricao_imobiliaria TEXT NOT NULL UNIQUE,
        id_contribuinte INTEGER NOT NULL REFERENCES contribuinte(id_contribuinte) ON DELETE CASCADE,
        endereco TEXT NOT NULL,
        bairro TEXT,
        cep TEXT,
        tipo_imovel TEXT DEFAULT 'RESIDENCIAL',
        valor_venal NUMERIC(14, 2),
        area_terreno NUMERIC(10, 2),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS divida (
        id_divida INTEGER PRIMARY KEY AUTOINCREMENT,
        id_imovel INTEGER NOT NULL REFERENCES imovel(id_imovel) ON DELETE CASCADE,
        exercicio_ano INTEGER NOT NULL,
        valor_original NUMERIC(14, 2) NOT NULL,
        valor_atualizado NUMERIC(14, 2) NOT NULL,
        tipo_tributo TEXT DEFAULT 'IPTU',
        status_divida TEXT DEFAULT 'EM_ABERTO',
        data_vencimento TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS processo (
        id_processo INTEGER PRIMARY KEY AUTOINCREMENT,
        numero_processo TEXT NOT NULL UNIQUE,
        id_divida INTEGER NOT NULL REFERENCES divida(id_divida) ON DELETE CASCADE,
        vara_judicial TEXT,
        status_processo TEXT DEFAULT 'EM_ANDAMENTO',
        data_ajuizamento TEXT NOT NULL,
        observacoes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS prefeitura_receitas (
        id_receita INTEGER PRIMARY KEY AUTOINCREMENT,
        exercicio INTEGER,
        orgao_codigo TEXT,
        orgao_nome TEXT,
        unidade_codigo TEXT,
        unidade_nome TEXT,
        rubrica_codigo TEXT,
        rubrica_descricao TEXT,
        fonte_recurso_codigo TEXT,
        fonte_recurso_nome TEXT,
        arrecadado_acumulado NUMERIC(14, 2),
        arrecadado_atualizado NUMERIC(14, 2),
        previsao_atualizada NUMERIC(14, 2),
        data_coleta TEXT,
        mes_coleta INTEGER,
        ano_coleta INTEGER,
        raw_hash TEXT UNIQUE
    );
    """)

    id_contribuinte_map = {}
    for c in CONTRIBUINTES_SEED:
        cursor.execute("""
            INSERT OR REPLACE INTO contribuinte (cpf_cnpj, nome, tipo_pessoa, email, telefone, beneficiario_iptu_social, categoria_protegida)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (c['cpf_cnpj'], c['nome'], c.get('tipo_pessoa', 'FISICA'), c['email'], c['telefone'], c.get('beneficiario_iptu_social', False), c.get('categoria_protegida', 'NENHUMA')))
        id_contribuinte_map[c['cpf_cnpj']] = cursor.lastrowid

    id_imovel_map = {}
    for i in IMOVEIS_SEED:
        id_c = id_contribuinte_map.get(i['cpf_cnpj_proprietario'])
        if not id_c:
            cursor.execute('SELECT id_contribuinte FROM contribuinte WHERE cpf_cnpj = ?', (i['cpf_cnpj_proprietario'],))
            row = cursor.fetchone()
            id_c = row[0] if row else 1
        cursor.execute("""
            INSERT OR REPLACE INTO imovel (inscricao_imobiliaria, id_contribuinte, endereco, bairro, cep, tipo_imovel, valor_venal)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (i['inscricao_cci'], id_c, i['endereco'], i.get('bairro', 'Plano Diretor'), i.get('cep', '77000-000'), i.get('tipo_imovel', 'RESIDENCIAL'), float(i.get('valor_venal') or 0.0)))
        id_imovel_map[i['inscricao_cci']] = cursor.lastrowid

    id_divida_map = {}
    for d in DIVIDAS_SEED:
        id_i = id_imovel_map.get(d['inscricao_cci'])
        if not id_i:
            cursor.execute('SELECT id_imovel FROM imovel WHERE inscricao_imobiliaria = ?', (d['inscricao_cci'],))
            row = cursor.fetchone()
            id_i = row[0] if row else 1
        v_orig = float(d['valor_original'])
        v_atual = round(v_orig + float(d['juros_multa']), 2)
        venc = f"{d['ano_exercicio']}-12-31"
        cursor.execute("""
            INSERT INTO divida (id_imovel, exercicio_ano, valor_original, valor_atualizado, tipo_tributo, status_divida, data_vencimento)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (id_i, d['ano_exercicio'], v_orig, v_atual, d.get('tipo_tributo', 'IPTU'), d.get('status', 'EM_ABERTO'), venc))
        id_divida_map[d['codigo_debito']] = cursor.lastrowid

    for p in PROCESSOS_SEED:
        id_d = id_divida_map.get(p['codigo_debito'])
        if not id_d:
            cursor.execute('SELECT id_divida FROM divida LIMIT 1')
            row = cursor.fetchone()
            id_d = row[0] if row else 1
        cursor.execute("""
            INSERT OR REPLACE INTO processo (numero_processo, id_divida, vara_judicial, status_processo, data_ajuizamento, observacoes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (p['numero_processo'], id_d, p['vara'], p.get('status_processo', 'EM_ANDAMENTO'), p['data_autuacao'], 'Auto cadastrado via seeds'))

    conn.commit()
    conn.close()
    print("Banco SQLite sitrib.db inicializado e populado com sucesso.")

if __name__ == "__main__":
    popular_sqlite()
