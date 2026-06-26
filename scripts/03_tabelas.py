"""
==========================================================================
03_tabelas.py

OBJETIVO
------------------------------------------------------------------------
Gerar estatísticas descritivas do estudo:

- Perfil da base PcD
- Distribuição por deficiência
- Salário por deficiência
- Porte empresarial por deficiência

Base: base_pcd_limpa.parquet
==========================================================================

"""

import pandas as pd
from pathlib import Path

# ======================================================================
# CAMINHO
# ======================================================================

PASTA_PROJETO = Path(__file__).resolve().parent.parent

ARQUIVO = (
    PASTA_PROJETO /
    "dados_tratados" /
    "base_pcd_limpa.parquet"
)

PASTA_TABELAS = PASTA_PROJETO / "tabelas"
PASTA_TABELAS.mkdir(exist_ok=True)

# ======================================================================
# LEITURA
# ======================================================================

print("="*60)
print("CARREGANDO BASE LIMPA")
print("="*60)

base = pd.read_parquet(ARQUIVO)

print(f"Registros: {len(base):,}")

# ======================================================================
# TABELA 1 — PERFIL GERAL
# ======================================================================

tabela1 = pd.DataFrame({

    "indicador": [
        "Total de vínculos",
        "Salário médio",
        "Salário mediano",
        "Idade média"
    ],

    "valor": [
        len(base),
        base["salario"].mean(),
        base["salario"].median(),
        base["idade"].mean()
    ]

})

tabela1.to_csv(
    PASTA_TABELAS / "tabela1_perfil_base.csv",
    index=False
)

# ======================================================================
# TABELA 2 — POR DEFICIÊNCIA
# ======================================================================

tabela2 = (
    base
    .groupby("tipo_deficiencia_desc")["salario"]
    .agg([
        "count",
        "mean",
        "median",
        "std",
        "min",
        "max"
    ])
    .round(2)
)

tabela2.to_csv(
    PASTA_TABELAS / "tabela2_salario_por_deficiencia.csv"
)

# ======================================================================
# TABELA 3 — PORTE × DEFICIÊNCIA
# ======================================================================

tabela3 = pd.crosstab(
    base["tipo_deficiencia_desc"],
    base["porte_desc"],
    normalize="index"
) * 100

tabela3 = tabela3.round(2)

tabela3.to_csv(
    PASTA_TABELAS / "tabela3_porte_por_deficiencia.csv"
)

# ======================================================================
# TABELA 3B — DEFICIÊNCIA × PORTE (visão invertida)
# ======================================================================

tabela3b = pd.crosstab(
    base["porte_desc"],
    base["tipo_deficiencia_desc"],
    normalize="index"
) * 100

tabela3b = tabela3b.round(2)

tabela3b.to_csv(
    PASTA_TABELAS / "tabela3b_deficiencia_por_porte.csv"
)

# ======================================================================
# TABELA 4 — DISTRIBUIÇÃO DA DEFICIÊNCIA
# ======================================================================

tabela4 = (
    base["tipo_deficiencia_desc"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .reset_index()
)

tabela4.columns = ["tipo_deficiencia", "percentual"]

tabela4.to_csv(
    PASTA_TABELAS / "tabela4_distribuicao_deficiencia.csv",
    index=False
)

# ======================================================================
# TABELA 5 — SALÁRIO POR PORTE EMPRESARIAL
# ======================================================================

tabela5 = (
    base
    .groupby("porte_desc")["salario"]
    .agg(
        quantidade="count",
        media="mean",
        mediana="median",
        desvio_padrao="std",
        minimo="min",
        maximo="max"
    )
    .round(2)
    .reset_index()
)

tabela5.to_csv(
    PASTA_TABELAS / "tabela5_salario_por_porte.csv",
    index=False,
    encoding="utf-8-sig"
)

print("✓ Tabela 5 gerada")

# ======================================================================
# OUTPUT FINAL
# ======================================================================

print("\nTABELAS GERADAS:\n")

print("✔ tabela1_perfil_base.csv")
print("✔ tabela2_salario_por_deficiencia.csv")
print("✔ tabela3_porte_por_deficiencia.csv")
print("✔ tabela4_distribuicao_deficiencia.csv")
print("✔ tabela5_salario_por_porte.csv")

print("\nOK")