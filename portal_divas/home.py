import base64
from pathlib import Path
import time

import streamlit as st


NAV_ITEMS = ["Início", "Sobre", "Conteúdos", "Projetos", "Participe"]

HERO_SLIDES = [
    {
        "eyebrow": "CONHECIMENTO · CONEXÃO · TRANSFORMAÇÃO",
        "title": "Ideias que|abrem caminhos.",
        "copy": "Um espaço para descobrir iniciativas, compartilhar conhecimento e aproximar pessoas que fazem a diferença.",
        "action": "Conheça o Portal DIVAS",
        "target": "#explorar",
        "art": "IDEIAS EM MOVIMENTO",
        "image": "hero-ideias.svg",
        "alt": "Formas circulares e traços em tons de rosa e laranja simbolizam ideias conectadas.",
    },
    {
        "eyebrow": "PESQUISA · DIÁLOGO · DESCOBERTA",
        "title": "Conhecimento|que circula.",
        "copy": "Encontre conteúdos e perspectivas que conectam experiências e ampliam conversas.",
        "action": "Explore os conteúdos",
        "target": "#explorar",
        "art": "SABER COMPARTILHADO",
        "image": "hero-conhecimento.svg",
        "alt": "Ilustração de um livro aberto em tons de lavanda e coral.",
    },
    {
        "eyebrow": "PARTICIPAÇÃO · PRESENÇA · MUDANÇA",
        "title": "Boas ideias|ganham espaço.",
        "copy": "Conheça iniciativas em movimento e descubra maneiras de participar.",
        "action": "Veja como participar",
        "target": "#explorar",
        "art": "IDEIAS EM AÇÃO",
        "image": "hero-participacao.svg",
        "alt": "Formas abstratas conectadas em tons de rosa, coral e lilás.",
    },
]

CATEGORIES = [
    ("01", "Conheça o portal", "Quem somos e o que nos move."),
    ("02", "Ideias e conhecimento", "Conteúdos, pesquisas e conversas."),
    ("03", "Ações em movimento", "Projetos, iniciativas e participação."),
]
ASSETS_DIR = Path(__file__).parent / "assets"


def _asset_data_uri(filename: str) -> str:
    """Embute SVG local para preservar o carregamento simples do protótipo."""
    encoded = base64.b64encode((ASSETS_DIR / filename).read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


@st.fragment(run_every="6s")
def _render_hero_carousel() -> None:
    if "hero_slide" not in st.session_state:
        st.session_state.hero_slide = 0
    now = time.monotonic()
    last_change = st.session_state.get("hero_last_change", now)
    if now - last_change >= 6:
        st.session_state.hero_slide = (st.session_state.hero_slide + 1) % len(HERO_SLIDES)
    st.session_state.hero_last_change = now

    slide_index = st.session_state.hero_slide % len(HERO_SLIDES)
    slide = HERO_SLIDES[slide_index]
    title_first, title_second = slide["title"].split("|")
    title = f"{title_first}<br><span>{title_second}</span>"
    dots = "".join(
        f'<span class="hero-dot {"is-active" if index == slide_index else ""}" aria-label="Slide {index + 1}"></span>'
        for index in range(len(HERO_SLIDES))
    )

    st.markdown(
        f"""
        <main id="inicio">
          <section class="hero hero-slide--{slide_index + 1}">
            <div class="hero-copy-block">
              <p class="eyebrow"><span class="eyebrow-line"></span> {slide["eyebrow"]}</p>
              <h1>{title}</h1>
              <p class="hero-copy">{slide["copy"]}</p>
              <a class="hero-link" href="{slide["target"]}">{slide["action"]} <span>↗</span></a>
            </div>
            <div class="hero-art hero-art--{slide_index + 1}">
              <img class="hero-illustration" src="{_asset_data_uri(slide["image"])}" alt="{slide["alt"]}">
              <span class="art-caption">{slide["art"]}</span>
            </div>
            <div class="hero-controls" aria-label="Controles do carrossel">
              <span class="hero-pagination">{slide_index + 1:02d}<i>/</i>{len(HERO_SLIDES):02d}</span>
              <span class="hero-dots" aria-hidden="true">{dots}</span>
            </div>
          </section>
        </main>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="hero_controls_row"):
        previous, spacer, next_slide = st.columns([1, 8, 1])
        with previous:
            if st.button("←", key="hero_previous", help="Slide anterior", use_container_width=True):
                st.session_state.hero_slide = (slide_index - 1) % len(HERO_SLIDES)
                st.session_state.hero_last_change = time.monotonic()
        with next_slide:
            if st.button("→", key="hero_next", help="Próximo slide", use_container_width=True):
                st.session_state.hero_slide = (slide_index + 1) % len(HERO_SLIDES)
                st.session_state.hero_last_change = time.monotonic()


def _render_navigation(mode: str) -> None:
    if mode == "Lateral" and not st.session_state.get("mobile_menu_open", False):
        with st.sidebar:
            st.markdown('<div class="sidebar-brand">✳ <span>DIVAS</span></div>', unsafe_allow_html=True)
            st.caption("PORTAL DE CONHECIMENTO")
            for item in NAV_ITEMS:
                st.markdown(f'<div class="sidebar-link">{item}</div>', unsafe_allow_html=True)
            st.divider()
            st.markdown('<div class="sidebar-note">Um espaço para compartilhar e conectar.</div>', unsafe_allow_html=True)
        return

    links = "".join(
        f'<a class="nav-link {"is-current" if item == "Início" else ""}" href="#{"inicio" if item == "Início" else "explorar" if item in ("Conteúdos", "Projetos") else "sobre"}">{item}</a>'
        for item in NAV_ITEMS
    )
    st.markdown(
        f"""
        <header class="topbar">
          <a class="brand" href="#inicio" aria-label="Portal DIVAS, início">
            <span class="brand-mark">✳</span><span class="brand-name">DIVAS</span>
          </a>
          <nav class="desktop-nav" aria-label="Navegação principal">{links}</nav>
          <a class="nav-cta" href="#explorar">Explorar <span aria-hidden="true">↗</span></a>
          <details class="mobile-nav">
            <summary aria-label="Abrir navegação"><span></span><span></span></summary>
            <nav aria-label="Navegação móvel">{links}<a class="mobile-cta" href="#explorar">Explorar conteúdos ↗</a></nav>
          </details>
        </header>
        """,
        unsafe_allow_html=True,
    )


def render_home() -> None:
    st.markdown('<div class="prototype-kicker">ESTUDO DE INTERFACE <span>·</span> VERSÃO 01</div>', unsafe_allow_html=True)
    mode = st.radio(
        "Comparar estilo de navegação",
        ["Superior", "Lateral"],
        horizontal=True,
        label_visibility="collapsed",
        key="navigation_mode",
    )
    _render_navigation(mode)

    _render_hero_carousel()

    st.markdown(
        """
          <section class="intro-row" id="sobre">
            <div class="intro-label-block">
              <p class="section-eyebrow">UM PORTAL, MUITAS POSSIBILIDADES</p>
              <span class="intro-index">01 <i>—</i> DIVAS</span>
            </div>
            <h2 class="intro-text">Conhecimento ganha força<br>quando <em>circula.</em></h2>
            <div class="intro-copy-block">
              <p class="intro-aside">O Portal DIVAS aproxima pessoas, ideias e iniciativas em um espaço feito para explorar e participar.</p>
              <a class="intro-link" href="#explorar">Descubra o que nos conecta <span>↗</span></a>
            </div>
            <span class="intro-spark" aria-hidden="true">✳</span>
          </section>

          <section class="explore-section" id="explorar">
            <div class="section-heading"><div><p class="section-eyebrow">EXPLORE O DIVAS</p><h2>Por onde começamos?</h2></div><span class="heading-index">3 FRENTES</span></div>
            <div class="category-grid">
        """,
        unsafe_allow_html=True,
    )

    columns = st.columns(3, gap="small")
    for column, (number, title, description) in zip(columns, CATEGORIES):
        with column:
            st.markdown(
                f"""
                <article class="category-card category-card--{number}">
                  <span class="card-number">{number} <i>—</i> DIVAS</span>
                  <span class="card-arrow" aria-hidden="true">↗</span>
                  <div class="category-visual category-visual--{number}" aria-hidden="true"><span></span><i></i><b></b></div>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </article>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
            </div>
          </section>
          <footer class="site-footer"><a class="footer-brand" href="#inicio">✳ DIVAS</a><span>Um espaço para ideias em movimento.</span><a href="#inicio">Voltar ao topo ↑</a></footer>
        """,
        unsafe_allow_html=True,
    )
