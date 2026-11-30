import streamlit as st


st.set_page_config(
    page_title="Portal DIVAS",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .block-container {
        max-width: 1100px;
        padding-top: 3rem;
        padding-bottom: 4rem;
      }
      .hero {
        padding: clamp(2rem, 6vw, 4.5rem);
        border-radius: 28px;
        color: #fff;
        background: linear-gradient(125deg, #401258 0%, #762a83 54%, #bd5b8b 100%);
        box-shadow: 0 24px 60px rgba(64, 18, 88, .18);
      }
      .hero-eyebrow {
        margin: 0 0 .75rem;
        color: #f1d8f1;
        font-size: .78rem;
        font-weight: 700;
        letter-spacing: .16em;
        text-transform: uppercase;
      }
      .hero h1 {
        margin: 0;
        color: #fff;
        font-size: clamp(2.5rem, 7vw, 4.5rem);
        line-height: 1.05;
      }
      .hero-copy {
        max-width: 650px;
        margin: 1.25rem 0 0;
        color: #f9edf8;
        font-size: 1.12rem;
        line-height: 1.7;
      }
      .section-label {
        margin: 2.5rem 0 .4rem;
        color: #762a83;
        font-size: .78rem;
        font-weight: 700;
        letter-spacing: .12em;
        text-transform: uppercase;
      }
      @media (max-width: 640px) {
        .block-container { padding-top: 1rem; }
        .hero { border-radius: 20px; }
      }
    </style>
    <section class="hero">
      <p class="hero-eyebrow">Portal DIVAS</p>
      <h1>Um espaço para<br>conectar ideias.</h1>
      <p class="hero-copy">
        Esta é a base inicial do site. Vamos construir aqui a apresentação,
        os conteúdos e as áreas do Portal DIVAS.
      </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<p class="section-label">Começando</p>', unsafe_allow_html=True)
st.subheader("O portal está sendo preparado")
st.write(
    "A estrutura inicial está pronta. O próximo passo é definir quais conteúdos "
    "e páginas farão parte do Portal DIVAS."
)
