import base64
from pathlib import Path

import streamlit as st


_IMAGE_PATH = Path(__file__).resolve().parents[1] / "assets" / "foto_melhorada.jpg"


def _about_image_data_uri() -> str | None:
    """Carrega a foto de st.secrets; usa o arquivo local como fallback."""
    try:
        secret_image = st.secrets.get("divas_photo_base64")
    except (FileNotFoundError, KeyError):
        secret_image = None

    if secret_image:
        image = "".join(secret_image.split())
        base64.b64decode(image, validate=True)
        return f"data:image/jpeg;base64,{image}"

    if not _IMAGE_PATH.is_file():
        return None
    image = base64.b64encode(_IMAGE_PATH.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{image}"


def render_sobredivas() -> None:
    """Apresentação editorial do Portal DIVAS."""
    image = _about_image_data_uri()
    intro_class = "about-intro" if image else "about-intro about-intro--no-photo"
    photo_markup = (
        f'''<figure class="about-photo">
              <img src="{image}" alt="Participantes do DIVAS reunidos em um registro coletivo.">
              <figcaption>Registro coletivo das pessoas que participaram do DIVAS.</figcaption>
            </figure>'''
        if image
        else ""
    )
    st.markdown(
        f"""
        <header class="topbar about-topbar">
          <a class="brand" href="?pagina=inicio" target="_self" aria-label="Portal DIVAS, início">
            <span class="brand-mark">✳</span><span class="brand-name">DIVAS</span>
          </a>
          <nav class="desktop-nav" aria-label="Navegação principal">
            <a class="nav-link" href="?pagina=inicio" target="_self">Início</a>
            <a class="nav-link is-current" href="?pagina=sobredivas" target="_self">Sobre</a>
            <a class="nav-link" href="?pagina=inicio#explorar" target="_self">Conteúdos</a>
            <a class="nav-link" href="?pagina=inicio#explorar" target="_self">Projetos</a>
          </nav>
          <a class="nav-cta" href="?pagina=inicio#explorar" target="_self">Explorar <span aria-hidden="true">↗</span></a>
          <details class="mobile-nav">
            <summary aria-label="Abrir navegação"><span></span><span></span></summary>
            <nav aria-label="Navegação móvel">
              <a class="nav-link" href="?pagina=inicio" target="_self">Início</a>
              <a class="nav-link is-current" href="?pagina=sobredivas" target="_self">Sobre</a>
              <a class="nav-link" href="?pagina=inicio#explorar" target="_self">Conteúdos</a>
              <a class="nav-link" href="?pagina=inicio#explorar" target="_self">Projetos</a>
            </nav>
          </details>
        </header>

        <main class="about-page">
          <section class="{intro_class}" aria-labelledby="about-title">
            <div class="about-intro-copy">
              <p class="section-eyebrow">SOBRE O PORTAL DIVAS</p>
              <h1 id="about-title">Um portal para conhecer ideias e iniciativas em movimento.</h1>
              <p class="about-lead">O DIVAS aproxima conhecimentos, pessoas e ações em um espaço feito para descobrir o que está acontecendo e entender o que move cada iniciativa.</p>
            </div>
            {photo_markup}
          </section>

          <section class="about-story" id="proposito">
            <div class="about-story-heading">
              <p class="section-eyebrow">NOSSO PROPÓSITO</p>
              <h2>Conhecimento ganha sentido quando pode circular.</h2>
            </div>
            <div class="about-story-copy">
              <p>O Portal DIVAS reúne e apresenta conhecimentos, pessoas e iniciativas em um só lugar. A proposta é facilitar descobertas, aproximar experiências e dar visibilidade ao que está em movimento.</p>
              <p>Ao navegar pelo portal, cada pessoa pode encontrar conteúdos, conhecer projetos e acompanhar ações. As informações são organizadas para apresentar seus temas e ajudar o público a compreender por que eles importam.</p>
            </div>
          </section>

          <section class="about-topics" aria-labelledby="about-topics-title">
            <div class="about-topics-heading">
              <p class="section-eyebrow">EXPLORE O PORTAL</p>
              <h2 id="about-topics-title">O que você encontra por aqui</h2>
            </div>
            <div class="about-topic-list">
              <article class="about-topic">
                <span>01 <i>—</i> CONHECIMENTO</span>
                <div><h3>Conteúdos para descobrir</h3><p>Pesquisas, textos e conversas que apresentam ideias e aproximam diferentes perspectivas.</p></div>
              </article>
              <article class="about-topic">
                <span>02 <i>—</i> INICIATIVAS</span>
                <div><h3>Projetos em movimento</h3><p>Ações, projetos e experiências que ajudam a entender como o conhecimento se transforma em prática.</p></div>
              </article>
              <article class="about-topic">
                <span>03 <i>—</i> DIVAS</span>
                <div><h3>Contexto para se aproximar</h3><p>Informações para conhecer o portal, seus temas e as pessoas e iniciativas que dão vida a esse espaço.</p></div>
              </article>
            </div>
          </section>

          <section class="about-invite">
            <p class="section-eyebrow">CONTINUE EXPLORANDO</p>
            <h2>Ideias ganham força quando circulam.</h2>
            <p>Conheça os conteúdos e as iniciativas reunidos no Portal DIVAS.</p>
            <a class="nav-cta" href="?pagina=inicio#explorar" target="_self">Explorar o portal <span aria-hidden="true">↗</span></a>
          </section>
        </main>

        <footer class="site-footer"><a class="footer-brand" href="?pagina=inicio" target="_self">✳ DIVAS</a><span>Um espaço para ideias em movimento.</span><a href="#proposito">Voltar ao propósito ↑</a></footer>
        """,
        unsafe_allow_html=True,
    )
