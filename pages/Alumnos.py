import streamlit as st
import pandas as pd
import os

CSV_PATH = "alumnos.csv"

st.set_page_config("Registrar alumnos")
st.title("Registro de alumnos")

# --------------------------
# Cargar CSV si existe
# --------------------------
if "datos" not in st.session_state:
    if os.path.exists(CSV_PATH):
        st.session_state.datos = pd.read_csv(CSV_PATH)
    else:
        st.session_state.datos = pd.DataFrame(
            columns=["Matricula", "Nombre", "Apellido"]
        )

# --------------------------
# Formulario para agregar
# --------------------------
matricula = st.text_input("Matrícula")
nombre = st.text_input("Nombre")
apellido = st.text_input("Apellido")

if st.button("Agregar"):
    if matricula.strip() and nombre.strip() and apellido.strip():

        # --- Validación: evitar matrículas duplicadas ---
        if matricula in st.session_state.datos["Matricula"].astype(str).values:
            st.error("La matrícula ya existe.")
        else:
            nuevo = pd.DataFrame({
                "Matricula": [matricula],
                "Nombre": [nombre],
                "Apellido": [apellido]
            })

            st.session_state.datos = pd.concat(
                [st.session_state.datos, nuevo],
                ignore_index=True
            )
            st.session_state.datos.to_csv(CSV_PATH, index=False)
            st.rerun()
    else:
        st.error("Ingresa todos los campos.")

# --------------------------
# Mostrar tabla con headers manuales
# --------------------------
st.header("Alumnos registrados")

# Encabezados
h1, h2, h3, h4 = st.columns([2, 2, 2, 1])
h1.markdown("**Matrícula**")
h2.markdown("**Nombre**")
h3.markdown("**Apellido**")
h4.markdown("**Acción**")

# Filas
for idx, fila in st.session_state.datos.iterrows():
    col1, col2, col3, col4 = st.columns([2, 2, 2, 1])

    col1.write(fila["Matricula"])
    col2.write(fila["Nombre"])
    col3.write(fila["Apellido"])

    if col4.button("Borrar", key=f"delete_{idx}"):
        st.session_state.datos = st.session_state.datos.drop(idx).reset_index(drop=True)
        st.session_state.datos.to_csv(CSV_PATH, index=False)
        st.rerun()
