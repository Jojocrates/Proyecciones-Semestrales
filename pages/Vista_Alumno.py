import streamlit as st
import pandas as pd
import os

ALUMNOS_CSV = "alumnos.csv"
MATERIAS_CSV = "materias.csv"
REGISTROS_CSV = "registros.csv"

st.set_page_config("Materias por alumno")
st.title("Materias registradas por alumno")

# --------------------------
# Verificar existencia de CSVs
# --------------------------
for csv_file, pagina in [(ALUMNOS_CSV, "Alumnos.py"),
                        (MATERIAS_CSV, "Materias.py"),
                        (REGISTROS_CSV, "Registros.py")]:
    if not os.path.exists(csv_file):
        st.error(f"No existe {csv_file}. Ve a la página '{pagina}' primero.")
        st.stop()

# --------------------------
# Cargar datos
# --------------------------
alumnos = pd.read_csv(ALUMNOS_CSV)
materias = pd.read_csv(MATERIAS_CSV)
registros = pd.read_csv(REGISTROS_CSV)

# --------------------------
# Dropdown para seleccionar alumno
# --------------------------
matricula_sel = st.selectbox(
    "Selecciona un alumno (matrícula)",
    alumnos["Matricula"].tolist()
)

# --------------------------
# Obtener información del alumno
# --------------------------
alumno_info = alumnos[alumnos["Matricula"] == matricula_sel].iloc[0]
st.write(f"**Materias de:** {alumno_info['Nombre']} {alumno_info['Apellido']}")

# --------------------------
# Filtrar registros del alumno
# --------------------------
registros_alumno = registros[registros["Matricula"] == matricula_sel]

# --------------------------
# Obtener materias correspondientes
# --------------------------
materias_alumno = registros_alumno.merge(
    materias[["Identificador", "Nombre", "Tipo", "IdTipo"]],
    left_on="Identificador",
    right_on="Identificador",
    how="left"
)

# --------------------------
# Mostrar tabla
# --------------------------
if materias_alumno.empty:
    st.info("Este alumno no tiene materias registradas.")
else:
    st.table(materias_alumno[["Identificador", "Nombre", "Tipo", "IdTipo"]])
