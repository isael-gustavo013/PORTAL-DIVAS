import base64
import json
from pathlib import Path

import streamlit as st


NAV_ITEMS = ["Início", "Sobre", "Conteúdos", "Projetos"]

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
        "background": "linear-gradient(112deg,#4b2058 0%,#71327f 58%,#91488f 100%)",
        "glow": "#edaddb35",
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
        "background": "linear-gradient(112deg,#4b2058 0%,#71327f 58%,#91488f 100%)",
        "glow": "#edaddb35",
    },
]

CATEGORIES = [
    ("01", "Conheça o portal", "Quem somos e o que nos move."),
    ("02", "Ideias e conhecimento", "Conteúdos, pesquisas e conversas."),
    ("03", "Ações em movimento", "Projetos, iniciativas e participação."),
]
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


@st.cache_data(show_spinner=False)
def _asset_data_uri(filename: str) -> str:
    """Embute e mantém em cache o SVG local usado pelo carrossel."""
    encoded = base64.b64encode((ASSETS_DIR / filename).read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _render_hero_carousel() -> None:
    """Renderiza o carrossel no navegador para trocar slides sem reruns do Streamlit."""
    slides = [
        {
            **slide,
            "image": _asset_data_uri(slide["image"]),
        }
        for slide in HERO_SLIDES
    ]
    slides_json = json.dumps(slides, ensure_ascii=False).replace("</", "<\\/")
    carousel_html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* {{ box-sizing:border-box; }}
html,body {{ margin:0; min-height:100%; background:transparent; font-family:'DM Sans',Arial,sans-serif; }}
.hero {{ position:relative; isolation:isolate; overflow:hidden; display:grid; grid-template-columns:1fr .92fr; align-items:center; min-height:430px; padding:clamp(2rem,5.6vw,5rem); border-radius:18px; color:#fff; background:linear-gradient(112deg,#4b2058 0%,#71327f 58%,#91488f 100%); transition:background 450ms ease; }}
.hero::after {{ content:''; position:absolute; z-index:-1; width:340px; height:340px; right:14%; top:-230px; border-radius:50%; background:var(--hero-glow,#f2a4c82b); filter:blur(2px); }}
.copy {{ position:relative; z-index:2; max-width:520px; }}
.eyebrow {{ margin:0; color:#d9b8dc; font-size:.64rem; font-weight:700; letter-spacing:.14em; line-height:1.5; }}
.eyebrow-line {{ display:inline-block; vertical-align:middle; width:24px; height:1px; margin-right:.45rem; background:#dd9bca; }}
h1 {{ margin:1.45rem 0 1rem; color:#fff; font:600 clamp(2.55rem,6vw,5rem)/1.02 'DM Sans',Arial,sans-serif; letter-spacing:-.065em; }}
h1 span {{ color:#dfa6ca; }}
.description {{ max-width:405px; margin:0; color:#eee2ef; font-size:.98rem; line-height:1.75; }}
.action,.action:link,.action:visited,.action:hover,.action:active,.action:focus-visible {{ display:inline-flex; align-items:center; gap:1rem; margin-top:1.8rem; padding:0; border:0; color:#f1e6f1; font-size:.83rem; font-weight:600; text-decoration:none; }}
.action span {{ color:#edb7d8; font-size:1.1rem; }}
.art {{ position:relative; z-index:1; justify-self:center; width:min(100%,390px); aspect-ratio:1.15; display:grid; place-items:center; isolation:isolate; }}
.art::before {{ content:''; position:absolute; z-index:-1; inset:12% 9%; border-radius:48% 52% 59% 41% / 45% 40% 60% 55%; background:radial-gradient(ellipse at 37% 34%,#dc91c875 0%,#a754a655 31%,#7f3b9166 57%,#52246022 77%,transparent 78%); filter:blur(2px); transform:rotate(-13deg); }}
.art img {{ display:block; width:100%; height:100%; object-fit:contain; filter:drop-shadow(0 16px 24px #1d082d55); }}
.art-caption {{ position:absolute; bottom:2%; color:#ead8ed; font-size:.55rem; letter-spacing:.16em; text-align:center; }}
.controls {{ position:absolute; z-index:3; right:1.2rem; bottom:1.1rem; display:flex; align-items:center; gap:.65rem; padding:.38rem .45rem .38rem .7rem; border:1px solid #ffffff30; border-radius:999px; background:#32113c88; backdrop-filter:blur(10px); }}
.pagination {{ color:#e8d5e9; font-size:.58rem; letter-spacing:.12em; white-space:nowrap; }}
.pagination i {{ padding:0 .3rem; color:#c88dbd; font-style:normal; }}
.dots {{ display:flex; align-items:center; gap:.3rem; }}
.dot {{ width:5px; height:5px; border-radius:9px; background:#a77eac; transition:width .2s ease,background .2s ease; }}
.dot.active {{ width:15px; background:#e4a8ce; }}
.buttons {{ display:flex; gap:.15rem; padding-left:.55rem; border-left:1px solid #ffffff35; }}
button {{ display:grid; width:30px; height:30px; place-items:center; padding:0; border:0; border-radius:50%; background:transparent; color:#f7eaf5; font:inherit; cursor:pointer; transition:background .18s ease,transform .18s ease; }}
button:hover {{ background:#ffffff20; color:#fff; transform:scale(1.08); }}
button:focus-visible {{ outline:2px solid #f1c9e6; outline-offset:2px; }}
@media(max-width:640px) {{
 .hero {{ display:block; min-height:0; padding:1.6rem 1.25rem 1rem; }}
 .eyebrow {{ font-size:.54rem; letter-spacing:.1em; }}
 h1 {{ margin:1.1rem 0 .8rem; font-size:clamp(2.45rem,11vw,3.4rem); }}
 .description {{ font-size:.9rem; }}
 .action {{ margin-top:1.2rem; }}
 .art {{ width:min(80%,270px); margin:.25rem auto 0; }}
 .art-caption {{ font-size:.48rem; }}
 .controls {{ right:.65rem; bottom:.6rem; gap:.4rem; padding:.28rem .32rem .28rem .5rem; }}
 .buttons {{ gap:0; padding-left:.35rem; }}
 button {{ width:28px; height:28px; }}
}}
</style>
</head>
<body>
<section class="hero" aria-roledescription="carrossel" aria-label="Destaques do Portal DIVAS">
  <div class="copy" aria-live="polite"></div>
  <div class="art"></div>
  <div class="controls">
    <span class="pagination" aria-live="polite"></span>
    <span class="dots" aria-hidden="true"></span>
    <span class="buttons">
      <button type="button" class="previous" aria-label="Slide anterior">←</button>
      <button type="button" class="next" aria-label="Próximo slide">→</button>
    </span>
  </div>
</section>
<script>
const slides = {slides_json};
const copy = document.querySelector('.copy');
const art = document.querySelector('.art');
const pagination = document.querySelector('.pagination');
const dots = document.querySelector('.dots');
let current = 0;
let timer;
function showSlide(index, direction=1) {{
  current = (index + slides.length) % slides.length;
  const slide = slides[current];
  document.querySelector('.hero').style.background = slide.background;
  document.querySelector('.hero').style.setProperty('--hero-glow', slide.glow);
  copy.innerHTML = `<p class="eyebrow"><span class="eyebrow-line"></span> ${{slide.eyebrow}}</p><h1>${{slide.title.split('|')[0]}}<br><span>${{slide.title.split('|')[1]}}</span></h1><p class="description">${{slide.copy}}</p><a class="action" href="${{slide.target}}" target="_top">${{slide.action}} <span>↗</span></a>`;
  art.innerHTML = `<img src="${{slide.image}}" alt="${{slide.alt}}"><span class="art-caption">${{slide.art}}</span>`;
  pagination.innerHTML = `${{String(current + 1).padStart(2,'0')}}<i>/</i>${{String(slides.length).padStart(2,'0')}}`;
  dots.innerHTML = slides.map((_,i) => `<span class="dot ${{i === current ? 'active' : ''}}"></span>`).join('');
  if (direction && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
    [copy, art].forEach(element => element.getAnimations().forEach(animation => animation.cancel()));
    copy.animate(
      [{{opacity:0,transform:`translateX(${{direction * 76}}px) translateY(8px)`}},{{opacity:1,transform:'translateX(0) translateY(0)'}}],
      {{duration:900,easing:'cubic-bezier(.22,.75,.2,1)',fill:'both'}}
    );
    art.animate(
      [{{opacity:0,transform:`translateX(${{direction * 110}}px) scale(.94)`}},{{opacity:1,transform:'translateX(0) scale(1)'}}],
      {{duration:1100,delay:70,easing:'cubic-bezier(.22,.75,.2,1)',fill:'both'}}
    );
  }}
}}
function restartTimer() {{ clearInterval(timer); timer = setInterval(() => showSlide(current + 1, 1), 6000); }}
document.querySelector('.previous').addEventListener('click', () => {{ showSlide(current - 1, -1); restartTimer(); }});
document.querySelector('.next').addEventListener('click', () => {{ showSlide(current + 1, 1); restartTimer(); }});
showSlide(0, 0);
restartTimer();
const reportHeight = () => window.parent.postMessage({{isStreamlitMessage:true,type:'streamlit:setFrameHeight',height:document.documentElement.scrollHeight}}, '*');
new ResizeObserver(reportHeight).observe(document.body);
window.addEventListener('load', reportHeight);
</script>
</body>
</html>"""
    st.iframe(
        carousel_html,
        height=470,
        alt="Carrossel de destaques do Portal DIVAS",
    )


def _render_navigation() -> None:
    current_page = st.query_params.get("pagina", "inicio")
    links = "".join(
        f'<a class="nav-link {"is-current" if (item == "Sobre" and current_page == "sobredivas") or (item == "Início" and current_page != "sobredivas") else ""}" href="{"?pagina=inicio" if item == "Início" else "?pagina=sobredivas" if item == "Sobre" else "?pagina=inicio#explorar"}" target="_self">{item}</a>'
        for item in NAV_ITEMS
    )
    st.markdown(
        f"""
        <header class="topbar about-topbar">
          <a class="brand" href="?pagina=inicio" target="_self" aria-label="Portal DIVAS, início">
            <span class="brand-mark">✳</span><span class="brand-name">DIVAS</span>
          </a>
          <nav class="desktop-nav" aria-label="Navegação principal">{links}</nav>
          <a class="nav-cta" href="?pagina=inicio#explorar" target="_self">Explorar <span aria-hidden="true">↗</span></a>
          <details class="mobile-nav">
            <summary aria-label="Abrir navegação"><span></span><span></span></summary>
            <nav aria-label="Navegação móvel">{links}<a class="mobile-cta" href="?pagina=inicio#explorar" target="_self">Explorar conteúdos ↗</a></nav>
          </details>
        </header>
        """,
        unsafe_allow_html=True,
    )

def render_home() -> None:
    _render_navigation()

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
              <a class="intro-link" href="#explorar" style="text-decoration:none!important;border:0!important">Descubra o que nos conecta <span>↗</span></a>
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
        arrow = (
            '<a class="card-arrow" href="?pagina=sobredivas" target="_self" '
            'aria-label="Conheça o Portal DIVAS">↗</a>'
            if number == "01"
            else '<span class="card-arrow" aria-hidden="true">↗</span>'
        )
        with column:
            st.markdown(
                f"""
                <article class="category-card category-card--{number}">
                  <span class="card-number">{number} <i>—</i> DIVAS</span>
                  {arrow}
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
