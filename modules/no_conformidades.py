import streamlit as st
from config.database import SessionLocal
from models.no_conformidad import NoConformidad

def no_conformidades():

    st.header("📋 No Conformidades")

    db = SessionLocal()

    with st.form("form_nc"):
        proceso = st.text_input("Proceso")
        descripcion = st.text_area("Descripción")
        causa = st.text_area("Causa")
        accion = st.text_area("Acción Correctiva")
        estado = st.selectbox("Estado", ["Abierto", "En proceso", "Cerrado"])

        guardar = st.form_submit_button("Registrar")

    if guardar:
        nc = NoConformidad(
            proceso=proceso,
            descripcion=descripcion,
            causa=causa,
            accion_correctiva=accion,
            estado=estado
        )

        db.add(nc)
        db.commit()

        st.success("No conformidad registrada")