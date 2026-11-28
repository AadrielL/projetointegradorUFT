"""
Script Executor Autônomo de População e Sincronização Contínua (30 Minutos)
Sistema de Inteligência Tributária (SITRIB) — SEFIN Palmas / UFT

Executa a ingestão contínua e higienização das bases fiscais pelo período de 30 minutos.
Uso direto:
    python scripts/popular_banco_30min.py
    python scripts/popular_banco_30min.py --duracao 30 --intervalo 120
"""

import sys
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from scripts.popular_banco import executar_populacao_continua


def main():
    parser = argparse.ArgumentParser(description="Executa o pipeline de população e sincronização contínua por 30 minutos.")
    parser.add_argument("--duracao", type=float, default=30.0, help="Duração total em minutos (padrão: 30 minutos).")
    parser.add_argument("--intervalo", type=int, default=120, help="Intervalo em segundos entre ciclos (padrão: 120s / 2 minutos).")
    parser.add_argument("--coletar-tudo", action="store_true", help="Consome todas as 182k receitas sem limite de páginas.")

    args = parser.parse_args()

    executar_populacao_continua(
        duracao_minutos=args.duracao,
        intervalo_segundos=args.intervalo,
        coletar_tudo=args.coletar_tudo,
    )


if __name__ == "__main__":
    main()
