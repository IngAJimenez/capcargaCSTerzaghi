import streamlit as st
import main_ES
import main_EN


# --- 1. Inicialización del Estado de Sesión ---
# Utilizamos st.session_state para almacenar y mantener el estado del idioma.
# Si 'language' no existe en el estado de sesión, lo inicializamos a 'Spanish'.
if 'language' not in st.session_state:
    st.session_state.language = 'Spanish'

# --- 2. Funciones Callback para cambiar el Idioma ---
# Estas funciones actualizan el valor de st.session_state.language
# y se activan cuando se pulsa un botón.

def set_language_english():
    """Cambia el idioma en el estado de sesión a Inglés."""
    st.subheader("Hello! This is a Multilingual Application")
    st.markdown("You have selected English 🇺🇸")
    st.markdown("Puede volver a Español 🇪🇸 dando click en el botón 'Español' de abajo.")
    st.session_state.language = 'English'

def set_language_spanish():
    """Cambia el idioma en el estado de sesión a Español."""
    st.subheader("¡Hola! Esta es una Aplicación Multilingüe")
    st.markdown("Ha seleccionado Español 🇪🇸 ")
    st.markdown("You can switch to English 🇺🇸 by clicking the 'English' button below.")
    st.session_state.language = 'Spanish'

#st.markdown("Seleccionar Idioma")
# --- 3. Renderizado de Botones ---
# Creamos dos columnas para los botones y les asignamos las funciones callback.
# Se usa 'disabled' para indicar qué idioma está activo actualmente.
col1, col2 = st.columns(2)

with col1:
    st.button(
        "English 🇺🇸",
        on_click=set_language_english,
        disabled=st.session_state.language == 'English',
        use_container_width=True
    )

with col2:
    st.button(
        "Español 🇪🇸",
        on_click=set_language_spanish,
        disabled=st.session_state.language == 'Spanish',
        use_container_width=True
    )

st.divider()

# --- 4. Renderizado de Contenido Dinámico ---
# El contenido de la aplicación cambia basado en el valor actual de st.session_state.language.

if st.session_state.language == 'Spanish':
    
    main_ES.main() #corre la app en español de main_ES.py
    st.info("Presiona el botón 'English' para cambiar el idioma.")

elif st.session_state.language == 'English':
    
    main_EN.main() #corre la app en inglés de main_EN.py
    st.info("Click the 'Español' button to switch languages.")

