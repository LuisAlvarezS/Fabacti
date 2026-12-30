import streamlit as st
import time
from datetime import date
import yfinance as yf

from constantes import COPYRIGHT, APP
from funciones import presentar_encabezado, conectarse_fabacti


if 'usuario' in st.session_state:
    presentar_encabezado()
    st.title(APP + " - Finanzas")
    st.subheader('Valor de las acciones en bolsa')
    st.divider()
    start_date = '2025-01-01'
    start_date2 = '2026-01-01'
    end_date = date.today().strftime("%Y-%m-%d")

    listaacciones = ['Oro','Bolsa Colombia','Ecopetrol','Bancolombia', 'Google','Apple','Microsoft','Amazon','Tesla','Meta','CitiGroup', 'Alibaba','S&P 500','AT&T', 'Intel', 'CocaCola', 'Exxon Mobil', 'Walt Disney', 'Toyota','Cisco','Oracle','Nike']
    listasimbolos = ['GC=F','ICOLCAP.CL','EC','CIB','GOOGL', 'AAPL', 'MSFT', 'AMZN', 'TSLA', 'META', 'C', 'BABA', 'FB', 'T', 'INTC', 'KO', 'XOM', 'DIS', 'TM', 'CSCO', 'ORCL', 'NKE']

    datos = yf.Tickers( 'GC=F ICOLCAP.CL EC CIB GOOGL AAPL MSFT AMZN TSLA META C BABA FB T INTC KO XOM DIS TM CSCO ORCL NKE')
    data = yf.download(listasimbolos, start_date2, end_date)
    rendimientos = (data / data.iloc[0] - 1) * 100

    gen_bolsa = st.radio(
    "Seleccione acciones en bolsa",
    listaacciones,
    horizontal= True
)
    st.divider()

    seleccion1 = gen_bolsa
    indice1 = listaacciones.index(seleccion1)
    simbolo1 = listasimbolos[indice1]
    datos11 = datos.tickers[simbolo1].info
    empresa = datos11['symbol'] + "--" + datos11['shortName']
    st.write(f"{empresa}")
    try:
        try:
            st.write(f"**Precio:** USD {datos11['currentPrice']:.2f}")
        except:
            st.write(f"**Precio:** No disponible")
        try:
            st.write(f"**Volumen:** {datos11['volume']:,}")
        except:
            st.write(f"**Volumen:** No disponible")
        try:
            st.write(f"**Capitalización de Mercado:** USD {datos11['marketCap']:,}")
        except:
            st.write(f"**Capitalización de Mercado:** No disponible")
        stock1 = yf.Ticker(simbolo1)
        data1 = stock1.history(start=start_date, end=end_date)
        st.line_chart(data1, y='Close', x_label = empresa, y_label= 'Precio USD', width='stretch')
    except:
        st.write('Sin datos')
    st.divider()  
    st.write(COPYRIGHT)
else:
    conectarse_fabacti()