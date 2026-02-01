#Computación en la Nube 
#Clase 13-01-2026

###Conversor de Monedas###

#Importamos la librería de streamlit
import streamlit as st

#Nos sirve para poner un titulo a nuestro programa
st.title("Conversor de Lempiras a Dolares")

#Declaración de variable donde vamos a recibir la cantidad de Lempiras
lempiras=st.number_input("Ingrese la cantidad de Lempiras", min_value=0.0)

#Aquí ocurre la magia, es la lógica del programa
if st.button ("Procesar"):
    dolares=lempiras/26.00
    st.write(f"El equivalente en dólares es : ${dolares:.2f}")
