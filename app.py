import streamlit as st

from config.database import engine, Base, SessionLocal
from models.usuario import Usuario
from utils.helpers import hash_password

from modules import login, dashboard, inspecciones, incidentes, no_conformidades

# Crear tablas
Base.metadata.create_all(bind=engine)

# Crear usuario admin automático
db = SessionLocal()
admin = db.query(Usuario).filter(Usuario.username == "admin").first()

if not admin:
    db.add(Usuario(
        username="admin",
        password=hash_password("1234"),
        rol="admin"
    ))
    db.commit()

# Config
st.set_page_config(page_title="SIG Platform", layout="wide")

if "login" not in st.session_state:
    st.session_state["login"] = False

if not st.session_state["login"]:
    login.login()

else:
    rol = st.session_state["rol"]

    st.sidebar.title(f"SIG Platform ({rol})")

    menu = ["Dashboard"]

    if rol in ["admin", "supervisor"]:
        menu += ["Inspecciones", "Incidentes", "No Conformidades"]

    if rol == "admin":
        menu += ["Cumplimiento Legal"]

    opcion = st.sidebar.selectbox("Menú", menu)

    if opcion == "Dashboard":
        dashboard.dashboard()

    elif opcion == "Inspecciones":
        inspecciones.inspecciones()

    elif opcion == "Incidentes":
        incidentes.incidentes()

    elif opcion == "No Conformidades":
        no_conformidades.no_conformidades()

    elif opcion == "Cumplimiento Legal":
        import modules.legal as legal
        legal.legal()

    
    menu += ["Horas Hombre"]