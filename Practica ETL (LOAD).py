#!/usr/bin/env python
# coding: utf-8

# In[1]:


# -*- coding: utf-8 -*-
import pandas as pd
import sqlite3

def ejecutar_etl():
    csv_url = "https://raw.githubusercontent.com/NationalSpark37/Practica-ETL-LOAD-/refs/heads/main/members%20(1).csv"

    try:
        df = pd.read_csv(csv_url)
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return

    # Base de datos nombrada con las iniciales del alumno (LM)
    db_name = "database_LM.db"
    conn = sqlite3.connect(db_name)

    try:
        # Carga determinista: reemplaza la tabla si existe y omite el índice de Pandas
        df.to_sql('miembros', conn, if_exists='replace', index=False)
        print("Fase LOAD completada con éxito.")

        # Extracción del esquema para validación de la práctica
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(miembros);")
        for col in cursor.fetchall():
            print(f"Columna: {col[1]} | Tipo: {col[2]}")

    except Exception as e:
        print(f"Error en la base de datos: {e}")
    finally:
        # Cierre seguro de la conexión para evitar bloqueos en el archivo .db
        conn.close()

if __name__ == "__main__":
    ejecutar_etl()


# In[ ]:




