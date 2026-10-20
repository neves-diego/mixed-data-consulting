from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# CONFIGURAÇÃO
st.set_page_config(
    page_title="Mixed Comunicação | Business Intelligence",
    page_icon="📊",
    layout="wide"
)

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_ANALYTICS = PASTA_PROJETO / "data" / "analytics"


# CARREGAMENTO DOS DADOS
@st.cache_data
def carregar_dados():
    receita = pd.read_excel(
        PASTA_ANALYTICS / "receita_mensal_clientes.xlsx"
    )

    evolucao = pd.read_excel(
        PASTA_ANALYTICS / "evolucao_financeira.xlsx"
    )

    eficiencia = pd.read_excel(
        PASTA_ANALYTICS / "eficiencia_clientes.xlsx"
    )

    return receita, evolucao, eficiencia


receita, evolucao, eficiencia = carregar_dados()

receita["competencia"] = pd.to_datetime(receita["competencia"])


# CABEÇALHO
st.title("📊 Mixed Comunicação")
st.subheader("Painel de Inteligência de Negócios")

st.caption(
    "Projeto demonstrativo de consultoria de dados "
    "com informações fictícias."
)



def formatar_moeda(valor):
    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

def formatar_numero(valor, casas=1):
    return (
        f"{valor:,.{casas}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


aba_executiva, aba_financeira, aba_operacional, aba_comercial = st.tabs(
    [
        "📊 Visão Executiva",
        "💰 Financeiro e Clientes",
        "⚙️ Operações e Projetos",
        "🤝 Comercial"
    ]
)

with aba_executiva:

    st.subheader("Panorama geral da agência")

    total_receita = receita["receita_total"].sum()
    total_clientes = receita["cliente_id"].nunique()
    total_faturas = receita["quantidade_faturas"].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Faturamento histórico", formatar_moeda(total_receita))
    c2.metric("Clientes faturados", total_clientes)
    c3.metric("Faturas emitidas", int(total_faturas))

    st.caption(
        "Indicadores referentes ao histórico completo de "
        "janeiro de 2025 a junho de 2026."
    )

    st.info(
        "Explore as outras abas para visualizar as análises "
        "financeiras, operacionais e comerciais."
    )

with aba_financeira:
    # FILTRO DE PERÍODO
    st.sidebar.header("Filtros")

    periodos = sorted(receita["competencia"].dropna().unique())

    periodo_selecionado = st.sidebar.select_slider(
        "Selecione o período",
        options=periodos,
        value=(periodos[0], periodos[-1]),
        format_func=lambda data: pd.Timestamp(data).strftime("%m/%Y")
    )

    data_inicio, data_fim = periodo_selecionado

    receita_filtrada = receita[
        receita["competencia"].between(data_inicio, data_fim)
    ].copy()


    # INDICADORES

    faturamento_total = receita_filtrada["receita_total"].sum()
    clientes_faturados = receita_filtrada["cliente_id"].nunique()
    quantidade_faturas = receita_filtrada["quantidade_faturas"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Faturamento no período",
       formatar_moeda(faturamento_total)
    )

    col2.metric(
        "Clientes faturados",
        clientes_faturados
    )

    col3.metric(
        "Faturas emitidas",
        int(quantidade_faturas)
    )


    # EVOLUÇÃO DO FATURAMENTO
    st.divider()
    st.subheader("Evolução mensal do faturamento")

    evolucao_filtrada = (
        receita_filtrada
        .groupby("competencia", as_index=False)
        .agg(faturamento=("receita_total", "sum"))
        .sort_values("competencia")
    )

    fig_evolucao = px.line(
        evolucao_filtrada,
        x="competencia",
        y="faturamento",
        markers=True,
        labels={
            "competencia": "Mês",
            "faturamento": "Faturamento (R$)"
        }
    )

    fig_evolucao.update_layout(
        hovermode="x unified"
    )

    st.plotly_chart(fig_evolucao, config={"responsive": True})


    # FATURAMENTO POR CLIENTE
    st.divider()
    st.subheader("Faturamento por cliente")

    ranking_clientes = (
        receita_filtrada
        .groupby("cliente", as_index=False)
        .agg(faturamento=("receita_total", "sum"))
        .sort_values("faturamento", ascending=False)
    )

    fig_clientes = px.bar(
        ranking_clientes,
        x="faturamento",
        y="cliente",
        orientation="h",
        labels={
            "faturamento": "Faturamento (R$)",
            "cliente": "Cliente"
        }
    )

    fig_clientes.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_clientes, config={"responsive": True})


    # TABELA DE DADOS
    st.divider()
    st.subheader("Detalhamento financeiro")

    st.dataframe(
        receita_filtrada,
        width="stretch",
        hide_index=True
    )
    # =========================================================

with aba_operacional:
    # EFICIÊNCIA OPERACIONAL
    # =========================================================

    st.divider()
    st.header("Eficiência Operacional")

    st.caption(
        "Receita por hora calculada apenas para meses "
        "com faturamento e apontamento de horas correspondentes."
    )

    receita_comparavel = eficiencia["receita_comparavel"].sum()
    horas_comparaveis = eficiencia["horas_comparaveis"].sum()

    receita_por_hora_geral = (
        receita_comparavel / horas_comparaveis
        if horas_comparaveis > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Receita por hora comparável",
        formatar_moeda(receita_por_hora_geral)
    )

    col2.metric(
        "Horas comparáveis",
        formatar_numero(horas_comparaveis)
    )

    col3.metric(
        "Clientes com apontamentos",
        eficiencia["cliente_id"].nunique()
    )

    fig_eficiencia = px.bar(
        eficiencia.sort_values("receita_por_hora"),
        x="receita_por_hora",
        y="cliente",
        orientation="h",
        labels={
            "receita_por_hora": "Receita por hora (R$)",
            "cliente": "Cliente"
        },
        title="Receita por hora por cliente"
    )

    st.plotly_chart(fig_eficiencia, config={"responsive": True})

    st.info(
        "O indicador não representa lucro ou rentabilidade. "
        "Três clientes não possuem registros de horas suficientes "
        "para esse cálculo. Os valores desta seção representam "
        "todo o histórico disponível, independentemente do filtro "
        "financeiro selecionado."
    )


    # =========================================================
    # PROJETOS E EQUIPE
    # =========================================================

    st.divider()
    st.header("Projetos e Equipe")

    projetos = pd.read_excel(
        PASTA_ANALYTICS / "projetos_analitico.xlsx"
    )

    equipe = pd.read_excel(
        PASTA_ANALYTICS / "horas_equipe_resumo.xlsx"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Projetos pontuais",
        len(projetos)
    )

    col2.metric(
        "Horas estimadas",
        f"{projetos['horas_estimadas'].sum():.0f}"
    )

    col3.metric(
        "Horas realizadas",
        f"{projetos['horas_realizadas'].sum():.0f}"
    )

    fig_equipe = px.bar(
        equipe.sort_values("horas_registradas"),
        x="horas_registradas",
        y="profissional",
        orientation="h",
        title="Horas contratuais registradas por profissional",
        labels={
            "horas_registradas": "Horas registradas",
            "profissional": "Profissional"
        }
    )

    st.plotly_chart(fig_equipe, config={"responsive": True})

    st.caption(
        "As horas registradas não representam necessariamente "
        "a carga horária total ou a capacidade dos profissionais."
    )


    # =========================================================
    # =====================================================
    # ENTREGAS DE COMUNICAÇÃO
    # =====================================================

    st.divider()
    st.subheader("Entregas de Comunicação")

    entregas = pd.read_excel(
        PASTA_ANALYTICS / "entregas_analitico.xlsx"
    )

    total_entregas = len(entregas)
    clientes_atendidos = entregas["cliente_id"].nunique()

    c1, c2 = st.columns(2)

    c1.metric("Entregas contratuais registradas", total_entregas)
    c2.metric("Clientes com entregas", clientes_atendidos)

    entregas_servico = (
        entregas["servico"]
        .value_counts()
        .reset_index()
    )

    entregas_servico.columns = ["servico", "quantidade"]

    fig_entregas = px.bar(
        entregas_servico,
        x="quantidade",
        y="servico",
        orientation="h",
        title="Entregas por serviço",
        labels={
            "quantidade": "Quantidade de entregas",
            "servico": "Serviço"
        }
    )

    fig_entregas.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_entregas,
        config={"responsive": True}
    )

    resultados_entregas = (
        entregas["resultado"]
        .value_counts()
        .reset_index()
    )

    resultados_entregas.columns = ["resultado", "quantidade"]

    fig_resultados = px.bar(
        resultados_entregas,
        x="resultado",
        y="quantidade",
        title="Situação das entregas",
        labels={
            "resultado": "Situação",
            "quantidade": "Quantidade"
        }
    )

    st.plotly_chart(
        fig_resultados,
        config={"responsive": True}
    )

    st.caption(
        "A análise considera exclusivamente entregas "
        "registradas dentro da vigência contratual. "
        "Os resultados representam situações registradas, "
        "não necessariamente cumprimento de prazos."
    )
with aba_comercial:
    # COMERCIAL
    # =========================================================

    st.divider()
    st.header("Desempenho Comercial")

    comercial = pd.read_excel(
        PASTA_ANALYTICS / "comercial_analitico.xlsx"
    )

    ganhos = (comercial["resultado"] == "Ganho").sum()
    perdidos = (comercial["resultado"] == "Perdido").sum()
    andamento = (comercial["resultado"] == "Em andamento").sum()

    decididos = ganhos + perdidos

    taxa_ganho = (
        ganhos / decididos * 100
        if decididos > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Leads totais", len(comercial))
    col2.metric("Leads em andamento", andamento)
    col3.metric("Taxa de ganho", f"{formatar_numero(taxa_ganho, 2)}%")

    funil = (
        comercial["resultado"]
        .value_counts()
        .reset_index()
    )

    funil.columns = ["resultado", "quantidade"]

    fig_comercial = px.bar(
        funil,
        x="resultado",
        y="quantidade",
        title="Distribuição dos resultados comerciais",
        labels={
            "resultado": "Resultado",
            "quantidade": "Quantidade de leads"
        }
    )

    st.plotly_chart(fig_comercial, config={"responsive": True})

    st.warning(
        "A base comercial contém 67 registros com "
        "inconsistências temporais. Por isso, indicadores "
        "de duração do ciclo comercial não foram calculados."
    )