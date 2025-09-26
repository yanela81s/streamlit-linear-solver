"""
Streamlit - Aplicativo sencillo para resolver ecuaciones de primer grado (sin sympy)
Archivo: app.py
Requisitos (requirements.txt):
  streamlit>=1.24

Descripción breve:
- Resuelve ecuaciones lineales en una variable (ej: 2*x + 3 = 7).
- La incógnita debe ser un número entero para validación.
- El usuario puede proponer una respuesta (entera) y pulsar "Verificar". Si es correcta, la app celebra con globitos (st.balloons()).

"""

import streamlit as st

st.set_page_config(page_title="Ecuaciones de 1er grado", layout="centered")

st.title("🧮 Ecuaciones de primer grado (modo interactivo)")
st.write("Escribe una ecuación lineal con una sola incógnita (x). La solución debe ser un entero.")

st.sidebar.header("Instrucciones")
st.sidebar.markdown(
    "- Usa `=` para separar lados de la ecuación (ej: `2*x + 3 = 7`).\n"
    "- Usa `*` para multiplicar (ej: `2*x`).\n"
    "- Después de resolver, introduce tu respuesta entera y pulsa **Verificar**.\n"
    "- Si tu respuesta es correcta, ¡globitos! 🎈"
)

# Entrada de ecuación
eq_input = st.text_input("Ecuación (ej: 3*x - 5 = 10):", "2*x + 3 = 7")

# Resolver ecuación sin sympy: suponemos forma ax + b = c
def resolver_ecuacion(expr: str):
    if "=" not in expr:
        return None
    left, right = expr.split("=", 1)
    try:
        # Evaluamos lado izquierdo y derecho como funciones de x
        # Sustituimos 'x' por un valor y deducimos coeficientes a, b
        # Método: asumimos formato ax + b
        # Extraer términos
        left = left.replace(" ", "")
        right = right.replace(" ", "")
        # Solo permitimos operaciones +, -, *, números y x
        # Evaluamos con x=0 y x=1 para calcular a y b
        def eval_side(side, xval):
            return eval(side.replace("x", f"({xval})"))
        L0 = eval_side(left, 0)
        L1 = eval_side(left, 1)
        R0 = eval_side(right, 0)
        R1 = eval_side(right, 1)
        # coeficientes de x
        a = (L1 - L0) - (R1 - R0)
        b = (L0 - R0)
        if a == 0:
            return None
        x_val = -b / a
        return x_val
    except Exception:
        return None

if st.button("Resolver ecuación"):
    sol = resolver_ecuacion(eq_input)
    if sol is None:
        st.error("No se pudo resolver la ecuación. Verifica el formato (ej: 2*x+3=7).")
        st.session_state['solution'] = None
    else:
        st.write(f"Solución calculada: x = {sol}")
        if abs(sol - int(sol)) < 1e-9:
            st.success("La solución es un entero. Puedes verificar tu respuesta.")
            st.session_state['solution'] = int(sol)
        else:
            st.info("La solución no es un entero exacto. No se puede usar el verificador.")
            st.session_state['solution'] = None

# Área de verificación
st.markdown("---")
st.header("Verifica tu respuesta (solo enteros)")
user_guess = st.number_input("Tu respuesta (entero):", step=1, format="%d")
if 'solution' not in st.session_state:
    st.session_state['solution'] = None

if st.button("Verificar"):
    if st.session_state['solution'] is None:
        st.warning("No hay solución entera disponible. Pulsa primero 'Resolver ecuación'.")
    else:
        correct = int(user_guess) == int(st.session_state['solution'])
        if correct:
            st.success("¡Correcto! 🎉")
            st.balloons()
        else:
            st.error("Incorrecto. Intenta de nuevo.")

st.markdown("---")
st.caption("Nota: este prototipo admite ecuaciones lineales simples de primer grado en la forma ax + b = c.")
