# ======================================================================
# SCRIPT 05 — DICIONÁRIO DE VARIÁVEIS (RAIS → ARTIGO)
# Gera arquivo Markdown com descrição das variáveis utilizadas
# ======================================================================

from pathlib import Path
import pandas as pd

# ----------------------------------------------------------------------
# Caminhos do projeto
# ----------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

PASTA_RELATORIO = BASE_DIR / "relatorio"
PASTA_RELATORIO.mkdir(exist_ok=True)

ARQUIVO_DICIONARIO = PASTA_RELATORIO / "variaveis_utilizadas.md"

# ----------------------------------------------------------------------
# DICIONÁRIO DAS VARIÁVEIS (núcleo do artigo)
# ----------------------------------------------------------------------

variaveis = [
    {
        "variavel_rais": "Tipo Deficiência - Código",
        "nome_pesquisa": "tipo_deficiencia",
        "tipo": "categórica",
        "descricao": "Classificação do tipo de deficiência do trabalhador (física, auditiva, visual, intelectual, múltipla, reabilitado)."
    },
    {
        "variavel_rais": "Vl Rem Média Nom",
        "nome_pesquisa": "salario",
        "tipo": "numérica",
        "descricao": "Remuneração média nominal do trabalhador no ano de referência."
    },
    {
        "variavel_rais": "Tamanho Estabelecimento - Código",
        "nome_pesquisa": "porte_empresa",
        "tipo": "categórica ordinal",
        "descricao": "Porte do estabelecimento empregador com base no número de vínculos formais."
    },
    {
        "variavel_rais": "Sexo - Código",
        "nome_pesquisa": "sexo",
        "tipo": "categórica",
        "descricao": "Sexo do trabalhador."
    },
    {
        "variavel_rais": "Idade",
        "nome_pesquisa": "idade",
        "tipo": "numérica",
        "descricao": "Idade do trabalhador no ano de referência."
    },
    {
        "variavel_rais": "Raça Cor - Código",
        "nome_pesquisa": "raca_cor",
        "tipo": "categórica",
        "descricao": "Classificação de raça/cor segundo registros administrativos."
    },
    {
        "variavel_rais": "Escolaridade Após 2005 - Código",
        "nome_pesquisa": "escolaridade",
        "tipo": "categórica ordinal",
        "descricao": "Nível de escolaridade do trabalhador."
    },
    {
        "variavel_rais": "CBO 2002 Ocupação - Código",
        "nome_pesquisa": "ocupacao",
        "tipo": "categórica",
        "descricao": "Classificação da ocupação segundo a CBO 2002."
    },
    {
        "variavel_rais": "CNAE 2.0 Classe - Código",
        "nome_pesquisa": "setor_atividade",
        "tipo": "categórica",
        "descricao": "Setor de atividade econômica do estabelecimento empregador."
    }
]

# ----------------------------------------------------------------------
# CONVERTER PARA DATAFRAME
# ----------------------------------------------------------------------

df_dic = pd.DataFrame(variaveis)

# ----------------------------------------------------------------------
# GERAR MARKDOWN
# ----------------------------------------------------------------------

texto = "# Dicionário de Variáveis Utilizadas na Pesquisa\n\n"

texto += "Este documento descreve as variáveis utilizadas na construção da base analítica derivada da RAIS.\n\n"

texto += "| Variável RAIS | Nome na pesquisa | Tipo | Descrição |\n"
texto += "|---------------|------------------|------|------------|\n"

for _, row in df_dic.iterrows():
    texto += f"| {row['variavel_rais']} | {row['nome_pesquisa']} | {row['tipo']} | {row['descricao']} |\n"

# ----------------------------------------------------------------------
# SALVAR ARQUIVO
# ----------------------------------------------------------------------

with open(ARQUIVO_DICIONARIO, "w", encoding="utf-8") as f:
    f.write(texto)

print("=" * 60)
print("DICIONÁRIO GERADO COM SUCESSO")
print("=" * 60)
print(f"Arquivo: {ARQUIVO_DICIONARIO}")
print("=" * 60)