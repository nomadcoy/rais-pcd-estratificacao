# 📊 RAIS PcD — Estratificação do Trabalho Formal no Brasil

Este projeto analisa padrões de estratificação salarial e ocupacional de trabalhadores com deficiência no mercado formal brasileiro, utilizando microdados administrativos da RAIS.

---

## 🎯 Objetivo

Investigar como o tipo de deficiência e o porte empresarial influenciam:

- Remuneração média  
- Distribuição entre empresas  
- Segmentação do mercado formal  

---

## ⚙️ Pipeline analítico

O projeto é totalmente reprodutível e estruturado em etapas:

01_construir_base.py   → Construção da base
02_limpeza.py          → Limpeza e padronização
03_tabelas.py          → Estatísticas descritivas
04_graficos.py         → Visualizações
07_relatorio.py        → Relatório final automatizado

---

## Principais achados

Forte heterogeneidade salarial entre tipos de deficiência; Trabalhadores reabilitados e com deficiência visual possuem maiores rendimentos médios; Deficiência intelectual concentra-se em faixas salariais inferiores; Relação não linear entre porte empresarial e remuneração

## Tecnologias

- Python
- Pandas
- Matplotlib
- Microdados administrativos (RAIS)

## Autor

Francisco Alves Soares
Cientista Social (UFMG)
Analista de Dados / Dev Full Stack

## Como executar o projeto

git clone https://github.com/SEU_USUARIO/rais-pcd-estratificacao.git
cd rais-pcd-estratificacao

pip install -r requirements.txt

python scripts/01_construir_base.py
python scripts/02_limpeza.py
python scripts/03_tabelas.py
python scripts/04_graficos.py
python scripts/07_relatorio.py

## Observação

Este projeto foi desenvolvido com foco em:

Reprodutibilidade
Transparência metodológica
Aplicação de ciência de dados em políticas públicas
Análise de desigualdades estruturais no mercado de trabalho formal