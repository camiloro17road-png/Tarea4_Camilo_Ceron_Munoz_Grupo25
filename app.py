import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Calidad del Aire - Colombia", layout="wide")

st.title("🌬️ Dashboard de Calidad del Aire en Colombia (SISAIRE)")
st.markdown("Análisis interactivo de contaminantes atmosféricos por departamento, municipio y año.")

@st.cache_data
def cargar_datos():
    df = pd.read_csv("https://www.datos.gov.co/resource/kekd-7v7h.csv")
    df["latitud"] = pd.to_numeric(df["latitud"], errors="coerce")
    df["longitud"] = pd.to_numeric(df["longitud"], errors="coerce")
    df["promedio"] = pd.to_numeric(df["promedio"], errors="coerce")
    return df

df = cargar_datos()

# --- BARRA LATERAL (FILTROS) ---
st.sidebar.header("Filtros de búsqueda")

departamentos = ["Todos"] + sorted(df["nombre_del_departamento"].dropna().unique().tolist())
depto_sel = st.sidebar.selectbox("Departamento:", departamentos)

variables = sorted(df["variable"].dropna().unique().tolist())
var_sel = st.sidebar.selectbox("Contaminante (Variable):", variables)

df_filtrado = df[df["variable"] == var_sel]
if depto_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nombre_del_departamento"] == depto_sel]

# --- MÉTRICAS PRINCIPALES (KPIs) ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Registros", f"{len(df_filtrado):,}")
col2.metric("Promedio Concentración", f"{df_filtrado['promedio'].mean():.2f}")
col3.metric("Valor Máximo", f"{df_filtrado['promedio'].max():.2f}")
col4.metric("Estaciones Activas", df_filtrado["estaci_n"].nunique() if "estaci_n" in df_filtrado.columns else "N/A")

st.divider()

# --- GRÁFICAS ---
graf1, graf2 = st.columns(2)

with graf1:
    st.subheader(f"Top 10 Municipios con mayor promedio de {var_sel}")
    top_mun = (
        df_filtrado.groupby("nombre_del_municipio")["promedio"]
        .mean()
        .reset_index()
        .sort_values(by="promedio", ascending=False)
        .head(10)
    )
    fig_bar = px.bar(
        top_mun,
        x="promedio",
        y="nombre_del_municipio",
        orientation="h",
        color="promedio",
        color_continuous_scale="Reds",
        labels={"promedio": "Concentración Promedio", "nombre_del_municipio": "Municipio"}
    )
    fig_bar.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_bar, use_container_width=True)

with graf2:
    st.subheader(f"Evolución Anual de {var_sel}")
    if "a_o" in df_filtrado.columns:
        evol_anual = df_filtrado.groupby("a_o")["promedio"].mean().reset_index()
        fig_line = px.line(
            evol_anual,
            x="a_o",
            y="promedio",
            markers=True,
            labels={"a_o": "Año", "promedio": "Concentración Promedio"}
        )
        st.plotly_chart(fig_line, use_container_width=True)

# --- MAPA DE ESTACIONES ---
st.subheader("📍 Ubicación Geográfica de las Estaciones de Monitoreo")
df_mapa = df_filtrado.dropna(subset=["latitud", "longitud"]).drop_duplicates(subset=["latitud", "longitud"])

if not df_mapa.empty:
    fig_map = px.scatter_map(
        df_mapa,
        lat="latitud",
        lon="longitud",
        color="promedio",
        size="promedio",
        hover_name="nombre_del_municipio",
        hover_data=["nombre_del_departamento", "promedio"],
        color_continuous_scale="YlOrRd",
        zoom=4.5,
        map_style="open-street-map"
    )
    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.info("No hay coordenadas válidas para mostrar en el mapa con los filtros actuales.")

# --- TABLA DE DATOS ---
with st.expander("Ver tabla de datos filtrados"):
    st.dataframe(df_filtrado.head(100), use_container_width=True)
