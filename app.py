
# ============================================================
# PORTFOLIO OPTIMIZER & INVESTMENT ANALYTICS
# Executive Dashboard
# ============================================================

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# 1. CONFIGURACIÓN GENERAL
# ============================================================

st.set_page_config(
    page_title="Portfolio Optimizer | Dashboard",
    page_icon="📊",
    layout="wide"
)

DIRECTORIO_DATOS = Path(__file__).parent / "data"

ARCHIVOS = {
    "Precios históricos": "precios_historicos.csv",
    "Rendimientos históricos": "rendimientos_historicos.csv",
    "Optimización": "resultados_optimizacion.csv",
    "Composición": "composicion_portafolio.csv",
    "Frontera eficiente": "frontera_eficiente.csv",
    "Contribución al riesgo": "contribucion_riesgo.csv",
    "Backtest Rolling": "backtest_rolling.csv",
    "Backtest Expanding": "backtest_expanding.csv",
    "Walk-Forward": "comparacion_walk_forward.csv",
    "Bootstrap": "resultados_bootstrap.csv",
    "Intervalos Bootstrap": "intervalos_bootstrap.csv",
    "Sensibilidad Bootstrap": "sensibilidad_bootstrap.csv"
}


# ============================================================
# 2. CARGA Y VALIDACIÓN DE DATOS
# ============================================================

@st.cache_data
def cargar_datos():

    datos = {}

    for nombre, archivo in ARCHIVOS.items():

        ruta = DIRECTORIO_DATOS / archivo

        if ruta.exists():

            datos[nombre] = pd.read_csv(
                ruta,
                index_col=0
            )

        else:
            datos[nombre] = None

    return datos


datos = cargar_datos()


def obtener_datos(nombre):

    return datos.get(nombre)


def mostrar_tabla(nombre):

    dataframe = obtener_datos(nombre)

    if dataframe is not None and not dataframe.empty:

        st.dataframe(
            dataframe,
            use_container_width=True
        )

    else:

        st.warning(
            f"No hay datos disponibles para: {nombre}"
        )


def encontrar_columna(dataframe, palabras):

    for columna in dataframe.columns:

        nombre = str(columna).lower()

        if any(palabra in nombre for palabra in palabras):

            return columna

    return None


# ============================================================
# 3. ENCABEZADO Y NAVEGACIÓN
# ============================================================

st.title("Portfolio Optimizer & Investment Analytics")

st.caption(
    "Sistema cuantitativo de análisis, optimización "
    "y evaluación de portafolios de inversión."
)

st.divider()

seccion = st.sidebar.selectbox(
    "Navegación",
    [
        "Resumen ejecutivo",
        "Optimización",
        "Rendimiento y riesgo",
        "Backtesting",
        "Validación estadística",
        "Datos del proyecto"
    ]
)


# ============================================================
# 4. RESUMEN EJECUTIVO
# ============================================================

if seccion == "Resumen ejecutivo":

    st.header("Resumen ejecutivo")

    rolling = obtener_datos("Backtest Rolling")
    composicion = obtener_datos("Composición")

    if rolling is not None and not rolling.empty:

        columnas_disponibles = rolling.columns.tolist()

        if (
            "Estrategia" in columnas_disponibles
            and "Equiponderado" in columnas_disponibles
        ):

            rendimientos_estrategia = (
                pd.to_numeric(
                    rolling["Estrategia"],
                    errors="coerce"
                ).dropna()
            )

            rendimientos_benchmark = (
                pd.to_numeric(
                    rolling["Equiponderado"],
                    errors="coerce"
                ).dropna()
            )

            capital_estrategia = (
                1 + rendimientos_estrategia
            ).cumprod()

            capital_benchmark = (
                1 + rendimientos_benchmark
            ).cumprod()

            n = len(rendimientos_estrategia)

            if n > 0:

                cagr = (
                    capital_estrategia.iloc[-1]
                    ** (252 / n)
                ) - 1

                volatilidad = (
                    rendimientos_estrategia.std()
                    * np.sqrt(252)
                )

                rentabilidad_total = (
                    capital_estrategia.iloc[-1] - 1
                )

                sharpe = (
                    (rendimientos_estrategia.mean() * 252 - 0.04)
                    / volatilidad
                    if volatilidad > 0
                    else np.nan
                )

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "CAGR",
                    f"{cagr:.2%}"
                )

                col2.metric(
                    "Rentabilidad total",
                    f"{rentabilidad_total:.2%}"
                )

                col3.metric(
                    "Volatilidad anualizada",
                    f"{volatilidad:.2%}"
                )

                col4.metric(
                    "Sharpe",
                    f"{sharpe:.3f}"
                )

                st.subheader("Evolución del capital")

                capital_comparado = pd.DataFrame({
                    "Estrategia Rolling": capital_estrategia.values,
                    "Benchmark equiponderado": capital_benchmark.values
                })

                figura = px.line(
                    capital_comparado,
                    title="Evolución del capital acumulado",
                    labels={
                        "value": "Capital inicial = 1",
                        "index": "Observación",
                        "variable": "Portafolio"
                    }
                )

                st.plotly_chart(
                    figura,
                    use_container_width=True
                )

    if composicion is not None:

        st.subheader("Composición del portafolio")

        mostrar_tabla("Composición")

    st.info(
        "Los indicadores de esta sección corresponden al "
        "backtest Rolling neto de costes, no a rentabilidades "
        "garantizadas ni a resultados futuros."
    )


# ============================================================
# 5. OPTIMIZACIÓN
# ============================================================

elif seccion == "Optimización":

    st.header("Optimización del portafolio")

    composicion = obtener_datos("Composición")
    optimizacion = obtener_datos("Optimización")
    frontera = obtener_datos("Frontera eficiente")

    if composicion is not None:

        st.subheader("Ponderaciones por activo")

        columna_activo = encontrar_columna(
            composicion,
            ["activo", "ticker"]
        )

        columna_peso = encontrar_columna(
            composicion,
            ["ponderación (%)", "ponderacion (%)"]
        )

        if columna_activo and columna_peso:

            figura = px.bar(
                composicion,
                x=columna_activo,
                y=columna_peso,
                title="Distribución de ponderaciones",
                labels={
                    columna_activo: "Activo",
                    columna_peso: "Ponderación (%)"
                }
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

        mostrar_tabla("Composición")

    st.subheader("Resultados de optimización")
    mostrar_tabla("Optimización")

    st.subheader("Frontera eficiente")

    if frontera is not None and not frontera.empty:

        columnas_numericas = frontera.select_dtypes(
            include=np.number
        ).columns.tolist()

        if len(columnas_numericas) >= 2:

            col_x, col_y = st.columns(2)

            with col_x:

                eje_x = st.selectbox(
                    "Variable del eje X",
                    columnas_numericas,
                    key="frontera_x"
                )

            with col_y:

                eje_y = st.selectbox(
                    "Variable del eje Y",
                    columnas_numericas,
                    index=1,
                    key="frontera_y"
                )

            figura = px.scatter(
                frontera,
                x=eje_x,
                y=eje_y,
                title="Exploración de la frontera eficiente"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

        mostrar_tabla("Frontera eficiente")


# ============================================================
# 6. RENDIMIENTO Y RIESGO
# ============================================================

elif seccion == "Rendimiento y riesgo":

    st.header("Análisis de rendimiento y riesgo")

    precios = obtener_datos("Precios históricos")
    riesgo = obtener_datos("Contribución al riesgo")

    if precios is not None and not precios.empty:

        st.subheader("Precios históricos")

        precios_numericos = precios.select_dtypes(
            include=np.number
        )

        if not precios_numericos.empty:

            figura = px.line(
                precios_numericos,
                title="Evolución histórica de precios ajustados"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

    if riesgo is not None:

        st.subheader("Contribución al riesgo")

        mostrar_tabla("Contribución al riesgo")

        columnas_numericas = riesgo.select_dtypes(
            include=np.number
        ).columns.tolist()

        if columnas_numericas:

            columna_grafico = st.selectbox(
                "Variable de contribución",
                columnas_numericas,
                key="contribucion_columna"
            )

            figura = px.bar(
                riesgo,
                y=columna_grafico,
                title="Contribución individual al riesgo"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

    rendimientos = obtener_datos("Rendimientos históricos")

    if rendimientos is not None:

        st.subheader("Rendimientos históricos")

        mostrar_tabla("Rendimientos históricos")


# ============================================================
# 7. BACKTESTING Y WALK-FORWARD
# ============================================================

elif seccion == "Backtesting":

    st.header("Evaluación fuera de muestra")

    rolling = obtener_datos("Backtest Rolling")
    expanding = obtener_datos("Backtest Expanding")

    walk_forward = obtener_datos("Walk-Forward")

    if rolling is not None:

        st.subheader("Backtest Rolling")

        mostrar_tabla("Backtest Rolling")

    if expanding is not None:

        st.subheader("Backtest Expanding")

        mostrar_tabla("Backtest Expanding")

    if walk_forward is not None:

        st.subheader("Comparación Walk-Forward")

        mostrar_tabla("Walk-Forward")

    if rolling is not None and not rolling.empty:

        columnas_requeridas = [
            "Estrategia",
            "Equiponderado"
        ]

        if all(
            columna in rolling.columns
            for columna in columnas_requeridas
        ):

            capital = pd.DataFrame({
                "Estrategia Rolling": (
                    1 + rolling["Estrategia"]
                ).cumprod(),

                "Benchmark": (
                    1 + rolling["Equiponderado"]
                ).cumprod()
            })

            figura = px.line(
                capital,
                title="Comparación de capital acumulado"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )


# ============================================================
# 8. VALIDACIÓN ESTADÍSTICA
# ============================================================

elif seccion == "Validación estadística":

    st.header("Validación estadística")

    bootstrap = obtener_datos("Bootstrap")
    intervalos = obtener_datos("Intervalos Bootstrap")
    sensibilidad = obtener_datos("Sensibilidad Bootstrap")

    if intervalos is not None:

        st.subheader("Intervalos Bootstrap")

        mostrar_tabla("Intervalos Bootstrap")

    if bootstrap is not None and not bootstrap.empty:

        st.subheader("Distribución de diferencias")

        columnas_disponibles = bootstrap.columns.tolist()

        if "Diferencia CAGR" in columnas_disponibles:

            figura = px.histogram(
                bootstrap,
                x="Diferencia CAGR",
                nbins=40,
                title="Distribución Bootstrap de diferencias de CAGR"
            )

            figura.add_vline(
                x=0,
                line_dash="dash"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

        if "Diferencia Sharpe" in columnas_disponibles:

            figura = px.histogram(
                bootstrap,
                x="Diferencia Sharpe",
                nbins=40,
                title="Distribución Bootstrap de diferencias de Sharpe"
            )

            figura.add_vline(
                x=0,
                line_dash="dash"
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

    if sensibilidad is not None:

        st.subheader("Sensibilidad a la longitud de bloque")

        mostrar_tabla("Sensibilidad Bootstrap")

    st.warning(
        "Los intervalos Bootstrap y las frecuencias de superioridad "
        "son estimaciones basadas en el historial observado. "
        "No representan probabilidades garantizadas de resultados futuros."
    )


# ============================================================
# 9. EXPLORADOR DE DATOS
# ============================================================

elif seccion == "Datos del proyecto":

    st.header("Explorador de datos")

    conjunto_seleccionado = st.selectbox(
        "Seleccionar conjunto de datos",
        list(ARCHIVOS.keys())
    )

    dataframe = obtener_datos(conjunto_seleccionado)

    if dataframe is not None:

        st.subheader(conjunto_seleccionado)

        col1, col2 = st.columns(2)

        col1.metric(
            "Registros",
            len(dataframe)
        )

        col2.metric(
            "Columnas",
            len(dataframe.columns)
        )

        st.dataframe(
            dataframe,
            use_container_width=True
        )

        csv = dataframe.to_csv().encode("utf-8")

        st.download_button(
            label="Descargar conjunto CSV",
            data=csv,
            file_name=f"{conjunto_seleccionado}.csv",
            mime="text/csv"
        )

    else:

        st.warning("Este conjunto no está disponible.")


# ============================================================
# 10. PIE DE PÁGINA
# ============================================================

st.divider()

st.caption(
    "Portfolio Optimizer & Investment Analytics | "
    "Python · Pandas · NumPy · SciPy · Streamlit · Plotly"
)

st.caption(
    "Herramienta de análisis cuantitativo con fines informativos. "
    "Los resultados históricos no garantizan resultados futuros."
)

# ==========================================
