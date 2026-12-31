
import base64

import streamlit as st
import pandas as pd
import sqlite3 as sql
import constantes as co

from constantes import COPYRIGHT, APP
from funciones import lista_libros, presentar_encabezado, lista_libros, lista_titulos, lista_autores, conectarse_fabacti, save_data

if 'usuario' in st.session_state:
    presentar_encabezado()

    df = lista_libros()
    dlibr = df
    totallibros = len(dlibr)
    dlibr = dlibr.sort_values(by = 'titulo', ascending=True)
    
    st.title(APP + " - Biblioteca")
    st.subheader(f"Total libros: {totallibros}")

    totallibros, consultatitulo, consultaautor, lista = st.tabs(['Libros', 'Consulta por titulo', 'Consulta por autor', 'Lista de libros'])

    with consultatitulo:
        libros = lista_titulos()
        buscar = st.selectbox('Seleccionar ',libros)  
        if buscar:
            libro = df[df['titulo'] == buscar]
            indice = 0
            portada = libro.iat[indice,6]
            col1, col2 = st.columns(2)
            with col1:
                if portada is not None:
                    try: 
                        st.image(portada,caption=libro.iat[indice,3], width = 300)
                    except:
                        st.write('Imagen no encontrada')    
                else:
                    st.write(' Sin IMAGEN')
            with col2:
                st.write('**ISBN**              : ', libro.iat[indice,1])
                st.write('**Tiulo**             : ', libro.iat[indice,2])
                st.write('**Autor**             : ', libro.iat[indice,3])
                st.write('**Leido Miriam**      : ', libro.iat[indice,4])
                st.write('**Leido Luis**        : ', libro.iat[indice,5])
                st.write('**Resumen**           : ', libro.iat[indice,7])
                st.write('**Categoria**         : ', libro.iat[indice,8])
                st.write('**Fecha Publicacion** : ', libro.iat[indice,9])
                st.write('**Editorial**         : ', libro.iat[indice,10])
                st.write('**Paginas**           : ', libro.iat[indice,11])
                st.write('**Comentario**        : ', libro.iat[indice,12])
        else:
            st.write('Libro no encontrado')

    with consultaautor:
        libros = lista_autores()
        buscar = st.selectbox('Seleccionar ',libros)  
        if buscar:
            libro = df[df['autor'] == buscar]
            for linea in libro.iterrows():
                portada = linea[1]['portada'] 
                col1, col2 = st.columns(2)
                with col1:
                    if portada is not None:
                        try: 
                            st.image(portada,caption=linea[1]['titulo'], width = 300)
                        except:
                            st.write('Imagen no encontrada')    
                    else:
                        st.write(' Sin IMAGEN')        
                with col2:
                    st.write('**ISBN**              : ', linea[1]['isbn'])
                    st.write('**Tiulo**             : ', linea[1]['titulo'])
                    st.write('**Autor**             : ', linea[1]['autor'])
                    st.write('**Leidom Miriam**     : ', linea[1]['leidom'])
                    st.write('**Ledo Luis**         : ', linea[1]['leidoa'])
                    st.write('**Resumen**           : ', linea[1]['resumen'])
                    st.write('**Categoria**         : ', linea[1]['categoria'])
                    st.write('**Fecha Publicacion** : ', linea[1]['fechapublicacion'])
                    st.write('**Editorial**         : ', linea[1]['editorial'])
                    st.write('**Paginas**           : ', linea[1]['paginas'])
                    st.write('**Comentario**        : ', linea[1]['comentario'])
    
        else:
            st.write('Libro no encontrado')
    
    with lista:

        #st.dataframe(dlibr) 
        # Mostrar editor interactivo
        edited_df = st.data_editor(dlibr, num_rows="dynamic")
                     #column_config = {'id_libros':None,'Leidom':None, 'Leidoa':None,'portada':None})
        # Botón para guardar cambios

        if st.button("Guardar cambios"):
            conn = sql.connect(co.BD)
            save_data(conn, edited_df, "libros")
            conn.close()

    with totallibros:

        # 3. CSS para el efecto hover sobre la portada
        st.markdown("""
        <style>
        .book-card {
            position: relative;
            width: 100%;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.25);
            margin-bottom: 20px;
        }

        .book-card img {
            width: 100%;
            height: 320px;
            object-fit: cover;
            display: block;
            transition: transform 0.3s ease;
        }

        .book-overlay {
            position: absolute;
            inset: 0;
            background: rgba(15, 23, 42, 0.88);
            color: #ffffff;
            padding: 16px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            opacity: 0;
            transition: opacity 0.25s ease;
            overflow-y: auto;
        }

        .book-card:hover .book-overlay {
            opacity: 1;
        }

        .book-card:hover img {
            transform: scale(1.05);
        }

        .book-overlay h4 {
            margin: 0 0 8px 0;
            font-size: 1.05rem;
            color: #f8fafc;
        }

        .book-overlay p {
            margin: 3px 0;
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        </style>
        """, unsafe_allow_html=True)

        # 4. Mostrar las portadas en cuadrícula (4 columnas por fila)
        st.title("Catálogo de Libros")
        libros = dlibr.to_dict(orient='records')

        columnas_por_fila = 4
        cols = st.columns(columnas_por_fila)

        for i, libro in enumerate(libros):

            if libro["portada"] is not None:
                try:
                    with open(libro["portada"], "rb") as f:
                        data = base64.b64encode(f.read()).decode()
                    src = f"data:image/jpeg;base64,{data}"
                except Exception as e:
                    #st.write(f"Error al cargar la portada de {libro['titulo']}: {e}")
                    src = None

            card_html = f"""
            <div class="book-card">
                <img src="{src}" alt="{libro['titulo']}">
                <div class="book-overlay">
                    <h4>{libro['titulo']}</h4>
                    <p><strong>Autor:</strong> {libro['autor']}</p>
                    <p><strong>ISBN:</strong> {libro['isbn']}</p>
                    <p><strong>Editorial:</strong> {libro['editorial']}</p>
                    <p><strong>Páginas:</strong> {libro['paginas']}</p>
                    <p><strong>Categoria:</strong> {libro['categoria']}</p>
                    <p><strong>Fecha Publicación:</strong> {libro['fechapublicacion']}</p>
                </div>
            </div>
            """
            with cols[i % columnas_por_fila]:
                if libro["portada"] is not None:
                    st.markdown(card_html, unsafe_allow_html=True)
        
    st.divider()
    st.write(COPYRIGHT)

else:
    conectarse_fabacti()