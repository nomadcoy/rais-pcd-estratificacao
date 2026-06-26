# ======================================================================
# SCRIPT 06 — NOTA METODOLÓGICA (WORD AUTOMÁTICO)
# ======================================================================

from pathlib import Path
from docx import Document

# ----------------------------------------------------------------------
# Caminhos
# ----------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

PASTA_RELATORIO = BASE_DIR / "relatorio"
PASTA_RELATORIO.mkdir(exist_ok=True)

ARQUIVO_SAIDA = PASTA_RELATORIO / "nota_metodologica.docx"

# ----------------------------------------------------------------------
# METADADOS (ajustáveis se quiser refinar depois)
# ----------------------------------------------------------------------

ANO = 2024
REGIAO = "Minas Gerais, Espírito Santo e Rio de Janeiro"
FONTE = "Relação Anual de Informações Sociais (RAIS)"
UNIDADE_ANALISE = "Vínculos formais de trabalho"

# ----------------------------------------------------------------------
# CRIAR DOCUMENTO
# ----------------------------------------------------------------------

doc = Document()

doc.add_heading("Nota Metodológica", 0)

# ----------------------------------------------------------------------
# 1. Introdução
# ----------------------------------------------------------------------

doc.add_heading("1. Introdução", level=1)

doc.add_paragraph(
    f"""
Este estudo analisa padrões de estratificação do mercado de trabalho formal brasileiro,
com foco em trabalhadores com deficiência. A base empírica utilizada é a {FONTE},
referente ao ano de {ANO}, abrangendo os estados de {REGIAO}.
"""
)

# ----------------------------------------------------------------------
# 2. Base de dados
# ----------------------------------------------------------------------

doc.add_heading("2. Base de dados", level=1)

doc.add_paragraph(
    f"""
A base de dados utilizada é composta por microdados administrativos da {FONTE}.
A unidade de análise é o {UNIDADE_ANALISE}, sendo cada registro correspondente
a uma relação entre trabalhador e estabelecimento empregador.
"""
)

doc.add_paragraph(
    """
Foram utilizados apenas vínculos formais ativos no período de referência,
excluindo-se formas de trabalho não registradas, como informalidade e
trabalho autônomo sem vínculo empregatício formal.
"""
)

# ----------------------------------------------------------------------
# 3. Identificação da deficiência
# ----------------------------------------------------------------------

doc.add_heading("3. Identificação da deficiência", level=1)

doc.add_paragraph(
    """
A identificação das pessoas com deficiência foi realizada a partir da variável
administrativa de registro de deficiência da RAIS, conforme classificação do
Ministério do Trabalho e Emprego.

Foram consideradas as seguintes categorias:
- Deficiência física
- Deficiência auditiva
- Deficiência visual
- Deficiência intelectual
- Deficiência múltipla
- Reabilitados
"""
)

# ----------------------------------------------------------------------
# 4. Variáveis
# ----------------------------------------------------------------------

doc.add_heading("4. Variáveis", level=1)

doc.add_paragraph(
    """
As principais variáveis analisadas incluem:
- Tipo de deficiência
- Remuneração média nominal
- Porte do estabelecimento empregador
- Características individuais (sexo, idade, escolaridade, raça/cor)
- Setor de atividade econômica
"""
)

# ----------------------------------------------------------------------
# 5. Estratégia analítica
# ----------------------------------------------------------------------

doc.add_heading("5. Estratégia analítica", level=1)

doc.add_paragraph(
    """
A análise foi conduzida em três etapas:

1. Estatísticas descritivas da distribuição dos vínculos segundo tipo de deficiência,
   remuneração e porte empresarial.

2. Análise de associação entre variáveis categóricas, com uso de tabelas de contingência.

3. Comparações de médias e distribuições salariais entre grupos de deficiência.

Os resultados devem ser interpretados como associações estatísticas, e não como
relações causais diretas.
"""
)

# ----------------------------------------------------------------------
# 6. Limitações
# ----------------------------------------------------------------------

doc.add_heading("6. Limitações", level=1)

doc.add_paragraph(
    """
A RAIS, embora seja uma base abrangente do mercado formal, não contempla o mercado informal
nem formas contemporâneas de contratação não registradas.

Além disso, a identificação da deficiência depende de registros administrativos,
podendo haver subnotificação ou inconsistências.

Por fim, a unidade de análise é o vínculo formal, e não o indivíduo, o que limita
a análise de trajetórias individuais.
"""
)

# ----------------------------------------------------------------------
# SALVAR
# ----------------------------------------------------------------------

doc.save(ARQUIVO_SAIDA)

print("=" * 60)
print("NOTA METODOLÓGICA GERADA COM SUCESSO")
print("=" * 60)
print(f"Arquivo: {ARQUIVO_SAIDA}")
print("=" * 60)