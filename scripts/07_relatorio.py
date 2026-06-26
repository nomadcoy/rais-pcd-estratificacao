from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
PASTA_TABELAS = BASE_DIR.parent / "tabelas"
PASTA_RELATORIO = BASE_DIR.parent / "relatorio_final"
PASTA_GRAFICOS = BASE_DIR.parent / "graficos"

PASTA_RELATORIO.mkdir(exist_ok=True)

def img(nome):
    return (PASTA_GRAFICOS / nome).as_posix()

# ==============================
# CARREGAR TABELAS
# ==============================
t1 = pd.read_csv(PASTA_TABELAS / "tabela2_salario_por_deficiencia.csv")
t2 = pd.read_csv(PASTA_TABELAS / "tabela3_porte_por_deficiencia.csv")
t3 = pd.read_csv(PASTA_TABELAS / "tabela5_salario_por_porte.csv")

# ==============================
# PERFIL DA BASE (NOVO)
# ==============================
perfil = t1[["tipo_deficiencia_desc", "count"]].copy()
perfil.columns = ["Tipo de deficiência", "Vínculos"]
perfil["%"] = (perfil["Vínculos"] / perfil["Vínculos"].sum()) * 100

total_vinculos = perfil["Vínculos"].sum()
media_geral = t1["mean"].mean()
mediana_geral = t1["median"].mean()

# ==============================
# HTML BASE
# ==============================
html = f"""
<html>
<head>
    <meta charset="utf-8">
    <title>RAIS PcD - Relatório</title>
    <style>
        body {{
            font-family: Arial;
            margin: 40px;
            background: #fafafa;
        }}
        h1 {{
            color: #222;
        }}
        h2 {{
            margin-top: 40px;
            color: #444;
            border-bottom: 1px solid #ddd;
            padding-bottom: 5px;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin-top: 10px;
            background: white;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: center;
        }}
        th {{
            background: #f0f0f0;
        }}
        .box {{
            background: white;
            padding: 15px;
            border: 1px solid #ddd;
            margin-top: 10px;
        }}
    </style>
</head>
<body>
<div style="text-align:center; margin-top:120px; margin-bottom:80px;">

    <h1 style="font-size:28px; margin-bottom:30px;">
        RAIS PcD — Análise da Estratificação do Trabalho Formal
    </h1>

    <h2 style="font-size:18px; font-weight:normal; margin-bottom:60px;">
        Estado de Minas Gerais, Espírito Santo e Rio de Janeiro<br>
        Ano de referência: 2025
    </h2>

    <p style="font-size:16px; margin-bottom:60px;">
        Relatório Técnico de Análise de Dados
    </p>

    <div style="margin-top:80px;">
        <p style="font-size:16px; line-height:1.8;">
        </p>
    </div>

    <div style="margin-top:60px; font-size:14px; color:#555;">
        2026
    </div>

</div>

<hr style="margin-top:80px; margin-bottom:40px;">

<h2>1. Nota Metodológica</h2>

<p>
Este estudo analisa padrões de estratificação do mercado de trabalho formal brasileiro, com foco em trabalhadores com deficiência. A base empírica utilizada é a Relação Anual de Informações Sociais (RAIS), referente ao ano de 2025, abrangendo os estados de Minas Gerais, Espírito Santo e Rio de Janeiro.
A base de dados é composta por microdados administrativos da RAIS, tendo como unidade de análise os vínculos formais de trabalho. Cada registro corresponde a uma relação entre trabalhador e estabelecimento empregador.
</p>

<p>
Foram considerados apenas vínculos formais ativos no período de referência, sendo excluídas formas de trabalho não registradas, como a informalidade e o trabalho autônomo sem vínculo empregatício formal. A identificação das pessoas com deficiência foi realizada a partir da variável administrativa de registro de deficiência da RAIS, conforme classificação do Ministério do Trabalho e Emprego. Foram consideradas as seguintes categorias: deficiência física, auditiva, visual, intelectual, múltipla e reabilitados.
</p>

<p>
As principais variáveis analisadas incluem o tipo de deficiência, a remuneração média nominal, o porte do estabelecimento empregador, bem como características individuais como sexo, idade, escolaridade e raça/cor, além do setor de atividade econômica. A análise foi conduzida em três etapas complementares. Inicialmente, foram elaboradas estatísticas descritivas da distribuição dos vínculos segundo tipo de deficiência, remuneração e porte empresarial. Em seguida, foram realizadas análises de associação entre variáveis categóricas, por meio de tabelas de contingência. Por fim, foram comparadas médias e distribuições salariais entre os diferentes grupos de deficiência. Os resultados apresentados devem ser interpretados como associações estatísticas, não implicando relações causais diretas entre as variáveis analisadas.
</p>

<p>
Como limitação, destaca-se que a RAIS, embora seja uma base abrangente do mercado formal de trabalho, não contempla o mercado informal nem formas contemporâneas de contratação não registradas. Além disso, a identificação da deficiência depende de registros administrativos, o que pode implicar subnotificação ou inconsistências. Por fim, a unidade de análise corresponde ao vínculo formal, e não ao indivíduo, o que limita a análise de trajetórias ocupacionais ao longo do tempo.
</p>

<h2>2. Dicionário de Variáveis</h2>

<table>
<tr>
<th>Variável RAIS</th>
<th>Nome na pesquisa</th>
<th>Tipo</th>
<th>Descrição</th>
</tr>

<tr>
<td>Tipo Deficiência - Código</td>
<td>tipo_deficiencia</td>
<td>Categórica</td>
<td>Classificação do tipo de deficiência (física, auditiva, visual, intelectual, múltipla, reabilitado)</td>
</tr>

<tr>
<td>Vl Rem Média Nom</td>
<td>salario</td>
<td>Numérica</td>
<td>Remuneração média nominal do trabalhador no ano de referência</td>
</tr>

<tr>
<td>Tamanho Estabelecimento</td>
<td>porte_empresa</td>
<td>Ordinal</td>
<td>Porte do estabelecimento empregador baseado no número de vínculos formais</td>
</tr>

<tr>
<td>Sexo</td>
<td>sexo</td>
<td>Categórica</td>
<td>Sexo do trabalhador</td>
</tr>

<tr>
<td>Idade</td>
<td>idade</td>
<td>Numérica</td>
<td>Idade do trabalhador no ano de referência</td>
</tr>

<tr>
<td>Raça/Cor</td>
<td>raca_cor</td>
<td>Categórica</td>
<td>Classificação de raça/cor segundo registros administrativos</td>
</tr>

<tr>
<td>Escolaridade</td>
<td>escolaridade</td>
<td>Ordinal</td>
<td>Nível de escolaridade do trabalhador</td>
</tr>

<tr>
<td>CBO 2002</td>
<td>ocupacao</td>
<td>Categórica</td>
<td>Classificação da ocupação</td>
</tr>

<tr>
<td>CNAE 2.0</td>
<td>setor_atividade</td>
<td>Categórica</td>
<td>Setor econômico do estabelecimento empregador</td>
</tr>
</table>

<h2>3. Metodologia Computacional e Reprodutibilidade</h2>

<p>
O processamento dos dados foi realizado em pipeline modular, estruturado em quatro etapas computacionais independentes, permitindo reprodutibilidade integral da análise.
</p>

<h3>Construção da base</h3>
<p>
O script <b>01_construir_base.py</b> realiza a leitura dos microdados da RAIS em blocos (chunks), reduzindo o consumo de memória e permitindo o processamento de grandes volumes de dados. O resultado é uma base reduzida com variáveis essenciais e uma base filtrada contendo apenas trabalhadores com deficiência.
</p>

<h3>Limpeza e preparação</h3>
<p>
O script <b>02_limpeza.py</b> executa a padronização dos dados, incluindo tratamento de valores inconsistentes, conversão de variáveis numéricas, criação de categorias analíticas e filtragem da base final utilizada nas análises.
</p>

<h3>Construção das tabelas</h3>
<p>
O script <b>03_tabelas.py</b> gera estatísticas descritivas fundamentais do estudo, incluindo perfil da base, distribuição por tipo de deficiência, remuneração média e análise por porte empresarial.
</p>

<h3>Geração de gráficos</h3>
<p>
O script <b>04_graficos.py</b> produz visualizações analíticas utilizadas no artigo, incluindo distribuições salariais e composição dos trabalhadores com deficiência por porte de empresa. Esse pipeline garante transparência metodológica, reprodutibilidade dos resultados e separação clara entre etapas de engenharia de dados e análise estatística.
</p>

<h2>4. Perfil da base de trabalhadores com deficiência</h2>

<div class="box">
<p><b>Total de vínculos:</b> {total_vinculos:.0f}</p>
<p><b>Remuneração média geral:</b> R$ {media_geral:.2f}</p>
<p><b>Remuneração mediana geral:</b> R$ {mediana_geral:.2f}</p>
</div>

{perfil.to_html(index=False)}

<h2>4.1 Hipótese 1 — Salário por deficiência</h2>
{t1.to_html(index=False)}
<h3>Visualização gráfica</h3>

<img src="{img('grafico_salario_por_deficiencia.png')}" 
     style="width:100%; max-width:700px; margin-top:10px;">

<p>
A Tabela "Salário por deficiência" apresenta a distribuição da remuneração dos trabalhadores com deficiência segundo o tipo de deficiência declarado na RAIS. Os resultados evidenciam diferenças expressivas entre os grupos, oferecendo evidências descritivas favoráveis à Hipótese 1.

Os trabalhadores reabilitados apresentaram a maior remuneração média da amostra (R$ 4.746,22), seguidos pelos trabalhadores com deficiência visual (R$ 4.408,09) e deficiência física (R$ 4.181,34). Em sentido oposto, os trabalhadores com deficiência intelectual registraram a menor remuneração média (R$ 2.679,82).

A análise das medianas reforça esse padrão. Enquanto os trabalhadores reabilitados apresentaram mediana salarial de R$ 3.486,29, os trabalhadores com deficiência intelectual registraram mediana de apenas R$ 1.731,02. A diferença entre esses grupos é proporcionalmente ainda maior do que aquela observada nas médias, indicando que a desigualdade não decorre apenas da presença de salários extremamente elevados, mas reflete uma distribuição estruturalmente distinta da remuneração entre os diferentes tipos de deficiência.

Os elevados desvios-padrão observados em todos os grupos revelam, ainda, significativa heterogeneidade interna das remunerações. Esse resultado indica que, mesmo dentro de cada categoria de deficiência, coexistem trabalhadores inseridos em ocupações de baixa remuneração e profissionais posicionados em cargos altamente qualificados e melhor remunerados.

Em conjunto, os resultados sugerem que a categoria "pessoa com deficiência" não constitui um grupo homogêneo no mercado formal de trabalho. Ao contrário, observa-se um processo de estratificação interna, no qual diferentes tipos de deficiência estão associados a posições distintas na estrutura salarial. Sob essa perspectiva, a deficiência opera não apenas como marcador de exclusão do mercado de trabalho, mas também como eixo de diferenciação das oportunidades de inserção e remuneração entre aqueles que conseguem acessar o emprego formal.

</p>

<h2>4.2 Hipótese 2 — Distribuição dos tipos de deficiência segundo o porte empresarial</h2>
{t2.to_html(index=False)}

<p>
A Tabela "Distribuição dos tipos de deficiência segundo o porte empresarial" apresenta a distribuição percentual dos trabalhadores com deficiência entre estabelecimentos de diferentes portes. Os resultados oferecem evidências descritivas favoráveis à Hipótese 2, indicando que a inserção dos diferentes tipos de deficiência varia conforme o porte do estabelecimento empregador.

Embora todos os grupos apresentem forte concentração em empresas médias e grandes, observam-se diferenças consistentes na intensidade dessa concentração. Trabalhadores com deficiência intelectual apresentam maior participação em empresas entre 250 e 499 empregados (31,69%) e menor presença relativa em organizações com mil ou mais empregados (13,31%). Em contraste, trabalhadores com deficiência física e visual apresentam distribuição mais equilibrada, com aproximadamente um quinto de seus vínculos concentrados em empresas com mais de mil empregados. Já os trabalhadores reabilitados exibem distribuição relativamente mais dispersa, com participação proporcionalmente maior em estabelecimentos de pequeno porte.

Esses resultados sugerem que os diferentes perfis de deficiência não se distribuem de forma uniforme entre as organizações, indicando padrões distintos de inserção institucional.

Como complemento, a Tabela 3B analisa a composição dos trabalhadores com deficiência dentro de cada faixa de porte empresarial. Diferentemente da tabela anterior, que examina para onde cada grupo se distribui, essa abordagem mostra quais perfis de deficiência compõem o conjunto de trabalhadores com deficiência em cada categoria de estabelecimento.

De modo geral, observa-se elevada estabilidade da composição dos grupos entre os diferentes portes. A deficiência física representa aproximadamente quatro em cada dez vínculos em praticamente todas as categorias de empresas, enquanto a deficiência visual mantém participação relativamente constante entre 18% e 22%.

Entretanto, alguns padrões permanecem evidentes sob essa nova perspectiva. A participação relativa dos trabalhadores com deficiência intelectual reduz-se significativamente nas empresas com mil ou mais empregados quando comparada às empresas de porte intermediário, enquanto os trabalhadores reabilitados também apresentam menor representatividade nas maiores organizações.

A convergência entre os resultados das Tabelas 3 e 3B reforça a consistência desses padrões descritivos e sugere que a distribuição dos trabalhadores com deficiência não ocorre de forma aleatória entre os diferentes portes empresariais. Esses achados permitem interpretar a inclusão de pessoas com deficiência como um processo de segmentação organizacional, no qual diferentes estruturas produtivas parecem absorver perfis distintos de trabalhadores.

Todavia, essa interpretação deve ser considerada preliminar. A confirmação da associação entre tipo de deficiência e porte empresarial dependerá da aplicação de testes de independência (Qui-quadrado) e de medidas de associação (V de Cramer), previstos para a etapa inferencial da pesquisa.

</p>

<h3>Visualização gráfica</h3>

<img src="{img('grafico_deficiencia_por_porte.png')}" 
     style="width:100%; max-width:700px; margin-top:10px;">

<h2>4.3 Hipótese 3 — Porte e salário</h2>
{t3.to_html(index=False)}

<p>
A Tabela "Porte e salário" apresenta a distribuição da remuneração dos trabalhadores com deficiência segundo o porte do estabelecimento empregador. Os resultados indicam apoio parcial à Hipótese 3, uma vez que a associação entre porte empresarial e remuneração não se mostrou estritamente linear.

Considerando que a distribuição dos salários apresenta forte assimetria, a mediana constitui a medida mais adequada para representar a remuneração típica dos trabalhadores. Observa-se que os estabelecimentos com mil ou mais empregados apresentam uma das maiores remunerações medianas da amostra (R$ 2.361,11), além da maior remuneração média (R$ 3.768,55), sugerindo que organizações de grande porte tendem a oferecer melhores condições salariais.

Entretanto, o maior valor mediano foi registrado entre empresas com 10 a 19 empregados (R$ 2.504,53), resultado que contraria a expectativa de crescimento contínuo dos salários à medida que aumenta o porte empresarial. Além disso, empresas de porte intermediário, especialmente aquelas entre 100 e 499 empregados, apresentaram as menores medianas salariais da amostra, próximas de R$ 1.955,00.

Esses resultados indicam que o efeito do porte empresarial sobre a remuneração provavelmente é mediado por outras características organizacionais, como a composição setorial das empresas, a estrutura ocupacional dos postos de trabalho e a distribuição das qualificações profissionais.

Observa-se ainda que os desvios-padrão aumentam conforme cresce o porte dos estabelecimentos, indicando maior heterogeneidade salarial nas grandes organizações. Esse padrão é compatível com estruturas organizacionais mais complexas, nas quais coexistem ocupações operacionais, técnicas, administrativas e gerenciais.

Em síntese, os resultados sugerem que empresas de maior porte tendem a concentrar remunerações superiores, mas essa tendência não ocorre de maneira uniforme ao longo de todas as categorias de porte. Assim, a Hipótese 3 recebe apoio parcial, indicando a necessidade de análises inferenciais capazes de controlar simultaneamente variáveis como ocupação (CBO), atividade econômica (CNAE), escolaridade e tipo de deficiência, permitindo estimar o efeito independente do porte empresarial sobre os salários.

</p>

</body>
</html>

<h2>5. Conclusão</h2>
<p>
Os resultados do presente estudo permitem delinear um quadro consistente de estratificação do trabalho formal de pessoas com deficiência no mercado brasileiro, a partir de diferentes dimensões de análise: tipo de deficiência, porte do estabelecimento empregador e remuneração.

Em primeiro lugar, os achados referentes à Hipótese 1 indicam a existência de diferenças salariais significativas entre os tipos de deficiência. Observa-se uma hierarquia clara de remuneração, na qual trabalhadores reabilitados, com deficiência visual e física apresentam maiores níveis médios de renda, enquanto trabalhadores com deficiência intelectual concentram as menores remunerações. A análise das medianas e dos elevados desvios-padrão reforça que essas diferenças não são apenas fruto de valores extremos, mas refletem uma estrutura distributiva desigual e altamente heterogênea dentro de cada grupo. Esse resultado sugere que a categoria “pessoa com deficiência” não constitui um bloco homogêneo, mas sim um conjunto internamente diferenciado no mercado de trabalho formal.

No que se refere à Hipótese 2, os dados indicam que a distribuição dos trabalhadores com deficiência entre os diferentes portes empresariais não ocorre de maneira aleatória. Embora haja forte concentração geral em empresas de médio e grande porte, identificam-se variações importantes entre os grupos, especialmente no caso da deficiência intelectual, que apresenta menor presença relativa em grandes organizações. A convergência entre diferentes formas de leitura dos dados reforça a hipótese de que há padrões de segmentação organizacional na absorção de trabalhadores com deficiência, sugerindo que diferentes estruturas empresariais tendem a incorporar perfis distintos de trabalhadores.

Quanto à Hipótese 3, os resultados apontam para uma relação apenas parcial entre porte empresarial e remuneração. Ainda que empresas de grande porte apresentem, em média, salários mais elevados e maior complexidade interna de remuneração, a relação não se mostra linear. A presença de valores medianos elevados em empresas de pequeno porte e a concentração de menores salários em estabelecimentos de porte intermediário indicam que outros fatores, como setor de atividade, estrutura ocupacional e composição das vagas, desempenham papel relevante na determinação da remuneração.

Em termos gerais, os resultados sugerem que a inclusão de pessoas com deficiência no mercado formal de trabalho é um processo estruturalmente heterogêneo, marcado por múltiplas camadas de diferenciação. Em vez de um padrão uniforme de inclusão, observa-se um arranjo complexo em que deficiência, tipo de organização e estrutura salarial interagem na produção de desigualdades internas.

Como principais limitações do estudo, destaca-se o uso de dados administrativos da RAIS, que não capturam o mercado informal nem trajetórias individuais de trabalho, além da possibilidade de subnotificação ou inconsistências no registro da deficiência. Adicionalmente, a análise aqui apresentada é de natureza descritiva, não permitindo inferência causal sobre os mecanismos que produzem as desigualdades observadas.

Por fim, como próximos passos da pesquisa, recomenda-se a aplicação de testes inferenciais de associação (como qui-quadrado e V de Cramer), bem como modelos de regressão multivariada para estimar o efeito independente de cada variável sobre a remuneração. Também se destaca a necessidade de incorporar variáveis adicionais, como ocupação (CBO), setor econômico (CNAE) e escolaridade, de modo a aprofundar a compreensão dos mecanismos de estratificação identificados neste estudo.

</p>

<h2>6. Anexo Técnico</h2>

<p>
Este anexo apresenta a estrutura computacional do projeto e os scripts utilizados na construção da base, tratamento dos dados, geração das tabelas e produção dos gráficos. O objetivo é garantir transparência, reprodutibilidade e rastreabilidade analítica de todo o processo de pesquisa.
</p>

<h3>Estrutura do projeto</h3>

<pre>
rais_pcd/
│
├── dados/
│   ├── microdados_RAIS (originais)
│   ├── base_completa_reduzida.parquet
│   ├── base_pcd.parquet
│   └── base_pcd_limpa.parquet
│
├── tabelas/
│   ├── tabela2_salario_por_deficiencia.csv
│   ├── tabela3_porte_por_deficiencia.csv
│   ├── tabela5_salario_por_porte.csv
│   └── perfil_base.csv
│
├── graficos/
│   ├── grafico_deficiencia_por_porte.png
│   ├── grafico_salario_por_deficiencia.png
│   └── grafico_salario_por_porte.png
│
├── scripts/
│   ├── 01_construir_base.py
│   ├── 02_limpeza.py
│   ├── 03_tabelas.py
│   ├── 04_graficos.py
│   └── 07_relatorio.py
│
├── relatorio_final/
│   └── relatorio_rais_pcd.html
│
└── nota_metodologica.md
</pre>

<h2>Autoria e Responsabilidade Técnica</h2>

<p>
Francisco Neto Alves Soares<br>
Cientista Social (UFMG)<br>
Analista de Dados / Desenvolvedor Full Stack 
</p>

<div style="page-break-before: always;"></div>

"""
# ==============================
# SALVAR
# ==============================
out_file = PASTA_RELATORIO / "relatorio_rais_pcd.html"

with open(out_file, "w", encoding="utf-8") as f:
    f.write(html)

print("Relatório gerado:", out_file)