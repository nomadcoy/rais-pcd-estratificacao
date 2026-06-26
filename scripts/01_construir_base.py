"""
==========================================================================
01_construir_base.py

OBJETIVO
------------------------------------------------------------------------
Ler os microdados da RAIS em chunks (blocos), reduzindo o consumo de memória.

O script gera dois arquivos:

1. base_completa_reduzida.parquet
   -> Contém TODOS os vínculos, mas somente com as variáveis necessárias.

2. base_pcd.parquet
   -> Contém apenas trabalhadores com deficiência.

Autor: Francisco Alves
Projeto: Estratificação das pessoas com deficiência na RAIS 2024
==========================================================================
"""

import pandas as pd
from pathlib import Path

# ======================================================================
# CONFIGURAÇÕES
# ======================================================================

from pathlib import Path

# Descobre automaticamente a pasta raiz do projeto
PASTA_PROJETO = Path(__file__).resolve().parent.parent

ARQUIVO_RAIS = (
    PASTA_PROJETO /
    "dados_brutos" /
    "RAIS_VINC_PUB_MG_ES_RJ.COMT"
)

# Tamanho dos blocos de leitura
CHUNKSIZE = 1_000_000


# ======================================================================
# COLUNAS UTILIZADAS NO ESTUDO
# ======================================================================

COLUNAS = [

    # Deficiência
    "Ind Portador Defic - Código",
    "Tipo Deficiência - Código",

    # Remuneração
    "Vl Rem Média Nom",

    # Porte do estabelecimento
    "Tamanho Estabelecimento - Código",

    # Variáveis de controle
    "Sexo - Código",
    "Idade",
    "Raça Cor - Código",
    "Escolaridade Após 2005 - Código",

    # Mercado de trabalho
    "CBO 2002 Ocupação - Código",
    "CNAE 2.0 Classe - Código"

]

# ======================================================================
# LISTAS QUE RECEBERÃO OS DADOS
# ======================================================================

lista_base = []
lista_pcd = []

total_vinculos = 0
total_pcd = 0

print("=" * 60)
print("LENDO A RAIS...")
print("=" * 60)

# ======================================================================
# LEITURA DA RAIS
# ======================================================================

for i, chunk in enumerate(

    pd.read_csv(
        ARQUIVO_RAIS,
        sep=",",
        encoding="latin1",
        usecols=COLUNAS,
        chunksize=CHUNKSIZE,
        low_memory=False
    )

):

    print(f"Processando chunk {i+1}...")

    total_vinculos += len(chunk)

    lista_base.append(chunk)

    pcd = chunk[
        chunk["Ind Portador Defic - Código"] == 1
    ].copy()

    total_pcd += len(pcd)

    lista_pcd.append(pcd)

# ======================================================================
# CONCATENA AS LISTAS
# ======================================================================

print("\nConcatenando bases...")

base = pd.concat(
    lista_base,
    ignore_index=True
)

base_pcd = pd.concat(
    lista_pcd,
    ignore_index=True
)

# ======================================================================
# SALVA AS BASES
# ======================================================================

print("Salvando arquivos...")

base.to_parquet(

    PASTA_PROJETO /
    "dados_tratados" /
    "base_completa_reduzida.parquet",

    index=False

)

base_pcd.to_parquet(

    PASTA_PROJETO /
    "dados_tratados" /
    "base_pcd.parquet",

    index=False

)

# ======================================================================
# RELATÓRIO FINAL
# ======================================================================

print("\n")

print("=" * 60)
print("PROCESSAMENTO CONCLUÍDO")
print("=" * 60)

print(f"Total de vínculos analisados : {total_vinculos:,}")

print(f"Total de PcD................ : {total_pcd:,}")

print(f"Percentual PcD.............. : {100*total_pcd/total_vinculos:.2f}%")

print("\nArquivos gerados:")

print("✓ base_completa_reduzida.parquet")

print("✓ base_pcd.parquet")

print("=" * 60)

