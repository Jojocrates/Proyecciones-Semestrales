# Planeaciones semestrales

Este programa permite a un mentor realizar los complicados registros sin utilizar Excel. Utiliza Streamlit para su funcionamiento, mostrando las páginas y formularios directamente en el navegador.

## Funcionalidades

- Registrar alumnos: Matrícula, Nombre, Apellido.
- Registrar materias: Identificador, Nombre, Tipo (Certificado, Carrera, Común), IdTipo.
- Asignar materias a alumnos y gestionar los registros.
- Consultar reportes:
  - Cantidad de registros por materia.
  - Materias asignadas a un alumno.

## Estructura de tablas generadas

- `alumnos.csv` → `Matricula, Nombre, Apellido`
- `materias.csv` → `Identificador, Nombre, Tipo, IdTipo`
- `registros.csv` → `Matricula, Identificador`

Cada tabla se crea automáticamente la primera vez que se registra un dato y se actualiza con los formularios de la aplicación.

## Requisitos

- Python 3.8+
- Streamlit
- Pandas

## Instalación

pip install streamlit pandas

## Ejecución

streamlit run app.py