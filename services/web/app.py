"""Interfaz (andamio). Solo presenta; sin lógica de negocio. Ver services/web/AGENTS.md."""

import os

import httpx
import streamlit as st

SERVICES = {
    "data": os.getenv("DATA_SERVICE_URL", "http://localhost:8001"),
    "models": os.getenv("MODELS_SERVICE_URL", "http://localhost:8002"),
    "agents": os.getenv("AGENTS_SERVICE_URL", "http://localhost:8003"),
}

st.set_page_config(page_title="Sabermetría para todos", page_icon="⚾", layout="wide")
st.title("Sabermetría para todos")
st.caption("Etapa 0: andamio. Las pestañas se llenan según el plan (docs/06-plan.md).")

with st.sidebar:
    st.subheader("Estado de los servicios")
    for name, url in SERVICES.items():
        try:
            ok = httpx.get(f"{url}/health", timeout=2).status_code == 200
        except httpx.HTTPError:
            ok = False
        st.write(("🟢 " if ok else "🔴 ") + name)

tabs = st.tabs(["Aprende", "Estadísticas", "Leaderboards", "Compara", "Modelos", "Mito o dato"])
pendientes = [
    "Fichas de conceptos y profesor con IA (etapa 5).",
    "Estadísticas por año de bateadores y pitchers (etapa 2).",
    "Mejores y más bajos con calificación mínima (etapa 2).",
    "Comparador con gráficas (etapa 4).",
    "Stuff+ por liga y tipo de lanzamiento (etapa 3). La escala es relativa a cada liga.",
    "Mitos desmontados con datos (etapa 4).",
]
for tab, texto in zip(tabs, pendientes, strict=True):
    with tab:
        st.info(texto)
