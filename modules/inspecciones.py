import streamlit as st
from datetime import date
from config.database import SessionLocal
from models.inspeccion import Inspeccion

def inspecciones():

    st.header("🚛 Inspecciones")

    db = SessionLocal()

    with st.form("form_inspeccion"):
        unidad = st.text_input("Unidad")
        conductor = st.text_input("Conductor")
        fecha = st.date_input("Fecha", date.today())

        frenos = st.selectbox("Frenos", ["Bueno", "Regular", "Malo"])
        luces = st.selectbox("Luces", ["Bueno", "Regular", "Malo"])
        obs = st.text_area("Observaciones")

        guardar = st.form_submit_button("Guardar")

    if guardar:
        nueva = Inspeccion(
            unidad=unidad,
            conductor=conductor,
            fecha=fecha,
            frenos=frenos,
            luces=luces,
            observaciones=obs
        )

        db.add(nueva)
        db.commit()

        st.success("Inspección registrada")