import streamlit as st

from portal_divas.home import render_home
from portal_divas.styles import load_styles


st.set_page_config(
    page_title="Portal DIVAS",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_styles()
render_home()
