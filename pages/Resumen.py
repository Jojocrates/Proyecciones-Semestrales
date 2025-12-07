import streamlit as st
import pandas as pd
import os

ALUMNOS_CSV = "alumnos.csv"
MATERIAS_CSV = "materias.csv"
REGISTROS_CSV = "registros.csv"

st.set_page_config("Registros por materia")
st.title("Cantidad de registros por materia")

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
registros = pd.read_csv(REGISTROS_CSV)
materias = pd.read_csv(MATERIAS_CSV)

# --------------------------
# Contar registros por materia
# --------------------------
conteo = registros.groupby("Identificador").size().reset_index(name="Cantidad de registros")

# Unir con nombres y tipos de las materias
tabla = conteo.merge(
    materias[["Identificador", "Nombre", "Tipo", "IdTipo"]],
    on="Identificador",
    how="left"
)

# Reordenar columnas
tabla = tabla[["Identificador", "Cantidad de registros", "Nombre", "Tipo", "IdTipo"]]

# --------------------------
# Mostrar tabla
# --------------------------
st.table(tabla)
