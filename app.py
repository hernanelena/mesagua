import streamlit as st
import streamlit.components.v1 as components

NUEVA_URL = "https://intasalta.github.io/mesadelagua/"

st.set_page_config(
    page_title="Nos mudamos · Mesa del Agua",
    page_icon="logo_mesa.png",
    layout="centered",
)

# 1) Intenta redirigir automáticamente sin clic
components.html(
    f"""
    <script>
      const url = "{NUEVA_URL}";
      try {{
        if (window.top && window.top !== window.self) {{
          window.top.location.replace(url);
        }} else {{
          window.location.replace(url);
        }}
      }} catch (e) {{
        try {{
          window.parent.location.replace(url);
        }} catch (e2) {{
          // Si el navegador bloquea el salto automático, queda visible el aviso de respaldo
        }}
      }}
    </script>
    """,
    height=0,
)

# 2) Aviso de respaldo si el navegador bloqueó la redirección automática
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2.5rem;
            max-width: 640px;
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.image("logo_mesa.png", width=260)
st.title("¡Nos mudamos a una nueva versión!")
st.markdown(
    """
    El **Mapa Mesa del Agua (Versión 2.0.0)** ahora funciona en una plataforma
    más rápida, moderna y adaptada a celulares, con fotografías instantáneas,
    filtros avanzados, estadísticas interactivas y fichas técnicas en PDF.

    Si no te redirige automáticamente en unos segundos, ingresá desde acá y actualizá tus marcadores:
    """
)

st.link_button(
    "Ir a la nueva Mesa del Agua →",
    NUEVA_URL,
    type="primary",
    use_container_width=True,
)

st.caption(f"Nueva dirección: {NUEVA_URL}")
