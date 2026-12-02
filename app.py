
import streamlit as st
import joblib

# Configuración de la página
st.set_page_config(
    page_title="Analizador de Sentimientos",
    page_icon="💬",
    layout="centered"
)

# Cargar modelo entrenado
@st.cache_resource
def cargar_modelo():
    return joblib.load("modelo_sentimientos.joblib")

modelo = cargar_modelo()

# Título
st.title("💬 Analizador de Sentimientos")

st.write(
    "Analiza comentarios y descubre si expresan "
    "un sentimiento positivo, negativo o neutral."
)

# Cuadro de texto
comentario = st.text_area(
    "Escribe tu comentario:",
    placeholder="Ejemplo: This product is amazing!"
)

# Botón de análisis
if st.button("Analizar Sentimiento"):

    if comentario.strip():

        prediccion = modelo.predict([comentario])[0]

        probabilidades = modelo.predict_proba([comentario])[0]

        confianza = max(probabilidades) * 100

        st.subheader("Resultado del análisis")

        if prediccion == "Positivo":
            st.success("😊 Sentimiento: Positivo")

        elif prediccion == "Negativo":
            st.error("😞 Sentimiento: Negativo")

        else:
            st.info("😐 Sentimiento: Neutral")

        st.metric(
            "Nivel de confianza",
            f"{confianza:.2f}%"
        )

    else:
        st.warning("Por favor, escribe un comentario.")
