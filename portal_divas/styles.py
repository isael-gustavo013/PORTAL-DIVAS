from pathlib import Path

import streamlit as st


STYLES_PATH = Path(__file__).parent / "styles.css"


def load_styles() -> None:
    """Carrega os estilos separados da estrutura e do conteúdo da página."""
    st.markdown(
        f"<style>{STYLES_PATH.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )
