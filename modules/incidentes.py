import streamlit as st
from datetime import date
from config.database import SessionLocal
from models.incidente import Incidente

def incidentes():

    st.header("⚠️ Incidentes")

    db = SessionLocal()

    with st.form("form_incidente"):
        tipo = st.selectbox("Tipo", ["Accidente", "Incidente", "Casi accidente"])
        fecha = st.date_input("Fecha", date.today())
        descripcion = st.text_area("Descripción")
        severidad = st.selectbox("Severidad", ["Baja", "Media", "Alta"])

        guardar = st.form_submit_button("Registrar")

    if guardar:
        nuevo = Incidente(
            tipo=tipo,
            fecha=fecha,
            descripcion=descripcion,
            severidad=severidad
        )
        st.success("Incidente registrado")

        analisis = analizar_con_ia(descripcion)

        st.subheader("🤖 Análisis IA")
        st.info(analisis)
        db.add(nuevo)
        db.commit()

        st.success("Incidente registrado")

import streamlit as st

def analizar_con_ia(descripcion):

    # Simulación IA (luego conectas OpenAI)
    if "choque" in descripcion.lower():
        return "Riesgo alto: reforzar capacitación en conducción defensiva"
    elif "derrame" in descripcion.lower():
        return "Riesgo ambiental: activar plan de contingencia"
    else:
        return "Evaluar causa raíz con metodología 5 por qué"
    
    from utils.ia import analizar_incidente