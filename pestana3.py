import streamlit as st

# Definición de protocolos y sus fichas técnicas
protocolos = {
    "VÍSPERA": {
        "disparador": "Condiciones normales, vigilancia preventiva.",
        "acciones": [
            "Monitoreo continuo de sensores.",
            "Preparación de equipos de respuesta.",
            "Comunicación de estado verde a todos los equipos."
        ]
    },
    "CÓDIGO ROJO": {
        "disparador": "Viento > 80 km/h o Inundación > 50 cm.",
        "acciones": [
            "Activación de equipos de emergencia.",
            "Evacuación de zonas críticas.",
            "Comunicación de alerta máxima (TITÁN)."
        ]
    },
    "RENACIMIENTO": {
        "disparador": "Condiciones post-crisis, inicio de recuperación.",
        "acciones": [
            "Evaluación de daños.",
            "Restablecimiento de operaciones.",
            "Comunicación de estado de recuperación."
        ]
    }
}

def determinar_protocolo(viento, inundacion):
    if viento > 80 or inundacion > 50:
        return "CÓDIGO ROJO"
    elif viento < 30 and inundacion < 10:
        return "VÍSPERA"
    else:
        return "RENACIMIENTO"

def mostrar():
    st.title("K-Lang: Manual de Batalla Interactivo")

    # Componente 1: Selector de Protocolos
    st.subheader("Selector de Protocolos")
    protocolo_sel = st.selectbox(
        "Selecciona un protocolo",
        list(protocolos.keys())
    )
    ficha = protocolos[protocolo_sel]
    st.markdown(f"**Disparador:** {ficha['disparador']}")
    st.markdown("**Secuencia de acciones:**")
    for accion in ficha['acciones']:
        st.markdown(f"- {accion}")

    st.markdown("---")

    # Componente 2: Simulador de Protocolos
    st.subheader("Simulador de Protocolos (Datos en Tiempo Real)")
    viento = st.slider("Velocidad del Viento (km/h)", 0, 120, 20)
    inundacion = st.slider("Nivel de Inundación (cm)", 0, 100, 0)
    protocolo_activo = determinar_protocolo(viento, inundacion)

    if protocolo_activo == "CÓDIGO ROJO":
        st.markdown(
            f"<div style='background-color:#ff4d4d;padding:20px;border-radius:10px;text-align:center;font-size:24px;color:white;'>"
            f"PROTOCOLO ACTIVO: <b>CÓDIGO ROJO: TITÁN</b></div>",
            unsafe_allow_html=True
        )
    elif protocolo_activo == "VÍSPERA":
        st.markdown(
            f"<div style='background-color:#4caf50;padding:20px;border-radius:10px;text-align:center;font-size:24px;color:white;'>"
            f"PROTOCOLO ACTIVO: <b>VÍSPERA</b></div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div style='background-color:#2196f3;padding:20px;border-radius:10px;text-align:center;font-size:24px;color:white;'>"
            f"PROTOCOLO ACTIVO: <b>RENACIMIENTO</b></div>",
            unsafe_allow_html=True
        )
