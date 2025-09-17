import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Si tienes la función real, importa así:
# from precog import predecir_riesgo

# Simulación temporal de la función de predicción
def predecir_riesgo(velocidad_media, intensidad_lluvia):
    # Simulación simple: riesgo aumenta con velocidad e intensidad
    riesgo = min(100, int(velocidad_media * 2 + intensidad_lluvia * 3))
    if riesgo > 80:
        nivel = "ALTO"
    elif riesgo > 50:
        nivel = "MEDIO"
    else:
        nivel = "BAJO"
    return f"{riesgo}% - {nivel}"

def mostrar():
    st.title("Precog: Monitor de Riesgo Táctico")

    # Componente 1: Mapa de Calor de Riesgo
    st.subheader("Mapa de Calor de Riesgo")
    fig, ax = plt.subplots()
    data = np.random.rand(10, 10)
    heatmap = ax.imshow(data, cmap='hot', interpolation='nearest')

    # Triángulo del Peligro (marcar 3 puntos críticos)
    puntos_criticos = [(2, 7), (6, 3), (8, 8)]
    for (y, x) in puntos_criticos:
        ax.plot(x, y, 'bo', markersize=10)
    # Unir los puntos con líneas
    triangle = np.array(puntos_criticos + [puntos_criticos[0]])
    ax.plot(triangle[:,1], triangle[:,0], 'b--', linewidth=2)
    ax.set_title("Mapa de Clústeres con Triángulo del Peligro")
    st.pyplot(fig)

    # Componente 2: Simulador de Riesgo Interactivo
    st.subheader("Simulador de Riesgo Interactivo")
    velocidad_media = st.slider("Velocidad Media (km/h)", 0, 120, 60)
    intensidad_lluvia = st.slider("Intensidad de Lluvia (mm/h)", 0, 50, 10)
    nivel_riesgo = predecir_riesgo(velocidad_media, intensidad_lluvia)
    st.markdown(f"**Nivel de Riesgo en Cascada:** {nivel_riesgo}")
