import streamlit as st
import pandas as pd
import os

CSV_PATH = "materias.csv"

st.set_page_config("Registrar materias")
st.title("Registro de materias")

# --------------------------
# Cargar CSV si existe
# --------------------------
if "materias" not in st.session_state:
    if os.path.exists(CSV_PATH):
        st.session_state.materias = pd.read_csv(CSV_PATH)
    else:
        st.session_state.materias = pd.DataFrame(
            columns=["Identificador", "Nombre", "Tipo", "IdTipo"]
        )

# --------------------------
# Formulario para agregar
# --------------------------
identificador = st.text_input("Número identificador")
nombre = st.text_input("Nombre de la materia")
tipo = st.selectbox("Tipo", ["certificado", "carrera", "común"])
id_tipo = st.text_input("Id del tipo")

if st.button("Agregar"):
    if identificador.strip() and nombre.strip() and id_tipo.strip():

        # --- Validación: evitar duplicados ---
        if identificador in st.session_state.materias["Identificador"].astype(str).values:
            st.error("El número identificador ya existe.")
        else:
            nuevo = pd.DataFrame({
                "Identificador": [identificador],
                "Nombre": [nombre],
                "Tipo": [tipo],
                "IdTipo": [id_tipo]
            })

            st.session_state.materias = pd.concat(
                [st.session_state.materias, nuevo],
                ignore_index=True
            )
            st.session_state.materias.to_csv(CSV_PATH, index=False)
            st.rerun()
    else:
        st.error("Completa todos los campos.")

# --------------------------
# Mostrar tabla manual con headers
# --------------------------
st.header("Materias registradas")

# Fila de headers
h1, h2, h3, h4, h5 = st.columns([2, 3, 2, 2, 1])
h1.markdown("**Identificador**")
h2.markdown("**Nombre**")
h3.markdown("**Tipo**")
h4.markdown("**IdTipo**")
h5.markdown("**Acción**")

# Fila por cada registro
for idx, fila in st.session_state.materias.iterrows():
    col1, col2, col3, col4, col5 = st.columns([2, 3, 2, 2, 1])

    col1.write(fila["Identificador"])
    col2.write(fila["Nombre"])
    col3.write(fila["Tipo"])
    col4.write(fila["IdTipo"])

    if col5.button("Borrar", key=f"delete_{idx}"):
        st.session_state.materias = st.session_state.materias.drop(idx).reset_index(drop=True)
        st.session_state.materias.to_csv(CSV_PATH, index=False)
        st.rerun()
