import streamlit as st

st.title('Calculadora de combustível')

# Inputs
etanol = st.number_input('Digite o valor do etanol', min_value=0.0)
gasolina = st.number_input('Digite o valor da gasolina', min_value=0.0)

if st.button('Resolver'):
    if gasolina > 0:
        resultado = etanol / gasolina
        
        if resultado < 0.70:
            msg = 'Abasteça com Etanol chefe 😁✌️'
        else:
            msg = 'Abasteça com gasolina chefe 😁✌️'
        
        st.success(msg)
    else:
        st.error('Digite um valor válido para gasolina')