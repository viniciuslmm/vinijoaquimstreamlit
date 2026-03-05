import streamlit as st
import pandas as pd
import numpy as np

# Título do aplicativo
st.title('Meu Primeiro Dashboard no Render')
st.write('Este é um exemplo de gráfico rodando no Streamlit.')

# Gerando dados aleatórios para o gráfico
dados = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['Linha A', 'Linha B', 'Linha C']
)

# Criando o gráfico de linhas
st.line_chart(dados)