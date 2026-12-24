import streamlit as st
import sqlite3

import os
import constantes as co
from funciones import presentar_encabezado, conectarse_fabacti

if 'usuario' in st.session_state:
    presentar_encabezado()
    st.title(co.APP + " - Artes y Hobbies")
    conn = sqlite3.connect(co.BD)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM artes_hobbies ORDER BY titulo")
    artes_hobbies = cursor.fetchall()
    artes, detalle = st.tabs(['Artes y Hobbies', 'Datos detallados'])

    with artes:
        for i, obra in enumerate(artes_hobbies):
            col_img, col_info = st.columns([3, 2], gap="medium")

            with col_img:
                if obra[8] and os.path.exists(obra[8]):
                    st.image(obra[8], use_container_width=True, width = 300)
                else:
                    st.info("Imagen no disponible.")

            with col_info:
                st.subheader(obra[1])
                st.markdown(f"**Autor:** {obra[2]}")
                st.markdown(f"**Categoría:** {obra[3]}")
                if obra[4]:
                    st.markdown(f"**Técnica:** {obra[4]}")
                if obra[5]:
                    st.markdown(f"**Dimensiones:** {obra[5]}")
                if obra[6]:
                    st.markdown(f"**Año:** {int(obra[6])}")
                if obra[7]:
                    st.divider()
                    st.write(obra[7])
    with detalle:
        st.dataframe(artes_hobbies)

    conn.close()    
else:
    conectarse_fabacti()

