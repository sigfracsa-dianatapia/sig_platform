import streamlit as st
import pandas as pd

def legal():

    st.title("⚖️ Cumplimiento Legal Perú")

    data = [
        ["Ley 29783", "Seguridad y Salud en el Trabajo", "Cumple"],
        ["D.S. 005-2012-TR", "Reglamento SST", "Cumple"],
        ["MTC - Transporte", "Revisión Técnica", "Pendiente"],
        ["SOAT", "Seguro obligatorio", "Vencido"]
    ]

    df = pd.DataFrame(data, columns=["Norma", "Descripción", "Estado"])

    st.dataframe(df)

    st.subheader("Alertas")

    alertas = df[df["Estado"] != "Cumple"]

    if not alertas.empty:
        st.error("⚠️ Tienes incumplimientos legales")
        st.dataframe(alertas)
    else:
        st.success("✔️ Cumplimiento al 100%")