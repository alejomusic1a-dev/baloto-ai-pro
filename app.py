
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from collections import Counter

st.set_page_config(
    page_title="BALOTO AI PRO",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 BALOTO AI PRO")
st.subheader("Centro de análisis estadístico")
st.caption("Baloto y Revancha | Análisis educativo")

st.info(
    "Las estadísticas describen resultados anteriores. "
    "No predicen ni garantizan resultados futuros."
)

st.sidebar.title("MENÚ PRINCIPAL")
seccion = st.sidebar.radio(
    "Selecciona una sección",
    [
        "Inicio",
        "Baloto",
        "Revancha",
        "Cargar resultados",
        "Estadísticas"
    ]
)

if "datos" not in st.session_state:
    st.session_state.datos = None

if seccion == "Inicio":
    st.title("Bienvenido a Baloto AI Pro")
    st.write("Sistema de análisis de resultados históricos.")
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Módulos", "2")
        st.write("🎯 Baloto")

    with col2:
        st.metric("Análisis", "Estadístico")
        st.write("🔄 Revancha")

    st.subheader("Funciones del sistema")
    st.write("""
    - Frecuencia de números.
    - Análisis de apariciones.
    - Comparación de resultados.
    - Gráficos estadísticos.
    - Importación de históricos oficiales.
    """)

elif seccion in ["Baloto", "Revancha"]:
    st.title("Análisis de " + seccion)

    archivo = st.file_uploader(
        "Carga el histórico CSV",
        type=["csv"],
        key=seccion
    )

    if archivo:
        try:
            df = pd.read_csv(archivo)
            st.session_state.datos = df
            st.success("Archivo cargado correctamente")
            st.dataframe(df, use_container_width=True)

            columnas = [
                c for c in df.columns
                if c.lower().startswith("n")
            ]

            if columnas:
                numeros = df[columnas].values.flatten()
                numeros = pd.to_numeric(
                    pd.Series(numeros),
                    errors="coerce"
                ).dropna().astype(int)

                frecuencias = Counter(numeros)

                tabla = pd.DataFrame(
                    frecuencias.items(),
                    columns=["Número", "Frecuencia"]
                ).sort_values(
                    "Frecuencia",
                    ascending=False
                )

                st.subheader("Frecuencia histórica")
                st.dataframe(
                    tabla,
                    use_container_width=True
                )

                fig = px.bar(
                    tabla,
                    x="Número",
                    y="Frecuencia",
                    title="Frecuencia de aparición"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
            else:
                st.warning(
                    "El CSV debe tener columnas n1, n2, n3, n4 y n5."
                )

        except Exception as e:
            st.error(f"Error al leer el archivo: {e}")
    else:
        st.info("Carga un archivo CSV para comenzar el análisis.")

elif seccion == "Cargar resultados":
    st.title("Importar resultados históricos")

    st.write(
        "Carga un archivo CSV con los resultados oficiales "
        "que quieras estudiar."
    )

    archivo = st.file_uploader(
        "Seleccionar archivo",
        type=["csv"]
    )

    if archivo:
        try:
            df = pd.read_csv(archivo)
            st.session_state.datos = df
            st.success("Histórico importado")
            st.dataframe(df, use_container_width=True)
        except Exception as e:
            st.error(str(e))

elif seccion == "Estadísticas":
    st.title("Centro de estadísticas")

    if st.session_state.datos is not None:
        df = st.session_state.datos

        st.metric("Registros cargados", len(df))

        st.write("Vista general del histórico")
        st.dataframe(df.describe(), use_container_width=True)
    else:
        st.warning(
            "Primero debes cargar un histórico CSV."
        )

st.divider()
st.caption("BALOTO AI PRO | Versión 1.0")
