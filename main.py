import streamlit as st
from pestana1 import mostrar as mostrar_pestana1
from pestana2 import mostrar as mostrar_pestana2
from pestana3 import mostrar as mostrar_pestana3

# Menú lateral para seleccionar pestaña
menu = st.sidebar.selectbox(
    "Selecciona una pestaña",
    ("Inicio", "Pestaña 1", "Pestaña 2", "Pestaña 3")
)

# Mostrar contenido según la pestaña seleccionada
if menu == "Inicio":
    st.title("Dashboard de Mando y Control")
    st.write("Bienvenido. Selecciona una pestaña en el menú lateral.")
elif menu == "Pestaña 1":
    mostrar_pestana1()
elif menu == "Pestaña 2":
    mostrar_pestana2()
elif menu == "Pestaña 3":
    mostrar_pestana3()
