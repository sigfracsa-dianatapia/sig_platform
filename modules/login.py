import streamlit as st
from config.database import SessionLocal
from models.usuario import Usuario
from utils.helpers import hash_password

def login():

    st.title("🔐 Login SIG Platform")

    db = SessionLocal()

    usuario = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Ingresar"):
        user = db.query(Usuario).filter(
            Usuario.username == usuario,
            Usuario.password == hash_password(password)
        ).first()

        if user:
            st.session_state["login"] = True
            st.session_state["rol"] = user.rol
            st.success("Bienvenido")
        else:
            st.error("Credenciales incorrectas")