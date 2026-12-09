"""Single-Phase Liquid Cooling Technical Handbook — Streamlit wrapper.

The handbook is one self-contained HTML document (handbook.html). This app
serves it full-screen inside Streamlit and fixes in-page links, which would
otherwise reload the app inside the embedded frame.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Single-Phase Liquid Cooling Technical Handbook",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove Streamlit chrome and padding so the handbook fills the window.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], #MainMenu, footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"] {display:none !important;}
      .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important;}
      [data-testid="stAppViewContainer"] > .main {padding:0 !important;}
      [data-testid="stVerticalBlock"] {gap:0 !important;}
      [data-testid="stElementContainer"]:has(style) {display:none !important;}
      iframe {display:block; width:100% !important; height:100vh !important; height:100dvh !important; border:0;}
    </style>
    """,
    unsafe_allow_html=True,
)

# In-page anchor links (#chapter) inside an embedded document resolve against
# the Streamlit URL and would navigate the frame away. Scroll instead.
LINK_FIX = """
<script>
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href^="#"]');
  if (!a) return;
  var id = decodeURIComponent(a.getAttribute('href').slice(1));
  e.preventDefault();
  var t = id ? document.getElementById(id) : document.body;
  if (t) {
    t.scrollIntoView({behavior: 'smooth', block: 'start'});
    if (t.tabIndex < 0 && !/^(A|BUTTON|INPUT|SELECT|TEXTAREA)$/.test(t.tagName)) t.setAttribute('tabindex', '-1');
    try { t.focus({preventScroll: true}); } catch (err) {}
  }
}, true);
</script>
"""


@st.cache_data(show_spinner=False)
def load_handbook() -> str:
    html = Path(__file__).with_name("handbook.html").read_text(encoding="utf-8")
    return html.replace("</body>", LINK_FIX + "</body>", 1) if "</body>" in html else html + LINK_FIX


components.html(load_handbook(), height=900, scrolling=True)
