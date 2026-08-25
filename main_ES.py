# apps/capacidad_carga.py
import streamlit as st

def main():
    import numpy as np

    st.set_page_config(page_title="GTN | Qa TERZAGHI", page_icon=":material/sort:", layout="centered")

    st.write("Esta aplicación permite calcular **zapatas cuadradas**, **rectangulares** y **circulares** en condiciones drenadas (φ > 0), sin factores de forma, inclinación ni profundidad.")
    st.write("Elige el tipo de cimentación y ajusta los parámetros para el cálculo:")

    tipo_cimentacion = st.selectbox(
        "Seleccione el tipo de cimentación:",
        ["Cuadrada", "Rectangular", "Circular"]
    )

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Geometría de la cimentación**")
        if tipo_cimentacion == "Circular":
            B = st.slider("Diámetro de la cimentación **B** (m)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
        elif tipo_cimentacion == "Rectangular":
            B = st.slider("Ancho de la cimentación **B** (m)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
            L = st.slider("Largo de la cimentación **L** (m)", min_value=0.1, max_value=20.0, value=1.0, step=0.1)
        else:
            B = st.slider("Ancho **B** y largo **L** de la cimentación (m)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)
        Df = st.slider("Profundidad de desplante **Df** (m)", min_value=0.1, max_value=5.0, value=1.0, step=0.1)

        st.divider()

        st.write("**Datos del suelo**")
        gamma = st.slider("Peso volumétrico del suelo **γ** (kN/m³)", min_value=10.0, max_value=25.0, value=18.0, step=0.1)
        c = st.slider("Cohesión del suelo **c** (kPa)", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
        phi = st.slider("Ángulo de fricción interna **φ** (°)", min_value=0.0, max_value=45.0, value=30.0, step=1.0)

        st.divider()

        st.write("**Factor de seguridad**")
        FS = st.slider("Factor de seguridad **FS**", min_value=1.0, max_value=5.0, value=3.0, step=0.1)

    with col2:
        st.image("capcarga1.png")

        # Cambiar ecuación según tipo de cimentación
        if tipo_cimentacion == "Cuadrada":
            st.latex(r"q_u = 1.3cN_c + qN_q + 0.4\gamma B N_\gamma")
            st.caption("Ecuación para cimentación **cuadrada**.")
        elif tipo_cimentacion == "Rectangular":
            st.latex(r"q_u = cN_c + qN_q + \frac{1}{2}\gamma B N_\gamma")
            st.caption("Ecuación para cimentación **rectangular**.")
        else:
            st.latex(r"q_u = 1.3cN_c + qN_q + 0.3\gamma B N_\gamma")
            st.caption("Ecuación para cimentación **circular**.")

        #Mostrar los factores de capacidad de carga (N) de Terzaghi
        st.latex(r"""
        \begin{align*}
            
        N_{q} &=\frac{e^{2\left ( 3\pi /4-\phi /2 \right )tan\left ( \phi  \right )}}{2 cos ^{2} \left ( 45 + \frac{\phi }{2} \right )}\\
                \\
                    
        N_c &= \frac{N_q - 1}{\tan \phi} \\
                \\
                    
        N_{\gamma} &=\frac{1}{2}\left ( \frac{K_{p\gamma }}{cos^{2}(\phi' )}-1 \right )*tan(\phi' )\\
            
        \end{align*}""")
        st.caption("Fuente: Terzaghi, K. (1943). *Theoretical Soil Mechanics*, Wiley, New York.")

        st.divider()

        st.warning("Ajusta los parámetros y haz clic en **CALCULAR** para obtener los resultados.")
        submit = st.button("CALCULAR", type="primary")

    # 🔹 Cálculos (al hacer clic en Calcular)
    if submit:
        # Convertir a radianes
        phi_rad = np.radians(phi)

        # Coeficientes de Terzaghi
        Nq = np.exp(2*(3*np.pi/4-phi_rad/2)*np.tan(phi_rad))/(2*np.cos(np.pi/4+phi_rad/2)**2)
        Nc = (Nq - 1) / np.tan(phi_rad) if phi != 0 else 5.7  # Nc ≈ 5.7 para φ = 0
        
        # Diccionario de valores Ny (Nγ) según phi, calculados por De Kumbhojkar 1993 (para zapata cuadrada)
        ny_dict = {
            0: 0.0,
            1: 0.01,
            2: 0.04,
            3: 0.06,
            4: 0.10,
            5: 0.14,
            6: 0.20,
            7: 0.27,
            8: 0.35,
            9: 0.44,
            10: 0.56,
            11: 0.69,
            12: 0.85,
            13: 1.04,
            14: 1.26,
            15: 1.52,
            16: 1.82,
            17: 2.18,
            18: 2.59,
            19: 3.07,
            20: 3.64,
            21: 4.31,
            22: 5.09,
            23: 6.00,
            24: 7.08,
            25: 8.43,
            26: 9.84,
            27: 11.60,
            28: 13.70,
            29: 16.18,
            30: 19.13,
            31: 22.65,
            32: 26.87,
            33: 31.94,
            34: 38.04,
            35: 45.41,
            36: 54.36,
            37: 65.27,
            38: 78.61,
            39: 95.03,
            40: 115.31,
            41: 140.51,
            42: 171.99,
            43: 211.56,
            44: 261.60,
            45: 325.34,
            46: 407.11,
            47: 512.84,
            48: 650.67,
            49: 831.99,
            50: 1072.80
        }

        # Interpolación lineal si phi no está en el diccionario
        phi_keys = sorted(ny_dict.keys())
        if phi in ny_dict:
            Ny = ny_dict[phi]
        else:
            for i in range(len(phi_keys)-1):
                if phi_keys[i] < phi < phi_keys[i+1]:
                    # Interpolación lineal
                    Ny = ny_dict[phi_keys[i]] + (ny_dict[phi_keys[i+1]] - ny_dict[phi_keys[i]]) * (phi - phi_keys[i]) / (phi_keys[i+1] - phi_keys[i])
                    break
                else:
                    Ny = ny_dict[phi_keys[-1]]  # Si phi > max key

        # Cálculo de qu y qadm (FS = 3 por defecto)
        q = gamma * Df

        # 🔹 Factor según tipo de cimentación
        if tipo_cimentacion == "Cuadrada":
            factor_formag = 0.4
        elif tipo_cimentacion == "Rectangular":
            factor_formag = 0.5
        else:
            factor_formag = 0.3

        if tipo_cimentacion == "Rectangular":
            factor_formac = 0.0
        else:
            factor_formac = 1.3

        q = gamma * Df
        qu = (factor_formac * c * Nc) + (q * Nq) + (factor_formag * gamma * B * Ny)
        qadm = qu / FS

        # POP-UP DE ÉXITO - Esto aparecerá en medio de la pantalla
        st.success("¡Cálculo completado!", icon="✅")

        # Eso muestra los globos
        st.balloons()
        
        st.subheader("📊 Resultados:")
        st.write(f"**Tipo de cimentación:** {tipo_cimentacion}")
        st.write(f"**Nc =** {Nc:.2f}")
        st.write(f"**Nq =** {Nq:.2f}")
        st.write(f"**Nγ =** {Ny:.2f}")
        st.info(f"Capacidad de carga última **qu = {qu:.2f} kPa**")
        st.write(f"Capacidad de carga admisible (FS={FS}) **qadm = {qadm:.2f} kPa**")
        st.success(f"Capacidad de carga TOTAL DEL ELEMENTO **Qu = {(qadm * B * L):.2f} kPa**")


        #st.markdown("**Nota:** El uso de esta aplicación es únicamente orientativo. Se recomienda corroborar la información con un especialista en geotecnia.")
        st.markdown("⚠️ **Descarga de responsabilidad:** Esta aplicación es una herramienta educativa y no sustituye la evaluación de un ingeniero geotécnico calificado. Consulta siempre a un profesional para el diseño final.")
        #st.image("anunciate_aqui.gif", use_container_width=True)
        st.write("Agradecemos a los usuarios su retroalimentación para mejorar esta herramienta. Si tiene sugerencias o detecta errores, puede contactarnos a través de nuestras redes sociales o al correo electrónico geotecniapps@gmail.com.")
        st.markdown("<center><h5>Made by GeotecniApps.com</h5></center>", unsafe_allow_html=True)
        # Mostrar la ecuacion de capacidad de carga de terzagui con los valores insertados

