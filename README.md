# Mixed Data Consulting | Diagnóstico de Negócio com Python e Streamlit

**Projeto de portfólio em Análise de Dados e Business Intelligence**  
**Área:** Financeiro · Operações · Comercial  
**Período analisado:** janeiro/2025 a junho/2026

## Visão geral

Como transformar informações espalhadas por diferentes áreas em uma visão integrada do negócio?

Neste projeto, assumi o papel de analista em uma consultoria de dados contratada por uma agência fictícia de comunicação. O desafio foi organizar informações financeiras, comerciais e operacionais para entender a evolução da receita, a concentração da carteira, o esforço dedicado aos clientes e o desempenho dos projetos.

A solução percorre o ciclo analítico: diagnóstico da qualidade dos dados, tratamento, integração, criação de indicadores, visualização e recomendações executivas.

> **Transparência:** este é um estudo demonstrativo construído com dados fictícios. Os números ilustram a aplicação da metodologia e não representam resultados reais de uma empresa.

## O desafio de negócio

As informações estavam distribuídas em sete bases: clientes, contratos, faturamento, projetos, horas da equipe, leads e entregas. Sem integração e critérios consistentes, responder a perguntas simples exigiria consultas manuais e poderia gerar indicadores divergentes.

A análise foi orientada por cinco perguntas:

- A receita está crescendo e como ela se distribui entre os clientes?
- Existe concentração relevante de faturamento?
- Quanto de receita é gerado por hora registrada?
- Os projetos são concluídos dentro das estimativas de esforço?
- O funil comercial oferece uma visão confiável das oportunidades?

## Resultados e evidências

<details>
</details>

| Indicador | Resultado |
|---|---:|
| Faturamento histórico | **R$ 987.156,00** |
| Clientes faturados | 15 |
| Faturas registradas | 190 |
| Entregas contratuais analisadas | 683 |
| Leads registrados | 128 |
| Projetos pontuais | 9 |
| Receita por hora nos registros comparáveis | R$ 181,47 |

### O que os dados revelaram

**Crescimento da receita:** o faturamento mensal passou de R$ 36.500 em janeiro/2025 para R$ 63.576 em junho/2026, uma variação de aproximadamente **74,2%** entre os meses comparados.

**Concentração da carteira:** os cinco maiores clientes responderam por **54,3%** do faturamento histórico. Esse indicador sinaliza a importância de acompanhar a dependência de contratos relevantes e trabalhar a diversificação da carteira.

**Esforço dos projetos:** oito dos nove projetos pontuais ultrapassaram a estimativa inicial. Foram registradas 349 horas, diante de 290 previstas: **59 horas adicionais**, ou desvio agregado de **20,3%**.

**Eficiência operacional:** a receita por hora agregada foi de R$ 181,47 nos registros comparáveis. O indicador ajuda a discutir alocação de esforço, mas não equivale a lucro ou margem.

**Qualidade do processo comercial:** dos 128 leads, 27 foram ganhos, 15 perdidos e 86 permaneciam em andamento. Entre as 42 oportunidades decididas, a taxa de ganho foi de **64,29%**. Foram identificadas ainda 67 inconsistências temporais, que limitam a análise do ciclo de vendas.

## Como desenvolvi

1. **Diagnóstico:** avaliei completude, duplicidades, padronização, consistência e integridade das sete bases.
2. **Tratamento:** organizei campos, datas e categorias, mantendo os dados originais separados das versões tratadas.
3. **Integração:** preparei conjuntos analíticos que relacionam informações financeiras, comerciais e operacionais.
4. **Análise:** calculei indicadores de receita, concentração de clientes, esforço por hora, desvios de projetos e conversão comercial.
5. **Visualização:** construí um dashboard interativo em Streamlit, organizado por visão executiva, financeiro, operações e comercial.
6. **Comunicação:** consolidei os achados em um relatório executivo com recomendações e limitações.

## Dashboard

O aplicativo permite explorar os indicadores por área:

- **Visão Executiva:** panorama do negócio.
- **Financeiro e Clientes:** evolução da receita e participação dos clientes.
- **Operações e Projetos:** horas, receita por hora e desvios de estimativa.
- **Comercial:** situação dos leads e taxa de ganho.

## Tecnologias

- **Python, Pandas e NumPy:** tratamento, validação e análise.
- **Jupyter Notebook:** exploração e diagnóstico.
- **Excel / OpenPyXL:** organização das bases analíticas.
- **Plotly e Streamlit:** visualizações e aplicação interativa.
- **Git e GitHub:** versionamento e documentação.

## Estrutura do projeto

```text
mixed-data-consulting/
├── app.py
├── data/
│   └── analytics/
├── docs/
│   └── relatorio_executivo.md
├── notebooks/
│   ├── 01_diagnostico_dados.ipynb
│   └── 01_qualidade_dos_dados.md
├── src/
│   └── gerar_dados.py
├── requirements.txt
└── README.md
```

## Como executar

```bash
git clone https://github.com/neves-diego/mixed-data-consulting.git
cd mixed-data-consulting
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Gerar as bases brutas fictícias para reproduzir o diagnóstico
python src/gerar_dados.py

# Abrir o notebook de diagnóstico
jupyter notebook notebooks/01_diagnostico_dados.ipynb

# Em outro terminal, iniciar o dashboard
python -m streamlit run app.py
```

O dashboard ficará disponível em `http://localhost:8501`.

O script `src/gerar_dados.py` cria os arquivos em `data/raw/`. Essas bases são ignoradas pelo Git porque contêm dados de trabalho gerados localmente. Execute o gerador antes do notebook; os resultados salvos anteriormente foram limpos para evitar que saídas de uma execução antiga sejam confundidas com os dados atuais. O dashboard utiliza os arquivos analíticos versionados em `data/analytics/`.

## Limitações e interpretação

- Os dados são fictícios e servem para demonstrar o processo analítico.
- Três clientes faturados não possuem apontamentos de horas.
- Receita por hora não representa lucro ou margem.
- O status das entregas não comprova cumprimento de prazos.
- Inconsistências de datas impedem conclusões confiáveis sobre a duração do ciclo comercial.
- Os valores dos projetos pontuais não foram somados ao faturamento histórico, evitando possível dupla contagem.

## Conclusão

O principal resultado deste trabalho foi construir uma visão integrada de áreas que normalmente são acompanhadas separadamente. A análise mostra como dados organizados podem revelar concentração de receita, desvios de planejamento e oportunidades de melhoria na gestão — e como esses achados podem ser traduzidos em recomendações compreensíveis para quem toma decisões.

## Autor

**Diego Neves** · [GitHub](https://github.com/neves-diego) · [LinkedIn](https://www.linkedin.com/in/diegoneves-analistadedados/)
