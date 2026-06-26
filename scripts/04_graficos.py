# ======================================================================
# 04_graficos.py — GERAÇÃO DE GRÁFICOS DO ARTIGO
# RAIS PcD — MG, ES, RJ
# ======================================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

PASTA_GRAFICOS = "../graficos"

os.makedirs(PASTA_GRAFICOS, exist_ok=True)

# ----------------------------------------------------------------------
# Caminhos
# ----------------------------------------------------------------------

PASTA_DADOS = "dados_tratados"
PASTA_GRAFICOS = "../graficos"

# ----------------------------------------------------------------------
# Carregar base limpa
# ----------------------------------------------------------------------

print("Carregando base...")

base = pd.read_parquet(f"{PASTA_DADOS}/base_pcd.parquet")

print(f"Base carregada: {base.shape}")

# ----------------------------------------------------------------------
# Preparação de variáveis descritivas (caso ainda não existam)
# ----------------------------------------------------------------------

# Deficiência (caso seja código numérico)
# base["tipo_deficiencia_desc"] = base["Tipo Deficiência - Código"]

# Porte (caso seja código)
# base["porte_desc"] = base["Tamanho Estabelecimento - Código"]

# Se já estiverem prontas, ignore esse bloco

# ----------------------------------------------------------------------
# GRÁFICO 1 — Distribuição de salários por tipo de deficiência
# ----------------------------------------------------------------------

print("Gerando gráfico 1...")

grafico1 = (
    base
    .groupby("Tipo Deficiência - Código")["Vl Rem Média Nom"]
    .median()
    .sort_values()
)

plt.figure(figsize=(10, 6))
grafico1.plot(kind="bar")

plt.title("Salário mediano por tipo de deficiência")
plt.ylabel("Salário mediano (R$)")
plt.xlabel("Tipo de deficiência")

plt.tight_layout()
plt.savefig(f"{PASTA_GRAFICOS}/grafico_salario_por_deficiencia.png", dpi=300)
plt.close()

# ----------------------------------------------------------------------
# GRÁFICO 2 — Distribuição de porte por tipo de deficiência
# ----------------------------------------------------------------------

print("Gerando gráfico 2...")

grafico2 = (
    pd.crosstab(
        base["Tipo Deficiência - Código"],
        base["Tamanho Estabelecimento - Código"],
        normalize="index"
    ) * 100
)

plt.figure(figsize=(12, 7))
grafico2.plot(kind="bar", stacked=True)

plt.title("Distribuição do porte das empresas por tipo de deficiência")
plt.ylabel("% dentro do tipo de deficiência")
plt.xlabel("Tipo de deficiência")

plt.legend(title="Porte da empresa", bbox_to_anchor=(1.05, 1), loc="upper left")

plt.tight_layout()
plt.savefig(f"{PASTA_GRAFICOS}/grafico_porte_por_deficiencia.png", dpi=300)
plt.close()

# ----------------------------------------------------------------------
# GRÁFICO 3 — Distribuição de deficiência por porte (visão invertida)
# ----------------------------------------------------------------------

print("Gerando gráfico 3...")

grafico3 = (
    pd.crosstab(
        base["Tamanho Estabelecimento - Código"],
        base["Tipo Deficiência - Código"],
        normalize="index"
    ) * 100
)

plt.figure(figsize=(12, 7))
grafico3.plot(kind="bar", stacked=True)

plt.title("Distribuição de deficiência por porte da empresa")
plt.ylabel("% dentro do porte")
plt.xlabel("Porte da empresa")

plt.legend(title="Tipo de deficiência", bbox_to_anchor=(1.05, 1), loc="upper left")

plt.tight_layout()
plt.savefig(f"{PASTA_GRAFICOS}/grafico_deficiencia_por_porte.png", dpi=300)
plt.close()

# ----------------------------------------------------------------------
# FINALIZAÇÃO
# ----------------------------------------------------------------------

print("====================================================")
print("GRÁFICOS GERADOS COM SUCESSO")
print("====================================================")
print("✓ grafico_salario_por_deficiencia.png")
print("✓ grafico_porte_por_deficiencia.png")
print("✓ grafico_deficiencia_por_porte.png")
print("====================================================")