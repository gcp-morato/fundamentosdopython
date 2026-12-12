
import streamlit as st
st.title("Área do Quadrado")
lado = st.number_input("Digite a medida do lado do quadrado:")
area = lado * lado
st.write("A área do quadrado é:", area)
