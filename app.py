import re
from pathlib import Path

import joblib
import streamlit as st


st.set_page_config(page_title="Analizador de sentimientos")


@st.cache_resource
def cargar_modelo():
    ruta = Path(__file__).with_name("modelo_sentimientos.joblib")
    return joblib.load(ruta)


def limpiar_texto(texto):
    texto = re.sub(r"<[^>]*>", " ", texto.lower())
    texto = re.sub(r"[^a-z0-9\s']", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


st.title("Analizador de sentimientos")

reseña = st.text_area(
    "Escribe o pega una reseña en inglés",
    placeholder="I loved the flavor and would buy this product again.",
)

if st.button("Analizar Sentimiento"):
    texto_limpio = limpiar_texto(reseña)

    if not re.search(r"[a-z0-9]", texto_limpio):
        st.warning("Escribe una reseña antes de analizarla.")
    else:
        modelo = cargar_modelo()
        probabilidades = modelo.predict_proba([texto_limpio])[0]
        indice = probabilidades.argmax()

        st.success(f"Sentimiento: {modelo.classes_[indice]}")
        st.metric("Confianza del modelo", f"{probabilidades[indice]:.1%}")