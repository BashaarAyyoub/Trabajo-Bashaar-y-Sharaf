import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def mostrar():
    st.title("Chronos: Visión Estratégica 2040")
    st.write("Dirigido a la Junta Directiva e Inversores. Selecciona una estrategia para visualizar el futuro de ChronoLogistics y Madrid.")

    col1, col2 = st.columns(2)
    with col1:
        fortaleza = st.button("Fortaleza Verde")
    with col2:
        bunker = st.button("Búnker Tecnológico")

    if fortaleza:
        st.subheader("Fortaleza Verde")
        # Imagen generada (simulada)
        fig, ax = plt.subplots(figsize=(4,3))
        ax.imshow(np.random.rand(100,100,3)*[0.2,0.8,0.2])  # Verde dominante
        ax.axis('off')
        st.pyplot(fig)
        st.markdown("""
        **Defensa:**  
        La Fortaleza Verde representa un Madrid resiliente y sostenible, donde la logística se integra con la naturaleza y la tecnología verde. Esta visión apuesta por energías limpias, movilidad eléctrica y espacios urbanos verdes, garantizando calidad de vida y liderazgo ecológico para ChronoLogistics.
        """)
    elif bunker:
        st.subheader("Búnker Tecnológico")
        # Imagen generada (simulada)
        fig, ax = plt.subplots(figsize=(4,3))
        ax.imshow(np.random.rand(100,100,3)*[0.2,0.2,0.8])  # Azul dominante
        ax.axis('off')
        st.pyplot(fig)
        st.markdown("""
        **Defensa:**  
        El Búnker Tecnológico apuesta por la máxima seguridad y eficiencia mediante automatización, IA y sistemas cerrados. Madrid se convierte en un hub logístico ultratecnológico, protegido ante cualquier amenaza, asegurando la supremacía de ChronoLogistics en el sector.
        """)
    else:
        st.info("Selecciona una estrategia para visualizar el futuro.")
