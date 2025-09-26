"""
Streamlit - Generador de ejercicios de MRU (Movimiento Rectilíneo Uniforme)
Archivo: app.py
Requisitos (requirements.txt):
  streamlit>=1.24

Descripción breve:
- Genera ejercicios de MRU (distancia, velocidad o tiempo).
- El usuario elige qué variable quiere calcular.
- La app genera datos aleatorios para las otras dos variables.
- El usuario introduce su respuesta, pulsa **Verificar** y recibe retroalimentación.
- Botón para generar un nuevo ejercicio.
"""

import streamlit as st
import random

st.set_page_config(page_title="Ejercicios MRU", layout="centered")

st.title("🚀 Generador de ejercicios de MRU")
st.write("Resuelve ejercicios de Movimiento Rectilíneo Uniforme. Elige qué calcular: velocidad, distancia o tiempo.")

st.sidebar.header("Instrucciones")
st.sidebar.markdown(
    "1. Elige la variable a calcular.\n"
    "2. Se generarán valores para las otras dos variables.\n"
    "3. Ingresa tu respuesta y pulsa **Verificar**.\n"
    "4. Usa **Nuevo ejercicio** para generar otro problema."
)

# Variables MRU: d = v * t
# Función para generar un ejercicio aleatorio
def generar_ejercicio(modo):
    if modo == "Velocidad":
        distancia = random.randint(50, 500)  # metros
        tiempo = random.randint(5, 50)       # segundos
        solucion = distancia / tiempo
        enunciado = f"Un objeto recorre {distancia} m en {tiempo} s. Calcula la velocidad (m/s)."
        return enunciado, solucion
    elif modo == "Distancia":
        velocidad = random.randint(2, 30)    # m/s
        tiempo = random.randint(5, 50)       # segundos
        solucion = velocidad * tiempo
        enunciado = f"Un objeto se mueve con velocidad constante de {velocidad} m/s durante {tiempo} s. Calcula la distancia recorrida (m)."
        return enunciado, solucion
    elif modo == "Tiempo":
        distancia = random.randint(100, 1000) # metros
        velocidad = random.randint(2, 30)     # m/s
        solucion = distancia / velocidad
        enunciado = f"Un objeto recorre {distancia} m a velocidad constante de {velocidad} m/s. Calcula el tiempo empleado (s)."
        return enunciado, solucion
    else:
        return "", None

# Guardar ejercicio en session_state
if 'enunciado' not in st.session_state:
    st.session_state['enunciado'] = None
if 'solucion' not in st.session_state:
    st.session_state['solucion'] = None
if 'modo' not in st.session_state:
    st.session_state['modo'] = "Velocidad"

# Selección de modo
modo = st.radio("¿Qué quieres calcular?", ("Velocidad", "Distancia", "Tiempo"))
st.session_state['modo'] = modo

col1, col2 = st.columns(2)
with col1:
    if st.button("Nuevo ejercicio"):
        enun, sol = generar_ejercicio(modo)
        st.session_state['enunciado'] = enun
        st.session_state['solucion'] = sol

# Mostrar enunciado
if st.session_state['enunciado']:
    st.subheader("Ejercicio")
    st.write(st.session_state['enunciado'])

    # Entrada de respuesta
    respuesta = st.number_input("Tu respuesta:", format="%.3f")

    if st.button("Verificar"):
        if st.session_state['solucion'] is None:
            st.warning("Primero genera un ejercicio.")
        else:
            sol = st.session_state['solucion']
            if abs(respuesta - sol) < 1e-3:
                st.success("✅ ¡Correcto! 🎉")
                st.balloons()
            else:
                st.error(f"❌ Incorrecto. La respuesta correcta era {sol:.3f}.")
