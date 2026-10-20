# Mixed Comunicação e Marketing | Consultoria em Dados

**Projeto de portfólio em Análise de Dados e Business Intelligence**

Análise integrada dos resultados financeiros, comerciais e operacionais de uma agência de comunicação, utilizando Python, Pandas, Excel e Streamlit.

O projeto simula uma consultoria de dados para uma pequena empresa, desde o diagnóstico e tratamento das bases até a construção de um dashboard executivo e a elaboração de recomendações de negócio.

> **Nota:** projeto demonstrativo desenvolvido com dados fictícios. Os resultados não representam informações financeiras ou operacionais reais da empresa.

## 1. Contexto e desafio

A Mixed Comunicação e Marketing atua em assessoria de imprensa, comunicação corporativa, produção de conteúdo e design, por meio de contratos mensais e projetos pontuais.

O cenário analisado contempla uma equipe de cinco profissionais e uma carteira de clientes com diferentes demandas e modelos de contratação.

O desafio foi integrar informações originalmente distribuídas em sete bases de dados, permitindo responder a perguntas como:

- Como o faturamento evoluiu ao longo do tempo?
- Quais clientes representam maior participação na receita?
- Qual a relação entre faturamento e horas registradas?
- Os projetos estão respeitando as estimativas de esforço?
- Como estão distribuídas as entregas de comunicação?
- Qual o desempenho do funil comercial?

## 2. Resultados principais

**Período analisado:** janeiro de 2025 a junho de 2026.

| Indicador | Resultado |
|---|---:|
| Faturamento histórico | R$ 987.156,00 |
| Clientes faturados | 15 |
| Faturas registradas | 190 |
| Receita por hora comparável | R$ 181,47 |
| Projetos pontuais | 9 |
| Entregas contratuais analisadas | 683 |
| Leads comerciais | 128 |
| Taxa de ganho entre oportunidades decididas | 64,29% |

### Insights de negócio

**Evolução financeira:** o faturamento mensal cresceu aproximadamente 74,2% entre janeiro de 2025 e junho de 2026.

**Concentração da carteira:** os cinco maiores clientes representaram 54,3% do faturamento histórico, indicando a importância de monitorar a dependência de contratos relevantes.

**Esforço operacional:** a receita por hora apresentou diferenças significativas entre clientes. O indicador auxilia na avaliação dos contratos, mas não deve ser confundido com rentabilidade.

**Planejamento de projetos:** oito dos nove projetos pontuais ultrapassaram as estimativas de horas, com desvio agregado de 20,3%.

**Qualidade comercial:** foram identificados 67 registros com inconsistências temporais, restringindo análises sobre o ciclo de vendas.

## 3. Metodologia

O projeto foi desenvolvido em etapas:

1. **Geração e diagnóstico:** construção das bases fictícias e identificação de problemas de qualidade.
2. **Tratamento:** padronização de campos, revisão de duplicidades e tratamento de inconsistências.
3. **Validação:** conferência de integridade e aplicação de critérios para análise dos registros.
4. **Análise exploratória:** investigação das dimensões financeira, operacional e comercial.
5. **Modelagem analítica:** preparação de sete conjuntos de dados para os indicadores.
6. **Visualização:** desenvolvimento de dashboard interativo em Streamlit.
7. **Recomendações:** elaboração de relatório executivo com diagnósticos e propostas de melhoria.

## 4. Dashboard interativo

O dashboard foi desenvolvido em Streamlit e organizado em quatro áreas:

| Área | Conteúdo |
|---|---|
| Visão Executiva | Indicadores gerais de faturamento e carteira |
| Financeiro e Clientes | Evolução da receita, ranking e detalhamento financeiro |
| Operações e Projetos | Receita por hora, horas da equipe, projetos e entregas |
| Comercial | Funil, situação dos leads e taxa de ganho |

O dashboard utiliza arquivos analíticos em Excel, preparados previamente com Python e Pandas.

## 5. Tecnologias

- **Python:** processamento e análise dos dados.
- **Pandas e NumPy:** tratamento, validação e cálculos.
- **Jupyter Notebook:** diagnóstico e exploração.
- **Excel e OpenPyXL:** leitura e organização dos conjuntos de dados.
- **Plotly:** gráficos interativos.
- **Streamlit:** desenvolvimento da aplicação.
- **Git e GitHub:** versionamento e documentação.

## 6. Estrutura do projeto

```text
mixed-data-consulting/
├── app.py
├── data/
│   ├── raw/             # Dados fictícios originais (locais)
│   ├── processed/       # Bases tratadas (locais)
│   └── analytics/       # Bases utilizadas pelo dashboard
├── docs/
│   └── relatorio_executivo.md
├── notebooks/
│   └── 01_diagnostico_dados.ipynb
├── src/
│   └── gerar_dados.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Como executar

Com Python instalado, clone o repositório e acesse a pasta do projeto.

Crie um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Execute o dashboard:

```bash
python -m streamlit run app.py
```

O aplicativo ficará disponível localmente, normalmente em `http://localhost:8501`.

## 8. Limitações e cuidados analíticos

A análise respeita algumas restrições das bases:

- Três clientes faturados não possuem registros de horas.
- Registros operacionais anteriores à vigência contratual foram excluídos das análises contratuais.
- Receita por hora não representa lucro ou margem.
- Os estados das entregas não comprovam cumprimento de prazos.
- Inconsistências nas datas comerciais limitam análises de duração do ciclo de vendas.
- Os valores contratados dos projetos pontuais não foram adicionados ao faturamento histórico, evitando possível dupla contagem.

Essas limitações foram mantidas explícitas para evitar conclusões não sustentadas pelos dados.

## 9. Relatório executivo

O documento [Relatório Executivo](docs/relatorio_executivo.md) apresenta os cinco principais diagnósticos da consultoria, suas implicações e recomendações práticas.

## 10. Autor

**Diego Neves**

Profissional de Comunicação e Análise de Dados, com atuação em relacionamento com clientes, processos e desenvolvimento de soluções analíticas.

[GitHub](https://github.com/neves-diego/)