import streamlit as st
import pandas as pd
from config.database import SessionLocal
from models.incidente import Incidente

def dashboard():

    st.title("📊 Dashboard SIG - Gestión de Indicadores")

    db = SessionLocal()
    incidentes = db.query(Incidente).all()

    # ==============================
    # VALIDACIÓN
    # ==============================
    if not incidentes:
        st.warning("No hay incidentes registrados aún")
        return

    # ==============================
    # CONVERTIR A DATAFRAME
    # ==============================
    data = []
    for i in incidentes:
        data.append({
            "fecha": i.fecha,
            "tipo": i.tipo,
            "severidad": i.severidad
        })

    df = pd.DataFrame(data)

    # Convertir fechas
    df["fecha"] = pd.to_datetime(df["fecha"], errors='coerce')
    df = df.dropna(subset=["fecha"])

    # ==============================
    # KPIs
    # ==============================
    total = len(df)
    accidentes = len(df[df["tipo"] == "Accidente"])

    # ⚠️ Esto luego lo conectamos a horas reales
    horas_hombre = 200000  

    IF = (accidentes * 1_000_000) / horas_hombre if horas_hombre else 0
    IS = (accidentes * 1_000) / horas_hombre if horas_hombre else 0

    st.subheader("📌 Indicadores Clave (KPIs)")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Incidentes", total)
    col2.metric("Índice de Frecuencia (IF)", round(IF, 2))
    col3.metric("Índice de Severidad (IS)", round(IS, 2))

    # ==============================
    # ALERTAS AUTOMÁTICAS
    # ==============================
    if total > 10:
        st.error("🔴 Alto número de incidentes")
    elif total > 5:
        st.warning("🟡 Nivel de incidentes moderado")
    else:
        st.success("🟢 Nivel de incidentes controlado")

    # ==============================
    # TENDENCIA MENSUAL
    # ==============================
    st.subheader("📈 Tendencia de Incidentes por Mes")

    df["mes"] = df["fecha"].dt.to_period("M").astype(str)
    mensual = df.groupby("mes").size()

    st.line_chart(mensual)

    # ==============================
    # INCIDENTES POR TIPO
    # ==============================
    st.subheader("📊 Incidentes por Tipo")

    tipo = df["tipo"].value_counts()
    tipo_df = pd.DataFrame(tipo)
    tipo_df.columns = ["Cantidad"]

    st.bar_chart(tipo_df)

    # ==============================
    # SEVERIDAD
    # ==============================
    st.subheader("⚠️ Distribución por Severidad")

    severidad = df["severidad"].value_counts()
    sev_df = pd.DataFrame(severidad)
    sev_df.columns = ["Cantidad"]

    st.bar_chart(sev_df)

    # ==============================
    # TABLA DETALLE
    # ==============================
    st.subheader("📋 Detalle de Incidentes")

    st.dataframe(df.sort_values(by="fecha", ascending=False), use_container_width=True)