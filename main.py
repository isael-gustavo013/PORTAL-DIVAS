import streamlit as st

from portal_divas.pages.inicio import render_home
from portal_divas.pages.sobredivas import render_sobredivas
from portal_divas.styles import load_styles


st.set_page_config(
    page_title="Portal DIVAS",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_styles()

if st.query_params.get("pagina") == "sobredivas":
    render_sobredivas()
else:
    render_home()
