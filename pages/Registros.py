import streamlit as st
import pandas as pd
import os

ALUMNOS_CSV = "alumnos.csv"
MATERIAS_CSV = "materias.csv"
REGISTROS_CSV = "registros.csv"

st.set_page_config("Registrar registros")
st.title("Asignar materias a Alumnos")

# --------------------------
# Verificar existencia de alumnos y materias
# --------------------------
if not os.path.exists(ALUMNOS_CSV):
    st.error("No existe la tabla de alumnos. Ve a la página 'Alumnos.py' primero.")
    st.stop()

if not os.path.exists(MATERIAS_CSV):
    st.error("No existe la tabla de materias. Ve a la página 'Materias.py' primero.")
    st.stop()

# --------------------------
# Cargar datos de alumnos y materias
# --------------------------
if "datos" not in st.session_state:
    st.session_state.datos = pd.read_csv(ALUMNOS_CSV)

if "materias" not in st.session_state:
    st.session_state.materias = pd.read_csv(MATERIAS_CSV)

# --------------------------
# Inicializar registros
# --------------------------
if "registros" not in st.session_state:
    if os.path.exists(REGISTROS_CSV):
        st.session_state.registros = pd.read_csv(REGISTROS_CSV)
    else:
        st.session_state.registros = pd.DataFrame(columns=["Matricula", "Identificador"])

# --------------------------
# Dropdowns para seleccionar alumno y materia
# --------------------------
alumno_sel = st.selectbox(
    "Selecciona un alumno (matrícula)",
    st.session_state.datos["Matricula"].tolist()
)

materia_sel = st.selectbox(
    "Selecciona una materia (identificador)",
    st.session_state.materias["Identificador"].tolist()
)

# Mostrar información del alumno y materia seleccionados
alumno_info = st.session_state.datos[st.session_state.datos["Matricula"] == alumno_sel].iloc[0]
materia_info = st.session_state.materias[st.session_state.materias["Identificador"] == materia_sel].iloc[0]

st.write(f"**Alumno:** {alumno_info['Nombre']} {alumno_info['Apellido']}")
st.write(f"**Materia:** {materia_info['Nombre']}")

# --------------------------
# Agregar registro
# --------------------------
if st.button("Agregar registro"):
    if ((st.session_state.registros["Matricula"] == alumno_sel) & 
        (st.session_state.registros["Identificador"] == materia_sel)).any():
        st.error("Este registro ya existe.")
    else:
        nuevo = pd.DataFrame({"Matricula": [alumno_sel], "Identificador": [materia_sel]})
        st.session_state.registros = pd.concat([st.session_state.registros, nuevo], ignore_index=True)
        st.session_state.registros.to_csv(REGISTROS_CSV, index=False)
        st.success("Registro agregado.")
        st.rerun()

# --------------------------
# Mostrar registros existentes con botón borrar
# --------------------------
st.header("Registros existentes")
for idx, fila in st.session_state.registros.iterrows():
    col1, col2, col3 = st.columns([2, 2, 1])

    col1.write(fila["Matricula"])
    col2.write(fila["Identificador"])

    if col3.button("Borrar", key=f"delete_{idx}"):
        st.session_state.registros = st.session_state.registros.drop(idx).reset_index(drop=True)
        st.session_state.registros.to_csv(REGISTROS_CSV, index=False)
        st.rerun()
