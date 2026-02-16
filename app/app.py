import streamlit as st
import psycopg2
import pandas as pd
import os

# Configuración de conexión mediante variables de entorno
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "cine_db"),
        user=os.getenv("DB_USER", "usuario"),
        password=os.getenv("DB_PASSWORD", "password123")
    )

st.title("🎬 Mi Videoteca Digital")

try:
    conn = get_connection()
    query = "SELECT * FROM peliculas"
    df = pd.read_sql(query, conn)

    st.subheader("Listado de Películas")
    st.dataframe(df)

    # Consulta simple
    director_buscado = st.selectbox("Filtrar por Director:", df['director'].unique())
    if st.button("Buscar"):
        resultado = df[df['director'] == director_buscado]
        st.write(f"Películas de {director_buscado}:")
        st.table(resultado)
    
    conn.close()
except Exception as e:
    st.error(f"Error conectando a la base de datos: {e}")
