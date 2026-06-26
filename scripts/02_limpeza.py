"""
==========================================================================
02_limpeza.py

OBJETIVO
------------------------------------------------------------------------
Realizar a limpeza e preparação da base de trabalhadores com deficiência.

Etapas:

1. Ler a base_pcd.parquet
2. Renomear variáveis
3. Converter salário para numérico
4. Remover registros inconsistentes
5. Criar categorias legíveis
6. Salvar base final para análise

Autor: Francisco Alves
==========================================================================
"""

import pandas as pd
from pathlib import Path

# ======================================================================
# CAMINHOS
# ======================================================================

PASTA_PROJETO = Path(__file__).resolve().parent.parent

ARQUIVO = (
    PASTA_PROJETO /
    "dados_tratados" /
    "base_pcd.parquet"
)

SAIDA = (
    PASTA_PROJETO /
    "dados_tratados" /
    "base_pcd_limpa.parquet"
)

# ======================================================================
# LEITURA
# ======================================================================

print("="*60)
print("LENDO BASE PcD")
print("="*60)

base = pd.read_parquet(ARQUIVO)

print(f"Registros originais: {len(base):,}")

# ======================================================================
# RENOMEAÇÃO DAS VARIÁVEIS
# ======================================================================

base = base.rename(columns={

    "Tipo Deficiência - Código": "tipo_deficiencia",
    "Vl Rem Média Nom": "salario",
    "Tamanho Estabelecimento - Código": "porte",
    "Sexo - Código": "sexo",
    "Idade": "idade",
    "Raça Cor - Código": "raca",
    "Escolaridade Após 2005 - Código": "escolaridade",
    "CBO 2002 Ocupação - Código": "cbo",
    "CNAE 2.0 Classe - Código": "cnae"

})

# ======================================================================
# CONVERSÃO DE TIPOS
# ======================================================================

base["salario"] = pd.to_numeric(
    base["salario"],
    errors="coerce"
)

# ======================================================================
# LIMPEZA
# ======================================================================

base = base[
    base["salario"] > 0
]

base = base[
    base["idade"].between(14,100)
]

# ======================================================================
# DICIONÁRIOS
# ======================================================================

sexo = {

    1:"Masculino",
    2:"Feminino"

}

tipo_deficiencia = {

    1:"Física",
    2:"Auditiva",
    3:"Visual",
    4:"Intelectual",
    5:"Múltipla",
    6:"Reabilitado"

}

porte = {

    1:"Até 4 vínculos",
    2:"5 a 9",
    3:"10 a 19",
    4:"20 a 49",
    5:"50 a 99",
    6:"100 a 249",
    7:"250 a 499",
    8:"500 a 999",
    9:"1000 ou mais"

}

# ======================================================================
# CRIA COLUNAS DESCRITIVAS
# ======================================================================

base["sexo_desc"] = base["sexo"].map(sexo)

base["tipo_deficiencia_desc"] = (
    base["tipo_deficiencia"]
    .map(tipo_deficiencia)
)

base["porte_desc"] = (
    base["porte"]
    .map(porte)
)

# ======================================================================
# RELATÓRIO
# ======================================================================

print()

print("Registros após limpeza:", len(base))

print()

print("Distribuição por deficiência:")

print(base["tipo_deficiencia_desc"].value_counts())

print()

print("Salário médio:")

print(round(base["salario"].mean(),2))

print()

print("Salário mediano:")

print(round(base["salario"].median(),2))

# ======================================================================
# SALVAR
# ======================================================================

base.to_parquet(
    SAIDA,
    index=False
)

print()

print("="*60)
print("BASE LIMPA SALVA")
print("="*60)

print(SAIDA)

